# HanBio

HanBio 是一套用于受体沉默、功能恢复和衰老相关机制研究的 Codex 工作流。每个课题独立保存进度和产物，不会一次跑完所有阶段。

## 开始

在 Codex 中打开本项目，用 `$hanbio` 开始，或直接给出已有信息：

```text
$hanbio 开始新课题。课题是［具体问题］，物种或研究模型是［背景］。
输入是［文件或目录；也可写“仅公开文献”］，结果保存到［输出目录］。
```

只输入 `$hanbio` 时，它会询问第一阶段所缺的信息。项目内未指定输出目录时，默认使用 `runs/<课题标识>`，每阶段在单独的尝试目录交付。`确认 1-r01` 这样的编号来自当次交付；`继续` 不算确认。要返工就说明修改项；换会话时用 `$hanbio 继续，输出目录是［原输出目录］` 续跑，仍保留未确认的闸门。

## 安装技能

从 [Releases](https://github.com/crimsonKernel/HanBio/releases) 下载
`HanBio-skill-v*.zip`，解压得到 `hanbio/` 文件夹后，放到：

- 用户级：`%USERPROFILE%\.codex\skills\hanbio`
- 项目级：项目根目录下的 `.agents\skills\hanbio`

ZIP 已包含 `SKILL.md`、阶段手册、闸门脚本和 Codex UI 元数据。安装后在新对话中使用 `$hanbio`。

| 阶段 | 主要交付 |
| --- | --- |
| 1 文献 | Deep 检索报告、证据表、三条可证伪假说 |
| 2 数据库 | BioMCP 核查报告和带来源 ID 的候选清单 |
| 3 机制判断 | A/B 路线的证据、不确定性与缺口 |
| 4A 表观再激活 | 计算与验证框架、对照、QC、读出 |
| 4B 小分子激活 | 正构/别构假说、结构和性质评估、带不确定性的候选排序 |
| 5 多组学 | 机制模型、支持与反证、后续验证 |
| 6 论文 | 稿件、统计报告、图件、引文核查和模拟预审 |

阶段 3 决定后续路线；如果选两条，依次验收 4A 和 4B。只有收到真实的审稿意见才可另外开启返修。关键数据、工具或证据缺失时停在原阶段。工作流不会修改原始数据、代为投稿或提供可执行湿实验方案。

## 项目文件

[技能入口](.agents/skills/hanbio/SKILL.md) · [各阶段手册](.agents/skills/hanbio/references/stages.md) · [阶段闸门](.agents/skills/hanbio/scripts/hanbio_gate.py)

闸门使用 Python 3 标准库，进度保存在每个课题的 `.hanbio/state.json`，不依赖聊天记录。真正的研究步骤仍需要相应的本地技能、BioMCP 和实际数据。测试仅使用临时目录中的合成文件，不会检索文献或访问数据库。

```powershell
python -B -m unittest discover -s tests -v
```
