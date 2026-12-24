---
title: Memory in the Age of AI Agents
arxiv_id: 2512.13564
source: arXiv:2512.13564
date: 2026-01
domain: survey
core_claim: |
  以 Forms（token-level / parametric / latent）、Functions（factual /
  experiential / working）、Dynamics（formation / evolution / retrieval）
  三个维度组织 agent memory 研究。
evidence_level: strong
code_available: yes (项目:Shichun-Liu/Agent-Memory-Paper-List，文献清单)
license: CC BY 4.0 (arXiv v2 HTML 标注)
local_pdf: pdfs/memory-in-the-age-of-ai-agents.pdf
memory_modules:
  - parser-chunker
  - retriever-reranker
  - dream-consolidator
  - memorydiff-generator
  - evaluator-benchmark
status: full
last_revised: 2026-12-25
---

# Memory in the Age of AI Agents(arXiv 2512.13564)

**来源与本轮复核范围：** 2026-12-25 对照
[arXiv v2（2026-01-13）](https://arxiv.org/abs/2512.13564v2) 的摘要、目录、
§2.3、§3–§5 的分类与选定表项、§6.1 评测表及 §7.4/§7.5/§7.7 相关段落。
本轮用于纠正分类、章节和错误归因，**没有逐篇核查被引论文，也没有复现实验**。
`status: full` 保留笔记成熟度含义，不等于全文重新审计通过；`evidence_level`
不为本页工程推断或未复核细节提供独立验证。下述定位均指在线 v2，未重新确认
本地 PDF 是否与其字节一致。

## 问题陈述

作者针对 agent memory 研究中的术语与组织方式提出统一分类框架。本笔记以
v2 的原始分类为准，帮助读者定位问题和追踪引用；不以作者人数、机构名单或
篇幅作为结论正确性的依据。

原文 [§2.3](https://arxiv.org/html/2512.13564v2#S2.SS3) 比较 agent memory、
LLM memory、RAG 和 context engineering 的联系与区别。不能将其简化为
“context 被动，所以不算 memory”：该文也将 working memory 纳入功能分类。

## 核心 claim

三个维度及其一级类别如下：

| 维度 | 一级类别 | 原文定位 |
|---|---|---|
| **Forms**：载体 | token-level / parametric / latent | [§3](https://arxiv.org/html/2512.13564v2#S3) |
| **Functions**：用途 | factual / experiential / working | [§4](https://arxiv.org/html/2512.13564v2#S4) |
| **Dynamics**：生命周期 | formation / evolution / retrieval | [§5](https://arxiv.org/html/2512.13564v2#S5) |

因此，`recall / personalization / planning / self-improvement / coordination`
可作为应用问题讨论，但不是作者的五类 Functions。`write / update / forget /
consolidate / transfer` 也不能替代 Dynamics 的一级分类。

## 方法 / 框架

阅读时先按上表定位，再在相应章节检查方法的具体归类。几个容易误读的关系：

- token-level、parametric、latent 是载体类别；episodic、semantic 或 procedural
  等词不能直接填入该文 Forms 的一级分类。
- 检索和检索后处理在 Dynamics 内；合并、更新、遗忘在 evolution 下继续展开。
- 原文 §4.2 的方法表将 **Reflexion** 列为 token-level、Insight、PE。
  旧笔记中的“Reflexion 的策略权重写回”已移除，不能据此把它当作 parametric
  memory 的实例。这里核对的是该综述表项，未代替对 Reflexion 原论文的独立审读。

章节导航也应修正为：§6 是 Resources and Frameworks，§7 是 Positions and
Frontiers，§8 是 Conclusion。多模态与共享记忆分别见
[§7.4](https://arxiv.org/html/2512.13564v2#S7.SS4) 和
[§7.5](https://arxiv.org/html/2512.13564v2#S7.SS5)，可信记忆见
[§7.7](https://arxiv.org/html/2512.13564v2#S7.SS7)。

## 评估 / benchmark

评测导航在 [§6.1 / Table 6](https://arxiv.org/html/2512.13564v2#S6.SS1)，
不是 §8。该表包含 LongMemEval、LoCoMo、MemoryAgentBench 等资源，并记录 factual /
experiential、模态、环境等维度。表项是作者整理的资源与描述，不是本仓的独立实验。

旧笔记将评测概括为“几乎全部偏向 Recall、对 Parametric 与 Forget 几乎零覆盖”，
本轮未找到足以支持该强度的定位，已撤回。评测选型应继续核对
[`../benchmarks/index.md`](../benchmarks/index.md) 与各 benchmark 原始协议。

## 5. 决策相关性 / Decision relevance

以下是**维护者工程推断**，并非论文规定的 kernel 架构：

- Forms 可帮助限定实现范围：例如外置文本记录系统可以优先实现 token-level
  载体，但不能由此把其他形态判为无关。
- Functions 可用于区分验收任务：事实与偏好保持、经验复用、当前任务上下文管理
  应有各自用例，而不只测一次召回。
- Dynamics 可用于检查写入、更新与读取的职责：`parser-chunker`、
  `dream-consolidator`、`retriever-reranker` 是本仓模块命名。
  `memorydiff-generator` 的可审变更约定同样是项目设计选择，非作者原语。
- 治理检查应贯穿这些职责。§7.7 已讨论可信记忆，因此不能声称该综述未覆盖
  安全、隐私或访问控制。

通用对照见 [`../docs/taxonomy.md`](../docs/taxonomy.md)；上述建议是否适合具体
系统，还需实现约束和评测证据。

## 优劣 / 注意事项

这套框架提供了区分载体、用途、生命周期的阅读入口；其分类和展望仍是作者综合，
不是互斥性、完备性或性能优势的实验证明。

本轮纠错还移除了未核实的机构/作者数量、具体方法落点、九项 challenge 计数，
以及对后续 `mnemonic-sovereignty` 论文的归因。不能将 2026 年 4 月条目直接写成
2026 年 1 月 v2 已讨论的工作。原文已有多模态与共享记忆章节，旧版“未覆盖多模态”
与“§6 是 multi-agent memory”的说法不再沿用。

## 待跟进

- 按需逐篇复核方法表中的代表工作，记录其自身版本与证据，避免由综述标签直接
  推导实现细节。
- 如需引用共享记忆的权限设计、可信记忆的技术方案或具体 benchmark 数字，
  继续追到相应原始论文和协议。
- 本轮未验证中文场景覆盖程度、全部定性比较或本地 PDF 版本，保留为待核查，
  不再将“未复核”写成“原文未覆盖”。

---

> *Ymem 项目对本笔记决策相关性的具体绑定见
> [`../docs/ymem-binding/relevance-index.md`](../docs/ymem-binding/relevance-index.md)。*
