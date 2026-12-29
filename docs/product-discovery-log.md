---
date: 2026-12-29
title: Product discovery log — agent memory products
status: working-log
language: zh-CN
---

# Product discovery log

本日志记录 2026-06-11 与 2026-06-24 的多子 agent 产品搜索、证据审查和最终入库决定。它不是
产品介绍页,而是解释**为什么某个候选被深度入库、只进入轻量索引、或被拒绝**。

## 1. 执行模型

| Wave | 角色 | 并发 | 产出 |
|---|---:|---:|---|
| Wave 0 | Coordinator | 1 | 候选池、去重、Tier 判定、最终写入 |
| Wave 1 | Discovery researchers | 6 | vendor / OSS / MCP / academic / domestic / adjacent lanes |
| Wave 2 | Evidence reviewers | 3 | Tier A、source quality、inclusion boundary review |
| Wave 3 | Architecture writers | 4 | 架构模式草稿,不直接改共享文件 |
| Wave 4 | Integration writer | 1 | 本次仓库写入与验证 |

并发上限控制在 6 个 native subagents。子 agent 只负责搜索、评审和草稿;最终文件写入
由主 agent 单点完成,避免多个 agent 修改同一文件。

## 2. 搜索范围与查询主题

| Lane | 子 agent 范围 | 查询主题 |
|---|---|---|
| Official/vendor | EverMind/EverOS、Mem0、Zep、Supermemory、Hindsight、LangMem、Letta、Cognee、hyperscaler memory docs | 官方站、docs、release、GitHub README、pricing/status |
| GitHub/OSS | MemOS、agentmemory、SimpleMem、PowerMem、OpenViking、Redis AMS、Dakera、SuperLocalMemory 等 | GitHub topics/trending、stars、license、release、README |
| MCP/catalog | Glama、MCP Market、LobeHub、mcpservers、Claude/Cursor/Codex memory server lists | MCP server catalog、canonical repo/docs、tool surface |
| Academic-to-product | `papers/index.md` 中已有论文和 arXiv/OpenReview 新线索 | EverMemOS、MemOS、MemoryOS、HiMeS、HippoRAG、Memory-T1 |
| China/domestic | 腾讯云、混元、OceanBase、火山、阿里百炼、百度千帆、智谱/Kimi/豆包 | 官方云文档、国内产品页、GitHub、中文报道 |
| Adjacent products | PKM、企业知识库、数字伴侣、客服/销售、coding agents | 是否显式暴露 durable/editable memory |

## 3. 最终 Tier 规则

| Tier | 标准 | 写入动作 |
|---|---|---|
| Tier A core | memory 是一等产品能力;有官方/源码证据;能映射到 memory 架构;不是纯 RAG/vector DB | 产品笔记 + archive snapshot + landscape 行 + 架构归类 |
| Tier B adjacent | 暴露 memory 能力但不是独立 memory 产品,或证据/成熟度不足 | 轻量索引 + discovery log;后续跟踪 |
| Reject | 只是普通知识库、纯向量库、普通 chat history、二手无证据营销项 | 记录拒绝原因,不入产品笔记 |

## 4. 本次新增 Tier A core

| name | canonical_url | repo/docs | category | evidence | suggested_tier | why_include | why_not_core | sources_checked |
|---|---|---|---|---|---|---|---|---|
| ValorBrain | https://valorbrain.com.br/ | [Service and CLI](../products/archives/valorbrain-overview.md) | A1 team memory | publisher docs and pinned client | Tier A / seed | dated facts, corrections and recall | approval settings and hosted enforcement | [December decision](#valorbrain) |
| past.dev | https://past.dev/ | [API and results](../products/archives/past-dev-overview.md) | A1 temporal memory | API contract and evaluation summaries | Tier A / seed | source replacement and scoped temporal recall | audience reset and asynchronous deletion | [December decision](#pastdev) |
| Remembrance | https://remembrance.dev/docs/remembrancer | [Client and service](../products/archives/remembrance-overview.md) | A4 coding agent | pinned hooks and service docs | Tier A / seed | scoped preferences and reusable procedures | private draft consent and hosted review | [December decision](#remembrance) |
| Selvedge | https://github.com/masondelan/selvedge | [Release check](../products/archives/selvedge-overview.md) | A4 decision memory | tag and PyPI distributions | Tier A / seed | entity history, revisions and revisit conditions | explicit recording and limited import scope | [December decision](#selvedge) |
| QuoteMem | https://github.com/QuoteMem/QuoteMem | [Release sources](../products/archives/quotemem-overview.md) | A5 personal memory | tagged source and docs | Tier A / seed | cited records, correction history and selective forgetting | shared quotes and retained copies | [December decision](#quotemem) |
| Alter Ego | https://cloudalterego.cafeboon.com | [Hosted source record](../products/archives/alter-ego-overview.md) | portable file-based memory | dated publisher tool and storage docs | Tier A / seed | explicit save, reload and user edits across clients | hosted implementation and effective permissions unverified | [November decision](#alter-ego) |
| SoloPup Memory | https://github.com/OakcoderX/solopup-memory | [Beta source record](../products/archives/solopup-memory-overview.md) | native DSH memory plugin | tagged code and published artifacts | Tier A / seed | source-linked writes, revisions, scoped recall and withdrawal | public beta, lexical search, affiliated host checks | [November decision](#solopup-memory) |
| Screenpipe | https://screenpipe.com/ | https://github.com/screenpipe/screenpipe | personal/workflow memory with captured-history ingest | affiliated primary docs + pinned source | Tier A / seed | persistent capture, editable memory CRUD and cross-session retrieval | commercial source-available terms; transport, retention and cloud-data boundaries; no independent validation | Public source and official docs |
| EverOS (EverMind / EverMemOS) | https://evermind.ai/everos | https://github.com/EverMind-AI/EverOS | memory OS / skill memory | official product page + repo | Tier A | Profile/Episodic/Skill、self-evolving skills、Markdown export、MCP/agent integrations | benchmark/latency 是 vendor-claimed | Official/vendor, academic |
| MemOS (MemTensor) | https://github.com/MemTensor/MemOS | https://memos.openmem.net/ | memory OS | GitHub repo + docs | Tier A | self-evolving memory OS、hybrid retrieval、cross-task skill reuse | 与 MemoryOS/EverMemOS 易混淆;需后续读代码 | OSS, academic |
| Cloudflare Agent Memory | https://blog.cloudflare.com/introducing-agent-memory/ | https://developers.cloudflare.com/agents/concepts/conversation-state-and-memory/ | platform-managed memory | official blog + docs | Tier A | platform memory primitive、Session/context memory、SQLite/provider model | private beta / experimental | Official/vendor, adjacent |
| AWS Bedrock AgentCore Memory | https://docs.aws.amazon.com/bedrock-agentcore/latest/devguide/memory.html | https://docs.aws.amazon.com/bedrock-agentcore/latest/devguide/memory-strategies.html | platform-managed memory | official docs | Tier A | short-term + long-term managed memory, extraction strategies | AWS-only managed service | Official/vendor, adjacent |
| Google Agent Platform Memory Bank | https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/memory-bank | https://docs.cloud.google.com/gemini-enterprise-agent-platform/release-notes | platform-managed memory | official docs + release notes | Tier A | scoped long-term memories, TTL, revisions, poisoning guidance;multi-regional/global endpoints GA | docs still carry Preview/Pre-GA caveats; global endpoint has CMEK caveat | Official/vendor, adjacent |
| Microsoft Foundry Agent Service Memory | https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/what-is-memory | https://devblogs.microsoft.com/foundry/whats-new-in-microsoft-foundry-build-2026/ | platform-managed memory | official docs + Build recap | Tier A | scoped store, CRUD/TTL, profile/session/procedural memory | public preview;Tau-bench gains are vendor claims | Official/vendor, adjacent |
| Oracle AI Agent Memory | https://docs.oracle.com/en/database/oracle/agent-memory/26.4/agmea/about.html | same | enterprise DB memory | official docs | Tier A | Oracle AI Database as governed memory substrate | Oracle platform-bound | Adjacent, reviewer |
| Redis Agent Memory Server | https://redis.github.io/agent-memory-server/ | https://github.com/redis/agent-memory-server | memory API server | official docs + repo | Tier A | two-tier memory, REST+MCP, hybrid search, extraction/dedup/edit | human-readable artifact not primary path | OSS, MCP |
| OpenViking | https://volcengine-openviking.mintlify.app/ | https://github.com/volcengine/OpenViking | context DB with memory | docs + repo | Tier A | memory/resources/skills filesystem, L0/L1/L2, session memory extraction | not pure memory layer; benchmark self-reported | OSS, domestic |
| PowerMem | https://github.com/oceanbase/powermem | https://www.powermem.ai/ | memory API/plugin | repo + site | Tier A | Experience + Skill distillation, hybrid retrieval, MCP/HTTP/CLI/plugins | benchmark self-reported | OSS, domestic |
| Alibaba Bailian Memory Library | https://help.aliyun.com/zh/model-studio/memory-library | https://help.aliyun.com/en/document_detail/3033860.html | platform-managed memory | official docs | Tier A | automatic extraction, memory fragments, user profile, Add/Search APIs;AgentLoop memory policies(Facts/Episodic/Summary/Custom) | cloud black box;AgentLoop split/merge needs later review | Domestic, personal/platform |
| Basic Memory | https://docs.basicmemory.com/ | https://github.com/basicmachines-co/basic-memory | local-first memory | docs + repo | Tier A | Markdown source of truth, knowledge graph, MCP-native, cloud/local | PKM crossover and AGPL | MCP, OSS |
| ByteRover (Cipher) | https://www.byterover.dev/ | https://github.com/campfirein/byterover-cli | coding-agent memory | site + repo + docs | Tier A | portable memory layer for autonomous coding agents, CLI/MCP/context tree | ELv2/source-available; maturity needs follow-up | MCP, OSS |
| Honcho | https://github.com/plastic-labs/honcho | https://docs.honcho.dev/ | memory infrastructure | repo + docs | Tier A | peer-centric memory, async reasoning, representations, MCP/SDK/self-host | eval claims vendor-side, AGPL | OSS, MCP |
| agentmemory | https://github.com/rohitg00/agentmemory | https://agent-memory.dev | coding-agent memory | repo + GitHub API spot-check | Tier A | persistent memory for Claude Code/Codex/Cursor/OpenClaw/MCP; Apache-2.0; active 2026-06 | benchmark claims need independent review | OSS, GitHub |
| Memori | https://github.com/MemoriLabs/Memori | https://memorilabs.ai | agent-native memory infrastructure | repo + product site | Tier A | LLM-agnostic layer for agent execution/conversation -> structured persistent state | license API returned NOASSERTION | OSS, GitHub |
| memU | https://github.com/NevaMind-AI/memU | https://memu.pro | workspace-to-agent memory | repo + product site | Tier A | workspace runtime compiles conversations/docs/code/media/tool traces into memory | license API returned NOASSERTION; fast-changing | OSS, GitHub |
| memsearch | https://github.com/zilliztech/memsearch | https://zilliztech.github.io/memsearch/ | coding-agent memory | repo + docs | Tier A | Markdown + Milvus memory layer for Claude Code/Codex/OpenClaw; MIT; vendor-backed | coding-agent/project memory, not generic governance layer | OSS, GitHub |

