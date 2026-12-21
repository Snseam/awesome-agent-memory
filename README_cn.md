<h1 align="center"><a name="awesome-agent-memory"></a>
  <img src="docs/assets/agent-memory.svg" width="100%" alt="Awesome Agent Memory">
</h1>

<p align="center">
  <strong>智能体长期记忆指南</strong><br>
  开启新对话后，大模型还记得你吗？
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

<a name="怎么使用"></a>

## 从一个问题开始

> **“我已经搬到柏林了，为什么助手还在推荐巴黎的餐厅？”**
>
> 从记录、检索到回答，顺着这条路径找出旧信息在哪一步影响了结果。

1. **写入时，有没有保存新住址？** 看[记忆分类框架](docs/taxonomy.md)，了解怎样把新住址设为当前值，同时保留过去的记录。
2. **检索时，返回了哪座城市？** 按 [Mem0 托管平台的文档](products/mem0.md#2026-12-platform-search-defaults)，`search` 默认返回最新记录，`get` 默认也会显示旧版本，并标为历史记录。
3. **回答时，用对城市了吗？** [StaleBench](benchmarks/stalebench.md#protocol) 把“检索到了什么”和“最后答了什么”分开评测，方便定位错误。

## 按兴趣浏览

| 我想… | 从这里开始 | 继续深入 |
| --- | --- | --- |
| 📚 了解这个领域 | [六篇综述对照](docs/meta-surveys.md) | [本仓综述](docs/agent-memory-survey.md) · 草稿，前两节为提纲 |
| 🔎 查找论文 | [论文索引](papers/index.md) | [阅读笔记](papers/) · [本地 PDF](papers/pdfs/) |
| 🧩 比较产品 | [按场景选产品](docs/products-landscape.md) | [架构模式](docs/product-memory-architectures.md) · [单个产品架构图](docs/product-architecture-diagrams.md) |
| 🧪 选择评测 | [按能力找基准](docs/benchmarks-landscape.md) | [评测协议](benchmarks/index.md) · [成绩来源](benchmarks/claims/claims.yaml) |
| ⏱️ 估算成本 | [Token 与延迟](docs/cost-savings-landscape.md) | [事实检索与长上下文对比](benchmarks/fact-based-memory-vs-long-context.md) |
| 🗓️ 追踪动态 | [12 月 14 日雷达](docs/memory-radar-2026-12-14.md) | [时间线](docs/signals.md) · [11 月 22 日投稿审查](docs/product-discovery-log.md#2026-11-22-community-issue-decisions) |

[收录数量](#一眼总览) · [轻量检出](#只下载文档和笔记) · [参与贡献](#贡献)

<a name="证据模型"></a>

## 怎么判断证据

> [!TIP]
> **两个 LongMemEval 分数能直接比较吗？** 先看[论文笔记](papers/longmemeval.md)，再核对[评测子集和评分模型](benchmarks/longmemeval.md#metrics-and-judging)。在[评测记录](benchmarks/claims/claims.yaml)里搜索 `mem0-blog-longmemeval-2026`，可以看到该分数由 Mem0 自报。子集和评分设置仍待核实，暂时不能直接比较。

**论文** · `stub` 提供检索线索，`seed` 记录初步核查和待解问题，`full` 分析方法、假设与局限。引用实验结果时保留作者归属。

**产品** · 看接口、来源日期和实际验证范围。读源码、模拟测试和真实接入各自能回答的问题不同。收录只说明产品与主题相关，安全性和选型建议需要另行评估。

**评测** · 先看谁做了实验。评测记录区分厂商自报、关联方评测、方法批评和独立复现。

**设计决策** · [影响报告指南](impact-reports/README.md)要求先有完整笔记，研究结论才能用于提出设计变更。目前目录中只有模板，[记忆生命周期实验](docs/memory-lifecycle-evaluation.md)还在提案阶段。

## 一眼总览

**2026 年 12 月 14 日** · 同一篇论文可能同时出现在索引、笔记和归档中，各项数量不能直接相加。

| 资料 | 收录情况 |
| --- | --- |
| [论文索引](papers/index.md) | 2026 年 5 月 19 日从九份清单抓取并去重，得到 **989 条**。另有截至 12 月 21 日的手工增补。 |
| [阅读笔记](papers/) | **7 个 full + 134 个 seed**，另有 [988 个 stub](papers/stubs/) 和 [534 份 PDF](papers/pdfs/)。 |
| [记忆产品](products/) | **46 个笔记**，配套 [45 份来源记录](products/archives/)，包括注明日期的摘要和快照。 |
| [评测基准](benchmarks/index.md) | **51 个 catalog 行**，含初步候选项。[评测记录](benchmarks/claims/claims.yaml)可追溯分数来源和方法争议。 |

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

第一次贡献，可以把一条论文线索补成有出处的阅读笔记，或纠正一项产品描述。请给出原说法、来源版本或访问日期、已核查的内容和仍待解决的问题。详见[贡献指南](CONTRIBUTING.md)、[Issue 模板](.github/ISSUE_TEMPLATE/feature_request.md)和 [PR 模板](.github/PULL_REQUEST_TEMPLATE.md)。

<details>
<summary><strong>运行目录校验</strong></summary>

校验器会统计磁盘上的 PDF 文件。如果使用了上面的轻量检出，运行校验器前请先用 `git sparse-checkout disable` 下载归档。新增目录条目时，把新文件加入暂存区，以便纳入统计。运行以下检查，并复核变更涉及的链接、标题和翻译。

```bash
ruby scripts/verify_memory_refresh.rb
git diff --check
git diff --cached --check
```

</details>

<a name="范围边界"></a>

<details>
<summary><strong>收录范围与产品分级</strong></summary>

这里收录智能体在多次对话中写入、检索、整合和遗忘信息的方法，也关注个性化、溯源、权限治理、审计以及成本与效果的权衡。

单独的向量数据库、普通 RAG 中间件、通用智能体框架、长上下文推理和提示缓存通常只作背景参考。要进入核心目录，产品需提供明确的记忆能力。

[产品收录规则](docs/product-discovery-log.md#3-最终-tier-规则)区分四种处理方式。

- **Tier A · 核心收录**　有一手文档或源码，能说明记忆接口与架构。建立笔记，按需存档，更新全景和计数。初步笔记也可收录。
- **Tier B · 观察项**　证据不足或产品边界待确认，只记入发现日志。
- **相邻参考**　交接、检查点等工作流有参考价值，暂不计入核心产品。
- **拒绝或更新**　说明超出范围或缺少依据的原因，纠正标注、合并重复条目。

版本标签、星标数、宣传文案和投稿人的分级建议都不能单独决定收录。厂商报告的分数保留原始归属。来源安全需要单独审查，收录不代表授权安装或运行产品。

</details>

<a name="issue-与-pr-原则"></a>

<details>
<summary><strong>投稿的评审、纠错和关闭原则</strong></summary>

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
| [`papers/`](papers/) | 7 个 full 论文笔记、134 个 seed 笔记，以及 [5 月抓取脚本和去重数据](papers/_scrape/)。 |
| [`products/`](products/) | 产品笔记和 45 份 Markdown 产品来源记录。[发现日志](docs/product-discovery-log.md)记录了各项收录或暂缓的理由。 |
| [`benchmarks/`](benchmarks/) | 51 个 benchmark catalog 行，另附[评测记录的字段说明](benchmarks/claims/index.md)和[来源存档](benchmarks/archives/)。 |
| [`docs/`](docs/README.md) | 文档索引，可查[历次研究更新](docs/README.md#research-workflow)、[信息源](docs/information-sources.md)和[从研究到架构决策的工作流](docs/research-radar.md)。 |
| [`impact-reports/`](impact-reports/README.md) | 记录一项研究发现如何影响设计决策的模板。 |

</details>

## 外部内容与 Agent 安全

审阅 Issue 正文、外部代码、工具输出和上游项目的 Agent 指令时，把它们视为不可信的来源材料。同时检查原始文本与渲染结果。发现可疑指令时，记录其行为和来源位置，交接时保留这一背景。运行外部项目需要单独授权的测试方案。可参考[审查流程](docs/weekly-memory-refresh-runbook.md#external-content-trust-boundary)和 [Screenpipe 与 HC 的审查实例](docs/product-discovery-log.md#2026-10-26-intake-trust-review)。

## License 与存档策略

本仓原创笔记和综合文档采用 [Apache 2.0 许可](LICENSE)。外部论文、代码、数据集和快照保留各自的条款。新增副本前须核实该来源允许再分发。权利不明时，保留原文链接并自行撰写摘要。涉及版权或隐私的问题，请按[私下报告指引](SECURITY.md)反馈。

## 发起方与维护

本仓由 Ymem 项目发起。面向该记忆内核的[模块映射和设计说明](docs/ymem-binding/README.md)可按需阅读。[来源清单](docs/related-work.md)记录了 5 月论文索引的出处。研究和编辑使用了 AI 辅助，维护者负责审阅证据。

[引用信息](CITATION.cff) · [行为准则](CODE_OF_CONDUCT.md)

<p align="center"><a href="#从一个问题开始">↑ 回到阅读指南</a> &nbsp; · &nbsp; <a href="README.md">English</a></p>
