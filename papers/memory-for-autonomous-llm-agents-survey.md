---
title: Memory for Autonomous LLM Agents — A Survey
arxiv_id: 2603.07670
source: arXiv:2603.07670
date: 2026-03
domain: survey
core_claim: |
  以 temporal scope、representational substrate、control policy 三维组织
  agent memory，并讨论 write–manage–read 闭环。正文 §4 包含参数记忆在内的
  六个机制小节；摘要仍称五类，本笔记保留这一来源内部差异。
evidence_level: medium-strong
code_available: 未在 PDF 中明确说明
license: (未在 PDF 中明确说明)
local_pdf: pdfs/memory-for-autonomous-llm-agents-survey.pdf
memory_modules:
  - ingest-adapter
  - parser-chunker
  - semantic-dedup
  - retriever-reranker
  - dream-consolidator
  - memorydiff-generator
  - evaluator-benchmark
status: full
last_revised: 2026-12-25
---

# Memory for Autonomous LLM Agents(arXiv 2603.07670)

**来源与本轮复核范围：** 2026-12-25 对照
[arXiv v1（2026-03-08）](https://arxiv.org/abs/2603.07670v1) 的摘要、目录、
§3 分类、§4 的机制标题与 §4.6 参数记忆段落，并核对 §5 列出的 benchmark 名称，
纠正旧笔记的分类与遗漏判断。
这不是全文重新审计；具体方法的原始论文、实验结果和本地 PDF 版本尚未逐项验证。
`status: full` 保留笔记成熟度含义，不能替代上述证据检查；原有 `evidence_level`
也不表示本仓已经独立复现。

## 问题陈述

Pengfei Du 的这份综述围绕 agent memory 的设计、实现和评估展开，并以
write–manage–read 闭环组织问题。该定位来自摘要；不据此声称 RAG 已解决
所有记忆问题，也不把 benchmark 论文误称为它要替代的另一份综述。

## 核心 claim

原文 §3 的三维 taxonomy 如下。它与 2512.13564 的框架有重叠，不能直接推断
某一套首次提出管理维度，或普遍比另一套更细。

| 维度 | 原文分类 | 原文定位 |
|---|---|---|
| **Temporal scope** | working / episodic / semantic / procedural | [§3.1](https://arxiv.org/html/2603.07670v1#S3.SS1) |
| **Representational substrate** | context-resident text / vector-indexed / structured / executable repositories；另讨论 hybrid | [§3.2](https://arxiv.org/html/2603.07670v1#S3.SS2) |
| **Control policy** | heuristic / prompted self-control / learned | [§3.3](https://arxiv.org/html/2603.07670v1#S3.SS3) |

`temporal scope` 在这里不是 short/mid/long 的时长枚举；`control policy` 区分
决策机制，不是 append、overwrite、supersede 等操作清单。数据库有效期、替代
关系和操作集合可以另行设计，但不能称为该文直接规定的 schema。

**机制计数需区分摘要与正文：** 摘要确实写“五类”，但
[正文 §4](https://arxiv.org/html/2603.07670v1#S4) 有以下六个小节：

1. §4.1 Context-resident memory and compression。
2. §4.2 Retrieval-augmented memory stores。
3. §4.3 Reflective and self-improving memory。
4. §4.4 Hierarchical memory and virtual context management。
5. §4.5 Policy-learned memory management。
6. §4.6 Parametric memory and weight-based adaptation。

[§4.6](https://arxiv.org/html/2603.07670v1#S4.SS6) 明确讨论通过微调或 adapter
将记忆与参数关联。因此，不能由摘要只列五类推导出“正文未覆盖 parametric memory”。
本页不替作者解释摘要与正文计数为何不同。

## 方法 / 框架

以下流程是**维护者的工程示意**，不是论文原图或逐字算法：

```text
交互结果 → 写入候选 → 管理已有状态 → 选择相关记忆 → agent 行动 → 新交互结果
```

分类回答“采用什么载体、什么角色、谁作决策”；机制小节讨论实现路径。
二者不能混成“操作名称 = control policy”。旧笔记所称“§4 有约 30 个系统的
三轴 × 五机制族大表”未在本轮得到支持，不再作为确认结论。

## 评估 / benchmark

评测入口是 [§5](https://arxiv.org/html/2603.07670v1#S5)，涉及 LoCoMo、MemBench、
MemoryAgentBench 和 MemoryArena。此前本笔记把它们分别压成 read、write 或
多 agent 冲突评测；这些标签不作为本轮确认结论，也不足以直接形成选型矩阵。
使用前应追到 [`../benchmarks/index.md`](../benchmarks/index.md) 与原始协议。

目录中的 Open Challenges 在 §9，§6 是应用场景；不再沿用旧版“§6 的九项
挑战”定位。本轮未验证综述引用的 benchmark 数字或跨论文性能比较。

## 4. 决策相关性 / Decision relevance

以下是**维护者工程推断**，不是作者要求的 kernel 实现：

- **temporal scope** 可提示区分当前工作状态、具体经历、抽象知识与技能；
  `valid_from / valid_to / supersedes` 是额外的数据建模选择，不能与该轴等同。
- **substrate** 提醒设计者检查文本、向量索引、结构化存储及可执行技能的需求，
  而不只在 vector store 与知识图谱之间选择。
- **control policy** 可用于决定由固定规则、模型工具调用还是学习策略控制操作；
  `append / overwrite / supersede / consolidate / forget` 属于另一层操作设计。
  不再把它们声称为该文的原始类别或与某产品 API 的一一映射。
- 选择某些机制并排除参数更新，是具体系统的范围决定，不能写成综述没有讨论
  参数记忆。通用对照见 [`../docs/taxonomy.md`](../docs/taxonomy.md)。

## 优劣 / 注意事项

该文提供了分类、机制和工程问题之间的阅读入口。分类本身不能证明覆盖完备、
实现有效或优于其他框架；具体方法与经验判断仍应追到一手论文和评测协议。

本轮纠正两处明确问题：旧版把 control policy 写成操作表；旧版声称遗漏
parametric memory，但正文 §4.6 已覆盖。对多模态也不能作“未覆盖”的绝对判断：
目录另有 §9.5 Multimodal and embodied memory。存在章节不代表覆盖深度已获验证。

## 待跟进

- 逐项核对代表方法的归类、实现与引用；本轮未确认旧版对 MemoryBank、Mem0、
  Letta、A-Mem 等方法的具体落点，不将这些例子作为已复核证据。
- 若要用综述设计评测，先复读四个 benchmark 的原始协议与版本；本轮不验证
  作者报告的性能数字，也不据此建立独立性能排名。
- 本地 PDF 版本、全部引用及治理细节仍待按需核对；摘要与正文的机制计数差异
  在引用时应保留说明。

---

> *Ymem 项目对本笔记决策相关性的具体绑定见
> [`../docs/ymem-binding/relevance-index.md`](../docs/ymem-binding/relevance-index.md)。*
