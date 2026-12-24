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
metrics: ["residue", "leak", "over_redaction"]
judge_type: "check"
code_available: "check"
data_available: "check"
license: "check"
known_limitations: ["Paper-author evaluation", "Targeted protocol excerpts checked; not a full-paper audit", "No independent reproduction"]
canonical_sources: ["https://arxiv.org/abs/2612.28144"]
confidence: "medium"
memory_modules: ["evaluator-benchmark", "provenance", "forgetting"]
last_revised: "2026-12-24"
---

# Losing Track of Sources

The protocol tests whether revoking a source removes its derived memory without
turning valid evidence into over-redaction. It compares Graphiti, Mem0 and
Cognee and highlights support-set metadata as a control worth auditing.
[Primary paper](https://arxiv.org/abs/2612.28144)

## Limits

[Section 3.3](https://arxiv.org/html/2612.28144v1#S3.SS3) distinguishes
stored, retrieved and asserted residue; it does not test external actions.
Section 3.5 evaluates Graphiti 0.29.3, Mem0 2.0.18 and Cognee 1.5.2, so findings
cannot be transferred to the newer releases in this weekly radar.

This is a paper-author evaluation. A relationship to the evaluated vendors
was not established. The harness, artifacts and independent reruns remain open.
