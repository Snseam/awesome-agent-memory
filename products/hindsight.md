---
title: Hindsight
type: product
source: https://github.com/vectorize-io/hindsight
date_first_seen: 2025-12
domain: learning-agent-memory
business_model: OSS + managed cloud
license: MIT
memory_modules:
  - ingest-adapter
  - semantic-dedup
  - retriever-reranker
  - dream-consolidator
  - evaluator-benchmark
status: seed
last_revised: 2026-12-28
archive: archives/hindsight-overview.md
---

# Hindsight

## 1. 一句话定位

Hindsight 是 Vectorize 推出的开源 agent memory system,口号是 "Agent Memory
That Learns":重点不是只 recall conversation history,而是让 agent 随反馈和
长期交互学习。

## 2. 是什么 / 做什么

Hindsight 提供 server、UI、Python/TypeScript clients 和 LLM wrapper。它支持
retain / recall / reflect 三类操作,也可以作为 wrapper 接到现有 LLM client
前,自动存取 memory。

官方 README 强调:

- LongMemEval benchmark 表现
- 可用 Docker 一键跑本地服务
- 支持多 LLM provider(OpenAI、Anthropic、Gemini、Groq、Ollama、LM Studio 等)
- 可用于 conversational agents 与 open-ended autonomous task agents

截至 2026-05-31 查询,GitHub metadata 约 15.2k stars / 857 forks,MIT
license。

2026-08-03 周更复核到官方 GitHub release `v0.8.6`(2026-07-29)。该 release
包括 `list_memory_units` 按 ingest age 过滤(`created_before`)以及多篇 memory
positioning blog/docs 更新。这里仅记录为产品行为与 API surface 更新;Hindsight
LongMemEval 相关数字仍按 vendor/affiliated claim 处理,不升级为独立复现。

2026-09-21 周更复核到官方 GitHub release `v0.10.0`(2026-09-14)。该 release
补充批量 document embedding、`o200k_base` tokenizer、oversized item retention
改进、per-bank text-search 开关、knowledge-base export，以及 coding-agent
import 修复。这里仍只记录官方 product behavior;没有把 release 或 README
数字解释成独立 benchmark 证据。

2026-09-28 复核 `v0.10.1`(2026-09-21) 官方 release:新增统一 bank
export/import 和 clone API;reflect 修复 recall/token budget 约束;修复 tenant-scoped
file keys 与 bank 删除时文件清理;coding-agent 首次注入可在 reflect/pages/recall
间选择。这些是发布说明中的产品行为/修复,尚未做运行复测或独立质量评估。

2026-09-29 官方 release `v0.10.2` 增加按 scope 选择 consolidation strategy、
面向 coding agent 的可配置/同步 concise extraction、consolidation API typing
以及 store/bank 修复。这里记录的是 release surface 与操作边界,不把 release
说明升级成独立质量证据。

### 2.1 2026-10-08 v0.10.3 scope and concurrency refresh

The official v0.10.3 release (sources checked 2026-10-26) extends shared-bank
governance with separate `OperationValidatorExtension` hooks for readable tag
groups and writable tag patterns. Read scopes are combined with the caller's
filters, while write scopes restrict tags on retained or edited content.
Bank-wide operations still depend on bank-level validators; the hooks do not
remove the need for a host authorization policy.

Consolidation updates now merge the target observation's current tags rather
than an earlier recall snapshot. The upstream change explicitly does not add
atomic compare-and-swap to external-store interfaces. For store-owned document
appends, a separate change replaces a bank-wide watermark condition with the
document's expected content hash and retries a lost append race.

These are upstream product-behavior and correctness changes. No local server,
provider, database, or independent benchmark reproduction was run for this
note.

