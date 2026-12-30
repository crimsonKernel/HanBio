# HanBio

**面向受体沉默、功能恢复与衰老机制研究的分阶段 Codex 科研工作流。**

HanBio 是依赖现有科研 skills 的编排层，不复制或替代它们。你可以单独调用任一依赖 skill，也可以用 `$hanbio` 从文献证据地图逐阶段推进到论文预审。集成模式每次只执行一个阶段；提交当前阶段产物并登记 review ID 后，等待你明确确认。

## 两种使用模式

| 模式 | 适用情况 | 入口 |
| --- | --- | --- |
| 单独调用 | 单次文献检索、单个组学或结构分析、独立论文生产 | 直接使用依赖 skill 的调用 ID，例如 `$paper-search-pro`、`$bio-pathway-gsea` 或 `$nature-writing`。各项用途和上游原文见[独立调用的 Skills](#独立调用的-skills)。 |
| HanBio 集成 | 需要按证据、机制判断和确认闸门连续推进的课题 | `$hanbio 开始新课题。课题是……输入是……结果保存到……`。每阶段交付后以当前 review ID 确认，再开放下一阶段。 |

明确调用独立 skill 时，直接按该 skill 的完整说明执行，不会强制启动 HanBio 全流程。依赖的调用 ID 和上游来源集中维护在[依赖目录](.agents/skills/hanbio/references/dependencies.md)，阶段输入、顺序与验收条件见[阶段手册](.agents/skills/hanbio/references/stages.md)。

## 安装

**从 Release 安装 HanBio**

1. 在 [HanBio Releases](https://github.com/crimsonKernel/HanBio/releases) 下载最新的 `HanBio-skill-v*.zip`。
2. 将包中的 `hanbio/` 文件夹解压到 `%USERPROFILE%\.codex\skills\hanbio`（用户级），或目标项目的 `.agents\skills\hanbio`（项目级）。
3. 新建 Codex 对话并调用 `$hanbio`。

当前仓库同步的安装包是 [`HanBio-skill-v0.1.2.zip`](HanBio-skill-v0.1.2.zip)；Release 页面提供正式发布资产和版本记录。

**从仓库使用**

克隆本仓库后，将 `.agents/skills/hanbio` 作为项目级 skill 使用；也可以将该目录复制到用户级 skills 目录。仓库根目录的 `.agents` 路径对应项目级安装布局。

HanBio 发布包和本仓库中的入口只提供编排规则、阶段手册、闸门脚本和 UI 元数据。`paper-search-pro`、BioSkills 及 Nature skills 必须在同一 Codex 环境中另行安装并可调用。BioMCP 是外部 MCP 工具服务，不是本地 skill；需由当前环境提供真实工具定义。缺失的依赖会让 HanBio 停在对应阶段并报告阻塞，不会伪造调用或查询结果。

## 六阶段工作流

下表完整保留最初的可复制指令。技能 ID 使用实际可调用名称；概念族名称（如 `methylation-analysis`）用于说明分类，不是可执行调用 ID。

| 阶段 | 原始可复制指令 | HanBio 实际调用 | 必须产出 | 下一阶段确认 |
| --- | --- | --- | --- | --- |
| 1 文献证据地图 | `$paper-search-pro 用 Deep 档检索“［你的具体课题］”，输出主要共识、争议、研究空白及可核验引用。` | `paper-search-pro` | `literature-report.md`、`evidence.tsv`、`hypotheses.md`（恰好 3 条可证伪假说） | 确认当前 ID，例如 `确认 1-r01` |
| 2 数据库核查 | `使用 BioMCP 核查候选受体、基因、已知配体、相关通路和已有干预证据。不得凭记忆补充。` | BioMCP 当前实际提供的查询工具；调用 schema 后按需核查 gene、protein、drug、pathway、article。记录真实工具名和来源 ID | `candidates.tsv`、`database-report.md` | `确认 2-r01` |
| 3 判断受体关闭机制 | `根据现有表达、甲基化、染色质和蛋白活性证据，区分表达沉默与蛋白功能失活；列出尚缺的关键证据。` | 汇总阶段 1、2 的已确认证据；本阶段不预调用路线分析 skill | `mechanism-decision.md`：证据矩阵、关键缺口和 A/B/AB 路线判断 | `确认 3-r01`，同时确认路线 A、B 或 AB |
| 4A 表观再激活路线 | `使用 bioSkills 的 methylation-analysis、atac-seq、genome-engineering 和 crispr-screens，设计计算分析与验证框架。` | 适用项：`bio-methylation-array-preprocessing`、`bio-methylation-array-qc-filtering`、`bio-methylation-differential-cpg`、`bio-methylation-dmr-detection`；`bio-atac-seq-atac-qc`、`bio-atac-seq-atac-peak-calling`、`bio-atac-seq-consensus-peakset`、`bio-atac-seq-differential-accessibility`；已有筛选数据适用时调用 `bio-crispr-screens-screen-qc` 或 `bio-crispr-screens-perturb-seq-analysis`；仅解释已有扰动时调用 `bio-genome-engineering-off-target-prediction` | `epigenetic-framework.md`：分析流程、对照、QC、读出指标和待开展项 | `确认 4A-r01` |
| 4B 小分子激活路线 | `使用 structural-biology 和 chemoinformatics，完成结构检查、位点分析、候选排序及性质评估；明确区分正构与别构假设。` | `bio-structural-biology-structure-validation`、`bio-structural-biology-binding-site-detection`；适用时调用 `bio-molecular-standardization`、`bio-molecular-descriptors`、`bio-pose-validation`、`bio-admet-prediction` | `structure-report.md`、`ranked-candidates.tsv`；候选预测标出不确定性 | `确认 4B-r01` |
| 5 多组学机制整合 | `联合 single-cell、pathway-analysis 和 workflows，分析受体恢复后的细胞状态、下游通路与衰老相关读出。` | 数据匹配时调用 `bio-single-cell-multimodal-integration`、`bio-pathway-gsea`、`bio-workflows-multi-omics-pipeline`；按数据选择 `bio-workflows-scrnaseq-pipeline`、`bio-workflows-multiome-pipeline` | `mechanism-model.md`、`mechanism-evidence.tsv`：机制模型、支持证据、反证与下一步验证 | `确认 5-r01` |
| 6 论文生产 | `依次调用 $nature-writing、$nature-statistics、$nature-figure、$nature-ref-verifier、$nature-reviewer；需要返修时再用 $nature-response。` | 严格依序：`nature-writing` → `nature-statistics` → `nature-figure` → `nature-ref-verifier` → `nature-reviewer`；真实返修意见且用户要求时才用 `nature-response` | `manuscript.md`、`statistics-report.md`、实际图件与 `figure-index.md`、`reference-audit.md`、`peer-review.md` | `确认 6-r01`；真实返修意见另开 R 阶段 |

4A/4B 由阶段 3 的证据和路线决定；AB 按 4A、4B 顺序逐个完成并分别确认。表中依赖并非每个课题全都强制运行：只有数据存在且 skill 适用时才调用对应的条件性依赖。没有数据时不模拟分析。BioMCP 工具名称以当前环境实际可调用 schema 为准，不能把猜测的名字当作查询结果。详细映射和直接原文见[依赖目录](.agents/skills/hanbio/references/dependencies.md)。

### 原始六阶段指令

以下指令按原始编排保留，可直接复制给 Codex。每次只执行当前阶段，交付后等待 review ID 确认。

**阶段 1 · 文献证据地图**

```text
$paper-search-pro 用 Deep 档检索“［你的具体课题］”，输出主要共识、争议、研究空白及可核验引用。
```

**阶段 2 · 数据库核查**

```text
使用 BioMCP 核查候选受体、基因、已知配体、相关通路和已有干预证据。不得凭记忆补充。
```

**阶段 3 · 判断受体关闭机制**

```text
根据现有表达、甲基化、染色质和蛋白活性证据，区分表达沉默与蛋白功能失活；列出尚缺的关键证据。
```

**阶段 4A · 表观再激活路线**

```text
使用 bioSkills 的 methylation-analysis、atac-seq、genome-engineering 和 crispr-screens，设计计算分析与验证框架。
```

**阶段 4B · 小分子激活路线**

```text
使用 structural-biology 和 chemoinformatics，完成结构检查、位点分析、候选排序及性质评估；明确区分正构与别构假设。
```

**阶段 5 · 多组学机制整合**

```text
联合 single-cell、pathway-analysis 和 workflows，分析受体恢复后的细胞状态、下游通路与衰老相关读出。
```

**阶段 6 · 论文生产**

```text
依次调用 $nature-writing、$nature-statistics、$nature-figure、$nature-ref-verifier、$nature-reviewer；需要返修时再用 $nature-response。
```

## 集成调用示例

**启动新课题**

```text
$hanbio 开始新课题。课题是［具体研究问题］，物种或研究模型是［背景］。
输入是［文件或目录；也可写“仅公开文献”］，结果保存到［输出目录］。
先执行阶段 1，交付后等待我确认。
```

**只使用公开文献**

```text
$hanbio 开始新课题。课题是［具体研究问题］，物种或研究模型是［背景］。
输入是公开文献；结果保存到［输出目录］。先完成阶段 1。
```

**阶段 3 选择路线**

```text
确认 3-r01。后续选择 AB，按 4A、4B 顺序逐阶段交付，每次等待当前 review ID 确认。
```

**确认、返工和续跑**

```text
确认 1-r01
返工：补充［需要修订的内容］，保留当前尝试并创建新尝试供复核。
$hanbio 继续，输出目录是［原输出目录］
```

`继续`、`收到` 或预先授权全部阶段不等于当前阶段确认。确认必须对应本课题当前交付的 review ID。

## 每次分析的约束

```text
输入是［文件或目录］，结果保存到［输出目录］。
所有引用、数值和数据库结论必须附来源。
计算预测与实验结论分开陈述；缺少数据就停止并告诉我，不要猜。
保存软件版本、参数、随机种子和运行日志，不修改原始数据。
```

仅使用公开资料时，要明确写出公开来源和查询范围。报告区分已执行结果、计算预测、数据库注释、实验结论和待验证推断。每次尝试保存 `run-log.md`；已确认的上游产物只读，原始数据不覆盖。

## 独立调用的 Skills

以下每个上游链接都直接指向对应仓库的 `SKILL.md`。BioMCP 单列为 MCP 工具，不提供虚构的本地原文链接。完整条件、调用示例和映射维护在[依赖目录](.agents/skills/hanbio/references/dependencies.md)。

| 调用 ID | 用途 | HanBio 阶段 | 上游原文 |
| --- | --- | --- | --- |
| `paper-search-pro` | Deep 文献检索和证据报告 | 1 | [SKILL.md](https://github.com/O0000-code/paper-search-pro/blob/main/SKILL.md) |
| `bio-methylation-array-preprocessing` | 甲基化阵列预处理 | 4A | [SKILL.md](https://github.com/GPTomics/bioSkills/blob/main/methylation-analysis/array-preprocessing/SKILL.md) |
| `bio-methylation-array-qc-filtering` | 甲基化阵列 QC | 4A | [SKILL.md](https://github.com/GPTomics/bioSkills/blob/main/methylation-analysis/array-qc-filtering/SKILL.md) |
| `bio-methylation-differential-cpg` | 差异 CpG 检验 | 4A | [SKILL.md](https://github.com/GPTomics/bioSkills/blob/main/methylation-analysis/differential-cpg-testing/SKILL.md) |
| `bio-methylation-dmr-detection` | 差异甲基化区域检测 | 4A | [SKILL.md](https://github.com/GPTomics/bioSkills/blob/main/methylation-analysis/dmr-detection/SKILL.md) |
| `bio-atac-seq-atac-qc` | ATAC-seq 质量控制 | 4A | [SKILL.md](https://github.com/GPTomics/bioSkills/blob/main/atac-seq/atac-qc/SKILL.md) |
| `bio-atac-seq-atac-peak-calling` | ATAC 峰调用 | 4A | [SKILL.md](https://github.com/GPTomics/bioSkills/blob/main/atac-seq/atac-peak-calling/SKILL.md) |
| `bio-atac-seq-consensus-peakset` | 共识峰集 | 4A | [SKILL.md](https://github.com/GPTomics/bioSkills/blob/main/atac-seq/consensus-peakset/SKILL.md) |
| `bio-atac-seq-differential-accessibility` | 差异可及性分析 | 4A | [SKILL.md](https://github.com/GPTomics/bioSkills/blob/main/atac-seq/differential-accessibility/SKILL.md) |
| `bio-crispr-screens-screen-qc` | 已有 CRISPR 筛选 QC | 4A | [SKILL.md](https://github.com/GPTomics/bioSkills/blob/main/crispr-screens/screen-qc/SKILL.md) |
| `bio-crispr-screens-perturb-seq-analysis` | 已有 Perturb-seq 分析 | 4A | [SKILL.md](https://github.com/GPTomics/bioSkills/blob/main/crispr-screens/perturb-seq-analysis/SKILL.md) |
| `bio-genome-engineering-off-target-prediction` | 解释已有扰动的脱靶证据 | 4A | [SKILL.md](https://github.com/GPTomics/bioSkills/blob/main/genome-engineering/off-target-prediction/SKILL.md) |
| `bio-structural-biology-structure-validation` | 结构质量检查 | 4B | [SKILL.md](https://github.com/GPTomics/bioSkills/blob/main/structural-biology/structure-validation/SKILL.md) |
| `bio-structural-biology-binding-site-detection` | 结合位点分析 | 4B | [SKILL.md](https://github.com/GPTomics/bioSkills/blob/main/structural-biology/binding-site-detection/SKILL.md) |
| `bio-molecular-standardization` | 分子规范化 | 4B | [SKILL.md](https://github.com/GPTomics/bioSkills/blob/main/chemoinformatics/molecular-standardization/SKILL.md) |
| `bio-molecular-descriptors` | 分子描述符与性质 | 4B | [SKILL.md](https://github.com/GPTomics/bioSkills/blob/main/chemoinformatics/molecular-descriptors/SKILL.md) |
| `bio-pose-validation` | 既有 pose 质量评估 | 4B | [SKILL.md](https://github.com/GPTomics/bioSkills/blob/main/chemoinformatics/pose-validation/SKILL.md) |
| `bio-admet-prediction` | ADMET 性质预测 | 4B | [SKILL.md](https://github.com/GPTomics/bioSkills/blob/main/chemoinformatics/admet-prediction/SKILL.md) |
| `bio-single-cell-multimodal-integration` | 单细胞多模态整合 | 5 | [SKILL.md](https://github.com/GPTomics/bioSkills/blob/main/single-cell/multimodal-integration/SKILL.md) |
| `bio-pathway-gsea` | GSEA 通路分析 | 5 | [SKILL.md](https://github.com/GPTomics/bioSkills/blob/main/pathway-analysis/gsea/SKILL.md) |
| `bio-workflows-multi-omics-pipeline` | 配对多组学流程 | 5 | [SKILL.md](https://github.com/GPTomics/bioSkills/blob/main/workflows/multi-omics-pipeline/SKILL.md) |
| `bio-workflows-scrnaseq-pipeline` | scRNA-seq 流程 | 5 | [SKILL.md](https://github.com/GPTomics/bioSkills/blob/main/workflows/scrnaseq-pipeline/SKILL.md) |
| `bio-workflows-multiome-pipeline` | 单细胞 multiome 流程 | 5 | [SKILL.md](https://github.com/GPTomics/bioSkills/blob/main/workflows/multiome-pipeline/SKILL.md) |
| `nature-writing` | 基于已核实证据写作 | 6 | [SKILL.md](https://github.com/Yuan1z0825/nature-skills/blob/main/skills/nature-writing/SKILL.md) |
| `nature-statistics` | 统计审查与报告 | 6 | [SKILL.md](https://github.com/Yuan1z0825/nature-skills/blob/main/skills/nature-statistics/SKILL.md) |
| `nature-figure` | 科研图件生产与检查 | 6 | [SKILL.md](https://github.com/Yuan1z0825/nature-skills/blob/main/skills/nature-figure/SKILL.md) |
| `nature-ref-verifier` | 逐项核验稿件引用 | 6 | [SKILL.md](https://github.com/Yuan1z0825/nature-skills/blob/main/skills/nature-ref-verifier/SKILL.md) |
| `nature-reviewer` | 论文预审 | 6 | [SKILL.md](https://github.com/Yuan1z0825/nature-skills/blob/main/skills/nature-reviewer/SKILL.md) |
| `nature-response` | 针对真实审稿意见准备返修 | R | [SKILL.md](https://github.com/Yuan1z0825/nature-skills/blob/main/skills/nature-response/SKILL.md) |

## 项目导航

- [HanBio 入口 skill](.agents/skills/hanbio/SKILL.md)
- [阶段手册](.agents/skills/hanbio/references/stages.md)
- [依赖目录与来源映射](.agents/skills/hanbio/references/dependencies.md)
- [阶段闸门脚本](.agents/skills/hanbio/scripts/hanbio_gate.py)
- [闸门测试](tests/test_hanbio_gate.py)

运行闸门测试：

```powershell
python -B -m unittest discover -s tests -v
```
