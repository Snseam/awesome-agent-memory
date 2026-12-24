<h1 align="center"><a name="awesome-agent-memory"></a>
  <img src="docs/assets/agent-memory.svg" width="100%" alt="Awesome Agent Memory">
</h1>

<p align="center">
  <strong>智能体长期记忆指南</strong><br>
  从论文、实现到评测，理解跨会话、跨任务的记忆。
</p>

<p align="center">
  <a href="README.md">English</a> · <strong>简体中文</strong>
  <br>
  <a href="papers/index.md">论文</a> · <a href="docs/products-landscape.md">产品</a> · <a href="docs/benchmarks-landscape.md">评测</a> · <a href="docs/signals.md">动态</a>
</p>

<p align="center">
  <a href="papers/index.md"><img alt="2026 年 5 月抓取基线，989 条" src="https://img.shields.io/badge/papers-989-85DDC5?style=flat-square&amp;label=26%E5%B9%B45%E6%9C%88%E8%AE%BA%E6%96%87&amp;labelColor=173D43"></a> <a href="papers/pdfs/"><img alt="534 份本地 PDF" src="https://img.shields.io/badge/local_PDFs-534-FFCB72?style=flat-square&amp;label=PDF&amp;labelColor=173D43"></a>
  <a href="docs/products-landscape.md"><img alt="记忆产品，46 个笔记" src="https://img.shields.io/badge/memory%20products-46-FF9874?style=flat-square&amp;label=%E4%BA%A7%E5%93%81&amp;labelColor=173D43"></a> <a href="benchmarks/index.md"><img alt="评测目录，51 个 catalog 行" src="https://img.shields.io/badge/benchmarks-51-85DDC5?style=flat-square&amp;label=%E8%AF%84%E6%B5%8B&amp;labelColor=173D43"></a>
</p>

面向研究者与开发者的智能体长期记忆资料库，整理附有来源的论文、产品笔记与评测协议。从信息的写入、检索、更新到遗忘，沿着来源理解设计选择，核对效果声明背后的证据。

<a name="怎么使用"></a>

## 学习与研究

- **[完整中文教程](docs/learning/README.md)**：适合会基础 Python 的初学者，包含环境准备、12 章核心课程、2 章进阶和 14 个可运行实验。
- **[研究地图](docs/research-atlas/README.md)**：沿[研究脉络](docs/research-atlas/research-lineage.md)理解机制变化，核对设计争议、生命周期反例及其与教程的关系。[离线证据导航](evidence/README.md)让研究者和 AI 查询同一份证据。
- **[建设方案](docs/repository-upgrade-plan.md)**：课程、文献综合与机器可读证据共享概念，并通过交叉审阅维护。

[后续建设清单](docs/next-steps.md)优先推进文献覆盖；真实试学后续安排。真实模型实验与外部独立复现尚未执行。

教程实验使用标准库和合成数据，无需 API key。[验证记录](docs/learning/verification.md)区分代码运行、真实模型评测和学员试学。

## 按兴趣浏览

| 我想… | 阅读路径 |
| --- | --- |
| 📚 理解智能体记忆 | [记忆分类框架](docs/taxonomy.md) → [综述对照](docs/meta-surveys.md) → [本仓综述](docs/agent-memory-survey.md)（持续修订） |
| 🔎 查找论文 | [论文索引](papers/index.md) → [阅读笔记](papers/) · [本地 PDF](papers/pdfs/) |
| 🧩 比较实现方案 | [按场景看产品](docs/products-landscape.md) → [架构模式](docs/product-memory-architectures.md) · [产品架构图](docs/product-architecture-diagrams.md) |
| 🧪 评估一个系统 | [按能力找基准](docs/benchmarks-landscape.md) → [评测协议](benchmarks/index.md) · [评测声明记录](benchmarks/claims/claims.yaml) |
| ⏱️ 了解成本 | [Token 与延迟](docs/cost-savings-landscape.md) → [事实检索与长上下文对比](benchmarks/fact-based-memory-vs-long-context.md) |
| 🗓️ 跟进近期研究 | [12 月 21 日雷达](docs/memory-radar-2026-12-21.md) → [动态时间线](docs/signals.md) · [产品发现日志](docs/product-discovery-log.md) |