Sources: [v0.10.3 release](https://github.com/vectorize-io/hindsight/releases/tag/v0.10.3),
[tag scopes #5048](https://github.com/vectorize-io/hindsight/pull/5048),
[concurrent tag edits #4897](https://github.com/vectorize-io/hindsight/pull/4897),
[document append condition #5389](https://github.com/vectorize-io/hindsight/pull/5389).

### 2.2 2026-11-10 v1.2.1 document tags and overlapping retains

Official stable release `v1.2.1` was published 2026-11-10 at 14:34:26 UTC
(sources checked 2026-11-18). It includes two document-memory behavior changes
absent from this note's earlier v0.10.3 coverage. PRs #6411 and #6433 merged on
2026-11-07, before the November 9–18 observation window. Their inclusion here
uses the November 10 release publication date.

**Partial document-tag updates.** `PATCH /documents/{id}` accepts `add_tags`
and `remove_tags`, preserving unspecified tags. Removals apply first, so a tag
in both lists remains. The database-backed path resolves current tags under a
document row lock, serializing concurrent changes and keeping document and
memory tags aligned. CLI flags and TypeScript client fields expose the same
operation. Mixing full-set `tags` with either partial field returns 422. The
whole resulting tag set must satisfy write scopes, and a store without readable
document tags rejects a partial update with 400. Custom stores must accept the
new `for_update` keyword on `current_document_tags`, with locking behavior
dependent on their implementation.

**Same-content retain overlap.** Concurrent retains of the same document and
content previously could write duplicate facts after the first batch. Under
the per-document row lock, the write now skips already committed identical
chunks and their facts. A chunk and its facts commit in the same transaction.
The guard also covers streaming recovery and single-batch delta writes. The
fix is scoped to same-content overlaps. Different-content retains retain the
existing later-writer-wins behavior, and store-owned banks use their existing
atomic retain call. General exactly-once ingestion would need broader evidence.

These are released product-behavior and correctness changes. Verification here
used official release metadata and maintainer PR descriptions. Upstream test
reports remain upstream evidence, with independent runtime and quality
validation still open.

[Official v1.2.1 release](https://github.com/vectorize-io/hindsight/releases/tag/v1.2.1),
[partial tag behavior and store limitations, PR #6411](https://github.com/vectorize-io/hindsight/pull/6411),
and [same-content retain overlap fix, PR #6433](https://github.com/vectorize-io/hindsight/pull/6433).

## 3. 关键技术选择

- **接口**:HTTP API、SDK、LLM wrapper、embedded Python server
- **操作**:`retain` / `recall` / `reflect`
- **部署**:Docker、本地 PostgreSQL、embedded Python;企业路线提到 Oracle AI
  Database 支持
- **目标场景**:每用户 memory、chat history、AI employee / task agent
- **benchmark**:LongMemEval 自报并声称有外部研究协作者复现

> Benchmark record: [`../benchmarks/longmemeval.md`](../benchmarks/longmemeval.md);
> event ledger row: `hindsight-longmemeval-2026` in
> [`../benchmarks/claims/claims.yaml`](../benchmarks/claims/claims.yaml)。

## 4. 决策相关性 / Decision relevance

- **对照点**:Hindsight 将"learning"放在"remembering"前面,是 memory kernel
  后续是否加入 feedback/reflection loop 的重要竞争样本。
- **借鉴点**:
  - LLM wrapper 是降低接入成本的强产品形态。
  - `reflect` 作为与 `recall` 分离的操作,有利于把 memory retrieval 与
    response shaping 分开。
  - Docker + UI + SDK 的本地体验比纯库更容易被 agent builder 试用。
- **差异点**:Hindsight 更像完整服务;本仓 kernel 仍强调 schema/provenance
  与 host 自治。

## 5. 适用 / 不适用场景

- **适用**:需要本地开源服务快速给 agent 加 memory;希望用 wrapper 接入现有
  LLM client;需要 UI/服务化部署而非只用 library。
- **不适用**:只需要极简 in-process memory;不接受额外 server / database;
  需要完全可解释、diff-first 的 memory mutation。

## 6. 注意事项 / 风险

- **benchmark 比较口径**:官方称部分结果被外部复现,但与其他 vendor 自报分数
  混在同一图表里,引用时应标注来源。
- **服务复杂度**:相对轻量 SDK,引入 server、UI、DB 后运维面更大。
- **managed cloud 边界**:开源仓库与 Vectorize 商业云能力需分别评估。

## 7. 进一步阅读

- archive: [`archives/hindsight-overview.md`](archives/hindsight-overview.md)
- GitHub:https://github.com/vectorize-io/hindsight
- Docs:https://hindsight.vectorize.io/
- Release:https://github.com/vectorize-io/hindsight/releases/tag/v0.7.1
- Release v0.8.6:https://github.com/vectorize-io/hindsight/releases/tag/v0.8.6
- Release v0.10.0:https://github.com/vectorize-io/hindsight/releases/tag/v0.10.0
- Release v0.10.1:https://github.com/vectorize-io/hindsight/releases/tag/v0.10.1
- Release v0.10.2:https://github.com/vectorize-io/hindsight/releases/tag/v0.10.2

---

> *Ymem 项目对本笔记决策相关性的具体绑定见
> [`../docs/ymem-binding/relevance-index.md`](../docs/ymem-binding/relevance-index.md)。*

## 2026-11-24 · v1.3.0

维护方称重提取保留事实最初的 retain 日期，MCP 客户端初始化时收到各 bank 的说明。（product_behavior）[发布记录](https://github.com/vectorize-io/hindsight/releases/tag/v1.3.0)

## 2026-12-21/22 · Sessions retention and sweep repair

The official v1.4.0 release expands Sessions API integration across coding-agent harnesses and adds bank-specific session retention and hooks. Retention does not delete unsaved turns; post-append/search hooks are best-effort rather than rollback guarantees. v1.4.1 fixes the session-sweep crash in v1.4.0 and Hermes session routing/tool-result isolation. These are maintainer-documented behaviors, not independently tested durability or privacy guarantees.

Sources: [v1.4.0](https://github.com/hindsightai/hindsight/releases/tag/v1.4.0), [v1.4.1](https://github.com/hindsightai/hindsight/releases/tag/v1.4.1), [retention/hooks PR](https://github.com/hindsightai/hindsight/pull/7734). The former `vectorize-io` repository redirects to `hindsightai`; this is the same product.
