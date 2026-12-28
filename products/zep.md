---
title: Zep
type: product
source: https://www.getzep.com
date_first_seen: 2024-05
domain: agent-memory-layer
business_model: OSS+SaaS
license: proprietary (hosted) + Apache 2.0 (Graphiti, the OSS core)
memory_modules:
  - retriever-reranker
  - semantic-dedup
  - dream-consolidator
  - memorydiff-generator
status: full
last_revised: 2026-12-28
archive: archives/zep-overview.md
---

# Zep

## 1. 一句话定位

Zep 是一个面向生产 agent 的 **temporal knowledge graph memory layer**,产品把
"对话记录 / 业务 JSON / 文档 / app 事件"统一摄入一张随时间演化的 context
graph,并暴露低延迟检索 API。

## 2. 是什么 / 做什么

Zep 的核心数据模型是一张 temporal context graph(其 OSS 底座叫
[Graphiti](graphiti.md)):节点是 entity(user / product / 自定义类型),边是带
时间窗的 fact triplet。fact 不是被删除而是被**失效**(invalidation),保留
valid-time 与 transaction-time 两条时间轴,所以可以问"现在是真的什么"或
"X 时刻是真的什么"。

API surface 走"开发者最小心智"路线:Python / TypeScript / Go SDK,典型用法是
`client.thread.add_messages(...)` 接受 chat 消息并返回为下一轮准备好的 context
字符串。也支持 JSON 业务数据与文档的直接摄入。

典型用法:作为 agent 的 stateful memory 后端(用户偏好、长期事实、跨 session
对话历史),官方主打"三行代码接入",并提供 sales / support / e-commerce /
healthcare 等行业的预置 entity schema 模板。

## 3. 关键技术选择

- **存储**:[Graphiti](graphiti.md) 是开源内核，支持 Neo4j、FalkorDB、Amazon Neptune 等后端。
  Graphiti 0.32 系列已移除 Kuzu 驱动。托管版的后端配置需单独核实。
- **记忆 unit**:entity node + fact edge(带 valid-time 区间);episode 作为
  ground-truth 原始入口
- **检索**:hybrid — 向量语义 + BM25 + graph traversal 三路融合
- **失效策略**:fact 被新事实覆盖时写入失效时间,而非物理删除;天然提供
  "为什么这条曾经成立"的审计链
- **性能**:产品页声称 P95 < 200ms,LoCoMo 单次检索 80.32%
- **合规**:SOC 2 Type II / HIPAA(hosted 版)

> Benchmark record: [`../benchmarks/locomo.md`](../benchmarks/locomo.md);
> event ledger row: `zep-locomo-2026` in
> [`../benchmarks/claims/claims.yaml`](../benchmarks/claims/claims.yaml)。

## 3.1 2026-08 changelog refresh

Zep official changelog entries around the 2026-08-03 refresh window added graph
query controls such as valid-time ordering for node/edge lists, opaque page
tokens, and `is_null` date filters. These support the product-behavior claim that
Zep is exposing more temporal graph control to applications. They do not change
the evidence class of Zep benchmark numbers, which remain vendor/self-claim
unless independently reproduced.

## 3.2 2026-09 changelog refresh

Zep v3 changelog entries around 2026-09-23 to 2026-09-25 add product-behavior
signals around graph/memory operations: Agent Skills are gated by Agent Memory
access, entity nodes expose source episodes, source traceability docs were
added, and ordering / deletion-summary rebuild fixes landed. These are
operational correctness and provenance-surface updates, not independent
benchmark evidence.

## 3.3 2026-10 changelog refresh

Zep official changelog entries on 2026-10-06 and 2026-10-08 added
memory-relevant graph behavior updates. Node summaries accepted by
`graph.node.update` can now be up to 5,000 characters, so generated summaries
can be written back without the earlier 500-character cap. Auto search now uses
the reranker for searches with more than 128 candidates and scores up to 200
candidates instead of using only reciprocal-rank-fusion order.

The 2026-10-08 changelog also changed identity matching across graphs: Zep now
uses entity-type identity properties to find existing entities in all graphs,
reducing duplicate entities that previously appeared when name or embedding
search did not also find the existing node. These entries are product-behavior
evidence for graph-memory update, deduplication, and retrieval behavior; they
are not independent benchmark evidence.

## 3.4 2026-10 v4 API refresh

Zep's official 2026-10-12 and 2026-10-14 changelog entries make the v4 Context
API and Python/TypeScript/Go v4 SDKs generally available while retaining the
same project data as v3 for incremental migration. The release exposes scoped
search methods, graph-neighbor/subgraph navigation through both API and Context
MCP tools, episode debug logs and ingestion traces, UUID-based resource
identity, and idempotent create retries. It also records data-integrity behavior:
identity matching is normalized for case/whitespace, generic names require a
shared neighbor before a non-model merge, and missing custom attributes no
longer overwrite stored values. These are official product-behavior signals,
not independent quality, security, or benchmark evidence.

