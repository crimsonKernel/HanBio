# HanBio

**面向受体沉默、功能恢复与衰老机制研究的分阶段 Codex 科研工作流。**

HanBio 是**工作流编排层**，负责按阶段调用你已有的检索、生物信息和论文生产 skills，并用证据与产物闸门管理进度。它不替代或复制这些 skills。每个课题有独立运行目录；每次只推进一个阶段，交付后等待确认，再进入下一阶段。

## 快速开始

在 Codex 中安装技能后，新建对话并输入 `$hanbio`。也可以直接提供研究问题和已有输入：

```text
$hanbio 开始新课题。课题是［具体研究问题］，物种或研究模型是［背景］。
输入是［文件或目录；也可写“仅公开文献”］，结果保存到［输出目录］。
```

如果没有指定输出目录，且当前项目是 HanBio，默认写入 `runs/<课题标识>`。工作流会在其中按阶段和尝试编号保存交付物，例如 `stage-1/r01/`。只提供 `$hanbio` 时，技能会先询问启动当前阶段所需的信息，不会预收后续阶段的全部材料。

## 安装技能

1. 打开 [HanBio Releases](https://github.com/crimsonKernel/HanBio/releases)，下载最新的 `HanBio-skill-v*.zip`。
2. 解压后，将其中的 `hanbio/` 文件夹放到以下任一位置：

   - **用户级**：`%USERPROFILE%\.codex\skills\hanbio`
   - **项目级**：目标项目根目录下的 `.agents\skills\hanbio`

3. 在新的 Codex 对话中输入 `$hanbio`。

压缩包包含 HanBio 的技能入口、阶段手册、阶段闸门脚本和 Codex UI 元数据，**不包含下表列出的依赖 skills**。用户级安装可供个人项目使用；项目级安装仅作用于该项目。依赖 skills 必须在同一 Codex 环境中另外安装且可调用；如果某项缺失，HanBio 会停在该阶段报告缺少项，不会假装调用成功。

## 工作流阶段

| 阶段 | 工作重点 | 主要交付物 |
| --- | --- | --- |
| **1 · 文献证据地图** | Deep 文献检索；梳理共识、争议与研究空白 | 文献报告、证据表、3 条可证伪假说 |
| **2 · 数据库核查** | 通过 BioMCP 核查候选受体、基因、配体、通路和干预证据 | 带来源 ID 的候选清单、数据库报告 |
| **3 · 机制判断** | 综合表达、表观、蛋白和活性证据，判断受体关闭方式 | A/B 路线判断、证据矩阵与缺口 |
| **4A · 表观再激活** | 规划甲基化、染色质及已有扰动证据的计算分析与验证框架 | 分析框架、对照、QC 与读出指标 |
| **4B · 小分子激活** | 检查结构和位点，评估已有候选分子的性质与证据 | 结构报告、带不确定性的候选排序 |
| **5 · 多组学整合** | 整合受体恢复后的细胞状态、通路与衰老相关读出 | 机制模型、支持与反证、后续验证 |
| **6 · 论文生产** | 依次进行写作、统计、制图、引用核查和预审 | 稿件、统计报告、图件、引用核查与预审意见 |

第 3 阶段确定后续路线：可走 4A、4B，或按顺序分别完成并验收 4A 与 4B。关键数据、工具或证据缺失时，工作流会停留在当前阶段并说明缺口。收到真实编辑决定或同行评审意见后，才可启动可选的 **R · 返修** 阶段。

## 已有 Skills 编排

下表列出 HanBio 会按当前阶段加载的依赖。实际调用时按 skill ID 路由；BioSkills 的磁盘目录名可能不同，详见 [阶段依赖与调用映射](.agents/skills/hanbio/references/stages.md#依赖解析规则)。不是每个课题都会调用每个条件性 skill：是否调用由数据类型、输入质量和该 skill 的适用范围决定。

| 阶段 | 编排调用 |
| --- | --- |
| **1 文献** | `paper-search-pro`（Deep 检索和完整报告） |
| **2 数据库** | BioMCP `gene`、`protein`、`drug`、`pathway`、`article` 查询工具；保存工具返回的来源 ID |
| **3 机制判断** | 汇总已确认的阶段 1、2 证据；不预调用路线分析 skills |
| **4A 表观** | `bio-methylation-array-preprocessing`、`bio-methylation-array-qc-filtering`、`bio-methylation-differential-cpg`、`bio-methylation-dmr-detection`；`bio-atac-seq-atac-qc`、`bio-atac-seq-atac-peak-calling`、`bio-atac-seq-consensus-peakset`、`bio-atac-seq-differential-accessibility`；已有筛选适用时用 `bio-crispr-screens-screen-qc` / `bio-crispr-screens-perturb-seq-analysis`；已有扰动特异性证据用 `bio-genome-engineering-off-target-prediction` |
| **4B 小分子** | `bio-structural-biology-structure-validation`、`bio-structural-biology-binding-site-detection`；`bio-molecular-standardization`、`bio-molecular-descriptors`、`bio-pose-validation`、`bio-admet-prediction` |
| **5 多组学** | `bio-single-cell-multimodal-integration`、`bio-pathway-gsea`、`bio-workflows-multi-omics-pipeline`；按数据选择 `bio-workflows-scrnaseq-pipeline` 或 `bio-workflows-multiome-pipeline` |
| **6 论文** | 严格依序：`nature-writing` → `nature-statistics` → `nature-figure` → `nature-ref-verifier` → `nature-reviewer` |
| **R 返修** | 只有真实编辑决定/审稿意见和用户明确要求时，调用 `nature-response` |

各阶段只加载当前需要的 skill 说明和它引用的必要文件；每次调用都传入真实输入目录、当前阶段输出目录，以及下方的来源、预测/实验区分和可复现性约束。缺少 skill、BioMCP 服务、数据或必需配置时阻塞当前阶段，不用回忆补齐结果。

## 阶段交付与确认

每个阶段的产物保存在独立尝试目录中，并包含 `run-log.md`。日志记录输入标识、工具与软件版本、参数、随机种子（如适用）、运行时间和输出位置。确认过的上游产物保持只读，原始数据不作修改。

阶段交付后，技能会给出本轮审核编号，例如 `1-r01`：

- 回复 **`确认 1-r01`** 才会验收该次产出并开放下一阶段。
- 回复 **`返工：［修改项］`** 会开启新尝试，保留之前的产物。
- **`继续`**、`收到` 或预先授权全部阶段，都不算对当前交付的确认。

进度保存在每个课题的 `.hanbio/state.json`，可跨对话续跑。切换对话时可使用 `$hanbio 继续，输出目录是［原输出目录］`；技能会读取闸门状态，不依赖聊天记录重建进度。

## 分析约束

调用分析工具、技能或子代理时，使用以下约束，并填入真实输入与输出路径：

```text
输入是［文件或目录］，结果保存到［输出目录］。
所有引用、数值和数据库结论必须附来源。
计算预测与实验结论分开陈述；缺少数据就停止并告诉我，不要猜。
保存软件版本、参数、随机种子和运行日志，不修改原始数据。
```

HanBio 面向非双用途基础受体研究与现有合规数据；不提供临床治疗建议或可直接执行的湿实验方案，不代为投稿。研究对象、数据或用途不满足安全与证据要求时，工作流会停止相关步骤并说明原因。

## 项目结构

```text
.agents/skills/hanbio/
├── SKILL.md                   # 工作流入口与阶段闸门规则
├── references/stages.md       # 各阶段输入、工具与验收标准
└── scripts/hanbio_gate.py     # 本地进度状态与交付确认
tests/
└── test_hanbio_gate.py        # 阶段状态和确认闸门测试
```

测试使用临时目录中的合成文件，不检索文献或访问数据库。运行闸门测试：

```powershell
python -B -m unittest discover -s tests -v
```
