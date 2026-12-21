---
title: "Losing Track of Sources: Revocation Error Benchmark"
benchmark_id: "losing-track-of-sources"
name: "Losing Track of Sources"
aliases: ["Losing Track of Sources"]
status: "seed"
origin_type: "paper_origin"
origin_source: "https://arxiv.org/abs/2612.28144"
first_public_date: "2026-12-17"
domain: "source_revocation"
modality: "text"
task_grain: "revocation_case"
capability_axes: ["revocation", "over_retention", "support_set"]
dataset_size: "40 source-revocation cases"
data_nature: "author_constructed revocation cases"
metrics: ["revocation_error", "residual_support"]
judge_type: "check"
code_available: "check"
data_available: "check"
license: "check"
known_limitations: ["Affiliated evaluation", "Abstract-level protocol", "No independent reproduction"]
canonical_sources: ["https://arxiv.org/abs/2612.28144"]
confidence: "medium"
memory_modules: ["evaluator-benchmark", "provenance", "forgetting"]
last_revised: "2026-12-21"
---

# Losing Track of Sources

The protocol tests whether revoking a source removes its derived memory without
turning valid evidence into over-redaction. It compares Graphiti, Mem0 and
Cognee and highlights support-set metadata as a control worth auditing.
[Primary paper](https://arxiv.org/abs/2612.28144)

## Limits

This is paper-origin, affiliated evidence. Exact harness details, data and
independent reruns remain open.