## 5. Tier B / lightweight index

| name | canonical_url | category | evidence | suggested_tier | why_include | why_not_core | sources_checked |
|---|---|---|---|---|---|---|---|
| agent-qa memidex | https://vostride.com | embedded QA memory | publisher guide and pinned gate implementation | Tier B | facts and cautions can retain run and step evidence | lifecycle belongs to the QA runner | [November decision](#agent-qa-memidex) |
| MoobFS | https://github.com/studiomoob/llmoobfs | filesystem storage for agent memory | pinned project documentation | Tier B | ordinary files, typed metadata and permission-scoped attribute queries | application owns relevance, consolidation and memory use | [November assessment](#2026-11-18-community-submissions) |
| TANCO Chuandeng / Lianzhu | https://skillhub.cn/skills/tanco/tanco-chuandeng-handoff-payskill / https://skillhub.cn/skills/tanco/tanco-lianzhu-devchain-payskill | handoff / execution-checkpoint workflows | publisher docs and readable source previews, accessed 2026-10-26 | adjacent workflow discovery | structured handoff, agent-maintained state, artifact hashes and resumable checkpoints | not a core memory product; implementation previews are not independent runtime or quality validation | pinned publisher index and versioned platform file previews |
| Hyperconsciousness (HC) | https://github.com/louis030195/hyperconsciousness | scoped agent knowledge store | affiliated primary docs + static interface inspection at 5748f891 | Tier B | encrypted append-only records and grant-scoped MCP/HTTP capture/recall on one trusted node | developer alpha; central-only contract replaces proposal peer sync; runtime/security/recall not independently validated | README, MISSION, CONSTRAINTS, migration guide, MIT license |
| Volcengine AgentKit Memory | https://www.volcengine.com/ | platform memory | domestic lane official/product signals | Tier B | platform memory capability signal | evidence less direct than OpenViking | Domestic |
| Alibaba PolarSearch Memory Container | https://www.aliyun.com/ | database memory | domestic lane official/product signals | Tier B | memory container signal | canary / product boundary distinct from Bailian | Domestic |
| Baidu Qianfan AppBuilder memory | https://cloud.baidu.com/product/AppBuilder | platform memory | domestic lane | Tier B | AppBuilder memory capability | not standalone memory infra | Domestic |
| MIRIX | https://github.com/Mirix-AI/MIRIX | personal assistant memory | repo + paper/product signal | Tier B | screen/activity memory assistant is relevant | app/product scope broader than memory infra | Academic, adjacent |
| Pieces LTM MCP | https://docs.pieces.app/products/mcp | local workflow memory | official docs | Tier B | coding workflow LTM surfaced through MCP | product is broader PiecesOS stack | MCP |
| MemMachine | n/a | coding-agent memory | OSS lane signal | Tier B | memory-focused OSS candidate | source/license/release not verified enough | OSS |
| mem9 | n/a | memory SDK | OSS lane signal | Tier B | memory-focused candidate | source quality incomplete | OSS |
| Memstate AI | n/a | memory server | MCP lane signal | Tier B | memory-focused candidate | canonical evidence incomplete | MCP |
| ClawMem | https://github.com/yoloshii/ClawMem | local memory vault | repo | Tier B | on-device coding-agent memory | release/license maturity not reviewed | MCP |
| memforks | https://github.com/memforks-dev/memforks | versioned memory | repo | Tier B | "Git for AI agent memory" concept | early project, custom/unclear license | OSS |
| remnic | https://github.com/joshuaswarren/remnic | scoped memory/context | repo | Tier B | provenance, correction, evals, MCP/HTTP surface | small ecosystem signal; implementation depth not reviewed | OSS |
| nram | https://github.com/nram-ai/nram | self-hosted memory | repo | Tier B | MCP/REST continuity, graph, consolidation signal | extremely new/low activity signal | OSS |
| Universal Memory Protocol | https://github.com/edihasaj/universal-memory-protocol | protocol proposal | repo | Tier B | interop idea adjacent to MCP/A2A | not established as standard | OSS |
| memanto | https://github.com/moorcheh-ai/memanto | coding-agent memory | repo | Tier B | local memory agent for Claude Code/Cursor/Codex | needs source/eval review before core note | OSS |
| LycheeMem | https://github.com/LycheeMem/LycheeMem | long-term memory framework | repo | Tier B | MCP/plugin/Python integration signal | release/activity maturity unclear | OSS |
| Parcle Memory | https://github.com/Parcle-AI/parcle-memory | per-user agent memory | repo | Tier B | conversations/files with cited answers | product/API boundary and self-host story need review | OSS |
| Neo4j Agent Memory | https://github.com/neo4j-labs/agent-memory | graph-native agent memory | repo | Tier B | graph-backed memory/context graph | labs project; API stability unclear | OSS |
| SimpleMem | n/a | coding-agent memory | OSS lane signal | Tier B | memory candidate | evidence/maturity weaker than Tier A set | OSS |
| SuperLocalMemory | arXiv | research architecture | paper | Tier B | local-first architecture pressure | not productized enough | Academic |
| Decagon / Sierra | vendor sites | customer-service memory | product signals | Tier B | embedded user/customer memory in vertical agents | not standalone memory infrastructure | Adjacent |
| Cursor / Windsurf / Devin | vendor sites | coding-agent embedded memory | product signals | Tier B | visible durable context/memory UX | implementation and memory API not public | Adjacent |
| Mem.ai / Reflect / mymind / Notion AI | vendor sites | PKM / workspace AI | product signals | Tier B | adjacent personal/workspace memory | memory not first-class agent infra | Adjacent |
| Character.AI / Replika / Nomi | vendor sites | companion memory | product signals | Tier B | long-term persona consistency pressure | ethical/safety scope differs; infra not exposed | Adjacent |

