---
title: Mem0 — memory layer for AI agents
source: https://github.com/mem0ai/mem0
date: 2024-2026 (ongoing)
domain: memory
memory_modules:
  - ingest-adapter
  - semantic-dedup
  - retriever-reranker
evidence_level: medium (open-source library, blog claims need independent benchmarking)
code_available: yes
license: Apache 2.0
status: seed
last_revised: 2026-12-14
---

# Mem0

## Core idea

提供一个语言无关、host-agnostic 的 memory layer:抽取关键 facts、做 dedup、
存 vector + metadata、按用户/session 范围查询。强调"agent 不需要管 memory 怎
么存,只调用 add / search / get"。

## Architecture (as advertised)

- LLM-based fact extraction from conversation turns
- Vector store + 关系图(可选 Neo4j)
- 检索:语义检索 + scope filtering(user_id / agent_id / run_id)
- Hosted SaaS + self-host SDK

## Decision relevance

**对照学习对象**:Mem0 占据了和 memory kernel 相似的生态位(host-agnostic memory
layer)。kernel 的差异化应该清晰:

| 维度 | Mem0 | memory kernel(目标) |
|---|---|---|
| 抽取 | LLM 抽 fact,粒度细,易产生噪声 | host 决定抽取策略,kernel 不强制抽 fact |
| Schema | 偏对话场景,User/Agent/Run 三元 scope | 通用 MemoryRecord + ProvenanceRef,不假设对话 |
| 整理 | 实时 merge / update | 离线 consolidate + MemoryDiff 候选 |
| 审计 | Platform 文档提供逐条 add/update 历史；尚未建立 host 审批式 mutation diff / rollback 语义 | 强:每次 consolidate 产 diff,host 决定接受 |
| Provenance | 弱 | 一等公民 |

## What to borrow

- Scope filtering 的实用性(user_id / session_id 等)值得在 `MemoryQuery` 中
  考虑
- 多语言文档与 quickstart 经验
- Hosted vs self-host 双轨的 packaging 思路(远期)

## What to deliberately not copy

- Mem0 的 LLM 抽 fact 默认管线:它在产品演示里好看,但在长期工作流里产生大量
  低价值 fact,反而是 memory kernel 要解决的问题
- in-place mutation:违背 kernel 的"diff 优先"原则

## Open questions

- Mem0 在 LongMemEval / MemoryAgentBench 上的实测表现?
- 长期 store 的存储成本是否被 LLM 抽取膨胀?

## 2026-04 算法 v2

2026-04-01 Mem0 在博客 "State of AI Agent Memory 2026: Benchmarks,
Architectures & Production Gaps" 公布了一版新算法(下文按时间称为 algorithm
v2;Mem0 自己没有用 "v2" 这个标签,但社区一般以发布时间区分)。两个核心
改动:

- **Single-pass hierarchical extraction**:单次抽取走层次化结构;特别地,
  **agent 自己生成的事实**在权重上被提到与用户陈述同等,记忆覆盖面扩大,
  对话之外的 agent 推理也进入 memory
- **Multi-signal retrieval**:并行打分,语义相似度 + BM25 关键词 + entity
  匹配三路融合成同一份排序结果(而不是 vector-first 串接 rerank)

Mem0 自报的 benchmark(LoCoMo 类基准对比上一代 baseline):

- **Temporal reasoning +29.6** 分
- **Multi-hop +23.1** 分

绝对分数(在 ~6,900 tokens/query 预算下):

| Benchmark | Score | Tokens/Query |
|-----------|-------|--------------|
| LoCoMo | 91.6 | 6,956 |
| LongMemEval | 93.4 | 6,787 |
| BEAM (1M) | 64.1 | 6,719 |
| BEAM (10M) | 48.6 | 6,914 |

> Benchmark records: [`LoCoMo`](../benchmarks/locomo.md),
> [`LongMemEval`](../benchmarks/longmemeval.md),
> [`BEAM`](../benchmarks/beam.md). These rows are vendor self-reports in
> [`../benchmarks/claims/claims.yaml`](../benchmarks/claims/claims.yaml), not
> independent reproductions.

### 对 memory kernel 的启发

- **agent fact 与 user fact 等权**这个选择,直接挑战了 kernel 现在的默认
  分级(我们倾向 user 高于 agent 推理)。需要列入 schema 讨论:`MemoryRecord`
  里是否要保留 `source_actor` + 不同 actor 的默认权重,而不是一刀切
- **三路并行检索** vs **串行 rerank** 是 retriever-reranker 模块的工程
  决策点;Mem0 选了并行融合,值得我们做 A/B
