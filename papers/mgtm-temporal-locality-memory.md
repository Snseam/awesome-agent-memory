---
title: "Multi-Granular Tree Memory: Preserving Temporal Locality for Long-Term Conversational Agents"
arxiv_id: "2612.14626"
source: arXiv:2612.14626v1
date: 2026-12-09
domain: memory
evidence_class: primary_paper
code_available: check
status: seed
last_revised: 2026-12-14
urls:
  - https://arxiv.org/abs/2612.14626
---

# Multi-Granular Tree Memory: Preserving Temporal Locality for Long-Term Conversational Agents

MGTM partitions interaction history into disjoint adjacent write units. Each is
processed once into a parent summary and atomic child facts. At retrieval time,
a summary hit contributes its children to the candidate pool, while dense and
BM25 retrieval supply evidence across units. The authors motivate this design
with repeated write costs and lost temporal locality in atomize-then-reconnect
pipelines.

**Maintainer inference:** compare event-preserving ingestion against independent
fact extraction before adding a complex global memory graph.

This is an abstract-level seed. The reported cost and judge-score comparisons
are author evidence; benchmark identities, configurations, full paper,
code/license and independent reproduction remain unchecked.

[Primary abstract](https://arxiv.org/abs/2612.14626)
