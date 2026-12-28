---
title: Graphiti
type: product
source: https://github.com/getzep/graphiti
date_first_seen: 2024-08
domain: KG-memory
business_model: OSS
license: Apache 2.0
memory_modules:
  - retriever-reranker
  - semantic-dedup
  - parser-chunker
  - memorydiff-generator
status: full
last_revised: 2026-12-28
archive: archives/graphiti-overview.md
---

# Graphiti

## 1. 一句话定位

Graphiti 是 Zep 团队开源的 **temporal knowledge graph 框架**,定位是"为 AI
agent 构建可增量更新、可时间旅行的事实图谱",作为 Zep 托管产品的 OSS 内核
独立可用。

## 2. 是什么 / 做什么

Graphiti 的核心抽象是把 fact 看作"在某段时间内成立的陈述",而不是永久三元
组。它围绕四个一等概念:

- **Entities (nodes)**:人 / 产品 / 概念,带可演化的 summary
- **Facts/Relationships (edges)**:三元组,带 valid-time 窗口
- **Episodes**:原始摄入数据,作为 ground truth
- **Custom Types**:开发者用 Pydantic 模型自定义实体 / 边类型

每条 fact 同时保留 **valid-time**(在世界中真的成立的时间段)和
**transaction-time**(进入系统的时间),允许"现在是真的什么"与"某 X
时刻是真的什么"两种查询。