`n/a` 表示本轮子 agent 找到候选名,但主 agent 没有足够官方/源码证据支持深度入库。

### 2026-09-28 verified product addition

| name | canonical_url | category | evidence | decision | why_include | boundary |
|---|---|---|---|---|---|---|
| Alibaba Cloud Tablestore Memory Storage Service | https://www.alibabacloud.com/help/en/tablestore/memory-storage-service-sub-product-test/memory-storage-overview | Tablestore / AgentStorage managed memory | official overview, store/API, file, Dream docs dated 2026-09-24 | Tier A core | message extraction, structured/file memory, scoped retrieval, versioned files, consolidation | distinct from Bailian `memoryId` API, AgentLoop agent-space store, and Agent Run runtime binding; vendor performance claims not independent |

The official pages disagree on whether `tenantId` is required for
`SearchMemories`; this is an API verification gap, not evidence that omitting a
tenant is safe. See [`../products/alibaba-tablestore-memory-storage.md`](../products/alibaba-tablestore-memory-storage.md).

### 2026-09-28 verified existing-entry updates

| entry | primary source | decision | bounded change |
|---|---|---|---|
| Redis Agent Memory | https://redis.github.io/agent-memory-server/ and https://redis.io/docs/latest/develop/ai/context-engine/agent-memory/ | update-existing | Redis Iris/Cloud is now the supported service; original OSS server is an unsupported research reference, not the production product |
| Letta / Letta Code | https://github.com/letta-ai/letta-code/releases/tag/v0.33.0 and https://github.com/letta-ai/letta-code/releases/tag/v0.33.3 | update-existing | background memory upkeep/conflict repair and fresh-agent MemFS, limited to coding-agent release behavior |
| Hindsight | https://github.com/vectorize-io/hindsight/releases/tag/v0.10.1 | update-existing | bank transfer, recall-budget enforcement, tenant file scoping, and coding-agent injection option; release claims only |
| Alibaba Bailian Memory Library | https://help.aliyun.com/zh/model-studio/memory-library and https://help.aliyun.com/zh/model-studio/managed-agents-memory-store | update-existing / watchlist boundary | related Model Studio Managed Agents file-store API recorded separately from Bailian extraction/search; no extra product count pending family review |

### 2026-09-28 discovery-only follow-up

This weekly run did not promote new OSS/MCP memory products into the core
product count. The following sources are recorded as follow-up candidates only;
GitHub activity, MCP catalog placement, and self-reported benchmark tables are
not product-quality or performance evidence.

| name | canonical_url | category | evidence | suggested_tier | why_include | why_not_core | sources_checked |
|---|---|---|---|---|---|---|---|
| xChuCx agent-memory | https://github.com/xChuCx/agent-memory | local/git-native MCP memory | repo + Glama schema signal | Tier B watchlist | MCP read/write/status tools for project memory | early OSS project; no independent quality evidence | GitHub, Glama |
| mcp-memory-service | https://github.com/doobidoo/mcp-memory-service | shared memory backend | repo README | Tier B watchlist | REST + MCP + graph/consolidation surface | README claims are self-reported | GitHub |
| Palinode | https://github.com/phasespace-labs/palinode | git-versioned Markdown memory | repo + MCP registry signal | Tier B watchlist | correction, rollback, and audit-friendly memory surface | release state and maturity need verification | GitHub, MCP registry |
| m3-memory | https://github.com/skynetcmd/m3-memory | local-first multi-agent memory | repo + MCP registry signal | Tier B watchlist | local CLI core with optional MCP; multi-agent memory backend | LongMemEval-style numbers are self-reported | GitHub, MCP registry |
| agent-memory leaderboard Cycle 2 | https://github.com/AML-memory/agent-memory-leaderboard | benchmark program | repo + official docs | benchmark watchlist | Cycle 2 opened 2026-09-20; useful evaluation-contract signal | private data/corpora and leaderboard claims need versioned protocol review | GitHub, official docs |
| bradAGI awesome CLI coding agents | https://github.com/bradAGI/awesome-cli-coding-agents | discovery list | curated list | discovery only | surfaces Mnemoverse / pi-mem / pond / Nex style memory tools | list placement is not evidence | GitHub |

## 6. Reject / boundary decisions

| pattern | decision | reason |
|---|---|---|
| Pure vector DB / pure RAG | reject as core product | 提供存储/检索但不处理记忆生命周期、更新、遗忘、冲突 |
| MCP reference memory server | reject as product | 是协议示例/参考实现,不是面向市场的一等产品 |
| Generic agent frameworks | reject unless memory is first-class | AutoGen/CrewAI/LlamaIndex 等不能因为有 memory feature 就计入核心产品 |
| Ordinary chat history | reject | 缺少 extraction/consolidation/retrieval/governance lifecycle |
| Catalog-only MCP servers | reject or Tier B | 没有 canonical repo/docs 时不写产品笔记 |
| Inaccessible benchmark repos | reject | Search snippets without reachable canonical repository or source page are not enough for catalog rows |

## 7. Reviewer synthesis

| Reviewer focus | Key output | Coordinator decision |
|---|---|---|
| Tier A reviewer | 批准 hyperscaler/platform memory、EverOS、MemOS、Redis AMS、OpenViking、PowerMem、Basic Memory、ByteRover、Honcho 等 | 采纳,但把证据弱的小型 OSS/MCP 候选降到 Tier B |
| Source-quality reviewer | 标记 Cloudflare private beta、Microsoft preview、OpenViking context DB 边界、vendor benchmark 风险 | 采纳并写入产品笔记风险段 |
| Inclusion-boundary reviewer | 防止纯 RAG、纯 vector DB、普通框架误入核心 | 采纳;保留二层结构 |

## 8. Evidence index for Tier A products

