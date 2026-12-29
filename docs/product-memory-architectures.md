---
title: Product memory architectures — cross-product patterns
date: 2026-12-29
status: working-note
language: zh-CN
---

# 产品整体 memory 架构

这份文档不是逐产品介绍,而是把当前 `products/` 里的 memory 产品抽象成可比较的
架构模式。详细单品图见 [`product-architecture-diagrams.md`](product-architecture-diagrams.md),
入库证据见 [`product-discovery-log.md`](product-discovery-log.md)。

## 1. 总览图

```mermaid
flowchart TB
    Products["Agent memory products"]
    OS["Memory OS / layered cognition"]
    Graph["Graph / temporal / ontology"]
    MCP["MCP / local-first / coding-agent memory"]
    Managed["Platform-managed memory"]
    Personal["Personal / portable memory"]
    Adjacent["Adjacent embedded memory"]

    Products --> OS
    Products --> Graph
    Products --> MCP
    Products --> Managed
    Products --> Personal
    Products --> Adjacent

    OS --> EverOS["EverOS"]
    OS --> MemOS["MemOS"]
    OS --> MemoryOS["MemoryOS"]
    OS --> TencentDB["TencentDB Agent Memory"]
    OS --> HyMemory["Hy-Memory"]
    Graph --> Zep["Zep"]
    Graph --> Graphiti["Graphiti"]
    Graph --> Cognee["Cognee"]
    Graph --> OpenViking["OpenViking"]
    MCP --> BasicMemory["Basic Memory"]
    MCP --> TreeRing["Tree Ring Memory"]
    MCP --> ByteRover["ByteRover"]
    MCP --> RedisAMS["Redis AMS"]
    MCP --> PowerMem["PowerMem"]
    MCP --> Honcho["Honcho"]
    Managed --> AWS["AWS AgentCore Memory"]
    Managed --> Google["Google Memory Bank"]
    Managed --> Microsoft["Microsoft Foundry Memory"]
    Managed --> Cloudflare["Cloudflare Agent Memory"]
    Managed --> Oracle["Oracle AI Agent Memory"]
    Managed --> Alibaba["Alibaba Bailian Memory"]
    Managed --> AlibabaTablestore["Alibaba Tablestore Memory Storage"]
    Managed --> Databricks["Databricks Managed Agent Memory"]
    Managed --> RedisManaged["Redis Agent Memory (Iris)"]
    Personal --> OpenAI["OpenAI Memory"]
    Personal --> Claude["Claude Dreams / memory"]
    Personal --> PersonalAI["Personal AI"]
    Personal --> Anuma["Anuma"]
    Personal --> Kinic["Kinic"]
```

## 2. Memory OS / layered cognition

| Field | Synthesis |
|---|---|
| architecture pattern | 把 memory 当作操作系统/认知层资源管理:raw trace -> atomic memories -> scenario/task summaries -> profile/skill/procedure |
| products mapped | EverOS、MemOS、MemoryOS、TencentDB Agent Memory、Hy-Memory、A-MEM、MemX |
| common data flow | host runtime 捕获消息/工具/文件 -> 抽取 facts/cases -> 分层整合 -> hybrid index -> pre-action retrieval -> context pack |
| memory types | working memory、episodic、semantic、profile、procedural/skill、task canvas |
| retrieval/consolidation strategy | 多信号召回 + 离线 consolidation;重复成功轨迹提升为 skill/procedure;低价值或过期记忆合并/降权 |
| governance/inspectability | Markdown export、Mermaid canvas、分层 artifact 是强 inspectability 信号;云端/自动蒸馏仍需要 diff/audit |
| confidence/unknowns | 高置信于模式;中置信于各家内部 schema。EverOS/PowerMem benchmark 均为 vendor-claimed。 |

```mermaid
flowchart TB
    Host["Host runtime: chat, tools, files, tasks"]
    Trace["Raw trace / episodic log"]
    Extract["Extraction: facts, preferences, cases, procedures"]
    Atom["Atomic memories"]
    Scenario["Scenario / task summaries"]
    Profile["Profile / long-term knowledge"]
    Skill["Skill / procedure memory"]
    Index["Hybrid indexes: vector + keyword + graph/wiki"]
    Retrieve["Pre-action retrieval + rerank"]
    Gate["Policy / confidence / permission gate"]
    Pack["Context packer"]
    Agent["LLM agent"]
    Async["Post-action async capture"]
    Consolidate["Consolidation: merge, link, supersede, expire"]
    Audit["Diff / audit / human or policy review"]

    Host --> Trace --> Extract --> Atom
    Agent --> Async --> Extract
    Atom --> Scenario --> Profile
    Scenario --> Skill
    Atom --> Index
    Profile --> Index
    Skill --> Index
    Agent --> Retrieve --> Index --> Gate --> Pack --> Agent
    Extract --> Consolidate --> Audit --> Index
```