API 是 Python 库(`pip install graphiti-core`),后端可插:Neo4j 5.26+,
FalkorDB 1.1.2+、Amazon Neptune（配合 OpenSearch Serverless）等。
[0.32 系列发布说明](https://github.com/getzep/graphiti/releases/tag/v0.32.1)记录了 Kuzu 驱动的移除和嵌入式 Relate 驱动的加入。

## 3. 关键技术选择

- **存储**:图数据库后端,非 vector store-only
- **记忆 unit**:entity node + 时间窗 fact edge + 原始 episode
- **检索**:hybrid — embedding 语义 + BM25 关键词 + graph traversal,**三路
  并行**而不是 vector-first 串接
- **更新模式**:**增量**,新 episode 不重算全图;新 fact 触发旧 fact 的
  valid-time 关闭而非删除
- **provenance**:每条 derived fact 可回溯到生成它的 episode
- **LLM provider**:支持 OpenAI / Anthropic 等；v1.0.1 移除 Groq client/extra，
  发布说明建议通过 OpenAI-compatible endpoint 接入 Groq。

### 3.2 2026-09 refresh

The official `v0.30.2` release updates graphiti-core and adds FalkorDB and
Neo4j integration fixes. It honors `NEO4J_DATABASE` in MCP, adds Saga nodes when
clearing by group IDs, uses request-scoped drivers for concurrent multi-group
isolation, and avoids a full Entity scan during FalkorDB edge full-text search.
These are upstream release signals about product behavior and correctness, not
independent quality or performance evidence.

### 3.3 2026-10 v0.31.0 refresh

The official v0.31.0 release upgrades the MCP SDK to 2.x, routes MCP tool calls
to the requested `group_id` graph, introduces LLMRuntime prompt/model routing,
and brings extraction, deduplication, and temporal fixes upstream from Zep's
fork. It also makes C2 combined extraction the default and adds node/edge
dedupe clients. These are upstream release-behavior and tenant-correctness
signals only; no independent performance or reliability conclusion follows.

### 3.4 2026-10 v0.31.2 lifecycle and server boundaries

The official v0.31.2 release (2026-10-20; sources checked 2026-10-26) adds
changes beyond v0.31.0 routing. Removing an episode now retains facts supported
by surviving episodes, removes the deleted episode from their provenance, and
rebuilds surviving entity summaries. Rebuild failure retains the old summary
and is logged; entity attributes are not rebuilt. This does not establish that
all derived traces of deleted content are erased.

Neptune full-text queries now apply group filters when loading search hits.
Because filtering follows OpenSearch top-hit selection, a group-scoped query
can still return fewer than the requested limit. The upstream PR reports query
and parameter tests, not a live Neptune/OpenSearch integration run.

The reference MCP and REST servers default to localhost and explicitly provide
no caller authentication or authorization. `group_id` routing is not an access
control boundary: applications must enforce caller permissions and decide which
episodes to ingest. These are upstream product-behavior and security-boundary
statements; no local server or independent reliability evaluation was run.

Sources: [v0.31.2 release](https://github.com/getzep/graphiti/releases/tag/v0.31.2),
[episode deletion #2025](https://github.com/getzep/graphiti/pull/2025),
[Neptune filtering #2031](https://github.com/getzep/graphiti/pull/2031),
[versioned security policy](https://github.com/getzep/graphiti/blob/v0.31.2/SECURITY.md).

## 4. 决策相关性 / Decision relevance

- **对照点**:Graphiti 是目前最直接可比的"开源 memory kernel"。它和本仓
  跟踪的 memory kernel 都试图把记忆做成一个独立 library,而不是绑定到 agent runtime
- **借鉴点**:
  - **双时间轴**(valid-time / transaction-time)的 schema 设计可以直接进
    `MemoryRecord` 的讨论稿
  - **三路并行检索**(语义 + BM25 + 图遍历)的工程取舍值得抄
  - 把 **episode** 作为 ground truth 一等概念,与 `ProvenanceRef`
    思路完全对齐
- **互补点**:
  - Graphiti 没有 dream-style 离线整理产物;`MemoryDiff` 与
    consolidate 流程是补充
  - Graphiti 要求图数据库后端;memory kernel 不假设特定存储介质,host 可选
- **不重叠 / 竞争点**:在"开源 memory 内核"这条线上 Graphiti 是直接对手。
  本仓视角下的差异化必须落在 audit / diff / host-agnostic 这几个轴上

## 5. 适用 / 不适用场景

- **适用**:已经决定走 KG 路线、能运维图数据库、需要时间维度查询的团队;
  研究 temporal KG memory 的人
- **不适用**:不想引入图数据库的本地优先 / PKM 场景;只需要 vector + scope
  filter 的简单 chat agent(Mem0 更轻);需要"读取后必须能解释每条结果
  来自哪条原始日志"的极高 audit 要求(provenance 已有,但 diff 流不在内)

## 6. 注意事项 / 风险

- **运行时依赖重**:Neo4j / FalkorDB 等图数据库不是无状态组件,会增加部署
  与运维复杂度
- **LLM 抽取成本**:entity / fact 抽取走 LLM,大流量摄入有可观 token 成本
- **小心 schema 漂移**:custom entity type 用 Pydantic,迭代时易发生
  schema 不兼容
- **生态绑定**:虽然 Apache 2.0,但路线由 Zep 公司主导,长期方向取决于其
  商业化策略
- **benchmark**:作为 Zep 80.32% LoCoMo 数字的底座出现,但 Graphiti 单独的
  公开 benchmark 数据相对稀疏
- **benchmark ledger**:Graphiti 只作为 Zep LoCoMo 数字的 foundation mention
  记录在 [`../benchmarks/claims/claims.yaml`](../benchmarks/claims/claims.yaml),
  不计为 standalone Graphiti score。

## 7. 进一步阅读

- archive: [`archives/graphiti-overview.md`](archives/graphiti-overview.md)
- 配套笔记:[`zep.md`](zep.md)(hosted 产品)
- 仓库:https://github.com/getzep/graphiti
- v0.31.0 release: https://github.com/getzep/graphiti/releases/tag/v0.31.0

---

> *Ymem 项目对本笔记决策相关性的具体绑定见
> [`../docs/ymem-binding/relevance-index.md`](../docs/ymem-binding/relevance-index.md)。*

## 2026-11-24 · v0.32.1

替代 v0.32.0 的发布记录列出 UUID 操作的 group 检查、同一图的并发摄取及移除 Kuzu driver。维护方称 v0.32.1 本身没有功能代码变化。（product_behavior）[发布记录](https://github.com/getzep/graphiti/releases/tag/v0.32.1)

## 2026-12-17 · v1.0.1

The official release marks the 1.0 API as stable, requires Python 3.11+, and
introduces a breaking migration: non-empty `group_id`, dedicated node/edge
namespaces and one search API. It also documents record updates, edge operations
and MCP/REST 1.0 transports. These are maintainer-reported release behaviors,
not independent quality or performance evidence. [Release](https://github.com/getzep/graphiti/releases/tag/v1.0.1)

## 2026-12-27 · MCP Server 2.0.0

This is an MCP-server release using **Graphiti Core 1.0.1**, not Core 2.0. Data-reading and data-changing tools require explicit per-call groups; community summaries are rebuilt through a separate operation. Supported transports are HTTP and stdio. Explicit group selection does not establish caller authorization. Migration and deployed behavior were not tested locally.

Sources: [release](https://github.com/getzep/graphiti/releases/tag/mcp-v2.0.0), [pinned migration guide](https://github.com/getzep/graphiti/blob/e7f2d977168703674f27f09adf8c5a496b19148f/MIGRATION.md). Published December 27 at 23:00 UTC (December 28 in Asia/Shanghai).