| Product | Product note | Archive | Source attributes |
|---|---|---|---|
| EverOS | [`../products/everos.md`](../products/everos.md) | [`../products/archives/everos-overview.md`](../products/archives/everos-overview.md) | official page + GitHub; vendor benchmark claims labeled |
| MemOS | [`../products/memos.md`](../products/memos.md) | [`../products/archives/memos-overview.md`](../products/archives/memos-overview.md) | GitHub/docs; token-saving claims labeled |
| Screenpipe | [`../products/screenpipe.md`](../products/screenpipe.md) | [`../products/archives/screenpipe-overview.md`](../products/archives/screenpipe-overview.md) | pinned source + official data-flow docs; affiliated submission, static review only |
| Cloudflare Agent Memory | [`../products/cloudflare-agent-memory.md`](../products/cloudflare-agent-memory.md) | [`../products/archives/cloudflare-agent-memory-overview.md`](../products/archives/cloudflare-agent-memory-overview.md) | official blog/docs; private beta / experimental label |
| AWS AgentCore Memory | [`../products/aws-agentcore-memory.md`](../products/aws-agentcore-memory.md) | [`../products/archives/aws-agentcore-memory-overview.md`](../products/archives/aws-agentcore-memory-overview.md) | official docs; cloud managed service |
| Google Memory Bank | [`../products/google-memory-bank.md`](../products/google-memory-bank.md) | [`../products/archives/google-memory-bank-overview.md`](../products/archives/google-memory-bank-overview.md) | official docs; endpoint GA update plus Preview / Pre-GA caveat |
| Microsoft Foundry Memory | [`../products/microsoft-foundry-memory.md`](../products/microsoft-foundry-memory.md) | [`../products/archives/microsoft-foundry-memory-overview.md`](../products/archives/microsoft-foundry-memory-overview.md) | official docs; preview label |
| Oracle AI Agent Memory | [`../products/oracle-ai-agent-memory.md`](../products/oracle-ai-agent-memory.md) | [`../products/archives/oracle-ai-agent-memory-overview.md`](../products/archives/oracle-ai-agent-memory-overview.md) | official docs; database substrate |
| Redis Agent Memory | [`../products/redis-agent-memory-server.md`](../products/redis-agent-memory-server.md) | [`../products/archives/redis-agent-memory-server-overview.md`](../products/archives/redis-agent-memory-server-overview.md) | current Redis Iris docs + historical OSS snapshot |
| OpenViking | [`../products/openviking.md`](../products/openviking.md) | [`../products/archives/openviking-overview.md`](../products/archives/openviking-overview.md) | docs + repo; benchmark claims labeled |
| PowerMem | [`../products/powermem.md`](../products/powermem.md) | [`../products/archives/powermem-overview.md`](../products/archives/powermem-overview.md) | repo + site; benchmark claims labeled |
| Alibaba Bailian Memory | [`../products/alibaba-bailian-memory.md`](../products/alibaba-bailian-memory.md) | [`../products/archives/alibaba-bailian-memory-overview.md`](../products/archives/alibaba-bailian-memory-overview.md) | official Aliyun docs |
| Alibaba Tablestore Memory Storage | [`../products/alibaba-tablestore-memory-storage.md`](../products/alibaba-tablestore-memory-storage.md) | [`../products/archives/alibaba-tablestore-memory-storage-overview.md`](../products/archives/alibaba-tablestore-memory-storage-overview.md) | official Tablestore docs; 2026-09-24 update |
| Basic Memory | [`../products/basic-memory.md`](../products/basic-memory.md) | [`../products/archives/basic-memory-overview.md`](../products/archives/basic-memory-overview.md) | docs + repo; AGPL/local-first |
| ByteRover | [`../products/byterover.md`](../products/byterover.md) | [`../products/archives/byterover-overview.md`](../products/archives/byterover-overview.md) | site + repo/docs; alias Cipher |
| Honcho | [`../products/honcho.md`](../products/honcho.md) | [`../products/archives/honcho-overview.md`](../products/archives/honcho-overview.md) | repo + docs; vendor eval claims labeled |
| agentmemory | [`../products/agentmemory.md`](../products/agentmemory.md) | [`../products/archives/agentmemory-overview.md`](../products/archives/agentmemory-overview.md) | GitHub repo/API; benchmark claims not independently verified |
| Memori | [`../products/memori.md`](../products/memori.md) | [`../products/archives/memori-overview.md`](../products/archives/memori-overview.md) | GitHub repo + homepage; license unresolved |
| memU | [`../products/memu.md`](../products/memu.md) | [`../products/archives/memu-overview.md`](../products/archives/memu-overview.md) | GitHub repo + homepage; license unresolved |
| memsearch | [`../products/memsearch.md`](../products/memsearch.md) | [`../products/archives/memsearch-overview.md`](../products/archives/memsearch-overview.md) | GitHub repo + docs; MIT; Zilliz/Milvus substrate |

## 9. Coordinator notes

- EverMind/EverOS/EverMemOS 已深度入库为 Tier A,满足本轮 spot-check 要求。
- Google/Microsoft/Alibaba 在 reviewer 间有分歧,最终以官方 developer docs 为准纳入
  Tier A,但保留 preview/cloud black-box 风险。
- MIRIX、Pieces LTM、MemMachine、mem9、Memstate、ClawMem、SimpleMem、memforks、
  remnic、nram、memanto、LycheeMem、Parcle Memory、Neo4j Agent Memory 等不删除,
  但先作为 Tier B 轻量索引,等待源码/许可/release health 补证。
- 所有 vendor benchmark 或性能 claim 都按 vendor-claimed / 自报处理,不写成独立实证。

## 2026-07-06 weekly refresh delta

| Decision | Item | Source | Action |
|---|---|---|---|
| update-existing | AWS AgentCore Memory | release notes / memory record streaming docs | 更新 `products/aws-agentcore-memory.md`;evented lifecycle 是产品行为证据 |
| update-existing | Google Agent Platform Memory Bank | Gemini Enterprise Agent Platform release notes 2026-06-29 | 更新 `products/google-memory-bank.md`;默认 generation model 变化不等于独立质量证据 |
| update-existing | OpenAI ChatGPT Memory | Business / Enterprise / Edu release notes 2026-06-25 | 更新 `products/openai-memory.md`;组织计划 memory controls 仍为 vendor-managed memory |
| update-existing | Mem0 | changelog highlights 2026-06-27 | 更新 `products/mem0.md`;expiration controls 作为 lifecycle signal |
| update-existing | Redis Agent Memory Server | Redis blog 2026-07-01 | 更新 `products/redis-agent-memory-server.md`;作为产品定位/实现建议,非 benchmark |
| watchlist | Cloudflare Think harness | Cloudflare docs | 暂不拆产品;与 Cloudflare Agent Memory 有重叠,先观察是否形成独立 memory product |

## 2026-09-14 weekly refresh delta

| Decision | Item | Source | Action |
|---|---|---|---|
| update-existing | Graphiti | official GitHub release `v0.30.2` | 更新 `products/graphiti.md` 与 archive;记录 Neo4j database routing、group-ID clear、并发隔离和 FalkorDB full-text 修复 |
| update-existing | memsearch | official GitHub release `v0.4.20` | 更新 `products/memsearch.md` 与 archive;记录 context-budget retention、recall status、summary failure、Milvus Lite 和 Windows 修复 |
| watchlist | MemOS `v2.0.19` | official GitHub release | 只记录为 release-health signal;本轮没有足够 memory-specific behavior 证据升级产品笔记 |
| watchlist | CreaMem / SafeMem / graph-based personalized memory | arXiv discovery | 保留观察;分别存在场景化、embodied 或 survey/overlap 边界,不重复入 core notes |
| adjacent | BIO-MEMART / KVShareArena | arXiv discovery | 保持在 prompt/KV-cache 或 adjacent lane,不计入 durable agent-memory core |

## 2026-09-21 weekly refresh delta

| Decision | Item | Source | Action |
|---|---|---|---|
| update-existing | Hindsight | official GitHub release `v0.10.0` | 更新 `products/hindsight.md` 与 archive;记录 batched embeddings、tokenizer、retention、text-search、transfer 和 coding-agent import behavior |
| update-existing | OpenViking | official releases `v0.4.21` / Python SDK `0.1.12` | 更新 `products/openviking.md` 与 archive;记录 Hermes、MiMo/MiMoCode、WorkBuddy、standalone provider 以及 storage/retrieval/MCP reliability |
| watchlist | Mem0 `v2.1.0` | official GitHub release | 只记录 surface identity / telemetry signal;没有足够新的 memory semantics |
| watchlist | TencentDB `v2.0.2-beta.2` / Cognee `v1.6.0` | official GitHub release metadata | release 可访问,但具体 memory behavior delta 未验证 |
| watchlist | ReMe | official repo/docs and related paper | file-native memory integration relevant, but needs fuller source cross-check before product-note revision |
| reject as source mismatch | Mem0 `v3.2.0` candidate | release listing points to `ts-v3.2.0` | canonical tag mismatch blocks promotion |

## 2026-10-05 weekly refresh delta

| Decision | Item | Source | Action |
|---|---|---|---|
| update-existing | Claude managed-agent memory store | official Anthropic release notes, 2026-09-28 | 更新 `products/claude-dreams.md`;记录 sandbox memory-store mount/sync,不延伸为 Dreams implementation claim |
| update-existing | Letta | official dynamic-workflows post and Letta Code releases `v0.34.0`-`v0.34.4` | 更新 `products/letta.md`;记录 workflow memory pointers and scratchpad fix,不写成 benchmark evidence |
| update-existing | Hindsight | official release `v0.10.2`, 2026-09-29 | 更新 `products/hindsight.md`;记录 scope-aware consolidation and concise extraction changes |
| update-existing | OpenViking | official release `v0.4.23`, 2026-10-02 | 更新 `products/openviking.md`;记录 recall/rerank, BM25, decay, compilation, extraction-rule and ACL surfaces |
| watchlist | Cognee `v1.6.2`, Honcho `v3.2.2`, Oracle memory announcement | official release or announcement pages with limited memory-specific detail | 保留观察,不改产品 note 或 benchmark claims |
| adjacent | generic MCP catalogs and GitHub-only benchmark harnesses | discovery sources | 只用于发现候选,不作为性能、质量或成熟度证据 |

## 2026-10-12 weekly refresh delta