## 3. Graph / temporal / ontology memory

| Field | Synthesis |
|---|---|
| architecture pattern | 把对话、事件、文档转成 entities/facts/relations,并保留时间、来源和 ontology 类型 |
| products mapped | Zep、Graphiti、Cognee、OpenViking、HippoRAG-like systems、Oracle AI Agent Memory |
| common data flow | episodes/docs -> parse/chunk -> entity/relation extraction -> temporal/ontology graph + vector/keyword index -> hybrid retrieval |
| memory types | entity facts、relationship edges、valid-time facts、source episodes、ontology nodes、summary/context cards |
| retrieval/consolidation strategy | semantic + BM25 + graph traversal + temporal filters;新事实 supersede 旧事实而非直接覆盖 |
| governance/inspectability | provenance、valid time、audit logs、graph explainability 是关键;闭源托管图需要额外审计接口 |
| confidence/unknowns | Zep/Graphiti/Cognee/OpenViking 公开材料充分;Oracle 以官方 docs 为主,底层实现细节有限。 |

```mermaid
flowchart TB
    Sources["Episodes / conversations / docs / business data"]
    Ingest["Ingest + parse + chunk"]
    Extract["Extract entities, facts, relations, ontology, timestamps"]
    Provenance["Raw episodes / source refs"]
    TemporalGraph["Temporal / ontology graph"]
    VectorKeyword["Vector + keyword indexes"]
    Consolidate["Supersede, dedup, summarize, retain/delete"]
    Retrieve["Hybrid retrieval: semantic + keyword + graph + temporal"]
    Pack["Rank, filter, compress, cite"]
    Agent["Agent / app / MCP client"]
    Governance["ACL, tenant isolation, retention, audit"]

    Sources --> Ingest --> Extract
    Sources --> Provenance
    Extract --> TemporalGraph
    Extract --> VectorKeyword
    Provenance --> TemporalGraph
    TemporalGraph --> Consolidate
    VectorKeyword --> Consolidate
    Consolidate --> Retrieve
    TemporalGraph --> Retrieve
    VectorKeyword --> Retrieve
    Retrieve --> Pack --> Agent
    Governance --- Provenance
    Governance --- TemporalGraph
```

### Dated facts and source replacement

