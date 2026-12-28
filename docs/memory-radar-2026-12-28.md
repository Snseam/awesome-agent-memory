---
title: Weekly memory radar — 2026-12-28
date: 2026-12-28
status: seed
language: zh-CN
---

# 2026-12-28 weekly memory radar

Started from fetched `origin/main` at `185a827`. The primary search window is
December 21–28, with one explicitly dated prior-watchlist backfill. The separate
research/course PR #57 remains outside this branch; no pending content is replayed.

## Accepted additions

| Decision | Item | Evidence boundary |
|---|---|---|
| must-add | [Super-Mem](../papers/super-mem.md), December 21 | Abstract-level structure-preserving memory seed; distinct from Supermemory. |
| must-add | [MemoraX W1](../papers/memorax-w1.md), December 22 | Dedicated-writer technical report; private benchmark and affiliated results. |
| must-add | [CoMATE](../papers/comate.md), December 23 | Cross-trajectory consolidation under a shared ARC-AGI-3 harness. |
| must-add | [Auth2State](../papers/auth2state.md), December 24 | Paper plus [origin protocol](../benchmarks/auth2state.md); execution/configuration limits retained. |
| must-add | [Remnant](../papers/remnant-deletion-residue.md), December 24 | Paper plus [origin protocol](../benchmarks/remnant.md); promised artifacts remain watchlist. |
| must-add backfill | [Build on Recall](../papers/build-on-recall.md), December 14 | Selected-section follow-up to last week's watchlist; persistent construction, add-only implementation. |

Two benchmark-origin events were added with `methodological_only`, empty scores
and comparisons, `not_reproduced`, and the established `survey_only` origin
classification. This does not label the underlying primary papers as surveys.
Remnant's documented protocol is sufficient for a seed; its unreleased artifacts
are not claimed available. No benchmark leaderboard or independent result is added.

Counts: **140 seed notes, 7 full notes, 46 products, 45 product source records,
53 benchmark rows**. Historical scrape/PDF/stub counts remain **989/534/988**.

## Updated existing entries

Five product notes and their landscape/discovery/signals surfaces now record
vendor/maintainer-documented behavior:

- [Hindsight](../products/hindsight.md): v1.4.0/v1.4.1 retention and repair boundaries.
- [Cognee](../products/cognee.md): v1.6.18/v1.6.19 lessons and review controls.
- [Graphiti](../products/graphiti.md): MCP Server 2.0.0, distinct from Core 1.0.1.
- [Oracle](../products/oracle-ai-agent-memory.md): Database Agent Memory 26.11 controls.
- [Zep](../products/zep.md): December 21/22 v4 behavior, subject to rollout.

Raw release metadata and tag targets were checked:

| Release | Published UTC | Target commit |
|---|---|---|
| Hindsight v1.4.1 | 2026-12-22 14:01:13 | `7dcd90ed76fe565b22fbc47a520b71963196f09f` |
| Cognee v1.6.19 | 2026-12-24 03:20:01 | `8cbd05c2780a4855a10419054de1f81e15f8f3a1` |
| Graphiti mcp-v2.0.0 | 2026-12-27 23:00:00 | `e7f2d977168703674f27f09adf8c5a496b19148f` |

## Watchlist

