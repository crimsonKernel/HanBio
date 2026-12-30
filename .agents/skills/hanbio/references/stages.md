# HanBio 阶段手册

只使用当前阶段的小节。每次分析均须使用入口文件中的约束模板。表格建议为 UTF-8 TSV；表内每条结论或测量须关联来源 ID 和位置。以闸门返回的 `required_artifacts` 为待交付文件清单，`run-log.md` 每阶段都要保存。完整依赖来源、精确调用 ID、条件和独立调用示例见 [依赖目录](dependencies.md)。

## 依赖解析规则

本手册中的依赖是 HanBio 需要调用的**现有技能 ID**，不是要复制进 HanBio 的文件。调用前按入口 `SKILL.md` 的“依赖技能与路由”读取实际安装的 `SKILL.md` 和其直接引用文件。文件夹名与 frontmatter 中的 `name` 可能不同：以当前会话可调用的技能 ID 为准，并在 `run-log.md` 记录解析到的路径、技能版本（若有）和调用时间。上游原文链接和可直接复制的独立提示维护在 [dependencies.md](dependencies.md)。

旧的概念族名只用于帮助理解，不能当作可执行的技能名。`调用 ID` 用于 `$skill-id` 路由；`安装目录` 仅用于定位磁盘上的 `SKILL.md`。二者不同时，以运行时注册的调用 ID 调用：