[ValorBrain](../products/valorbrain.md) resolves a fact key by date and authority. Its [approval policy](https://github.com/ValorBrain/valorbrain-docs/blob/09a768923d6703ba19d1652f9f3a49132797d341/content/docs/en/guides/agent-governance-checklist.mdx#L55-L72) can leave a proposed value pending while readers still see the old one. [past.dev](../products/past-dev.md) derives memories from dated data points. A [same-source correction](https://past.dev/docs/memory-api/how-it-works) replaces prior evidence, and a resend without the previous [audience](https://past.dev/docs/memory-api/access-control) can expand access. A temporal query therefore needs two checks. Which version is still available, and who can read it? These API contracts leave the underlying storage model open.

## 4. MCP / local-first / coding-agent memory

| Field | Synthesis |
|---|---|
| architecture pattern | sidecar memory substrate: IDE/agent hooks capture work, MCP exposes recall/write/delete/export tools, local files or DB store state |
| products mapped | Basic Memory、Tree Ring Memory、ByteRover、Redis Agent Memory Server (OSS reference)、PowerMem、Honcho、Supermemory MCP、Pieces LTM、ClawMem、agentmemory、memsearch、memU、Memori |
| common data flow | IDE/session hooks -> extraction -> Markdown/context tree/local DB -> hybrid index -> MCP recall -> session briefing/context injection |
| memory types | project decisions、file history、debug episodes、preferences、skills、timeline、audit trail |
| retrieval/consolidation strategy | vector + BM25 + graph/timeline;session stop 或 compaction 前做总结,重复模式提升为 skills |
| governance/inspectability | 最强模式是 artifact-first:Markdown/context tree/git diff。DB-first 需要 export/audit/delete trail。 |
| confidence/unknowns | Basic Memory/Redis/PowerMem/Honcho 证据强;Tree Ring Memory 证据来自官方 repo/press kit,但仍是 protocol-preview;小型 MCP servers 需要补 license/release/source health。 |

```mermaid
flowchart LR
    IDE["IDE / coding agent"]
    Hooks["Hooks: session start/stop, tool use, prompt submit"]
    MCP["MCP tools: remember, search, get, delete, export"]
    Extract["Extraction + normalization"]
    Artifacts["Local artifacts: Markdown, context tree, vault"]
    DB["Local/server DB: SQLite, Redis, Milvus, OceanBase, Postgres"]
    Index["Hybrid indexes: vector + BM25 + graph + timeline"]
    Context["Retrieved context / session briefing"]
    Consolidate["Dedup, decay, summarize, promote skills"]
    Audit["Provenance, snapshots, diff, export"]

    IDE --> Hooks --> Extract
    IDE --> MCP --> Extract
    Extract --> Artifacts
    Extract --> DB
    Artifacts --> Index
    DB --> Index
    Index --> Context --> IDE
    Index --> Consolidate
    Consolidate --> Artifacts
    Consolidate --> DB
    Artifacts --> Audit
    DB --> Audit
```

### Procedures, preferences and code decisions

[Remembrance](../products/remembrance.md) can query a hosted skill registry at prompt time. A [preference correction](https://github.com/DreamArkInc/remembrance-skills/blob/093eaa45e92799e52e2018ed5f1323e2b83c8cef/packages/claude-code-plugin/scripts/hook-core.mjs#L14857-L14965) has its own scope. A private draft has its own submission state. A skill's published version cannot answer whether the client sent a particular draft.

[Selvedge](../products/selvedge.md) keeps an explicit decision against a code entity in local SQLite. The [write interface](https://github.com/masondelan/selvedge/blob/3005433ee033bb06206541e434c2672d62893c7f/selvedge/server.py#L339-L391) can identify the earlier decision it replaces and the condition for revisiting it. Testing reuse means checking both the history a client read and the code change it made afterward.

### Native DeepSeek Harness memory

SoloPup Memory uses DSH's native write and recall path. Markdown holds the topic text, ledgers tie revisions to owner messages, and a SQLite coordinator tracks withdrawal across managed stores. A reviewer can trace the prior record a correction supersedes and the owner message that supports it. Restoring those controls requires more than a copy of the Markdown. [Product note](../products/solopup-memory.md) · [Tagged storage design](https://github.com/OakcoderX/solopup-memory/blob/6664b3a37c33ea7272dd550592538f5c11c43c38/README.en.md#L129-L137)

### Service-backed memory spaces

GoodMem puts the write decision in the host application. It persists selected content in a space and makes it available to authorized readers in later sessions. The early-access HTTP MCP exposes retrieval and diagnostics. Applications can ingest through a write-capable API. Retrieval can create query logs when an administrator enables logging. This is the architecture mapping proposed by the affiliated contributor in #26. Runtime permission enforcement and retrieval quality have yet to be measured here. [Product note](../products/goodmem.md) · [MCP reference](https://docs.goodmem.ai/docs/reference/mcp/)

## 5. Platform-managed memory

| Field | Synthesis |
|---|---|
| architecture pattern | 云平台提供 managed memory store + identity scope + retrieval tools;开发者配置 scope、TTL、strategy、权限 |
| products mapped | AWS AgentCore Memory、Google Memory Bank、Microsoft Foundry Memory、Cloudflare Agent Memory、Oracle AI Agent Memory、Alibaba Bailian Memory、Alibaba Tablestore Memory Storage、Databricks Managed Agent Memory、Redis Agent Memory (Iris) |
| common data flow | app/agent events -> managed extraction -> scoped store -> semantic/search retrieval -> prompt/tool injection -> cloud governance |
| memory types | session events、user profile、facts、chat summaries、procedural memory、thread context cards |
| retrieval/consolidation strategy | 平台内置抽取/合并/过期;部分平台暴露 strategy、TTL、CRUD 或 provider abstraction |
| governance/inspectability | IAM/RBAC、tenant isolation、TTL、CRUD、export、audit 是核心;内部提取/排序通常黑箱 |
| confidence/unknowns | 官方 docs 证据强;Cloudflare private beta、Google Preview/Pre-GA、Microsoft preview、Databricks beta 需要时间标签。 |

```mermaid
flowchart TB
    App["Agent app / cloud runtime"]
    Events["Chat turns, tool results, files, business events"]
    Strategy["Extraction strategy / provider / topic config"]
    Scope["Identity scope: user, agent, tenant, session, memoryId"]
    Store["Managed memory store"]
    Retrieve["Scoped semantic/search retrieval"]
    Inject["Prompt or tool context injection"]
    Govern["IAM/RBAC, TTL, CRUD, audit, poisoning defense"]
    Response["Agent response/action"]

    App --> Events --> Strategy --> Scope --> Store
    Store --> Retrieve --> Inject --> Response --> Events
    Govern --- Scope
    Govern --- Store
    Govern --- Retrieve
```

## 6. Personal / portable memory

| Field | Synthesis |
|---|---|
| architecture pattern | 账号级或用户拥有的 memory vault,从日常聊天/文件/浏览器/应用数据抽取可跨模型使用的个人上下文 |
| products mapped | OpenAI Memory、Claude memory/Dreams、Gemini personal context、Personal AI、Anuma、Kinic、Screenpipe、Alter Ego |
| common data flow | personal interactions -> extraction -> account/vault store -> scoped recall -> personalized response |
| memory types | saved facts、chat-history memory、preferences、persona、private entries、portable vault memories |
| retrieval/consolidation strategy | consumer assistants 多为黑箱排序;portable memory 产品强调 edit/delete/export/private flags |
| governance/inspectability | 消费者需要 memory on/off、per-memory delete、temporary/incognito chat、export/wipe;企业需要 admin disable |
| confidence/unknowns | 用户控制面证据较强;内部 schema、冲突解决、保留策略通常不公开。 |

[Screenpipe](../products/screenpipe.md) adds an inspectable variant: captured
screen/audio history and a separate editable-memory API. Capture, curated-memory
CRUD and downstream model use have different data/retention boundaries; the
shared pattern diagram below does not establish automatic extraction or scoped
authorization for every product.

Alter Ego stores its rules, contexts and journals in the user's selected cloud folder or Git repository. Its MCP tools append or open files when the client calls them. The publisher separates file storage, in-transit tool content, retained provider tokens and copies in the AI conversation. [Product note](../products/alter-ego.md) · [Privacy policy](https://cloudalterego.cafeboon.com/privacy.html)

```mermaid
flowchart TB
    Raw["Raw inputs: chats, files, browser/app data"]
    Extract["Extraction: facts, summaries, profiles"]
    Scope["Account / vault / app / project scope"]
    Store["Managed memory store or user vault"]
    Retrieve["Scoped recall / RAG / memory tool"]
    Inject["Context injection into assistant"]
    Response["Personalized response"]
    Controls["Edit, delete, export, temporary chat, private flags"]

    Raw --> Extract --> Scope --> Store
    Store --> Retrieve --> Inject --> Response --> Raw
    Controls --- Scope
    Controls --- Store
    Controls --- Retrieve
```

### Shared quotations and selective forgetting

[QuoteMem](../products/quotemem.md) links personal memories to message spans. Its [history reader](https://github.com/QuoteMem/QuoteMem/blob/32ac2d8c44694619792badbc325e277f3f600e90/src/quotemem/publication/history.py#L1-L24) follows revisions and replacements within the reader's scope. If two facts share one sentence, removing a fact from recall can leave the [quotation supporting the other fact](https://github.com/QuoteMem/QuoteMem/blob/32ac2d8c44694619792badbc325e277f3f600e90/docs/forgetting.md#L72-L83) intact. A deletion check needs to inspect both records, their source text and any separate host copies.

## 7. 对比表

| Pattern | Best signal | Weakness | Best Ymem design pressure |
|---|---|---|---|
| Memory OS / layered cognition | 明确处理 episodic/semantic/profile/skill lifecycle | 自动抽取和 skill distillation 容易黑箱 | `dream-consolidator` + diff review |
| Graph / temporal / ontology | provenance、valid time、关系可解释 | graph schema 和 ontology 成本高 | `ProvenanceRef` + temporal conflict policy |
| MCP / local-first / coding-agent | host integration 强,人类可审计 artifact 可行 | 小项目证据噪声大,协议安全边界复杂 | host-agnostic tools + audit/export/delete |
| Platform-managed memory | IAM/ops/scale 强,企业可直接采购 | 云黑箱、preview 状态、lock-in | scope/TTL/policy 最低治理基线 |
| Personal / portable memory | 贴近真实用户长期使用 | safety/consent/ownership 风险高 | mnemonic sovereignty + user controls |

## 8. 总结

当前产品集合说明一个明显趋势:agent memory 正从 "SDK + vector store" 扩展成五类
基础设施路线。最重要的分水岭不是用不用向量库,而是产品是否公开处理**写入、整合、
召回、遗忘、治理、审计**这六个生命周期问题。只有把这些问题作为一等能力的产品,
才进入核心产品层;其他 memory-adjacent 产品保持轻量索引。