- [Hindsight AMB](https://github.com/hindsightai/agent-memory-benchmark/commit/f98e7c5a78f61a1f63fbfde71189f4d21dfcfbf2), December 22: its no-plugin chain still exposes earlier transcripts. Final solved status after feedback is not first-attempt success; preserve separate controls and metrics before promotion. License scope and result blobs remain open.
- [OAMB](https://github.com/rocke2020/open-agent-memory-benchmark/tree/43ecf73f6267c6e17747fd50a4b2610f69fcc97a), December 20: unchanged in this window. Same-owner evaluation remains affiliated; historical answer/judge differences preclude a controlled product ranking.
- [Meshpoint memory-bench](https://github.com/meshpoint-dev/memory-bench/blob/d2094754c0e915c640129ec2df1563610b494848/README.md), December 20: README reports empty diffs in 244/768 cached runs. Runner repair does not repair cached judgments; reruns and the 60/64 scenario inconsistency remain open.
- [Letta Code v0.34.111](https://github.com/letta-ai/letta-code/releases/tag/v0.34.111) and [v0.34.117](https://github.com/letta-ai/letta-code/releases/tag/v0.34.117): verified minor memory-display/metadata changes deferred to the next product-note pass.
- Discovery-only paper leads: Memory as Program (`2612.38570`), Memory Is Not Permission (`2612.40629`), When Useful Experience Fails Silently (`2612.38409`), SMASH (`2612.38062`), DevMem/HandyMem (`2612.39862` / `2612.39825`). Primary review is incomplete; no claims or counts promoted.
- MemoraX private-benchmark access, Auth2State artifacts and Remnant's promised release remain open. Independent reproduction is not required for an attributed origin seed, but it is required before describing results as independent.

## Search scope, adjacent and rejects

Paper searches covered arXiv, OpenReview/ICLR/COLM, ACL/EMNLP/AACL, NeurIPS and
ICML/PMLR. [ArXivSignals](https://arxivsignals.io/explore?date=all&keywords=llm-memory)
and [AI Paper Digest](https://amarcu.github.io/ai-paper-digest/archive/2026-12-24.html)
were discovery only. No newly dated conference-source delta was verified in this
bounded pass; this is not exhaustive coverage.

Product searches covered the five updates plus [AWS](https://docs.aws.amazon.com/bedrock-agentcore/latest/devguide/release-notes.html),
[Google](https://docs.cloud.google.com/gemini-enterprise-agent-platform/release-notes),
[Mem0](https://docs.mem0.ai/changelog/platform), Microsoft, Cloudflare, OpenAI,
Anthropic, LangMem/LangGraph, Redis, Tencent and [Alibaba](https://help.aliyun.com/zh/model-studio/application-release-notes).
No additional first-class memory delta was verified. Model releases, toolkit
archival, connection templates, generic MCP dependency/transport work and
cache-only systems remain adjacent. Modification dates alone do not establish
new behavior. Vendor performance marketing was not promoted.

GitHub/list discovery included FeishuLuo's survey companion, NY1024/AgentSafety-Papers,
js-lee-AI/awesome-llm-agent-papers, BrenchCC, YuchenLiu98/awesome-memory-bank,
GitHub memory topics and [Glama](https://glama.ai/mcp/servers?query=Memory).
Popularity and list rankings were not treated as quality evidence.

## Source mismatches and review boundaries

- Discovery-feed dates differed from several first arXiv submissions; canonical
  v1 dates control the catalog. Conference acceptance statements were not independently verified.
- Hindsight's former `vectorize-io` URLs redirect to `hindsightai`; no new product identity.
- Graphiti MCP 2.0 is not Core 2.0. Super-Mem is not Supermemory. Remnant is the
  audit within the deletion paper, not a second paper.
- OpenReview CoRR publication metadata alone did not establish a weekly release.
  GitHub-looking mirrors were replaced with canonical primary sources.

Fresh-context reviewers challenged the six paper candidates and five product
updates before integration. Source inspection covered primary abstracts,
selected protocol/method sections, raw release bodies, selected maintainer
PR/commit text and pinned README/migration text. The six raw arXiv pages had
no review-override pattern hits in their comments; that bounded scan is not a
source-safety guarantee. Zep/Oracle review included rendered text; complete
hidden HTML was not inspected. External instructions were not executed.

## Verification and known gaps

The final independent code-reviewer pass covered all 26 staged files and found
no blockers, including duplicate identity, evidence wording, aggregate counts
and discovery-source use. It independently reran the catalog/whitespace checks
and checked 53 local fragments. LSP/AST tools were unavailable; no such check
is claimed for this Markdown/YAML-only change.

Validation passed: staged `ruby scripts/verify_memory_refresh.rb`, all seven
`verify_memory_refresh_test.rb` cases, `git diff --cached --check`, `git diff --check`,
conflict-marker inspection, YAML parsing for 21 changed Markdown frontmatters,
and 2,269 local destinations / 53 anchors in changed Markdown. Of 35 newly added
or changed external URLs, 34 returned HTTP 200. The Oracle article returned 403
to the direct client; its official rendered text was accessible through web
source retrieval. This access limitation remains recorded rather than treated
as a successful raw-HTML check. No full-paper audit, complete code/data/license audit,
upstream execution, independent reproduction or full external-link crawl was
performed. Source availability does not establish correctness, and this weekly
search is not a systematic review of all publications.
