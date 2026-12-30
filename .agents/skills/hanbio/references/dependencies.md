# HanBio 依赖目录

本文件是调用 ID、调用条件和上游原文链接的维护入口。HanBio 只编排依赖，不复制或替代上游 skill。概念族是分类名；`调用 ID` 才是运行时可调用的名字。上游链接直接指向对应 `SKILL.md`。

## paper-search-pro

| 调用 ID | 概念族 | HanBio 阶段 | 调用条件 | 独立调用示例 | 上游原文 | 备注 |
| --- | --- | --- | --- | --- | --- | --- |
| `paper-search-pro` | 文献检索 | 1，必需 | 新课题证据地图 | `$paper-search-pro 用 Deep 档检索“［课题］”，输出共识、争议、研究空白和可核验引用。` | [SKILL.md](https://github.com/O0000-code/paper-search-pro/blob/main/SKILL.md) | 按原技能要求使用 Deep 报告流程；保存原始返回和检索记录。 |

## BioSkills

BioSkills 的调用 ID 含 `bio-` 前缀。只在相应数据和问题适用时调用标为“条件性”的项目；没有输入就不能把计划或预测写成执行结果。

| 调用 ID | 概念族 | HanBio 阶段 | 调用条件 | 独立调用示例 | 上游原文 | 备注 |
| --- | --- | --- | --- | --- | --- | --- |
| `bio-methylation-array-preprocessing` | methylation-analysis | 4A | 条件性：甲基化阵列原始数据 | `$bio-methylation-array-preprocessing 分析［输入目录］并将可复现产物保存到［输出目录］。` | [SKILL.md](https://github.com/GPTomics/bioSkills/blob/main/methylation-analysis/array-preprocessing/SKILL.md) | 记录阵列平台、参考和预处理参数。 |
| `bio-methylation-array-qc-filtering` | methylation-analysis | 4A | 条件性：阵列 QC | `$bio-methylation-array-qc-filtering 检查［输入目录］中的甲基化阵列数据。` | [SKILL.md](https://github.com/GPTomics/bioSkills/blob/main/methylation-analysis/array-qc-filtering/SKILL.md) | 保留样本/探针排除原因和 QC 指标。 |
| `bio-methylation-differential-cpg` | methylation-analysis | 4A | 条件性：有适当设计的位点比较 | `$bio-methylation-differential-cpg 对［输入目录］执行差异 CpG 分析。` | [SKILL.md](https://github.com/GPTomics/bioSkills/blob/main/methylation-analysis/differential-cpg-testing/SKILL.md) | 需有可核验分组、协变量及实验单位。 |
| `bio-methylation-dmr-detection` | methylation-analysis | 4A | 条件性：区域级问题且有合适数据 | `$bio-methylation-dmr-detection 在［输入目录］检测差异甲基化区域。` | [SKILL.md](https://github.com/GPTomics/bioSkills/blob/main/methylation-analysis/dmr-detection/SKILL.md) | 记录区域方法、参数和基因组版本。 |
| `bio-atac-seq-atac-qc` | atac-seq | 4A | 条件性：ATAC-seq 数据 | `$bio-atac-seq-atac-qc 检查［输入目录］中的 ATAC-seq 数据。` | [SKILL.md](https://github.com/GPTomics/bioSkills/blob/main/atac-seq/atac-qc/SKILL.md) | 阈值必须来自设计或来源，不清楚时标待定。 |
| `bio-atac-seq-atac-peak-calling` | atac-seq | 4A | 条件性：适用的 ATAC-seq reads | `$bio-atac-seq-atac-peak-calling 对［输入目录］进行 ATAC 峰调用。` | [SKILL.md](https://github.com/GPTomics/bioSkills/blob/main/atac-seq/atac-peak-calling/SKILL.md) | 记录参考基因组及调用参数。 |
| `bio-atac-seq-consensus-peakset` | atac-seq | 4A | 条件性：需要跨样本共识峰 | `$bio-atac-seq-consensus-peakset 从［输入目录］构建共识峰集。` | [SKILL.md](https://github.com/GPTomics/bioSkills/blob/main/atac-seq/consensus-peakset/SKILL.md) | 输入峰集和合并规则需可追溯。 |
| `bio-atac-seq-differential-accessibility` | atac-seq | 4A | 条件性：有可比较组别与可及性计数 | `$bio-atac-seq-differential-accessibility 比较［输入目录］的染色质可及性。` | [SKILL.md](https://github.com/GPTomics/bioSkills/blob/main/atac-seq/differential-accessibility/SKILL.md) | 以独立样本为推断单位并记录协变量。 |
| `bio-crispr-screens-screen-qc` | crispr-screens | 4A | 条件性：已有 CRISPR 筛选数据 | `$bio-crispr-screens-screen-qc 检查已有筛选数据［输入目录］。` | [SKILL.md](https://github.com/GPTomics/bioSkills/blob/main/crispr-screens/screen-qc/SKILL.md) | 仅分析已有材料，不生成筛选库或实验参数。 |
| `bio-crispr-screens-perturb-seq-analysis` | crispr-screens | 4A/5 | 条件性：已有 Perturb-seq 数据 | `$bio-crispr-screens-perturb-seq-analysis 分析已有 Perturb-seq 数据［输入目录］。` | [SKILL.md](https://github.com/GPTomics/bioSkills/blob/main/crispr-screens/perturb-seq-analysis/SKILL.md) | 不从单细胞数推断独立生物学重复数。 |
| `bio-genome-engineering-off-target-prediction` | genome-engineering | 4A | 条件性：解释已有扰动材料的脱靶证据 | `$bio-genome-engineering-off-target-prediction 评估［已有扰动材料］的特异性证据。` | [SKILL.md](https://github.com/GPTomics/bioSkills/blob/main/genome-engineering/off-target-prediction/SKILL.md) | HanBio 仅解释已有材料，不设计或优化编辑序列。 |
| `bio-structural-biology-structure-validation` | structural-biology | 4B | 条件性：有可定位结构 | `$bio-structural-biology-structure-validation 检查［结构文件或记录］的质量。` | [SKILL.md](https://github.com/GPTomics/bioSkills/blob/main/structural-biology/structure-validation/SKILL.md) | 标注结构来源、物种、亚型和局限。 |
| `bio-structural-biology-binding-site-detection` | structural-biology | 4B | 条件性：结构质量可用于位点分析 | `$bio-structural-biology-binding-site-detection 分析［结构］的候选结合位点。` | [SKILL.md](https://github.com/GPTomics/bioSkills/blob/main/structural-biology/binding-site-detection/SKILL.md) | 明确位点是实测、推断还是未分类。 |
| `bio-molecular-standardization` | chemoinformatics | 4B | 条件性：有来源明确的既有分子 | `$bio-molecular-standardization 规范化［输入目录］中的已有分子记录。` | [SKILL.md](https://github.com/GPTomics/bioSkills/blob/main/chemoinformatics/molecular-standardization/SKILL.md) | 保留原始标识、结构和变换记录。 |
| `bio-molecular-descriptors` | chemoinformatics | 4B | 条件性：需要候选分子描述符 | `$bio-molecular-descriptors 计算［输入目录］中已有候选的适用描述符。` | [SKILL.md](https://github.com/GPTomics/bioSkills/blob/main/chemoinformatics/molecular-descriptors/SKILL.md) | 描述符不证明受体激活或实验效力。 |
| `bio-pose-validation` | chemoinformatics | 4B | 条件性：已有 pose 且适用验证方法 | `$bio-pose-validation 检查［输入目录］中的既有 pose。` | [SKILL.md](https://github.com/GPTomics/bioSkills/blob/main/chemoinformatics/pose-validation/SKILL.md) | 预测 pose 不等于实测结合或功能激活。 |
| `bio-admet-prediction` | chemoinformatics | 4B | 条件性：适用域匹配的已有候选 | `$bio-admet-prediction 评估［输入目录］中已有候选的 ADMET 预测及局限。` | [SKILL.md](https://github.com/GPTomics/bioSkills/blob/main/chemoinformatics/admet-prediction/SKILL.md) | 预测不是实验结论或临床建议。 |
| `bio-single-cell-multimodal-integration` | single-cell | 5 | 条件性：有匹配的多模态单细胞数据 | `$bio-single-cell-multimodal-integration 整合［输入目录］中的现有多模态数据。` | [SKILL.md](https://github.com/GPTomics/bioSkills/blob/main/single-cell/multimodal-integration/SKILL.md) | 输入需有样本映射、模态和批次信息。 |
| `bio-pathway-gsea` | pathway-analysis | 5 | 条件性：有适合的排序统计量 | `$bio-pathway-gsea 对［输入目录］中的排序统计量执行 GSEA。` | [SKILL.md](https://github.com/GPTomics/bioSkills/blob/main/pathway-analysis/gsea/SKILL.md) | 记录基因集版本及多重检验处理。 |
| `bio-workflows-multi-omics-pipeline` | workflows | 5 | 条件性：存在可匹配的配对多组学数据 | `$bio-workflows-multi-omics-pipeline 评估［输入目录］的多组学整合流程。` | [SKILL.md](https://github.com/GPTomics/bioSkills/blob/main/workflows/multi-omics-pipeline/SKILL.md) | 没有样本配对关系时不能声称纵向整合。 |
| `bio-workflows-scrnaseq-pipeline` | workflows | 5 | 条件性：存在 scRNA-seq 数据 | `$bio-workflows-scrnaseq-pipeline 分析［输入目录］中的现有 scRNA-seq 数据。` | [SKILL.md](https://github.com/GPTomics/bioSkills/blob/main/workflows/scrnaseq-pipeline/SKILL.md) | 只在数据和问题适用时调用。 |
| `bio-workflows-multiome-pipeline` | workflows | 5 | 条件性：存在单细胞 multiome 数据 | `$bio-workflows-multiome-pipeline 分析［输入目录］中的现有 multiome 数据。` | [SKILL.md](https://github.com/GPTomics/bioSkills/blob/main/workflows/multiome-pipeline/SKILL.md) | 不为缺失模态模拟分析。 |

## Nature skills

初次论文生产严格依次调用前五项。返修 skill 只在用户提供真实编辑决定或审稿意见且要求修订时调用。

| 调用 ID | 概念族 | HanBio 阶段 | 调用条件 | 独立调用示例 | 上游原文 | 备注 |
| --- | --- | --- | --- | --- | --- | --- |
| `nature-writing` | Nature 论文生产 | 6，必需且首位 | 有已确认证据和真实结果 | `$nature-writing 基于［已确认材料］起草［稿件范围］，逐项标明证据来源。` | [SKILL.md](https://github.com/Yuan1z0825/nature-skills/blob/main/skills/nature-writing/SKILL.md) | 不补写缺失的研究结果。 |
| `nature-statistics` | Nature 论文生产 | 6，必需且第二位 | 冻结稿件及真实统计材料齐备 | `$nature-statistics 审查［统计材料］并生成统计报告。` | [SKILL.md](https://github.com/Yuan1z0825/nature-skills/blob/main/skills/nature-statistics/SKILL.md) | 统计单位、假设和不确定性须清楚。 |
| `nature-figure` | Nature 论文生产 | 6，必需且第三位 | 真实图件源数据可用 | `$nature-figure 为［真实源数据］制作并检查科研图件。` | [SKILL.md](https://github.com/Yuan1z0825/nature-skills/blob/main/skills/nature-figure/SKILL.md) | 交付实际图件及数据/脚本索引。 |
| `nature-ref-verifier` | Nature 论文生产 | 6，必需且第四位 | 有待核验的稿件引用 | `$nature-ref-verifier 核验［稿件］中的引用并报告未核验项。` | [SKILL.md](https://github.com/Yuan1z0825/nature-skills/blob/main/skills/nature-ref-verifier/SKILL.md) | 不擅自修改外部文献库。 |
| `nature-reviewer` | Nature 论文生产 | 6，必需且第五位 | 稿件及前序材料已冻结 | `$nature-reviewer 预审［冻结稿件材料］并列出主要问题和证据依据。` | [SKILL.md](https://github.com/Yuan1z0825/nature-skills/blob/main/skills/nature-reviewer/SKILL.md) | 如实报告无法实现的独立审查条件。 |
| `nature-response` | Nature 论文生产 | R，条件性 | 有真实意见且用户明确要求返修 | `$nature-response 根据［真实编辑决定或审稿意见］准备逐点回复。` | [SKILL.md](https://github.com/Yuan1z0825/nature-skills/blob/main/skills/nature-response/SKILL.md) | 不模拟意见；未完成验证写为待作者提供。 |

## BioMCP 外部工具

BioMCP 是 MCP 服务，不是本地 skill。阶段 2 先发现当前会话真正提供的工具、读取其 schema，再按需查实体。查询结果必须保存实际返回的记录 ID、来源和日期；服务不可用或无可核验来源时，停止并报告。不要凭记忆创建工具名、记录 ID 或数据库结论。

| 工具概念 | HanBio 阶段 | 调用条件 | 必须记录 |
| --- | --- | --- | --- |
| gene、protein、drug、pathway、article 查询 | 2 | 当前 BioMCP 服务实际提供相应工具时，按候选与问题选择 | 精确工具名、schema、输入参数、原始响应、源记录 ID、访问日期、未命中范围 |

## 通用独立调用约束

```text
输入是［文件或目录］，结果保存到［输出目录］。
所有引用、数值和数据库结论必须附来源。
计算预测与实验结论分开陈述；缺少数据就停止并告诉我，不要猜。
保存软件版本、参数、随机种子和运行日志，不修改原始数据。
```
