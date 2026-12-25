"""Persist stage progress and approve only the artifacts sent for review."""

import argparse
import hashlib
import json
import os
import stat
import sys
import tempfile
from contextlib import contextmanager
from pathlib import Path, PureWindowsPath


ARTIFACTS = {
    "1": ("literature-report.md", "evidence.tsv", "hypotheses.md"),
    "2": ("candidates.tsv", "database-report.md"),
    "3": ("mechanism-decision.md",),
    "4A": ("epigenetic-framework.md",),
    "4B": ("structure-report.md", "ranked-candidates.tsv"),
    "5": ("mechanism-model.md", "mechanism-evidence.tsv"),
    "6": ("manuscript.md", "statistics-report.md", "figure-index.md",
          "reference-audit.md", "peer-review.md"),
    "R": ("response.md",),
}


class GateError(ValueError):
    pass


def require(condition, message):
    if not condition:
        raise GateError(message)


def local_path(root, relative):
    unix, windows = Path(relative), PureWindowsPath(relative)
    require(not unix.anchor and not windows.anchor and unix.parts
            and not any(part in (".", "..") or ":" in part for part in windows.parts),
            f"Expected a relative path inside the attempt: {relative}")
    candidate = root.joinpath(*unix.parts)
    for path in (candidate, *candidate.parents):
        try:
            info = path.lstat()
        except FileNotFoundError:
            continue
        require(not stat.S_ISLNK(info.st_mode) and not
                (getattr(info, "st_file_attributes", 0) & stat.FILE_ATTRIBUTE_REPARSE_POINT),
                f"Links and reparse points are not allowed: {path}")
    require(candidate.resolve().is_relative_to(root.resolve()),
            f"Path escapes the run directory: {relative}")
    return candidate


def attempt_path(stage, attempt):
    return f"stage-{stage}/r{attempt:02d}"


def required_artifacts(stage):
    return (*ARTIFACTS[stage], "run-log.md") if stage else ()


def collect(root, attempt_dir, names):
    results = {}
    for name in names:
        file = local_path(attempt_dir, name)
        require(file.is_file() and file.stat().st_size > 0,
                f"Missing or empty artifact: {file}")
        with file.open("rb") as stream:
            results[file.relative_to(root).as_posix()] = hashlib.file_digest(stream, "sha256").hexdigest()
    return results


@contextmanager
def locked(directory):
    lock = directory / "write.lock"
    try:
        lock.mkdir()
    except FileExistsError as error:
        raise GateError(f"Run is locked by another writer: {lock}") from error
    try:
        yield
    finally:
        lock.rmdir()


def write_state(path, state):
    descriptor, temporary = tempfile.mkstemp(dir=path.parent, prefix="state-", suffix=".tmp")
    try:
        with os.fdopen(descriptor, "w", encoding="utf-8") as stream:
            json.dump(state, stream, ensure_ascii=False, indent=2)
            stream.write("\n")
        os.replace(temporary, path)
    finally:
        Path(temporary).unlink(missing_ok=True)


def new_attempt(root, state, stage, attempt=1):
    if stage:
        local_path(root, attempt_path(stage, attempt)).mkdir(parents=True, exist_ok=False)
    state.update(stage=stage, attempt=attempt if stage else None,
                 status="working" if stage else "complete", blocker=None, pending=None)


def next_stage(stage, route):
    if stage == "3":
        return "4B" if route == "B" else "4A"
    if stage == "4A":
        return "4B" if route == "AB" else "5"
    return {"1": "2", "2": "3", "4B": "5", "5": "6", "6": None, "R": None}[stage]


def transition(root, state, args):
    stage, attempt, status = state["stage"], state["attempt"], state["status"]
    if args.command == "revision":
        confirmed = {item["stage"] for item in state["history"]}
        require(status == "complete" and "6" in confirmed and "R" not in confirmed,
                "Revision is available once, after stage 6 is confirmed.")
        new_attempt(root, state, "R")
        return

    if args.command == "confirm":
        pending = state["pending"]
        require(status == "awaiting_confirmation" and pending["review_id"] == args.review_id,
                "No matching pending review; use status to read the current review ID.")
        require(collect(root, root, pending["hashes"]) == pending["hashes"],
                "Reviewed artifacts changed; use retry to prepare a new review.")
        if stage == "3":
            state["route"] = pending["route"]
        state["history"].append(pending)
        new_attempt(root, state, next_stage(stage, state["route"]))
        return

    require(stage == args.stage and attempt == args.attempt,
            "Stage or attempt does not match the current run; use status.")
    if args.command == "retry":
        new_attempt(root, state, stage, attempt + 1)
        return
    require(status == "working", "Only a working attempt can be blocked or submitted for review.")
    if args.command == "block":
        require(args.reason.strip(), "Missing blocker reason.")
        state.update(status="blocked", blocker=args.reason.strip())
        return

    require((stage == "3") == bool(args.route), "--route is required for stage 3 only.")
    directory = local_path(root, attempt_path(stage, attempt))
    hashes = collect(root, directory, (*required_artifacts(stage), *args.artifact))
    state.update(status="awaiting_confirmation",
                 pending={"stage": stage, "attempt": attempt, "route": args.route,
                          "review_id": f"{stage}-r{attempt:02d}",
                          "paths": list(hashes), "hashes": hashes})


def view(root, state):
    stage, pending = state["stage"], state["pending"]
    return {
        **state,
        "run_dir": str(root),
        "attempt_dir": str(root / attempt_path(stage, state["attempt"])) if stage else None,
        "review_id": pending["review_id"] if pending else None,
        "required_artifacts": required_artifacts(stage),
    }


def run(args):
    root = args.run_dir
    require(root.is_absolute() and ".." not in root.parts, "--run-dir must be an absolute path without '..'.")
    state_path = local_path(root, ".hanbio/state.json")
    if args.command == "status":
        return view(root, json.loads(state_path.read_text(encoding="utf-8")))
    if args.command == "init":
        require(args.question.strip(), "Provide a nonempty research question.")
        state_path.parent.mkdir(parents=True, exist_ok=True)
    with locked(state_path.parent):
        if args.command == "init":
            require(not state_path.exists(), "This output directory already has a HanBio run.")
            state = {"question": args.question.strip(), "route": None, "history": []}
            new_attempt(root, state, "1")
        else:
            state = json.loads(state_path.read_text(encoding="utf-8"))
            transition(root, state, args)
        write_state(state_path, state)
    return view(root, state)


def parser():
    command = argparse.ArgumentParser(description=__doc__)
    command.add_argument("--run-dir", type=Path, required=True)
    actions = command.add_subparsers(dest="command", required=True)
    actions.add_parser("init").add_argument("--question", required=True)
    actions.add_parser("status")
    actions.add_parser("revision")
    for name in ("block", "retry", "review"):
        action = actions.add_parser(name)
        action.add_argument("--stage", choices=ARTIFACTS, required=True)
        action.add_argument("--attempt", type=int, required=True)
        if name == "block":
            action.add_argument("--reason", required=True)
        if name == "review":
            action.add_argument("--route", choices=("A", "B", "AB"))
            action.add_argument("--artifact", action="append", default=[])
    actions.add_parser("confirm").add_argument("--review-id", required=True)
    return command


def main():
    args = parser().parse_args()
    try:
        print(json.dumps(run(args), indent=2))
    except (OSError, ValueError, KeyError) as error:
        print(json.dumps({"error": str(error)}), file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
