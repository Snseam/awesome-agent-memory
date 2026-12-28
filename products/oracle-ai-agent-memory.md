---
title: Oracle AI Agent Memory
type: product
source: https://docs.oracle.com/en/database/oracle/agent-memory/26.4/agmea/about.html
date_first_seen: 2026-06
domain: enterprise-db-memory
business_model: Oracle AI Database / enterprise platform
license: Proprietary database feature / SDK docs
memory_modules:
  - ingest-adapter
  - retriever-reranker
  - policy-privacy
status: seed
last_revised: 2026-12-28
archive: archives/oracle-ai-agent-memory-overview.md
---

# Oracle AI Agent Memory

## 1. 一句话定位

Oracle AI Agent Memory 是基于 Oracle AI Database 的企业 agent 持久记忆层,把
working memory 与 long-term memory 放进统一的数据库治理边界。

## 2. 是什么 / 做什么

Oracle 文档称 Agent Memory 为 enterprise AI agents 的 persistent memory layer。
它包含 short-term memory(thread context cards、conversation summaries)和 long-term
memory(`add` / `search` workflows),用于保存用户偏好、规则和跨会话 facts。

## 3. 关键技术选择

- **Converged database substrate**:把 vector、graph、JSON、transactional 等能力
  统一到 Oracle AI Database。
- **Short-term memory**:thread context cards 与 summaries 维持当前任务状态。
- **Long-term memory**:`add` 和 `search` workflow 管理偏好、规则和 facts。
- **MCP integration**:文档提到可通过 MCP Server 与 Oracle Private Agent Factory
  或外部框架集成。

## 3.1 2026-06 refresh

2026-06-29 复核时,Oracle 26.4 文档索引可访问,确认 Agent Memory 已作为 26.4
官方文档集存在。Oracle developer blog 的 Claude / Oracle / LangChain 组合文章在
本环境返回 403,因此不把该 blog 的架构定位升级为本仓强证据;后续可人工复核后再补。

## 3.2 2026-07 affiliated report signal

2026-07 radar 发现 Oracle-affiliated Agent Memory report(arXiv:2607.13157)。
它可作为 Oracle 路线的 watchlist / affiliated evidence,但 LongMemEval 或其他结果
不能写成独立复现或客观 superiority claim;后续若纳入 claims ledger,必须标记 actor
与 Oracle 关联。

## 3.3 2026-10 enterprise governance signal

Oracle 2026-10-06 developer blog describes a 26.8 Agent Memory update published
on 2026-09-22 that connects Agent Memory to Oracle Deep Data Security. The
product-behavior delta is that the database can evaluate the signed-in user's
identity token on every read and write instead of treating application-supplied
user IDs as proof of identity. The same post frames enterprise agent memory
around three audit questions: whose memory it is, who else can read or write it,
and what memory the agent saw when it acted.

Oracle's 2026-09-25 OCI Generative AI post is adjacent but useful context:
project-scoped long-term memory uses `memory_subject_id` plus per-conversation
`memory_access_policy` values such as `recall_and_store`, `recall_only`,
`store_only`, and `none`. This appears in OCI Generative AI rather than the
Oracle AI Database Agent Memory docs, so this note treats it as an Oracle
managed-memory family signal rather than a fully merged product surface.

## 3.4 2026-12 Private Agent Factory workflow memory

Oracle's December 9 post describes workflow integration in Private Agent Factory
26.10: when enabled, Agent Memory extracts durable memories in the background
after successful chats. Workflow builders can guide what is saved, and authorized
users can edit or delete memory cards through Inspect Memory. This is a
vendor-documented integration behavior, not independent validation of extraction,
deletion, access control or deployment isolation. The dated official blog was
readable through web retrieval on December 14; direct raw HTTP retrieval returned
403, so hidden raw content was not inspected. [Oracle announcement,
December 9](https://blogs.oracle.com/database/private-ai-agents-end-to-end-new-ways-to-get-deploy-and-scale-oracle-private-agent-factory)

## 4. 决策相关性 / Decision relevance

- **对照点**:Oracle 代表 "enterprise database becomes memory substrate" 路线。
- **借鉴点**:把 memory scoping、authentication、authorization 明确交给集成方和
  数据库治理层,适合企业级 memory 讨论。
- **差异点**:它是数据库/平台能力,不是独立开源 memory SDK。

## 5. 适用 / 不适用场景

- **适用**:Oracle Database 既有客户;强合规、强审计、企业数据边界内的 agent。
- **不适用**:轻量开源 agent;个人 local-first memory;需要快速跨云迁移的产品。

## 6. 注意事项 / 风险

- **实现依赖**:价值建立在 Oracle AI Database 生态之上。
- **安全责任**:官方文档强调 integrating application 负责 end-user auth、authorization
  和正确 memory scoping。
- **成熟度**:需要继续跟踪 26.x 文档与 SDK 变化。

## 7. 进一步阅读

- archive: [`archives/oracle-ai-agent-memory-overview.md`](archives/oracle-ai-agent-memory-overview.md)
- Docs:https://docs.oracle.com/en/database/oracle/agent-memory/26.4/agmea/about.html
- Docs index:https://docs.oracle.com/en/database/oracle/agent-memory/26.4/agmea/index.html
- Affiliated report:https://arxiv.org/abs/2607.13157
- Enterprise governance blog:https://blogs.oracle.com/developers/building-the-enterprise-brain-what-changes-when-agent-memory-belongs-to-a-company
- OCI Generative AI long-term memory:https://blogs.oracle.com/ai-and-datascience/oci-generative-ai-long-term-memory

---

> *Ymem 项目对本笔记决策相关性的具体绑定见
> [`../docs/ymem-binding/relevance-index.md`](../docs/ymem-binding/relevance-index.md)。*

## 2026-12-21 · Database Agent Memory 26.11

Oracle documents SODA metadata filtering, managed scope indexes, filtered deletion, FLOAT32 vectors for new stores and optional hash partitioning. SDK similarity scoring remains exact COSINE; partitioning does not itself guarantee lower latency. Metadata predicates do not replace application authorization. This concerns Database Agent Memory, separately from the Private Agent Factory workflow discussed above.

The article's billion-record performance figures remain vendor claims and are not promoted here. [Official article](https://blogs.oracle.com/developers/whats-new-in-oracle-ai-agent-memory-26-11-scaling-to-billions-of-memories) · [26.11 API docs](https://docs.oracle.com/en/database/oracle/agent-memory/26.11/guide/api/index.html). No runtime or independent benchmark verification was performed.
