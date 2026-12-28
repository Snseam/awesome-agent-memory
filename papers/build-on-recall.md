---
title: "Build on Recall: Query-reusable Just-in-Time Construction for On-Device Agent Memory"
arxiv_id: "2612.21580"
source: arXiv:2612.21580v1
date: 2026-12-14
domain: memory
benchmark_used: ["LoCoMo", "LifeBench", "MemoryAgentBench"]
evidence_class: primary_paper
code_available: "not audited"
status: seed
last_revised: 2026-12-28
urls:
  - https://arxiv.org/abs/2612.21580
---

# Build on Recall: Query-reusable Just-in-Time Construction for On-Device Agent Memory

Build on Recall stores raw history, constructs memory when queries activate regions, and retains constructed entries for later reuse. Hybrid retrieval preserves access to raw evidence. Prefix-aligned answering and construction enable cache reuse.

Selected [method and evaluation sections](https://arxiv.org/html/2612.21580v1#S3) establish an **add-only** implementation, not deletion or conflict-resolution guarantees. Savings depend on access patterns: Table 3 reports higher total tokens for Async than Eager on LoCoMo. No universal cost reduction is inferred.

This December 14 paper is a backfill from the [December 21 watchlist](../docs/memory-radar-2026-12-21.md). The [pinned README](https://github.com/N-E-E/Build-On-Recall/blob/f0a5bab8b00d14aed5aefbc5a140bf964a6ea1ce/README.md) lists five experiment profiles; it does not establish complete coverage of every paper result. No code execution, full artifact/license audit or independent rerun was performed.

[Primary source](https://arxiv.org/abs/2612.21580)
