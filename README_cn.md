# awesome-agent-memory

**简体中文** · [English](README.md)

一份关于 **LLM 智能体长期记忆**的研究与工程资料库。你可以在这里查找有关跨会话记忆和更新的论文，比较不同产品开放的记忆接口，也可以核对一项评测分数究竟测了什么。

[收录数量](#一眼总览) · [轻量检出](#只下载文档和笔记) · [参与贡献](#贡献)

## 怎么使用

| 你想了解什么？ | 从这里开始 |
| --- | --- |
| 第一次了解智能体记忆 | 先读[记忆分类框架](docs/taxonomy.md)，理解记忆如何写入、更新和检索。[综述索引](docs/meta-surveys.md)对比了六篇外部综述的研究视角。本仓的[持续更新综述](docs/agent-memory-survey.md)仍是草稿，前两节目前只有提纲。 |
| 找某个问题的论文 | 按标题或主题搜索[论文索引](papers/index.md)。打开笔记后，看开头的 `status` 字段，了解这篇论文读到了什么程度。 |
| 比较记忆服务或 SDK | 按使用场景查[产品全景](docs/products-landscape.md)，再对照[跨产品架构模式](docs/product-memory-architectures.md)或[单个产品的架构图](docs/product-architecture-diagrams.md)。 |
| 给某项记忆能力挑评测 | [评测全景](docs/benchmarks-landscape.md)按能力梳理测试，[评测目录](benchmarks/index.md)列出具体协议和候选条目。 |
| 估算使用记忆的成本 | [成本专题](docs/cost-savings-landscape.md)整理了 token 预算、延迟和检索开销，也收录了[事实检索与长上下文的对照评测](benchmarks/fact-based-memory-vs-long-context.md)。 |
| 看近期新增与收录理由 | 查[按日期整理的动态](docs/signals.md)、[11 月 18 日研究更新](docs/memory-radar-2026-11-18.md)和[11 月 22 日社区投稿决定](docs/product-discovery-log.md#2026-11-22-community-issue-decisions)。 |

**两个 LongMemEval 分数能直接比吗？** 先读[论文笔记](papers/longmemeval.md)，看它怎样测试助手能否更新旧事实、在证据不足时拒答。再看[评测协议](benchmarks/longmemeval.md)，了解测试子集和评分模型为什么会影响比较。在[评测记录](benchmarks/claims/claims.yaml)里搜索 `mem0-blog-longmemeval-2026` 可以看到，分数由 Mem0 自报，直接比较前还需核实它使用的子集和评分设置。

## 一眼总览

**目录快照 · 2026-11-22**。同一篇论文可以同时有索引条目、占位记录、PDF 和阅读笔记。把这些数量相加会重复计算同一篇论文。

| 资料 | 统计口径 |
| --- | --- |
| [![2026 年 5 月抓取基线，989 条](https://img.shields.io/badge/papers-989-brightgreen.svg?label=May%202026%20scrape)](papers/index.md) | 5 月 19 日从九份公开清单抓取后去重所得。索引另收录了截至 11 月 18 日的手工增补。 |
| [![534 份本地 PDF](https://img.shields.io/badge/local_PDFs-534-orange.svg)](papers/pdfs/) | 归档的论文文件数。阅读进度另见[论文笔记](papers/)。 |
| [论文笔记](papers/) | **7 个 full + 119 个 seed**，分别为完整笔记和初步笔记。另有 [988 个 stub](papers/stubs/) 用于发现论文。 |
| [![记忆产品，46 个笔记](https://img.shields.io/badge/memory%20products-46-purple.svg)](docs/products-landscape.md) | 记录产品公开描述的能力。配套的 [45 份来源记录](products/archives/)包括带日期的摘要和页面快照。 |
| [![评测目录，45 个 catalog 行](https://img.shields.io/badge/benchmarks-45-blueviolet.svg)](benchmarks/index.md) | 目录包含初步候选条目。[评测记录](benchmarks/claims/claims.yaml)注明谁使用了这项评测、报告了结果或提出了方法上的质疑。 |

## 只下载文档和笔记

索引和笔记都能直接在 GitHub 上阅读。需要本地搜索时，用下面的命令即可检出论文索引、笔记和来源摘要，跳过 PDF 目录。

```bash
git clone --filter=blob:none --depth=1 --no-checkout https://github.com/Snseam/awesome-agent-memory.git
cd awesome-agent-memory
git sparse-checkout set --no-cone '/*' '!/papers/pdfs/'
git checkout
```

这组命令检出最新版本。只想读某一篇论文时，可从[论文索引](papers/index.md)打开原文链接。

### 用本仓的 Skill 评审项目

要用这批资料评审自己的项目，可以在支持 Skill 的工具中审阅并启用[本仓 Skill](.codex/skills/awesome-agent-memory/SKILL.md)。给它一个具体的代码库或设计文档。下面是一个在本仓目录里使用的例子。

```text
使用 $awesome-agent-memory，把当前仓库作为 AAM_ROOT，把 /path/to/my-project
作为 TARGET_ROOT。比较项目更新过时事实的方式，引用可对照的实现，
并提出一个能发现错误更新的评测方案。
```

## 证据模型

| 读到的材料 | 如何判断它能支持什么结论 |
| --- | --- |
| 论文笔记 | `stub` 记录论文线索，`seed` 记录初步核查及开放问题，`full` 分析方法、假设与限制。引用作者报告的实验结果时，应注明报告方。 |
| 产品笔记 | 核对接口、来源日期和验证方式。静态读码、模拟测试、真实集成测试各有适用范围。收录表示与主题相关，产品推荐和安全评估另需证据。 |
| 评测分数 | 看谁做的实验、用了哪个子集、怎样评分。评测记录区分厂商自报、关联方评测、方法批评和独立复现。 |
| 架构建议 | 沿来源链接核查维护者的判断。[Impact Report 指南](impact-reports/README.md)要求在提出设计变更前先有完整笔记。目前目录中只有模板。[记忆生命周期实验](docs/memory-lifecycle-evaluation.md)仍处于提案阶段，尚待执行。 |

## 仓库地图

<details>
<summary>按目录浏览，查看资料之间的关系</summary>

```mermaid
flowchart LR
  R["README"] --> D["docs/<br/>综述、taxonomy、信息源、signals"]
  R --> P["papers/<br/>索引、full notes、stubs、PDFs"]
  R --> PR["products/<br/>产品笔记和页面快照"]
  R --> B["benchmarks/<br/>协议笔记和 claims ledger"]
  D --> A["架构图谱<br/>产品模式和逐产品图"]
  P --> IR["impact-reports/<br/>决策模板"]
  PR --> IR
  B --> IR
  IR --> ADR["kernel 决策<br/>实验和 ADR 在外部仓库完成"]
  D -. "可选项目绑定" .-> Y["docs/ymem-binding/"]
```

### 仓库结构

| 目录 | 内容 |
| --- | --- |
| [`papers/`](papers/) | 7 个 full 论文笔记、119 个 seed 笔记，以及 [5 月抓取脚本和去重数据](papers/_scrape/)。 |
| [`products/`](products/) | 产品笔记和 45 份 Markdown 产品来源记录。[发现日志](docs/product-discovery-log.md)记录了各项收录或暂缓的理由。 |
| [`benchmarks/`](benchmarks/) | 45 个 benchmark catalog 行，另附[评测记录的字段说明](benchmarks/claims/index.md)和[来源存档](benchmarks/archives/)。 |
| [`docs/`](docs/README.md) | 文档索引，可查[历次研究更新](docs/README.md#research-workflow)、[信息源](docs/information-sources.md)和[从研究到架构决策的工作流](docs/research-radar.md)。 |
| [`impact-reports/`](impact-reports/README.md) | 记录一项研究发现如何影响设计决策的模板。 |

</details>

## 范围边界

纳入范围：

- LLM agent 的长程、多会话记忆；
- 记忆写入、检索、整合、遗忘、个性化、溯源、治理和审计；
- 把 memory 作为一等能力公开暴露的产品；
- 用于评估记忆行为、个性化、时间推理、遗忘或 memory-layer 成本/质量权衡的 benchmark。

排除或仅作为相邻背景：

- 没有 memory lifecycle 的纯 vector DB；
- 不处理更新、整合或遗忘的普通 RAG 中间件；
- memory 不是一等接口的通用 agent 框架；
- 单独的 long-context inference 或 prompt cache；
- 被包装成独立证据的厂商性能 claims。

产品判定遵循[发现日志中的规则](docs/product-discovery-log.md#3-最终-tier-规则)：

| 决定 | 依据 | 结果 |
|---|---|---|
| Tier A core | 记忆是一等能力，有一手文档／源码证据，并能映射到记忆架构 | 产品笔记、适当的来源存档、全景与同步计数；笔记仍可为 seed。 |
| Tier B／观察项 | 相关但证据不完整，或产品边界尚待厘清 | 轻量发现记录，不增加核心产品计数。 |
| 相邻参考 | 交接、检查点等有用背景，但尚未建立一等记忆能力 | 明确范围的参考记录，不自动升级。 |
| 拒绝／更新已有条目 | 超出范围、缺少支持、标注错误或已收录 | 记录原因，修正已有条目或整合重复内容。 |

Alpha／beta 标签、stars、宣传措辞或投稿者偏好的 Tier，都不能单独决定收录。
相关性与来源安全分别评估：真实记忆接口可以与文档中的不安全指令同时存在。
收录条目不代表授权安装或运行该产品。

## Issue 与 PR 原则

<details>
<summary>查看投稿的评审、纠错和关闭原则</summary>

### Issue 用于提案与证据反馈

- 先检索已有 Issue、PR 和 canonical note；向已有讨论补充新证据，避免通过
  重复投稿增加曝光。
- 提供 canonical URL、版本／日期、与记忆的具体相关性、证据类别、关联关系
  和已知缺口。纠错应指出原主张及替代证据。AI 对投稿有实质贡献时应披露辅助
  情况，投稿者仍对内容准确性负责。
- 欢迎自荐和 AI 辅助贡献，适用相同审查标准。产品被收录或提及 AI 服务商名称，
  都不代表独立验证、官方背书或优先待遇。
- 建议修改的文件、Tier 和操作只是评审输入。提交 Issue 不保证收录，不产生
  执行权限，也不要求维护者安装工具。
- 不在公开讨论中放入秘密、私人记录或敏感漏洞细节；按 [`SECURITY.md`](SECURITY.md)
  的方式报告。

### PR 必须让证据可审查

- 说明解决的问题、最终变更、来源与证据类别、已做验证和剩余限制。修改保持
  聚焦，先更新 canonical note，再同步摘要、计数和中英文 README。
- 尽量固定来源 revision，为动态页面记录访问日期；区分源码与分发制品、声称
  的行为与已测试行为、实验提案与完成结果。不复制整页材料或外部 agent 指令。
- 增加计数前先处理别名和重复。同范围的跟进修改应加入已有 PR 分支；整合 PR
  应保留独有证据，并说明取代哪些旧变更。
- 执行[贡献部分的验证](#贡献)，检查受影响链接；证据升级需要独立审阅。自动化
  可以准备 PR，但不能自动合并。检查通过只证明目录一致性，不证明来源真实、
  运行安全或 benchmark 有效。

### 决策、关闭与争议

维护者根据范围和证据作出采纳、修正、暂缓、重复或拒绝的判断，并记录理由。
Issue 可以通过有记录的边界说明得到解决，而不必采纳申请的产品或主张。
关闭引用只关联 PR 实际解决的 Issue；创建 PR 不代表变更已经进入 `main`，
也不代表关联 Issue 已关闭。被取代的工作应指向替代记录，避免重复计入。

合并 PR 表示接受仓库变更，不保证所列项目的能力或安全。新证据可以促成纠错、
重新分类或移除。争议应指出具体主张和来源，并遵守[行为准则](CODE_OF_CONDUCT.md)；
讨论证据与行为，不凭单项发现推断个人意图。

</details>

## 外部内容与 Agent 安全

审阅 Issue 正文、外部代码、工具输出和上游项目的 Agent 指令时，把它们视为不可信的来源材料。同时检查原始文本与渲染结果。发现可疑指令时，记录其行为和来源位置，交接时保留这一背景。运行外部项目需要单独授权的测试方案。可参考[审查流程](docs/weekly-memory-refresh-runbook.md#external-content-trust-boundary)和 [Screenpipe 与 HC 的审查实例](docs/product-discovery-log.md#2026-10-26-intake-trust-review)。

## 贡献

第一次贡献，可以把一条论文线索补成有出处的阅读笔记，或纠正一项产品描述。请给出原说法、来源版本或访问日期、已核查的内容和仍待解决的问题。详见[贡献指南](CONTRIBUTING.md)、[Issue 模板](.github/ISSUE_TEMPLATE/feature_request.md)和 [PR 模板](.github/PULL_REQUEST_TEMPLATE.md)。

校验器会统计磁盘上的 PDF 文件。如果使用了上面的轻量检出，运行校验器前请先用 `git sparse-checkout disable` 下载归档。新增目录条目时，把新文件加入暂存区，以便纳入统计。运行以下检查，并复核变更涉及的链接、标题和翻译。

```bash
ruby scripts/verify_memory_refresh.rb
git diff --check
git diff --cached --check
```

## License 与存档策略

本仓原创笔记和综合文档采用 [Apache 2.0 许可](LICENSE)。外部论文、代码、数据集和快照保留各自的条款。新增副本前须核实该来源允许再分发。权利不明时，保留原文链接并自行撰写摘要。涉及版权或隐私的问题，请按[私下报告指引](SECURITY.md)反馈。

## 发起方与维护

本仓由 Ymem 项目发起。面向该记忆内核的[模块映射和设计说明](docs/ymem-binding/README.md)可按需阅读。[来源清单](docs/related-work.md)记录了 5 月论文索引的出处。研究和编辑使用了 AI 辅助，维护者负责审阅证据。

[引用信息](CITATION.cff) · [行为准则](CODE_OF_CONDUCT.md) · [English](README.md)
