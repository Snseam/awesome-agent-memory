---
title: "Mem-∞: Test-time Evolving Memory Embedding Models"
arxiv_id: "2612.05129"
source: arXiv:2612.05129v1
date: 2026-12-03
domain: memory
benchmark_used: [LoCoMo, BEAM-1M, HaluMem-Medium]
evidence_class: primary_paper
code_available: check
status: seed
last_revised: 2026-12-14
urls:
  - https://arxiv.org/abs/2612.05129
---

# Mem-∞: Test-time Evolving Memory Embedding Models

Mem-∞ uses a learned updater to accumulate experience into an associative state
that changes a memory generator through low-rank coupling. The generator
produces a query-time memory embedding for evidence retrieval. Training combines
contrastive evidence supervision and replay with embedding-space reinforcement
learning.

**Maintainer inference:** evolving retrieval embeddings offer a comparison point
for manually designed external memory maintenance pipelines.

This December 3 paper is a recovery-window seed, not a December 14 publication.
Comparisons with memory products and the EverOS integration are author-reported,
not independent product evaluations. Full-paper review, affiliations and
evaluation setup, code/license inspection and reproduction remain open.

[Primary abstract](https://arxiv.org/abs/2612.05129)