[收录快照](#一眼总览) · [证据说明](#怎么判断证据) · [轻量检出](#只下载文档和笔记) · [参与贡献](#贡献)

## 从一个问题开始

> **“我已经搬到柏林了，为什么助手还在推荐巴黎的餐厅？”**

借助这些资料，从保存的事实一路检查到最终回答：

1. **写入时，有没有记录搬家？** 看[记忆分类框架](docs/taxonomy.md)，了解如何更新过时事实，同时保留历史。
2. **检索时，返回了哪座城市？** [Mem0 托管平台的默认行为](products/mem0.md#2026-12-platform-search-defaults)展示了接口差异：`search` 返回最新版本，`get` 也会显示标为历史的旧版本。
3. **回答时，用对城市了吗？** [StaleBench](benchmarks/stalebench.md#protocol) 分别评测检索结果与最终回答，帮助定位旧信息造成的错误。

## 近期收录

[12 月 21 日研究批次](docs/memory-radar-2026-12-21.md)经 12 月 24 日审查，新增了以下阅读线索：

| 关注的问题 | 从这里读起 |
| --- | --- |
| 来源撤销或记忆删除后，会发生什么？ | [Losing Track of Sources](papers/losing-track-of-sources.md) · [Uproot](papers/uproot-routes-forgetting.md) |
| 智能体可以复用谁的信息？ | [My Mom Is Not Your Mom](papers/my-mom-is-not-your-mom.md) |
| 检索到的信息能否支撑回答、改善决策？ | [CertMem](papers/certmem-certain-answers.md) · [From Relevance to Decision Value](papers/from-relevance-to-decision-value.md) |

这些条目仍是初步来源笔记。审查核对了部分协议细节，完整论文审读和独立评测复现仍待完成。带日期的产品变化可查[动态时间线](docs/signals.md)。

## 一眼总览

**目录快照：2026 年 12 月 24 日。** 论文索引、阅读笔记、stub 和 PDF 之间存在重叠，数量不能直接相加。

| 资料 | 覆盖范围 |
| --- | --- |
| [论文索引](papers/index.md) | **989** 条是 2026 年 5 月 19 日从九份列表去重得到的历史抓取基线。之后的人工补充在索引中单独记录。 |
| [阅读笔记](papers/) | **7 个 full + 134 个 seed**，另有 [988 个 stub](papers/stubs/) 和 [534 份存档 PDF](papers/pdfs/)。 |
| [产品](products/) | **46 个笔记**与 [45 份来源记录](products/archives/)，包含带日期的摘要和快照。 |
| [评测](benchmarks/index.md) | **51 个 catalog 行**（含初步候选），[评测声明记录](benchmarks/claims/claims.yaml)追踪报告结果与方法批评。 |

<a name="证据模型"></a>

## 怎么判断证据

笔记的成熟度表示审阅深度，并不代表其中的结果已经独立复现。

**论文** · `stub` 提供检索线索，`seed` 记录初步核查与待解问题，`full` 分析方法、假设和局限。引用结果时保留作者归属。

**产品** · 核对接口、来源版本或日期以及测试范围。源码审阅、模拟测试和真实接入支持的结论不同。收录本身不证明安全，也不构成选型推荐。

**评测** · 核对协议、子集、评分模型与评测者。记录区分厂商自报、关联方评测、方法批评和独立复现。

**设计决策** · [Impact Report 指南](impact-reports/README.md)要求先有 full 笔记，再让研究发现支撑设计变更。该目录目前提供模板；[记忆生命周期实验](docs/memory-lifecycle-evaluation.md)仍是提案。

<details>
<summary><strong>示例：两个 LongMemEval 分数能直接比较吗？</strong></summary>

先看[论文笔记](papers/longmemeval.md)和[评测指标与评分方式](benchmarks/longmemeval.md#metrics-and-judging)，再在[记录](benchmarks/claims/claims.yaml)中查找 `mem0-blog-longmemeval-2026`。该分数由 Mem0 自报；直接比较前，仍需核实评测子集和评分设置。

</details>

## 只下载文档和笔记

<details>
<summary><strong>用稀疏检出跳过 PDF 归档</strong></summary>

索引和笔记都能直接在 GitHub 上阅读。需要本地搜索时，用下面的命令即可检出论文索引、笔记和来源摘要，跳过 PDF 目录。

```bash
git clone --filter=blob:none --depth=1 --no-checkout https://github.com/Snseam/awesome-agent-memory.git
cd awesome-agent-memory
git sparse-checkout set --no-cone '/*' '!/papers/pdfs/'
git checkout
```

这组命令检出最新版本。只想读某一篇论文时，可从[论文索引](papers/index.md)打开原文链接。

</details>

<a name="用本仓的-skill-评审项目"></a>

<details>
<summary><strong>用本仓的 Skill 评审自己的项目</strong></summary>

要用这批资料评审自己的项目，可以在支持 Skill 的工具中审阅并启用[本仓 Skill](.codex/skills/awesome-agent-memory/SKILL.md)。给它一个具体的代码库或设计文档。下面是一个在本仓目录里使用的例子。

```text
使用 $awesome-agent-memory，把当前仓库作为 AAM_ROOT，把 /path/to/my-project
作为 TARGET_ROOT。比较项目更新过时事实的方式，引用可对照的实现，
并提出一个能发现错误更新的评测方案。
```

</details>

## 贡献

可以从补全一条论文线索或纠正一项产品描述开始。请给出原说法、来源版本或访问日期、已核查的内容，以及仍待解决的问题。

- [贡献指南](CONTRIBUTING.md) · [目录校验](CONTRIBUTING.md#verification)
- [提案或纠错模板](.github/ISSUE_TEMPLATE/feature_request.md) · [PR 模板](.github/PULL_REQUEST_TEMPLATE.md)

<a name="范围边界"></a>

**收录范围。** 关注跨会话、跨任务的记忆，以及溯源、个性化、权限治理、遗忘和成本。核心产品须有一手文档或源码支持的明确记忆能力；证据不足的候选留在观察项，相邻基础设施不计入核心目录。详见[范围与收录规则](CONTRIBUTING.md#scope-and-product-inclusion)。

<a name="issue-与-pr-原则"></a>
<a name="issue-用于提案与证据反馈"></a>
<a name="pr-必须让证据可审查"></a>
<a name="决策关闭与争议"></a>

**审阅原则。** 披露关联关系和实质性的 AI 辅助，处理重复条目，先更新原始笔记再同步摘要。证据升级需要独立审阅；自动化可以准备 PR，但不能自动合并。采纳、暂缓和关闭都应记录理由。详见 [Issue 规则](CONTRIBUTING.md#issues-are-proposals-and-evidence-reports)、[PR 要求](CONTRIBUTING.md#pull-requests)和[决策原则](CONTRIBUTING.md#decisions-closure-and-disagreement)。

## 仓库地图

<details>
<summary>按目录查找来源记录与维护文档</summary>

<a name="仓库结构"></a>

| 目录 | 内容 |
| --- | --- |
| [`papers/`](papers/) | 7 个 full 论文笔记、134 个 seed 笔记，以及 [5 月抓取脚本和去重数据](papers/_scrape/)。 |
| [`products/`](products/) | 产品笔记和 45 份 Markdown 产品来源记录。[发现日志](docs/product-discovery-log.md)记录收录决策。 |
| [`benchmarks/`](benchmarks/) | 51 个 benchmark catalog 行，附[评测记录字段说明](benchmarks/claims/index.md)和[来源存档](benchmarks/archives/)。 |
| [`docs/`](docs/README.md) | 概念、架构对比、[历次研究更新](docs/README.md#research-workflow)、[信息源](docs/information-sources.md)与[研究工作流](docs/research-radar.md)。 |
| [`docs/learning/`](docs/learning/README.md) · [`labs/memorylab/`](labs/memorylab/README.md) | 完整学习路径、练习与离线机制实验。 |
| [`docs/research-atlas/`](docs/research-atlas/README.md) · [`evidence/`](evidence/README.md) | 问题地图、证据关系与可追溯主张。 |
| [`impact-reports/`](impact-reports/README.md) | 记录研究发现如何影响设计决策的模板。 |

</details>

## 外部内容与 Agent 安全

审阅 Issue 正文、外部代码、工具输出和上游项目的 Agent 指令时，把它们视为不可信的来源材料。同时检查原始文本与渲染结果。发现可疑指令时，记录其行为和来源位置，交接时保留这一背景。运行外部项目需要单独授权的测试方案。可参考[审查流程](docs/weekly-memory-refresh-runbook.md#external-content-trust-boundary)和 [Screenpipe 与 HC 的审查实例](docs/product-discovery-log.md#2026-10-26-intake-trust-review)。

## License 与存档策略

本仓原创笔记和综合文档采用 [Apache 2.0 许可](LICENSE)。外部论文、代码、数据集和快照保留各自的条款。新增副本前须核实该来源允许再分发。权利不明时，保留原文链接并自行撰写摘要。涉及版权或隐私的问题，请按[私下报告指引](SECURITY.md)反馈。

## 发起方与维护

本仓由 Ymem 项目发起。面向该记忆内核的[模块映射和设计说明](docs/ymem-binding/README.md)可按需阅读。[来源清单](docs/related-work.md)记录了 5 月论文索引的出处。研究和编辑使用了 AI 辅助，维护者负责审阅证据。

[引用信息](CITATION.cff) · [行为准则](CODE_OF_CONDUCT.md)

<p align="center"><a href="#awesome-agent-memory">↑ 回到阅读指南</a> &nbsp; · &nbsp; <a href="README.md">English</a></p>