## 4. 决策相关性 / Decision relevance

- **对照点**:Zep 占据和 memory kernel 几乎相同的生态位 — host-agnostic 的记忆层。它
  对外的 surface(add / get / search / context)和我们的目标 API 高度同构。
- **借鉴点**:
  - fact 的 **valid-time + transaction-time 双时间轴**,正是我们 audit 路线想
    要的形状,可以直接进 `MemoryRecord` schema 讨论
  - 失效而非删除,与 kernel "diff 优先、不就地 mutate"的原则同源
  - graph + vector + BM25 三路融合,是 retriever-reranker 模块的合理基线
- **互补点**:Zep 不提供 dream-style 离线整理 job(它是在线增量的),kernel 的
  `consolidate` 与 MemoryDiff 是一块差异化空间
- **不重叠 / 竞争点**:hosted Zep 直接面向 production agent 开发者,价值主张
  是"省时间";memory kernel 的目标是 host-app 可拆装的 library,不与 Zep 直接竞争
  end-user,但 GraphitiOSS 是直接可比的对手

## 5. 适用 / 不适用场景

参照 [`products-landscape.md`](../docs/products-landscape.md)(若存在)的
domain × audience 表:

- **适用**:对话型 agent(客服、销售、私人助理)、需要可追溯 fact 演化的
  enterprise 场景、希望"几天上线"而非自建 stack 的团队
- **不适用**:对存储介质 / schema 有强约束的本地优先工作流(PKM、个人 wiki);
  以图谱推理为产品核心的应用(应该直接用 Graphiti 而非 hosted Zep);要求
  数据完全不出境且无图数据库运维能力的小团队

## 6. 注意事项 / 风险

- **vendor lock-in**:hosted Zep 的 entity schema / API surface 与本地
  Graphiti 不完全等价,迁回 OSS 不是零成本
- **数据出境**:hosted 仅有美区,境外团队需要走自建 Graphiti 路线
- **图数据库运维成本**:Neo4j / FalkorDB 等是真正的运行时依赖,不像纯
  vector store 那样无状态
- **benchmark 自报**:LoCoMo 80.32% 是产品页声明,与 Mem0 / LangMem 的可比性
  需要独立复现
- **温度计**:Zep 把"知识图谱 + LLM extraction"的复杂度藏在 API 后面,出
  问题时排错路径长

## 7. 进一步阅读

- archive: [`archives/zep-overview.md`](archives/zep-overview.md)
- 配套笔记:[`graphiti.md`](graphiti.md)(OSS 内核)
- 官方:https://www.getzep.com、https://help.getzep.com/(docs 已迁移)
- v3 changelog:https://help.getzep.com/v3/changelog
- Current changelog:https://help.getzep.com/changelog
- 2026-10-06 changelog:https://help.getzep.com/changelog/2026/10/6
- 2026-10-08 changelog:https://help.getzep.com/v3/changelog/2026/10/8
- v4 GA: https://help.getzep.com/changelog/2026/10/14
- graph-integrity update: https://help.getzep.com/changelog/2026/10/12

---

> *Ymem 项目对本笔记决策相关性的具体绑定见
> [`../docs/ymem-binding/relevance-index.md`](../docs/ymem-binding/relevance-index.md)。*


## 3.5 2026-11 Agent Skills refresh

Zep announced general availability of Agent Skills on November 4. The same changelog records a separate Context MCP fix for allowed groups on an Okta org authorization server: Zep requests the groups scope when the identity provider supports it. These are vendor-documented product behaviors. [Zep changelog, November 4](https://help.getzep.com/changelog/2026/11/4)

## 3.6 2026-11-30 policy and SDK refresh

The November 30 changelog makes typed content policies available to all Enterprise
accounts, replacing per-account enablement and typed-rule private preview. The
Python, TypeScript and Go v4 SDKs 4.2.0 expose batch-item errors, episode
`wait_status`/`expired_at`, ingestion candidate outcomes and typed policy fields.
The dashboard also supports member approval of candidate Agent Skills, including
manual approval. These are product-behavior updates recovered during the
December 14 review, not a December release or independent evidence of policy
effectiveness. The general changelog warns that some announced features may
still be rolling out. [Zep changelog,
November 30](https://help.getzep.com/v4/changelog/2026/11/30)

## 2026-12-21/22 · v4 deletion and connector behavior

The December 21 v4 changelog documents rebuilding affected entity summaries after episode deletion and retaining earlier same-thread context during large-batch ingestion. December 22 records multiple graph bindings for supported connector sources. This update records the **v4 API** scope alongside the earlier deletion-summary notes; it does not prove complete forgetting.

The general changelog warns that some features may still be rolling out. These are vendor-announced behaviors, not confirmed availability for every tenant or independent correctness results. [December 21](https://help.getzep.com/v4/changelog/2026/12/21) · [December 22](https://help.getzep.com/v4/changelog/2026/12/22) · [Rollout notice](https://help.getzep.com/v4/changelog).
