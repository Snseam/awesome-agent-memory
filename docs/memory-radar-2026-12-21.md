---
title: Weekly memory radar — 2026-12-21
date: 2026-12-21
status: seed
language: zh-CN
---

# 2026-12-21 weekly memory radar

本轮从 `origin/main` 的 `c2f5650` 出发，覆盖 12 月 14 日至 21 日的 arXiv、官方产品发布记录和 GitHub discovery。所有新论文与 benchmark 仍是 abstract/origin-level seed；产品条目只记录维护方发布行为。

## Accepted additions

- Papers: CertMem, Uproot, My Mom Is Not Your Mom, Losing Track of Sources, and From Relevance to Decision Value.
- Benchmark protocols: Uproot, My Mom Is Not Your Mom, Losing Track of Sources, and LangState. These are origin-only rows with no cross-system score comparison.
- Product updates: Graphiti v1.0.1, Cognee v1.6.14, and agentmemory v0.9.39 (with v0.9.37/.38 changelog context).

## Watchlist, adjacent and rejected

- **Watchlist:** [Hindsight AMB](https://github.com/hindsightai/agent-memory-benchmark), [OAMB](https://github.com/rocke2020/open-agent-memory-benchmark), [Meshpoint memory-bench](https://github.com/meshpoint-dev/memory-bench), agentmemory self-evaluations and [learning-harness](https://github.com/iamsamyiok/learning-harness). Executable protocols, controls and affiliation need further review before promotion; discovery alone cannot support a performance conclusion. Independent reproduction is not a prerequisite for a clearly attributed origin-protocol seed.
- **Watchlist:** [Build on Recall](https://arxiv.org/abs/2612.21580) describes query-triggered long-term memory construction retained for reuse. Its on-device and KV-reuse components do not make it cache-only; method and protocol review remained pending at that snapshot. [December 28 follow-up](memory-radar-2026-12-28.md) promotes a seed after selected-section review.
- **Adjacent:** generic MCP tooling, KV/cache-only work, context compression and inference infrastructure without a verified first-class memory capability. [MisakaNet](https://github.com/Ikalus1988/MisakaNet) stays a product discovery lead pending capability review.
- **No update promoted:** the scanned Alibaba, AWS, Microsoft, Google and OpenAI pages did not establish a dated new delta for this batch. This is a bounded search outcome, not a claim that these vendors shipped no memory changes.

## Verification and known gaps

Canonical arXiv and release URLs were checked from primary pages; detailed code/data/license audits, full-paper reads, benchmark execution, independent reproductions and a full external-link crawl remain open.


## 2026-12-24 merge review

The merge review corrected unsupported Cognee release clauses, Graphiti's
removed Groq extra, the signals table delimiter and the missing documentation
index entry. Build on Recall moved to watchlist because reusable construction
is directly memory-relevant.

Release metadata was read from raw GitHub release bodies and tag targets:

| Release | Published (UTC) | Tag target commit |
|---|---|---|
| Graphiti v1.0.1 | 2026-12-17 15:35:50 | `946db6bd543ae45aa657bf855afd8d8a64ef1e16` |
| Cognee v1.6.14 | 2026-12-16 00:23:02 | `4fb106d3954fd87fd437b7ca52db7a9d6bb98093` |
| agentmemory v0.9.39 | 2026-12-20 23:12:53 | `49fa519dbf9c1dbe04768500dc0762e76dc33ffb` |

The raw PR body had no comments or submitted reviews. The inspected release
bodies contained no concealed review-override instructions; migration/install
examples were treated as source data and not executed. This inspection does
not cover all linked content or establish implementation safety.

The source review also corrected LangState's two evaluation sets and artifact
availability, Uproot's measured deletion trade-offs and non-erasure caveat,
and Losing Track's actual metrics and tested versions. Paper authorship alone
does not establish vendor affiliation. My Mom's README license scope and open
audits were checked at `b0cdf4fc5ebd5423b3cab3e15ac77ac2939a080e`.

Raw arXiv abstract comments for all six accepted sources and inspected
repository README text were checked for concealed instructions. None redirecting
the catalog review were found in that scope. Selected protocol sections were
read, but no full-paper audit, upstream runtime execution or independent
reproduction was performed. Code and dataset contents remain unaudited.