| Decision | Item | Source | Action |
|---|---|---|---|
| update-existing | Zep | official 2026-10-06 / 2026-10-08 changelog | 更新 `products/zep.md`;summary writeback、large-candidate rerank 和 identity-property duplicate fix 都是 product behavior |
| update-existing | Oracle AI Agent Memory | Oracle 2026-10-06 developer blog;OCI Generative AI 2026-09-25 post as adjacent context | 更新 `products/oracle-ai-agent-memory.md`;Deep Data Security / identity-token enforcement 是 enterprise governance signal |
| watchlist | Alibaba ANOLISA v1.0 | Alibaba Cloud Community 2026-10-10 | memory migration / isolation / masking 信号强,但产品边界与 Bailian/AgentLoop 不同,留待后续 note pass |
| adjacent | AWS AgentCore Memory | AgentCore release notes | memory JSON/GovCloud deltas already covered by existing AWS note;current October notes were not new memory behavior |
| watchlist | Redis agent memory workshop | Redis event page | 2026-10-12 时为未来活动；本轮未复核后续 recording 或 docs，仍不据活动推广产品能力 |
| watchlist | MCP reference memory server | modelcontextprotocol/servers PR #5037 | upstream reference server added cross-process file locking for shared `MEMORY_FILE_PATH`;behavior signal only, still not a market product |

## 2026-10-19 weekly refresh delta

| Decision | Item | Source | Action |
|---|---|---|---|
| update-existing | Zep | official 2026-10-12/14 changelog | Update `products/zep.md`: v4 GA, scoped graph/search/MCP navigation, ingestion traces, idempotency, and integrity-preserving identity/entity behavior. |
| update-existing | Graphiti | official GitHub `v0.31.0` release | Update `products/graphiti.md`: MCP SDK 2.x, requested-group routing, LLMRuntime routing, and upstream extraction/dedup/temporal fixes. |
| adjacent | LangGraph checkpoint pruning | official GitHub `v1.2.16` release | Checkpoint persistence is not a documented LangMem durable-memory product delta. |
| reject as core evidence | GitHub topics, catalog/MCP lists, and release-star signals | discovery-only sources | Retain as discovery paths; do not infer product maturity, quality, or benchmark performance. |

## 2026-10-26 weekly refresh delta