- BEAM 1M → 10M 报告 **25% 退化**,说明长尺度 temporal 推理仍未解决 —
  这是 `evaluator-benchmark` 模块应该重点跟的题目

### 待验证

- Mem0 自报数字 vs 独立复现(`evaluator-benchmark` 套件覆盖之前需要
  存疑)
- "single-pass hierarchical" 的层次结构具体是什么(博客未给出 schema)
- agent fact 等权对 noise 的实际影响 — 是否真的没有放大低价值 fact?

> 来源:https://mem0.ai/blog/state-of-ai-agent-memory-2026
> archive:[`archives/mem0-blog-state-of-2026.md`](archives/mem0-blog-state-of-2026.md)、
> [`archives/mem0-april-2026-release.md`](archives/mem0-april-2026-release.md)

## 2026-06/07 SDK expiration controls

Mem0 changelog highlights around 2026-06-27 added first-class expiration
controls for memory writes, updates, and reads in Python / TypeScript SDKs. This
is product-behavior evidence that Mem0 is moving memory lifecycle beyond add /
search toward retention policy. It should not be mixed with benchmark claims.

> 来源:https://docs.mem0.ai/changelog/highlights

## 2026-08 DeepSeek Harness plugin

Mem0 changelog highlights in late August added a DeepSeek Harness plugin under
`@mem0/deepseek-plugin`. The product surface exposes `search_memory` and
`add_memory` tools and keeps the existing `userId` / `agentId` / `runId`
scoping model.

This is product-behavior evidence that Mem0 continues to package memory as
agent-tool plumbing across model/harness ecosystems. It is not independent
quality evidence and should not be mixed with the LoCoMo/LongMemEval/BEAM
claims ledger.

> 来源:https://docs.mem0.ai/changelog/highlights

## 2026-09 DolphinBench

Mem0 introduced DolphinBench as an action-based agent-memory benchmark and
Pareto-frontier framing over task completion, cost, and latency. The blog says
the suite contains 600 tool-using tests with solvability gates. This repository
tracks DolphinBench as a benchmark seed at
[`../benchmarks/dolphinbench.md`](../benchmarks/dolphinbench.md) and records its
claims as vendor-affiliated / paper-origin evidence in
[`../benchmarks/claims/claims.yaml`](../benchmarks/claims/claims.yaml).

The benchmark is useful for cost-aware evaluation design, but Mem0 leaderboard
or Pareto claims must not be treated as independent performance evidence until
an external reproduction with enough setup detail exists.

> 来源:https://arxiv.org/abs/2609.24971、
> https://mem0.ai/blog/introducing-dolphinbench-mapping-the-pareto-frontier-of-agent-memory

## 2026-10 temporal lifecycle controls

Mem0's official 2026-10-20 guide (checked 2026-10-26) documents a broader
Mem0 Platform / `MemoryClient` time-aware surface than the earlier expiration-only
update: a write-time `timestamp` can preserve event
time during imports; `latest_only` selects a current state while retaining prior
records; `expiration_date` and `show_expired` separate expiry from deletion; and
time-window filters, `reference_date`, project-level soft decay reranking via
`client.project.update(decay=True)`, and per-record `history(memory_id)` expose
time-aware recall plus add/update history with old values, new values, and times.

This is **product-behavior evidence** from Mem0, not an independent evaluation
of temporal correctness, forgetting, or retrieval quality. For Ymem it makes
event time, current-versus-historical state, expiration, reproducible reference
time, and history/auditability concrete compatibility questions rather than
implying that Mem0's behavior has been independently reproduced. The guide does
not establish OSS feature parity, transaction-time snapshots, or point-in-time
restore: `reference_date` supplies a relative-time reference for retrieval, and
history is not a documented approval or rollback contract.

> 来源:https://mem0.ai/blog/managing-time-in-ai-memory

## 2026-12 Platform search defaults

The December 4 Platform changelog changes default `search` behavior: it hides
superseded memories and replaces a superseded hit with its latest active version.
Applications can include superseded history with `latest_only=false`. Default
`get` behavior is unchanged and still includes superseded memories marked as
history. These are vendor-documented hosted Platform semantics, not evidence of
OSS parity or independently verified correction/retrieval quality. Tests of
current-state recall should distinguish search from historical record access.
[Platform changelog, December 4](https://docs.mem0.ai/changelog/platform);
[Dream read behavior](https://docs.mem0.ai/platform/features/dream).

## Notes

(随版本更新追踪)

---

> *Ymem 项目对本笔记决策相关性的具体绑定见
> [`../docs/ymem-binding/relevance-index.md`](../docs/ymem-binding/relevance-index.md)。*
