---
title: "A Write-Path Reconciliation Leak in Shared Agent Memory"
arxiv_id: "2612.12108"
source: arXiv:2612.12108v1
date: 2026-12-07
domain: memory
evidence_class: primary_paper
code_available: check
status: seed
last_revised: 2026-12-14
urls:
  - https://arxiv.org/abs/2612.12108
---

# A Write-Path Reconciliation Leak in Shared Agent Memory

The authors study a constructed shared Mem0 2.2.1 pool with per-user read gating
that deliberately omits Mem0's native per-user ID. In this setup, the write-time
extractor can retrieve another user's record and reflect its value into a record
owned by the writer. They report that owner-scoping the extractor's context
closes this value-leak path while preserving legitimate updates.

**Maintainer inference:** enforce authorization before constructing reconciliation
context, in addition to filtering subsequent reads.

This abstract-level seed does not establish a leak in default Mem0 deployments.
Results depend on the constructed namespace, stored identifiers and extractor
model. Full-paper review, affected configuration validation, code/license checks
and independent reproduction remain open.

[Primary abstract](https://arxiv.org/abs/2612.12108)
