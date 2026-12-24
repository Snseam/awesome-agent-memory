---
title: Meta-surveys index
date: 2026-05-19
last_revised: 2026-12-25
status: working-spec
language: zh-CN
---

# Meta-surveys

这是**选定的外部综述与分类资源索引**，方便比较切入角度，不是穷尽性文献普查。
`../papers/` 中的笔记保留各自成熟度与复核范围；有笔记或标记 `full`，均不意味着
已逐条验证原文引用、独立复现实验或确认整篇综述的覆盖完整。

原作者的框架与本仓的综合分开阅读：[`taxonomy.md`](taxonomy.md) 给出带版本的分类
对照，[`agent-memory-survey.md`](agent-memory-survey.md) 是维护者的活综述；
学习顺序见 [`learning/README.md`](learning/README.md)，研究问题导航见
[`research-atlas/README.md`](research-atlas/README.md)。

## 索引表

本次复核日期为 **2026-12-25**。前两行核对分类章节；后两行只核对指定版本的
标题、摘要与版本信息，不扩大为整篇论文或本地笔记的重新审计。

| Survey | 主来源与版本 | 切入角度 | 本地笔记 / 复核限制 |
|---|---|---|---|
| **Memory in the Age of AI Agents** | [arXiv 2512.13564 v2](https://arxiv.org/abs/2512.13564v2)，2026-01-13 | Forms（token-level / parametric / latent）、Functions（factual / experiential / working）、Dynamics（formation / evolution / retrieval） | [笔记](../papers/memory-in-the-age-of-ai-agents.md)；本轮更正分类与章节定位，范围见笔记开头 |
| **Memory for Autonomous LLM Agents** | [arXiv 2603.07670 v1](https://arxiv.org/abs/2603.07670v1)，2026-03-08 | temporal scope、representational substrate、control policy；后者区分 heuristic / prompted / learned 决策机制 | [笔记](../papers/memory-for-autonomous-llm-agents-survey.md)；本轮校正分类与正文机制目录，记录摘要/正文计数差异；方法和实验细项未全面复核 |
| **From Storage to Experience** | [arXiv 2605.06716 v1](https://arxiv.org/abs/2605.06716v1)，2026-05-07 | 摘要提出 Storage → Reflection → Experience 的演化框架 | [既有笔记](../papers/from-storage-to-experience.md)；本轮未核对其公式、方法归类与评测细项 |
| **A Survey on Long-Term Memory Security in LLM Agents** | [arXiv 2604.16548 v7](https://arxiv.org/abs/2604.16548v7)，2026-12-05 | 摘要以记忆生命周期与安全目标组织安全和治理议题 | [历史笔记：Mnemonic Sovereignty](../papers/mnemonic-sovereignty.md)；本地旧标题与细项尚未同步为 v7，勿将旧笔记直接归因给 v7 |

另有 [TsinghuaC3I/Awesome-Memory-for-Agents 的固定 README](https://github.com/TsinghuaC3I/Awesome-Memory-for-Agents/blob/bb8a6a331ded78edc3abdbfc1abe981ef9ea5dc2/README.md#overview)
可作为分类与发现入口。它是文献清单，不作为另一篇 survey 计数。

此前索引中的 **A Survey on Lifelong LLM Agents**（qianlima-lab）及
**LLM Agent Memory: A Unified Representation–Management Perspective**（OpenReview）
尚缺本页可复核的唯一论文标识与版本链接，暂留为发现线索。补齐出处前，不确认其
发表日期、框架细节或正式收录状态。

## 三个主流 taxonomy 的对照

沿用标题以保留旧链接；“三个”指本页所选来源，不表示领域共识或排名。
完整分类、层级与主来源定位见 [`taxonomy.md`](taxonomy.md)。

- **2512.13564 v2** 区分载体、功能和生命周期。Functions 不等于读路径，
  Dynamics 同时包括 formation、evolution 和 retrieval。
- **2603.07670 v1** 从时间角色、载体、决策机制切入。`control policy` 不等于
  `append / overwrite / supersede` 操作表，也没有在本页被认定为该维度的首次提出。
- **TsinghuaC3I README** 先区分 short-term / long-term，再在 long-term 内区分
  整理是否依赖任务结果。不能将它改写为任意 `Persistence × Curation` 组合。

三方分类之间的近似对应、模块命名与学习顺序均为**维护者综合**，不归因给原作者。

## 外部 survey 与本仓 survey 的分工

| 使用场景 | 外部来源能提供什么 | 本仓的编辑工作 |
|---|---|---|
| 理解术语 | 指定版本内的作者定义与分类 | 对照术语，保留差异与原文定位 |
| 查找工作 | 该来源收录的文献与引用链 | 连接 canonical paper、benchmark、product 条目 |
| 形成设计选择 | 作者的论证、方法描述与作者报告的结果 | 明确工程推断、适用条件和待验证问题 |
| 制订评测 | 原文讨论的协议及相关文献 | 追到 benchmark 原始协议，区分厂商报告与独立证据 |
| 更新资料 | arXiv 版本或仓库修订 | 记录复核日期与范围，处理版本漂移 |

各外部来源的读者、覆盖范围和更新节奏不同，本页不对它们作“求全”“引用完备”
或固定半年更新一次的统一承诺。使用任何结论时，应沿链接核对对应版本和证据范围。
