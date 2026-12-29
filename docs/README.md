# Documentation map

This directory contains the concept layer for awesome-agent-memory. Use it to
decide what to read before opening the paper index or the product notes.

## Read first

1. Start with the [taxonomy](taxonomy.md) for the vocabulary of memory systems,
   then compare the perspectives in the [external survey index](meta-surveys.md).
2. The maintainers’ [living survey](agent-memory-survey.md) is a draft. Sections 1
   and 2 are outlines. Sections 3 and 4 cover evaluation and design observations.
3. [`research-radar.md`](research-radar.md) — workflow for turning papers,
   products, and benchmark evidence into ResearchItems, ImpactReports,
   experiments, and ADRs.
4. [`weekly-memory-refresh-runbook.md`](weekly-memory-refresh-runbook.md) —
   Codex weekly refresh runbook for papers, products, GitHub discovery, and
   benchmarks.
5. [November 18 research consolidation](memory-radar-2026-11-18.md) — research findings, PR history, product submissions and evaluation protocols.
6. [October consolidation](memory-radar-consolidation-2026-10-26.md) — decisions from the six September and October weekly refreshes.
7. [`cost-savings-landscape.md`](cost-savings-landscape.md) — focused map of
   agent-memory papers, algorithms, code paths, and products that reduce token,
   latency, or runtime cost.
8. [`benchmarks-landscape.md`](benchmarks-landscape.md) — benchmark map by
   capability, usage type, and evidence independence.
9. [`products-landscape.md`](products-landscape.md) — product map by domain and
   audience.
10. [`product-architecture-diagrams.md`](product-architecture-diagrams.md) —
   architecture diagrams for the current memory product notes.
11. [`product-memory-architectures.md`](product-memory-architectures.md) —
   cross-product memory architecture patterns and comparison tables.

## Concept docs

| File | Purpose |
|---|---|
| [`agent-memory-survey.md`](agent-memory-survey.md) | Living survey for memory architectures, retrieval, consolidation, forgetting, and evaluation. |
| [`taxonomy.md`](taxonomy.md) | Cross-walk of external taxonomies and common memory-kernel responsibilities. |
| [`meta-surveys.md`](meta-surveys.md) | External survey index from late 2025 through 2026 H1. |
| [`signals.md`](signals.md) | Reverse-chronological release, comparison, and blog signal log. |
| [`cost-savings-landscape.md`](cost-savings-landscape.md) | Dedicated cost-savings lane for token reduction, budgeted retrieval, SLM/offline consolidation, and product practice signals. |
| [`benchmarks-landscape.md`](benchmarks-landscape.md) | Benchmark usage landscape split by raw mentions, eval uses, vendor claims, and independent evidence. |
| [`product-discovery-log.md`](product-discovery-log.md) | Multi-agent product discovery log with Tier A / Tier B / reject decisions. |
| [`product-memory-architectures.md`](product-memory-architectures.md) | Cross-product architecture patterns across memory OS, graph, MCP/local, platform-managed, and personal memory. |
| [`product-architecture-diagrams.md`](product-architecture-diagrams.md) | Mermaid architecture diagrams for product notes and public implementation patterns. |

## Research workflow

| File | Purpose |
|---|---|
| [`research-radar.md`](research-radar.md) | Generic Radar loop: paper/product/benchmark -> ResearchItem or BenchmarkItem -> ImpactReport -> sandbox -> ADR. |
| [`weekly-memory-refresh-runbook.md`](weekly-memory-refresh-runbook.md) | Weekly Codex automation contract for source search, subagent review, verification, and PR output. |
| [December 29 community review](product-discovery-log.md#2026-12-29-community-issue-decisions) | Five product decisions, an [ALFWorld evaluation case](../benchmarks/archives/adaptive-agent-memory-alfworld.md) and the [intake trust review](product-discovery-log.md#december-intake-trust-review). |
| [December 21 weekly radar](memory-radar-2026-12-21.md) | Source revocation, speaker isolation, forgetting routes and dated product migrations. |
| [December 14 weekly radar](memory-radar-2026-12-14.md) | Memory ownership, write-path authorization, experience transfer and decision-critical protocols. |
| [November 30 weekly radar](memory-radar-2026-11-30.md) | Memory utility, lexical evidence expansion, and read/write policy compatibility. |
| [November 18 research consolidation](memory-radar-2026-11-18.md) | Current research findings, coverage of the PR history and source decisions. |
| [`memory-radar-2026-11-16.md`](memory-radar-2026-11-16.md) | November 16 weekly source review, carried forward in the November 18 consolidation. |
| [`memory-radar-consolidation-2026-10-26.md`](memory-radar-consolidation-2026-10-26.md) | Six-week consolidation, duplicate decisions, source repairs, and current evidence boundaries. |
| [`memory-lifecycle-evaluation.md`](memory-lifecycle-evaluation.md) | Proposed experiments for scope, temporal state, forgetting, downstream utility, and migration; not executed. |
| [`memory-radar-2026-10-26.md`](memory-radar-2026-10-26.md) | 2026-10-26 historical weekly source and inclusion decisions. |
| [`memory-radar-2026-10-19.md`](memory-radar-2026-10-19.md) | 2026-10-19 historical weekly source and inclusion decisions. |
| [`memory-radar-2026-10-12.md`](memory-radar-2026-10-12.md) | 2026-10-12 historical weekly source and inclusion decisions. |
| [`memory-radar-2026-10-05.md`](memory-radar-2026-10-05.md) | 2026-10-05 historical weekly source and inclusion decisions. |
| [`memory-radar-2026-09-28.md`](memory-radar-2026-09-28.md) | 2026-09-28 historical weekly source and inclusion decisions. |
| [`memory-radar-2026-09-21.md`](memory-radar-2026-09-21.md) | 2026-09-21 historical weekly source and inclusion decisions. |
| [`information-sources.md`](information-sources.md) | Source catalog for papers, products, communities, and zh-CN information channels. |
| [`related-work.md`](related-work.md) | Positioning against sibling agent-memory awesome-lists. |

## Product and project bindings

| File | Purpose |
|---|---|
| [`products-landscape.md`](products-landscape.md) | Agent-memory products grouped by domain and buyer/audience. |
| [`product-discovery-log.md`](product-discovery-log.md) | Evidence index and inclusion-boundary record for product-search runs. |
| [`ymem-binding/README.md`](ymem-binding/README.md) | Ymem-specific module names, stance, and radar bindings. Safe to skip if you only need the generic reading list. |

The detailed paper index lives outside this directory at
[`../papers/index.md`](../papers/index.md). Product notes live under
[`../products/`](../products/), with archived source-page snapshots in
[`../products/archives/`](../products/archives/). Benchmark protocol notes live
under [`../benchmarks/`](../benchmarks/), with usage events in
[`../benchmarks/claims/claims.yaml`](../benchmarks/claims/claims.yaml).
