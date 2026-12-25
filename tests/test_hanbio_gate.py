import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path


GATE = Path(__file__).resolve().parents[1] / ".agents/skills/hanbio/scripts/hanbio_gate.py"


class GateTests(unittest.TestCase):
    def setUp(self):
        temporary = tempfile.TemporaryDirectory()
        self.addCleanup(temporary.cleanup)
        self.run_dir = Path(temporary.name).resolve() / "run with spaces"

    def cli(self, *args, failure=None):
        result = subprocess.run(
            [sys.executable, str(GATE), "--run-dir", str(self.run_dir), *map(str, args)],
            capture_output=True, text=True, encoding="utf-8", check=False,
        )
        if failure is not None:
            self.assertNotEqual(result.returncode, 0, result.stdout)
            self.assertIn(failure, result.stderr)
            return None
        self.assertEqual(result.returncode, 0, result.stderr)
        return json.loads(result.stdout)

    def init(self):
        return self.cli("init", "--question", "Synthetic test question")

    def stage_args(self, state):
        return "--stage", state["stage"], "--attempt", state["attempt"]

    def fill(self, state):
        directory = Path(state["attempt_dir"])
        for name in state["required_artifacts"]:
            (directory / name).write_text(f"Synthetic: {name}", encoding="utf-8")
        return directory

    def review(self, state, *options):
        self.fill(state)
        pending = self.cli("review", *self.stage_args(state), *options)
        self.assertEqual(pending["status"], "awaiting_confirmation")
        self.assertEqual(pending["stage"], state["stage"])
        return pending

    def approve(self, state, *options):
        return self.cli("confirm", "--review-id", self.review(state, *options)["review_id"])

    def test_explicit_confirmation_and_required_files(self):
        self.cli("status", failure="state.json")
        self.assertFalse(self.run_dir.exists())
        state = self.init()
        self.cli("init", "--question", "Different", failure="already has")
        self.cli("review", *self.stage_args(state), failure="Missing or empty")
        directory = self.fill(state)
        (directory / "run-log.md").write_text("")
        self.cli("review", *self.stage_args(state), failure="run-log.md")
        pending = self.review(state)
        self.assertEqual(pending, self.cli("status"))
        self.cli("confirm", "--review-id", "1-r99", failure="No matching")
        next_stage = self.cli("confirm", "--review-id", pending["review_id"])
        self.assertEqual((next_stage["stage"], next_stage["status"]), ("2", "working"))
        self.assertEqual(next_stage["history"][0]["review_id"], pending["review_id"])
        self.cli("confirm", "--review-id", pending["review_id"], failure="No matching")

    def test_block_retry_and_changed_artifacts(self):
        state = self.init()
        first = self.fill(state)
        self.cli("block", *self.stage_args(state), "--reason", "Missing sources")
        self.assertEqual(self.cli("status")["blocker"], "Missing sources")
        self.cli("review", *self.stage_args(state), failure="Only a working")
        second = self.cli("retry", *self.stage_args(state))
        self.cli("retry", *self.stage_args(state), failure="does not match")
        directory = self.fill(second)
        extra = directory / "report.html"
        extra.write_text("<p>First version</p>", encoding="utf-8")
        pending = self.review(second, "--artifact", "report.html")
        extra.write_text("<p>Other version</p>", encoding="utf-8")
        self.cli("confirm", "--review-id", pending["review_id"], failure="artifacts changed")
        third = self.cli("retry", *self.stage_args(second))
        self.assertTrue((first / "run-log.md").is_file())
        self.assertEqual(extra.read_text(encoding="utf-8"), "<p>Other version</p>")
        fresh = self.review(third)
        self.cli("confirm", "--review-id", pending["review_id"], failure="No matching")
        self.assertEqual(self.cli("confirm", "--review-id", fresh["review_id"])["stage"], "2")

    def test_routes_and_optional_revision(self):
        base = self.run_dir
        for route, expected in (("A", ["4A"]), ("B", ["4B"]), ("AB", ["4A", "4B"])):
            with self.subTest(route=route):
                self.run_dir = base / route
                state = self.init()
                self.cli("revision", failure="after stage 6")
                self.fill(state)
                self.cli("review", *self.stage_args(state), "--route", "A", failure="stage 3 only")
                state = self.approve(self.approve(state))
                self.fill(state)
                self.cli("review", *self.stage_args(state), failure="required for stage 3")
                pending = self.review(state, "--route", route)
                self.assertIsNone(pending["route"])
                state = self.cli("confirm", "--review-id", pending["review_id"])
                self.assertEqual(state["route"], route)
                for stage in [*expected, "5", "6"]:
                    self.assertEqual(state["stage"], stage)
                    state = self.approve(state)
                self.assertEqual(state["status"], "complete")
                self.assertIsNone(state["stage"])
                self.assertEqual([item["stage"] for item in state["history"]],
                                 ["1", "2", "3", *expected, "5", "6"])
                revision = self.cli("revision")
                self.assertEqual(revision["stage"], "R")
                self.assertEqual(self.approve(revision)["status"], "complete")
                self.cli("revision", failure="available once")

    def test_artifacts_cannot_escape_current_attempt(self):
        state = self.init()
        directory = self.fill(state)
        outside = directory.parent / "outside.txt"
        outside.write_text("Outside the attempt", encoding="utf-8")
        for path in ("../outside.txt", "..\\outside.txt", str(outside)):
            self.cli("review", *self.stage_args(state), "--artifact", path,
                     failure="relative path inside the attempt")
        self.assertEqual(self.cli("status")["status"], "working")
        try:
            (directory / "local-link.txt").symlink_to(outside)
        except OSError:
            self.skipTest("Creating symlinks requires extra privileges on this Windows host")
        self.cli("review", *self.stage_args(state), "--artifact", "local-link.txt",
                 failure="Links and reparse points")


if __name__ == "__main__":
    unittest.main()