| 概念族 | 调用 ID | 安装目录 | 选择条件 |
| --- | --- | --- | --- |
| methylation-analysis | `bio-methylation-array-preprocessing` ([原文](https://github.com/GPTomics/bioSkills/blob/main/methylation-analysis/array-preprocessing/SKILL.md))、`bio-methylation-array-qc-filtering` ([原文](https://github.com/GPTomics/bioSkills/blob/main/methylation-analysis/array-qc-filtering/SKILL.md))、`bio-methylation-differential-cpg` ([原文](https://github.com/GPTomics/bioSkills/blob/main/methylation-analysis/differential-cpg-testing/SKILL.md))、`bio-methylation-dmr-detection` ([原文](https://github.com/GPTomics/bioSkills/blob/main/methylation-analysis/dmr-detection/SKILL.md)) | `bio-methylation-analysis-array-preprocessing`、`bio-methylation-analysis-array-qc-filtering`、`bio-methylation-analysis-differential-cpg-testing`、`bio-methylation-analysis-dmr-detection` | 按阵列/测序、QC、位点/区域问题选择 |
| atac-seq | `bio-atac-seq-atac-qc` ([原文](https://github.com/GPTomics/bioSkills/blob/main/atac-seq/atac-qc/SKILL.md))、`bio-atac-seq-atac-peak-calling` ([原文](https://github.com/GPTomics/bioSkills/blob/main/atac-seq/atac-peak-calling/SKILL.md))、`bio-atac-seq-consensus-peakset` ([原文](https://github.com/GPTomics/bioSkills/blob/main/atac-seq/consensus-peakset/SKILL.md))、`bio-atac-seq-differential-accessibility` ([原文](https://github.com/GPTomics/bioSkills/blob/main/atac-seq/differential-accessibility/SKILL.md)) | 同调用 ID | 按数据与比较选择；先 QC 再差异分析 |
| crispr-screens | `bio-crispr-screens-screen-qc` ([原文](https://github.com/GPTomics/bioSkills/blob/main/crispr-screens/screen-qc/SKILL.md))、`bio-crispr-screens-perturb-seq-analysis` ([原文](https://github.com/GPTomics/bioSkills/blob/main/crispr-screens/perturb-seq-analysis/SKILL.md)) | 同调用 ID | 仅分析已有筛选材料；Perturb-seq 需要单细胞扰动数据 |
| genome-engineering | `bio-genome-engineering-off-target-prediction` ([原文](https://github.com/GPTomics/bioSkills/blob/main/genome-engineering/off-target-prediction/SKILL.md)) | 同调用 ID | 仅解释已有扰动材料的特异性证据 |
| structural-biology | `bio-structural-biology-structure-validation` ([原文](https://github.com/GPTomics/bioSkills/blob/main/structural-biology/structure-validation/SKILL.md))、`bio-structural-biology-binding-site-detection` ([原文](https://github.com/GPTomics/bioSkills/blob/main/structural-biology/binding-site-detection/SKILL.md)) | 同调用 ID | 结构质量通过后再评估位点 |
| chemoinformatics | `bio-molecular-standardization` ([原文](https://github.com/GPTomics/bioSkills/blob/main/chemoinformatics/molecular-standardization/SKILL.md))、`bio-molecular-descriptors` ([原文](https://github.com/GPTomics/bioSkills/blob/main/chemoinformatics/molecular-descriptors/SKILL.md))、`bio-pose-validation` ([原文](https://github.com/GPTomics/bioSkills/blob/main/chemoinformatics/pose-validation/SKILL.md))、`bio-admet-prediction` ([原文](https://github.com/GPTomics/bioSkills/blob/main/chemoinformatics/admet-prediction/SKILL.md)) | `bio-chemoinformatics-molecular-standardization`、`bio-chemoinformatics-molecular-descriptors`、`bio-chemoinformatics-pose-validation`、`bio-chemoinformatics-admet-prediction` | 只对来源明确且适用的方法/既有候选调用 |
| single-cell | `bio-single-cell-multimodal-integration` ([原文](https://github.com/GPTomics/bioSkills/blob/main/single-cell/multimodal-integration/SKILL.md))、`bio-workflows-scrnaseq-pipeline` ([原文](https://github.com/GPTomics/bioSkills/blob/main/workflows/scrnaseq-pipeline/SKILL.md))、`bio-workflows-multiome-pipeline` ([原文](https://github.com/GPTomics/bioSkills/blob/main/workflows/multiome-pipeline/SKILL.md)) | 同调用 ID | 依实际数据模态选择，不为缺失模态模拟分析 |
| pathway-analysis | `bio-pathway-gsea` ([原文](https://github.com/GPTomics/bioSkills/blob/main/pathway-analysis/gsea/SKILL.md)) | `bio-pathway-analysis-gsea` | 输入需有合适的排序统计量；按问题可发现其它 `bio-pathway-*` 技能 |
| workflows | `bio-workflows-multi-omics-pipeline` ([原文](https://github.com/GPTomics/bioSkills/blob/main/workflows/multi-omics-pipeline/SKILL.md)) | 同调用 ID | 仅适用于同一样本有配对多组学数据的纵向整合 |

上表中的 BioSkills 调用 ID 可直接独立调用；例如 `$bio-atac-seq-atac-qc`、`$bio-structural-biology-binding-site-detection` 和 `$bio-pathway-gsea`。每个 ID 的上游 `SKILL.md` 直链、用途和输入边界见 [dependencies.md](dependencies.md)。

`paper-search-pro` 原文为 [paper-search-pro/SKILL.md](https://github.com/O0000-code/paper-search-pro/blob/main/SKILL.md)。Nature 系列 ID 与其原文见 [dependencies.md](dependencies.md)，并严格按阶段 6 的顺序调用。BioMCP 是外部工具服务，不由本地 `SKILL.md` 代替；必须使用实际 BioMCP 查询并保存来源 ID。

## 1. 文献证据地图

**依赖条件**：必需依赖为 `paper-search-pro`；只使用公开文献时不要求本地数据，但必须明确检索范围。该 skill 或其必需配置不可用时阻塞阶段。

**输入**：具体课题、与问题有关的物种或模型范围、纳入边界及已有材料；无本地数据可使用公开文献。

**执行**：调用 `paper-search-pro`，使用 Deep 档的人用报告流程，保留工具原始报告、检索式、来源覆盖和 PRISMA-S 运行记录。以当前 `attempt_dir` 为工作区，不在技能安装目录运行。将检索报告原样保留，并把其 Markdown 报告复制为 `literature-report.md`；保留 HTML 报告、检索记录与来源导出文件作为附加交付物。单独生成证据表和假说，不将检索命中数误写成支持结论。不能用 headless 检索结果替代完整报告。若下游工具会改写输入，只在工作副本执行，保留检索原始返回；不要把数据副本计成独立检索。遵守该工具的语言、访问和检索限制；必需配置缺失时停止并报告，不静默降档。

**交付与验收**：

- `literature-report.md`：主要共识、争议、研究空白和检索范围，区分原始研究、综述、预印本；记录筛选规则与未覆盖来源，给出可核验 DOI、PMID 或其他永久标识。
- `evidence.tsv`：证据 ID、主张、研究设计、物种/模型、比较和读出、效应或方向（若报道）、原文位置、来源 ID、局限及支持/反证方向。只读到摘要就标明，不补全文细节。
- `hypotheses.md`：恰好三条有依据、可证伪的假说，逐条指定可观察预测、比较对象、何种结果会推翻它及关联证据 ID。若无法负责任地提出三条，说明缺口并停止，不能凑数。

**独立调用示例**：

```text
$paper-search-pro 用 Deep 档检索“［你的具体课题］”，输出主要共识、争议、研究空白及可核验引用。
输入是公开文献；结果保存到［输出目录］。
```

## 2. 数据库核查

**依赖条件**：必需依赖为当前环境实际提供的 BioMCP MCP 工具。先发现工具并读取 schema；查询类型按候选和问题选择，不假设每类工具都存在。

**输入**：已确认的阶段 1 产物、候选实体、物种，必要时有亚型、同义名和基因组版本；实体有歧义先澄清。

**执行**：发现并调用实际的 BioMCP 工具；按需加载 `gene`、`protein`、`drug`、`pathway`、`article` 等对应的查询定义。核查受体、编码基因、已知配体、通路和已有干预证据。保存调用参数、可保存的原始响应、源记录 ID 和访问日期；不凭记忆补充、不把普通网页检索冒充 BioMCP。服务不可用或目标无法定位时阻塞本阶段。

**交付与验收**：

- `candidates.tsv`：实体类型、规范名称、同义名、物种/亚型、数据库及源记录 ID（例如 HGNC、UniProt、ChEMBL、Reactome、PMID/DOI）、支持的关系、证据类型、原始来源定位、查询日期及歧义。区分结合、激活、拮抗与未知，不把跨物种证据直接搬用。
- `database-report.md`：对应关系、证据冲突、检索范围和未查到/不可核验项。查询无命中要写覆盖范围；有主张但无可核验来源的行不得列为已核实。

## 3. 判断受体关闭机制

**依赖条件**：需要已确认的阶段 1、2 产物及同一相关背景下的表达、表观和蛋白活性证据；本阶段不调用下游分析 skills。关键判别数据不足时阻塞，不强选 A/B 路线。

**输入**：已确认的 1、2 成果及与问题相关的现有表达、甲基化、染色质、蛋白量/定位和蛋白活性证据。先比对物种、亚型、细胞类型、处理、时间点、测量与 QC 可比性。

**执行**：分开评估两个问题：受体表达/可用量是否下降，受体存在时是否仍有功能低下。表达下降与甲基化或染色质变化只能支持表观机制假说，不能单独证明因果；蛋白存在而信号减弱也不能排除定位、配体、测定与下游环节的解释。列表记录支持、反证、混杂与关键缺失证据。

**交付与验收**：`mechanism-decision.md` 给出证据矩阵（证据 ID、观察、同一背景的可比性、对 A/B 的支持或反证、可信度和限制）、判别逻辑及后续需要的数据。可支持 A（表达沉默假说）或 B（蛋白存在但功能受损假说）时登记对应路线；两种机制均有支持而不能选其一时，说明依据，和用户确定选哪一条或选 AB。AB 顺序固定为 4A 后 4B，分别验收；AB 不是“证据不足”的占位项。缺关键判别证据则保存缺口并 `block`，不提交有路线的验收。

## 4A. 表观再激活路线

**依赖条件**：阶段 3 已确认 A 或 AB。甲基化、ATAC、CRISPR 筛选和 off-target skill 均按实际数据和问题条件调用；不因提示中出现概念族而强制运行全部依赖。

**输入**：已确认的 A 或 AB 判定、匹配的样本/参考基因组元数据，以及受体表达、甲基化、可及性证据。分析实际数据需要可读数据及设计；只做框架时要有足够的现有证据明确比较对象和适用条件，未获数据的计算标为待开展。

**执行**：按数据类型调用 `bio-methylation-array-preprocessing`、`bio-methylation-array-qc-filtering`、`bio-methylation-differential-cpg`、`bio-methylation-dmr-detection` 中适用的技能；ATAC 使用 `bio-atac-seq-atac-qc`、`bio-atac-seq-atac-peak-calling`、`bio-atac-seq-consensus-peakset`、`bio-atac-seq-differential-accessibility` 中适用的技能；已有筛选使用 `bio-crispr-screens-screen-qc` 或 `bio-crispr-screens-perturb-seq-analysis`。以 `bio-genome-engineering-off-target-prediction` 检查**已有**扰动材料的靶向特异性与混杂证据，只做证据解释，不生成或优化编辑序列、载体、筛选库或操作条件。缺必要技能或数据时记录阻塞，不用虚构结果代替。

**交付与验收**：`epigenetic-framework.md` 含输入与计算步骤、参考/批次与独立重复、基线及阴阳性/适当的扰动对照、甲基化与 ATAC 的 QC 和失效判据、受体表达/蛋白与下游功能的不同读出、统计比较和能否证伪的结论。确切的数值阈值须有设计或来源，未预定则标待定；区分“计划”和“已分析”，不得把验证框架写成成功恢复。

**独立调用示例**：

```text
$bio-methylation-dmr-detection 分析［甲基化输入目录］，结果保存到［输出目录］。
所有引用、数值和数据库结论必须附来源；缺少数据就停止并告诉我，不要猜。
```

## 4B. 小分子激活路线

**依赖条件**：阶段 3 已确认 B 或 AB，且有来源明确、目标匹配的结构和既有候选分子。结构与 chemoinformatics skills 根据可用结构、候选数据及方法适用域选择调用。

**输入**：已确认的 B 或 AB 判定、与物种和亚型匹配的结构记录及证据，和来源明确的现有候选分子/已知配体。结构或候选来源缺失、目标无法对应时阻塞，不从数据库记忆填表。

**执行**：用 `bio-structural-biology-structure-validation`、`bio-structural-biology-binding-site-detection` 核查结构质量、状态和位点来源。用 `bio-molecular-standardization`、`bio-molecular-descriptors`、`bio-pose-validation`、`bio-admet-prediction` 处理适用的既有分子，检查性质、排序和方法适用域。只有具备可验证的结构和方法时才做相应预测。正构与别构位点分别标注为有实测、推断或未能分类，并交代参照配体和未知项。只评估非双用途对象及现有化合物，不提供合成、施用或人体剂量指导。

**交付与验收**：

- `structure-report.md`：结构来源与质量、位点与对照证据、正构/别构假说、候选排序准则和适用范围、限制及需验证的功能读出。
- `ranked-candidates.tsv`：分子标识及来源、目标亚型、位点假说及证据级别、分数/性质的来源和单位、排序理由、不确定性、实测与预测字段分开。结合、对接分和性质预测均不等同于激活或有效。

**独立调用示例**：

```text
$bio-structural-biology-binding-site-detection 分析［结构文件或记录］，结果保存到［输出目录］。
明确区分实测位点、计算预测和待验证推断，并保存软件版本、参数和运行日志。
```

## 5. 多组学机制整合

**依赖条件**：所选的 4A/4B 路线已确认，且有受体恢复相关的实际数据。single-cell、pathway-analysis 和 workflows 依输入模态、配对关系及排序统计量是否适用而调用。

**输入**：所选 4A/4B 全部验收、受体恢复相关的实际组学数据、样本映射、分组、时间点、对照、重复与批次信息。只有阶段 4 计划或缺少必要的配对关系时不能交付机制分析。

**执行**：按模态使用 `bio-single-cell-multimodal-integration`、`bio-pathway-gsea`、`bio-workflows-multi-omics-pipeline`；仅在对应数据存在时使用 `bio-workflows-scrnaseq-pipeline` 或 `bio-workflows-multiome-pipeline`。以供体或独立样本为推断单位，不拿细胞数冒充重复。检查组间设计、QC、批次与组成变化、多重检验，并区分受体恢复、细胞状态、通路线索与衰老相关读出；标记物变化本身不证明因果或衰老逆转。

**交付与验收**：`mechanism-model.md` 描述带可信度的机制模型、支持与反证、替代解释、限制和下一步验证；`mechanism-evidence.tsv` 逐条列出模型边、组学来源或记录 ID、实验单位、方向/效应和不确定性、证据类型、复现位置。缺失模态保留为空缺，不替换为模拟值。

**独立调用示例**：

```text
$bio-pathway-gsea 对［包含排序统计量的输入目录］执行 GSEA，结果保存到［输出目录］。
所有通路版本、数值和数据库结论附来源；没有合适排序统计量就停止，不要猜。
```

## 6. 论文生产

**依赖条件**：需要已确认的阶段 1–5 产物、真实统计与图件源数据和可核验参考文献；五个 Nature skill 按指定顺序调用。任一必要材料缺失时停在本阶段。

**输入**：已确认的阶段 1–5 产物、稿件的研究定位、真实的统计与图件源数据、可核验的参考文献。期刊专属要求以目标期刊为准，不把通用风格当投稿政策。

**执行并按序验收**：

1. [`nature-writing`](https://github.com/Yuan1z0825/nature-skills/blob/main/skills/nature-writing/SKILL.md) → `manuscript.md`：只用已核实证据起草，结论、结果与来源对应。缺决定性事实或结果则停。
2. [`nature-statistics`](https://github.com/Yuan1z0825/nature-skills/blob/main/skills/nature-statistics/SKILL.md) → `statistics-report.md`：对齐独立实验单位、重复、效应与不确定性、检验与多重比较；未经请求且无数据不开展新的统计推断。
3. [`nature-figure`](https://github.com/Yuan1z0825/nature-skills/blob/main/skills/nature-figure/SKILL.md) → 实际图件与 `figure-index.md`：尊重该技能已有的 Python/R 选择和图件质量闸门，索引记录图件、对应数据/脚本和 QA 证据；把交付的图件也作为 `review --artifact` 逐一登记。不能用空索引替代图。
4. [`nature-ref-verifier`](https://github.com/Yuan1z0825/nature-skills/blob/main/skills/nature-ref-verifier/SKILL.md) → `reference-audit.md`：对稿件引用逐项验证，报告差异及未核验项；不擅自修改外部文献库。承重引用未核实时停止。
5. [`nature-reviewer`](https://github.com/Yuan1z0825/nature-skills/blob/main/skills/nature-reviewer/SKILL.md) → `peer-review.md`：使用同一份冻结稿件材料，默认三份相互独立的预审及后置综合；若没有隔离能力，按该技能如实告知限制，不声称完成互盲审查。

初次交付含稿件、统计报告、图件、引文核查和预审意见；模拟审稿的阻塞意见须清楚呈现，不宣称稿件可投稿。如需修订本阶段，使用新尝试并重做受改动影响的核查。

**独立调用示例**：

```text
$nature-writing 基于［已确认的研究材料］起草稿件，结果保存到［输出目录］。
只使用可核实证据；缺少决定性事实就停止并列出缺口。
```

## R. 返修（可选）

**输入**：已确认的阶段 6、用户真实收到的编辑决定或审稿意见、稿件和可核验的修改依据。无材料就先请用户提供，不启动 R。

**执行与验收**：调用 [`nature-response`](https://github.com/Yuan1z0825/nature-skills/blob/main/skills/nature-response/SKILL.md)，按其要求澄清必要的决定类型。交付 `response.md` 及所需的带修订标注的稿件副本，逐点对应真实意见、完成状态和稿件位置。尚未完成的验证不得写成已做，缺项标 `AUTHOR_INPUT_NEEDED`。交付后仍需确认，不发送邮件或投稿。