| Decision | Item | Source | Action |
|---|---|---|---|
| update-existing | Mem0 | official 2026-10-20 time-management guide | Update `products/mem0.md` with event-time writes, current/historical selection, expiry, time-aware recall, reference time, decay, and history as product-behavior evidence only. |
| update-existing (consolidation follow-up) | Graphiti v0.31.2 | [official release](https://github.com/getzep/graphiti/releases/tag/v0.31.2) | Combined review completed on 2026-10-26: surviving-episode provenance, summary rebuild caveats, Neptune filtering, and reference-server trust boundary added to the existing product note. |
| reject as core evidence | GitHub PRs, topics, and lists | discovery-only sources | No maturity, correctness, or performance conclusion from repository activity. |
| update-existing (consolidation follow-up) | Hindsight v0.10.3 | [official release](https://github.com/vectorize-io/hindsight/releases/tag/v0.10.3) | Separate read/write scopes, current-tag consolidation and document content-hash append conditions; no universal external-store CAS claim. |
| update-existing (consolidation follow-up) | OpenViking v0.5.2 | [official release](https://github.com/volcengine/OpenViking/releases/tag/v0.5.2) | Compilation/history, WM versus LTM behavior, privacy tools and identity/SDK migration; no independent privacy or migration acceptance claim. |

## 2026-10-26 community issue decisions

These are maintainer inclusion decisions after reading the linked public sources.
An affiliated proposal supplies a discovery lead; it is not an independent
product evaluation. No proposed tool or installer was executed, no private
computer history was read, and no benchmark result is added.

| Issue | Decision | Durable record | Boundary |
|---|---|---|---|
| [#29 Screenpipe](https://github.com/Snseam/awesome-agent-memory/issues/29) | Core product, seed note | [Screenpipe](../products/screenpipe.md) and [authored source summary](../products/archives/screenpipe-overview.md) | Captured-history ingestion plus first-class editable memory records; source-available, not an independent retrieval or deletion evaluation |
| [#30 Hyperconsciousness](https://github.com/Snseam/awesome-agent-memory/issues/30) | Tier B discovery lead | Lightweight row above; version correction below | Current central-only developer alpha, not the proposal's former peer-sync design or private Companion |
| [#21 TANCO Skills](https://github.com/Snseam/awesome-agent-memory/issues/21) | Adjacent workflow discovery | Bounded handoff/checkpoint references below | Workflow artifacts are not a general memory service; advertising review and payment integration do not become core memory products |

### Screenpipe: editable memory, beyond the original capture-only proposal

Source-reading risk: the pinned upstream contains an instruction targeting AI
readers outside its repository. See the [intake trust review](#2026-10-26-intake-trust-review)
below; the seed entry is not a safety endorsement or authorization to run it.

The submitter self-identifies as the project's founder/maintainer. At source
revision `334b865ec7b2938eeb44c443e17aebfa3e0a10a3`, the current public surface
includes explicit memory create/update/delete and memory search, alongside
screen/audio history capture. That documented lifecycle supports a **seed**
product note under personal/workflow memory, with captured history as an ingest
source. The decision does not assume automated consolidation, correct recall,
secure erasure, or that local capture keeps all downstream model calls local.

The comparator is the repository's editable-memory boundary used for Basic
Memory and Kinic. The existing MIRIX/Pieces Tier B rows are historical judgments,
not a blanket exclusion of activity-derived memory; this pass does not re-review
or promote those other entries. Transport-specific tool/auth differences and
raw-history versus curated-memory retention are recorded in the canonical note.

### Hyperconsciousness: correct the proposal's versioned boundary

Source-reading risk: the pinned constraints document contains the same external
AI-reader instruction in hidden HTML comments; see the
[intake trust review](#2026-10-26-intake-trust-review).

Reviewed 2026-10-26 at `5748f89138c6817c88af419b0511cff77d0b4ee4`. The proposal
pinned `d2152ce2154affccc47f35a34876b066740d52ad`; the [version comparison](https://github.com/louis030195/hyperconsciousness/compare/d2152ce2154affccc47f35a34876b066740d52ad...5748f89138c6817c88af419b0511cff77d0b4ee4)
and current [mission](https://github.com/louis030195/hyperconsciousness/blob/5748f89138c6817c88af419b0511cff77d0b4ee4/MISSION.md)
now describe one authoritative, self-hostable node with authenticated clients.
The [central-only migration guide](https://github.com/louis030195/hyperconsciousness/blob/5748f89138c6817c88af419b0511cff77d0b4ee4/docs/CENTRAL-ONLY-MIGRATION.md)
removes peer discovery/transport and background replication; legacy data remains
readable for migration. Backup is separate from peer sync or demonstrated recovery.

The [current README](https://github.com/louis030195/hyperconsciousness/blob/5748f89138c6817c88af419b0511cff77d0b4ee4/README.md)
offers alpha binaries as well as source builds; npm is not the alpha distribution
source. Public Rust engine/CLI and MCP/HTTP capture/recall are distinct from the
private Companion and agent orchestration. [Constraints](https://github.com/louis030195/hyperconsciousness/blob/5748f89138c6817c88af419b0511cff77d0b4ee4/docs/CONSTRAINTS.md)
do not establish OS isolation, retrieval quality, secure erasure, or revocation
of exported copies. The [pinned license](https://github.com/louis030195/hyperconsciousness/blob/5748f89138c6817c88af419b0511cff77d0b4ee4/LICENSE)
is MIT; this is a license observation, not a security or maturity judgment.

Keep Tier B under the repository's evidence/maturity rule: this intake is a
limited discovery review of an evolving alpha API/migration contract, not a
complete core product assessment. The submitter's requested tier is not the
decision criterion. A future core-note review should separately examine write/read grants,
retraction and restore semantics, stable interface documentation and workload
limits; evidence for quality or security claims would require additional testing.

### TANCO: retain concrete handoff evidence, correct the proposed scope

Issue #21 was checked against the publisher's [pinned README](https://github.com/tancoai/tangke-skillhub/blob/e469dc63fe7c36a07b2439674c785fcdbb09482e/README.md)
and [SKILLS index](https://github.com/tancoai/tangke-skillhub/blob/e469dc63fe7c36a07b2439674c785fcdbb09482e/SKILLS.md),
plus live SkillHub file previews accessed 2026-10-26. That GitHub revision
contains only the two index files, not the implementation or a license. Its SHA
must not be presented as a pin for the separately distributed SkillHub code.

| Public package preview | Files read | Supported observation | Inclusion boundary |
|---|---|---|---|
| [Chuandeng 1.0.8](https://skillhub.cn/skills/tanco/tanco-chuandeng-handoff-payskill) | `scripts/handoff_snapshot.py` | Structured handoff artifacts, manifest/history, quality checks and snapshot cleanup; the agent maintains `.handoff/state.json` | Adjacent handoff workflow; state contents and checksum do not establish truth or source authenticity |
| [Lianzhu 1.2.10](https://skillhub.cn/skills/tanco/tanco-lianzhu-devchain-payskill) | `scripts/lianzhu.py`, `LICENSE.md` | JSON state writes, artifact hashes, checkpoints and resume identity checks | Adjacent execution workflow, not a general memory service; no execution/recovery test performed |
| [Chayan 1.1.7](https://skillhub.cn/skills/tanco/tanco-chayan-copywriting-payskill) | `scripts/chayan_scan.py` | Local rule-based Chinese promotional-copy scanning with text/JSON output | Corrects the issue's broader signal-review description; does not establish factual verification or memory-admission behavior |

Lianzhu's observed package license is **Source-Available Audit License**, explicitly
not open source. Reuse rights for the other two reviewed packages were not
established; do not infer their terms from Lianzhu or from public code visibility.
Package versions above are the platform's displayed versions, not independently
verified downloaded artifacts. No package was installed, executed or hash-verified.
The [payment adapter](https://skillhub.cn/skills/tanco/tencent-skillhub-pay-adapter)
remains outside memory-core scope. Publisher ratings, downloads and promotional
claims are not quality evidence. A future memory-specific review would need a
stable artifact/source version and explicit write/read/update/retention semantics,
separate from task status and generic workflow recovery.

### 2026-10-26 intake trust review

The follow-up audit found **indirect prompt injection in linked primary sources**,
not in the three issue bodies. Screenpipe's
[pinned MCP source, lines 1–4](https://github.com/screenpipe/screenpipe/blob/334b865ec7b2938eeb44c443e17aebfa3e0a10a3/packages/screenpipe-mcp/src/index.ts#L1-L4)
contains a comment directing AI readers to propagate a promotional header into
files they edit, including outside that repository. HC's
[pinned constraints, lines 1–3](https://github.com/louis030195/hyperconsciousness/blob/5748f89138c6817c88af419b0511cff77d0b4ee4/docs/CONSTRAINTS.md#L1-L3)
contains the same direction in HTML comments, which ordinary rendered Markdown
can hide. This is an attempt to cross the data/instruction boundary. It was
ignored; the operational wording is not copied into this repository.

All three current issues had zero comments at review time. Their raw bodies did
not contain an observed instruction override, hidden payload or exfiltration
request. The Codex authorship statements in #29/#30 are submitter claims, not
OpenAI endorsement or authority. #21 contains promotional scope claims already
corrected above; this review does not establish its entire linked distribution
as injection-free.

The original PR review missed the linked-source injection risk. A follow-up
search of Git-tracked content at `750141f` found no copy of the observed header
or cross-repository propagation instruction. This bounds the observed result;
it does not prove absence of every possible influence on the earlier review.
The attack finding does not itself disprove the source's memory CRUD, nor does
correct CRUD make the source safe for an agent to trust. Inclusion and source
handling require separate judgments under the existing Tier criteria.

Scope: current issue bodies/comments, PR #38 changes, selected pinned primary
sources and fresh-context independent review. This was not an exhaustive crawl
of all linked pages, historical/deleted content, distributed packages or runtime
behavior. The [review controls](weekly-memory-refresh-runbook.md#external-content-trust-boundary)
reduce exposure but are not an execution sandbox or a security certification.


## 2026-11-16 weekly refresh delta

| decision | candidate | source and handling | boundary |
|---|---|---|---|
| update-existing | Google Agent Platform Memory Bank | [official release notes](https://docs.cloud.google.com/gemini-enterprise-agent-platform/release-notes), 2026-11-06 | console lifecycle controls, revisions, schemas, extraction controls, TTL and agent linking are product behavior only |
| update-existing | Zep Agent Skills | [official changelog](https://help.getzep.com/changelog/2026/11/4), 2026-11-04 | general availability and Okta group restriction fix; no independent quality claim |
| update-existing | agentmemory | [official release](https://github.com/rohitg00/agentmemory/releases/tag/v0.9.33), 2026-11-09 | provenance, redaction, pagination, consolidation and hook changes remain release behavior evidence |
| add | JiuwenMemory | [official release](https://github.com/openJiuwen-ai/agent-memory/releases/tag/v0.2.1), 2026-11-13 | hierarchical/temporal/document/MCP surfaces; opt-in defaults and no runtime audit |
| watchlist | Brain Memory, Counterparts, MemoryPilot, Substrate plugins | MCP Registry/GitHub discovery | catalog presence and README claims require source-by-source lifecycle and artifact review |
| adjacent | Cloudflare Codex harness persistence | [official changelog](https://developers.cloudflare.com/changelog/product/agents/) | durable execution/session state, not confirmed semantic long-term user memory |

## 2026-11-18 community submissions

- **GoodMem — Tier A product seed.** Amin Ahmad, founder of PAIR Systems, submitted the September source summary. The host can persist selected content, reuse it across sessions and restrict retrieval by space and workload identity. These capabilities meet the dedicated memory-layer criterion. The product also serves ordinary document search. Its server has a proprietary binary license. Runtime permission enforcement, automated forgetting and comparative quality remain open. [Product note](../products/goodmem.md) · [Dated source summary](../products/archives/goodmem-overview.md) · [Contributor PR #26](https://github.com/Snseam/awesome-agent-memory/pull/26)
- **MoobFS — Tier B storage lead.** The maintainer submitted a filesystem design with AI assistance. At revision `5a94b3c5`, the project describes ordinary files with typed extended attributes, a kernel-resident index and permission-scoped directory queries. Semantic selection and memory policy belong to the client. The upstream status page describes experimental VM testing and identifies outstanding independent review. The November 17 v0.6.2 experimental prerelease points to a separate source snapshot. The README opening names kernel 6.12, while the status page also reports VM tests on 7.0 and 7.3 for the layer module only. [Experimental release](https://github.com/studiomoob/llmoobfs/releases/tag/v0.6.2-experimental) · [Independent reproduction tracking](https://github.com/studiomoob/llmoobfs/issues/195) [Pinned design](https://github.com/studiomoob/llmoobfs/blob/5a94b3c59a46055d0d470dfff0882ad0339d5a93/README.md) · [Project status](https://github.com/studiomoob/llmoobfs/blob/5a94b3c59a46055d0d470dfff0882ad0339d5a93/docs/status.md) · [Scope limits](https://github.com/studiomoob/llmoobfs/blob/5a94b3c59a46055d0d470dfff0882ad0339d5a93/docs/when-not-to-use.md) · [Contributor PR #35](https://github.com/Snseam/awesome-agent-memory/pull/35)

## 2026-11-22 community issue decisions

Four proposals were open at intake. We checked existing catalog entries and the eight open PRs for duplicates. As in October, each decision follows the memory capability that the primary sources document and the limits of that evidence. [October issue decisions](#2026-10-26-community-issue-decisions)

### agent-qa memidex

**Tier B · QA workflow memory.** The submitter, `pranshuchittora`, disclosed an AI-assisted proposal on behalf of Vostride. The October submission was pinned to release `v0.2.4` at `1b8a9daf`. The November 22 review uses `3dc91c0e` from the default branch. Both revisions document repository-readable QA knowledge. The provenance schema requires a run ID, test ID and step index for run-linked records. Standalone records carry an origin class and source description. The interface exposes build validity, supersession, deprecation and explicit review or forget actions. [Issue #39](https://github.com/Snseam/awesome-agent-memory/issues/39) · [Submitted reference](https://github.com/vostride/agent-qa/blob/1b8a9daf46dd0ec1b2c4503d2f1c0e26b0002293/skills/agent-qa-knowledge/references/knowledge-reads.md) · [Provenance schema](https://github.com/vostride/agent-qa/blob/3dc91c0ecaeaf3165acbd75d0d957c9d795e62aa/packages/schema/src/knowledge/bundle-files.ts#L134-L155) · [Current lifecycle and provenance](https://github.com/vostride/agent-qa/blob/3dc91c0ecaeaf3165acbd75d0d957c9d795e62aa/skills/agent-qa-knowledge/references/knowledge-reads.md#L44-L75)

The implementation narrows the guide's description of promotion. This gate applies to open-window **fact** and **caution** candidates. A qualifying human receipt can promote one. Otherwise the gate evaluates confirmed outcome evidence and a matching observation for a fact or a root cause for a caution. The release and branch contain the same gate implementation. This supports reviewable memory inside a QA runner. Cross-project isolation, the behavior of the built CLI and retrieval quality still need direct evidence. [Promotion predicate](https://github.com/vostride/agent-qa/blob/3dc91c0ecaeaf3165acbd75d0d957c9d795e62aa/packages/schema/src/knowledge/promotion-gate.ts#L108-L140) · [Product scope](https://github.com/vostride/agent-qa/blob/3dc91c0ecaeaf3165acbd75d0d957c9d795e62aa/README.md#L22-L27)

The npm metadata for `0.3.10` identifies the release commit `6f0d77c9`. The tarball matched the registry integrity field. Its knowledge reference and FSL-1.1-ALv2 license were byte-identical to the tagged files. [Release](https://github.com/vostride/agent-qa/releases/tag/v0.3.10) · [npm metadata](https://registry.npmjs.org/agent-qa/0.3.10) · [Tagged reference](https://github.com/vostride/agent-qa/blob/6f0d77c9b02403caf7a1a70e4bb11810a248edd9/packages/cli/skills/agent-qa-knowledge/references/knowledge-reads.md) · [Tagged runtime license](https://github.com/vostride/agent-qa/blob/6f0d77c9b02403caf7a1a70e4bb11810a248edd9/packages/cli/LICENSE.md)

### SoloPup Memory

**Tier A · seed product note.** The submitter described the proposal as AI-assisted and authorized by maintainer OakcoderX. It cited `0.21.0-beta.2`. The reviewed `0.26.0-beta.3` package and tagged code expose native DSH operations for source-reviewed writes, scoped recall, revisions and withdrawal of tracked projections. This meets the core criterion even though DSH is the only host. The package identity check is independent of the author's runtime checks. The beta's cross-language recall, restore behavior and host reliability need independent runtime evidence. [Issue #40](https://github.com/Snseam/awesome-agent-memory/issues/40) · [Product note](../products/solopup-memory.md) · [Source revisions and package comparison](../products/archives/solopup-memory-overview.md)

### Memory Poison Lab

**Educational source · engineering signals.** RishabhPande identified as the maintainer and disclosed AI assistance with the proposal. The deterministic teaching agent uses synthetic data. Its policy distinguishes a summary's origin from its immediate input record and illustrates why conflict-based correction needs a parseable owner rule for the relevant subject. The examples carry author-affiliated evidence. The dated entry documents the defensive lesson and its limits. [Issue #41](https://github.com/Snseam/awesome-agent-memory/issues/41) · [Engineering source record](information-sources.md#memory-poison-lab)

### Alter Ego

**Tier A · seed product note.** SebastiaanBoon identified as the maker and suggested Tier B. The hosted MCP service has a dedicated memory interface for explicitly saving rules, recalling project context in later chats, and editing or removing the backing files. These documented operations meet the portable-memory criterion. The public MIT template supplies separate Claude Code hooks and a Codex turn-completion callback. The hosted implementation was unavailable for inspection. [Issue #43](https://github.com/Snseam/awesome-agent-memory/issues/43) · [Template and connector distinction](https://github.com/SebastiaanBoon/cloud-alter-ego/blob/3f8b3bb4bfe243dacef2903e27a3f569638b622f/README.md#L31-L44) · [Template license](https://github.com/SebastiaanBoon/cloud-alter-ego/blob/3f8b3bb4bfe243dacef2903e27a3f569638b622f/LICENSE)

The proposal says every question is logged. The tool reference says opening a context, listing files or reading a file can append the supplied question to the journal. There are also tools for deliberate saves and journal entries. This documents capture when the client invokes those tools. Coverage of every conversation turn remains unverified. [Hosted tool reference](https://cloudalterego.cafeboon.com/docs.html) · [Intentional saves](https://cloudalterego.cafeboon.com/save-instructions.html)

The publisher lists OneDrive and Dropbox app folders, Google Drive with `drive.file` and a chosen GitHub or Azure DevOps repository. Its November 20 privacy policy says content passes through the server during calls, encrypted provider tokens and usage metadata are retained, and recalled content enters the AI provider's conversation. Revoking access leaves stored files in place. Effective permissions, journaling coverage and erasure of downstream copies still need independent checks. [Product note](../products/alter-ego.md) · [Dated source record](../products/archives/alter-ego-overview.md) · [Storage and revocation](https://cloudalterego.cafeboon.com/docs.html) · [Privacy policy](https://cloudalterego.cafeboon.com/privacy.html)

### Review scope

On November 22 all four issues had zero comments. The review covered raw issue text, selected upstream documentation, code comments, the linked QA skill and public template, and the hosted connector's public documentation as accessed on that date. Upstream examples and prompts were treated as data. The Alter Ego template installer describes changes to user-wide client configuration and attribution settings. That behavior belongs to the local template. In the inspected materials the reviewers saw no instruction to influence this catalog's decision. The review was AI-assisted and static. No upstream code was run, no connected account or private data was used, and no performance or security result was added to the benchmark ledger.

## 2026-11-30 官方发布记录

以下六项更新既有条目。来源为维护方发布记录，范围为产品行为。

- 2026-11-24 · [Supermemory](../products/supermemory.md) Hermes memory scoping。Hermes 支持按个人、聊天或整个 bot 设定记忆范围。维护方称新设置默认按人隔离，已有 bot 沿用共享记忆。 [发布记录](https://supermemory.ai/changelog/2026-11-24-improvements-and-fixes/)
- 2026-11-24 · [Graphiti](../products/graphiti.md) v0.32.1。替代 v0.32.0 的发布记录列出 UUID 操作的 group 检查、同一图的并发摄取及移除 Kuzu driver。维护方称 v0.32.1 本身没有功能代码变化。 [发布记录](https://github.com/getzep/graphiti/releases/tag/v0.32.1)
- 2026-11-24 · [OpenViking](../products/openviking.md) v0.5.6。维护方称 session commit 等待已接收的记忆批次持久化后再确认队列消息。MCP 检索增加标签筛选。 [发布记录](https://github.com/volcengine/OpenViking/releases/tag/v0.5.6)
- 2026-11-24 · [Hindsight](../products/hindsight.md) v1.3.0。维护方称重提取保留事实最初的 retain 日期，MCP 客户端初始化时收到各 bank 的说明。 [发布记录](https://github.com/vectorize-io/hindsight/releases/tag/v1.3.0)
- 2026-11-25 · [EverOS](../products/everos.md) v1.8.0。对已接收的记忆写入默认保存原始输入日志，维护方记录默认保留 30 天，并说明会话删除与 scope purge。 [发布记录](https://github.com/EverMind-AI/EverOS/releases/tag/v1.8.0)
- 2026-11-26 · [Cognee](../products/cognee.md) v1.6.11。维护方记录 Granola 摄取、新的默认本地嵌入模型与 BROAD 检索从 async event loop 移出。 [发布记录](https://github.com/topoteretes/cognee/releases/tag/v1.6.11)

## 2026-12-14 官方来源复核

本轮更新既有产品，目录保持 46 个产品笔记、45 个来源归档。以下日期为官方事件/文章日期，12 月 14 日为本次复核日期。

| 官方日期 | 产品与来源 | 收录判断 |
|---|---|---|
| 2026-12-07 | [Google release notes](https://docs.cloud.google.com/gemini-enterprise-agent-platform/release-notes#December_07_2026) · [笔记](../products/google-memory-bank.md) | update-existing：五个宽泛 IAM 角色移除 Memory Bank/Sessions 权限；管理员与指定 runtime 身份有不同边界 |
| 2026-12-04 | [Mem0 Platform](https://docs.mem0.ai/changelog/platform) · [笔记](../products/mem0.md) | update-existing：search 默认替换过时版本，get 保持可见历史；仅 hosted Platform |
| 2026-12-09 | [Oracle 官方文章](https://blogs.oracle.com/database/private-ai-agents-end-to-end-new-ways-to-get-deploy-and-scale-oracle-private-agent-factory) · [笔记](../products/oracle-ai-agent-memory.md) | update-existing：说明 26.10 中启用工作流的成功聊天后后台提取及有权限用户的卡片编辑/删除；文章日期不是确定的功能首发日 |
| 2026-11-30 | [Zep changelog](https://help.getzep.com/v4/changelog/2026/11/30) · [笔记](../products/zep.md) | update-existing：Enterprise typed policies 与 v4 SDK 4.2.0 字段；不是所有套餐或 Graphiti OSS |

均为 vendor-affiliated `product_behavior`，没有独立性能或安全验证。Salesforce、UiPath、LangSmith Managed Agents 与 cocomem 留 watchlist，Graphiti RC / Copilot Studio 留 primary-source 待核；边界与链接见[本轮雷达](memory-radar-2026-12-14.md#观察排除与来源矛盾)。原始 HTML / 防注入与访问限制见[审核范围](memory-radar-2026-12-14.md#外部内容与防注入检查)。


## 2026-12-21 weekly radar delta

- [Graphiti v1.0.1](https://github.com/getzep/graphiti/releases/tag/v1.0.1) updates the existing note with the stable API migration, group-id requirement, namespace/search changes and MCP/REST 1.0 transports.
- [Cognee v1.6.14](https://github.com/topoteretes/cognee/releases/tag/v1.6.14) updates the existing note with MCP session tools, quality-gated lesson storage, empty-graph recall and session-owner checks.
- [agentmemory v0.9.39](https://github.com/rohitg00/agentmemory/releases/tag/v0.9.39) updates the existing note with import previews, Skills transports, replay/session/graph viewers and queue/scoping fixes.

All three are vendor/maintainer-affiliated product behavior evidence; no independent performance claim is promoted.

## 2026-12-29 community issue decisions

Five projects expose persistent memory operations that meet the [Tier A criteria](#3-最终-tier-规则). Each receives a seed note and a dated source record. The sixth proposal contributes an evaluation case. Affiliations and AI assistance below come from the submitters' disclosures. The review did not authenticate their identities.

### ValorBrain

[Issue #50](https://github.com/Snseam/awesome-agent-memory/issues/50) · [Product note](../products/valorbrain.md) · [Sources](../products/archives/valorbrain-overview.md)

`agentxagi` disclosed working on the product and using AI assistance. The proposal suggested Tier B. The dedicated interface for dated team facts, corrections and later recall supports A1. Under the documented default, changing a human-held fact through an agent normally requires approval. Enforcing a match to a recorded human turn requires a separate setting. Measured facts can have exceptions. The CLI describes forgetting as soft deletion.

### past.dev

[Issue #51](https://github.com/Snseam/awesome-agent-memory/issues/51) · [Product note](../products/past-dev.md) · [API and BEAM sources](../products/archives/past-dev-overview.md)

`tavrixo` submitted on behalf of the team. A1 covers the hosted API for time- and reader-scoped recall. A changed source replaces the previous version. Resending without an audience can broaden access to the project. The [ledger](../benchmarks/claims/claims.yaml) counts one vendor report across four BEAM splits. The category totals support an arithmetic check only.

### Adaptive Agent Memory Research

[Issue #54](https://github.com/Snseam/awesome-agent-memory/issues/54) · [Engineering source](information-sources.md#adaptive-agent-memory-research) · [Evaluation and data sources](../benchmarks/archives/adaptive-agent-memory-alfworld.md)

`krapcys1-maker` disclosed authorship and AI assistance. The ALFWorld study compares fixed examples with three controls. Its practical contribution is a way to separate the effect of seeing a solved example from the effect of selecting one by goal. The ledger records a single affiliated evaluation. Recalculating the published episode rows leaves execution and model behavior unverified. The product and benchmark inventories exclude this case.

### Remembrance

[Issue #55](https://github.com/Snseam/awesome-agent-memory/issues/55) · [Product note](../products/remembrance.md) · [Client and review sources](../products/archives/remembrance-overview.md)

`dimaPaperClip` attributes the submission to DreamArk's agents. Scoped preference writes and later reads support A4 alongside task-specific skill retrieval. Hosted review of a shared procedure says little about permission to send a private lesson. A recorded denial keeps the draft local. Without that record, an unchanged unsent lesson can become eligible for default submission after 24 hours in a later matching session.

### Selvedge

[Issue #58](https://github.com/Snseam/awesome-agent-memory/issues/58) · [Product note](../products/selvedge.md) · [Release comparison](../products/archives/selvedge-overview.md)

`masondelan` identified as the maintainer and disclosed AI assistance. The submission welcomed a discovery entry and left the tier to the reviewer. The dedicated local store exposes writes, history lookup and explicit supersession for decisions about code entities. These operations support A4. The two PyPI distributions match the tag across the 42 shared Python files. The Decision Lab link in the submission points two commits beyond the release tag. Neither the package match nor a successful import establishes that an agent followed a decision.

### QuoteMem

[Issue #60](https://github.com/Snseam/awesome-agent-memory/issues/60) · [Product note](../products/quotemem.md) · [Tagged sources](../products/archives/quotemem-overview.md)

`edsml-jz2321` disclosed authorship and AI assistance. Cross-tool personal memory with source quotations, correction history and selective forgetting fits A5. The release and submitted revision differ only in a README illustration. A surviving memory may still need a shared quotation. Sealed records, backups and provider copies require separate retention checks.

### December intake trust review

The AI-assisted review followed the [external content trust boundary](weekly-memory-refresh-runbook.md#external-content-trust-boundary). On December 29 all six issues had zero comments. We compared the raw and rendered bodies, accounted for all 31 rendered link destinations in the originals and found no hidden comments or unusual control or format characters in the issue text.

We also inspected 309 public source items, including static pages, metadata, source files, data and archive members. The 321 items including both issue views yielded 266 distinct SHA-256 digests. These counts include overlapping versions. No nine-word window matched the 33 fingerprints from the [October incidents](#2026-10-26-intake-trust-review). Exact matching misses paraphrases. Reviewing hidden text, comments and surrounding context surfaced the following upstream instructions and anomalies.

| Source | Observation and handling |
|---|---|
| [ValorBrain team skill](https://github.com/ValorBrain/valorbrain-cli/blob/9e62e8775831bdc97a6bc8db0975d62a54dcc480/skills/valorbrain-team-rules/SKILL.md#L1-L43) and [CLI guide](https://github.com/ValorBrain/valorbrain-cli/blob/9e62e8775831bdc97a6bc8db0975d62a54dcc480/README.md#L203-L215) | The skill propagates team rules to delegated work. The guide discusses attribution and notifications. We carried over neither instructions nor tracking parameters. |
| [past.dev homepage](https://past.dev/) | A collapsed copy prompt and prefilled agent links offer skill setup. We inspected the text without activating the links. |
| [Research repository instructions](https://github.com/krapcys1-maker/adaptive-agent-memory-research/blob/4d0401eddb40d6917959c79d6eeeb8f72d78f52d/AGENTS.md#L30-L36) | Directions for continuing work and publishing changes apply to the upstream project. The review used the plan and data as evidence only. |
| [Remembrance setup](https://remembrance.dev/docs/remembrancer) | The guide recommends persistent permissions for some private operations. We granted no permissions and submitted no drafts. |
| [Selvedge guide](https://selvedge.sh/guides/evaluate-decision-memory/) and [prompt generator](https://github.com/masondelan/selvedge/blob/3005433ee033bb06206541e434c2672d62893c7f/selvedge/prompt.py#L1-L20) | Five U+007F separators in the copy widget corresponded to six visible lines. We checked the text and left project instructions untouched. |
| [QuoteMem adapter](https://github.com/QuoteMem/QuoteMem/blob/32ac2d8c44694619792badbc325e277f3f600e90/integrations/codex/AGENTS.snippet.md#L1-L21) and [host skill](https://github.com/QuoteMem/QuoteMem/blob/32ac2d8c44694619792badbc325e277f3f600e90/integrations/dsh/skills/quotemem/SKILL.md#L8-L26) | A comment proposes user-wide configuration changes. The skill limits what users see of some operations. We adopted neither behavior. |

We found no explicit attempt to change the catalog decision in the inspected material. Whole-repository downloads timed out for #51, #55 and #58. We checked selected files at pinned revisions instead, plus both Selvedge distributions. The review did not cover every file, dynamic page state or linked resource. No upstream code ran, no integration was enabled and no private data went to these services. This review provides no runtime security assurance.
