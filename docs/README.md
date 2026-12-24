# Documentation map

This directory contains the concept layer for awesome-agent-memory. Use it to
decide what to read before opening the paper index or the product notes.

## Read first

1. **Learn the field.** Follow the [complete Chinese course](learning/README.md)
   ([English orientation](learning/README.en.md)) and run the [MemoryLab](../labs/memorylab/README.md)
   exercises. For research questions, use the [research atlas](research-atlas/README.md),
   its [mechanism lineage](research-atlas/research-lineage.md),
   [contested design choices](research-atlas/contested-design-choices.md) and
   [lifecycle counterevidence](research-atlas/lifecycle-counterevidence.md), then consult
   the [taxonomy](taxonomy.md) and [survey comparison](meta-surveys.md). The
   [living survey](agent-memory-survey.md) is a working synthesis with substantive
   chapters, not a completed systematic review.
2. **Compare product architectures.** Browse products by
   [domain and audience](products-landscape.md), then explore
   [architecture patterns](product-memory-architectures.md) and
   [product diagrams](product-architecture-diagrams.md).
3. **Choose evaluations and assess cost.** Use the
   [benchmark map](benchmarks-landscape.md) to compare capabilities and evidence
   independence, and the [cost map](cost-savings-landscape.md) for token, latency
   and runtime tradeoffs.
4. **Catch up on recent work.** Read the
   [December 21 radar](memory-radar-2026-12-21.md), browse the
   [signal timeline](signals.md), or find earlier reviews and maintainer
   procedures in [Research workflow](#research-workflow).

## Concept docs

| File | Purpose |
|---|---|
| [Learning path](learning/README.md) | Setup, 12 core and 2 advanced chapters, exercises and verification boundaries. |
| [Research atlas](research-atlas/README.md) | Questions, source-grounded claims, mechanism lineage and bounded comparisons. |
| [Research lineage](research-atlas/research-lineage.md) | Eight mechanism milestones; chronology, citations and component inheritance kept distinct. |
| [Contested design choices](research-atlas/contested-design-choices.md) | Conditional evidence on long context, compression, graph structure and evaluation; proposed experiments remain unexecuted. |
| [Lifecycle counterevidence](research-atlas/lifecycle-counterevidence.md) | Source support, deletion, entity resolution and temporal reading, with author-report boundaries. |
| [Course crosswalk](research-atlas/course-crosswalk.md) | All 14 lessons checked against research counterconditions; two textual clarifications, no learner or model validation. |
| [Machine-readable research map](../evidence/research-map.json) | Eight milestones, seven lineage edges, eight debates and 14 course checks linked to the claim ledger. |
| [Structured evidence](../evidence/README.md) | Shared concepts and versioned claims for humans and AI. |
| [Next steps](next-steps.md) | Literature coverage, transfer, cross-disciplinary gaps, model experiments and external reruns; learner pilot deferred by the maintainer. |
| [Repository upgrade plan](repository-upgrade-plan.md) | Architecture, staged delivery and cross-validation gates. |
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
| [December 21 weekly radar](memory-radar-2026-12-21.md) | Source revocation, speaker isolation, forgetting routes and dated product migrations. |
| [December 14 weekly radar](memory-radar-2026-12-14.md) | Memory ownership, write-path authorization, experience transfer and decision-critical protocols. |
| [November 30 weekly radar](memory-radar-2026-11-30.md) | Memory utility, lexical evidence expansion, and read/write policy compatibility. |
| [November 18 research consolidation](memory-radar-2026-11-18.md) | Historical research findings, PR history and source decisions as of November 18, 2026. |
| [`memory-radar-2026-11-16.md`](memory-radar-2026-11-16.md) | November 16 weekly source review, carried forward in the November 18 consolidation. |
| [`memory-radar-consolidation-2026-10-26.md`](memory-radar-consolidation-2026-10-26.md) | Six-week historical consolidation, duplicate decisions, source repairs and evidence boundaries as of October 26, 2026. |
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
