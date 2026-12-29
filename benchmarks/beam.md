---
title: BEAM — million-token long-term memory scale benchmark
benchmark_id: beam
name: BEAM
aliases:
  - BEAM (100K)
  - BEAM (500K)
  - BEAM (1M)
  - BEAM (10M)
status: candidate
origin_type: paper_origin
origin_source: ../papers/stubs/beyond-a-million-tokens-benchmarking-and-enhancing-long.md
first_public_date: 2025-10-31
domain: long_scale_memory
modality: text
task_grain: qa
capability_axes:
  - long_scale_recall
  - temporal_reasoning
  - scale_degradation
dataset_size:
  token_scale: "100K / 500K / 1M / 10M variants reported in product claims"
data_nature: check
metrics:
  - score
  - tokens_per_query
judge_type: check
code_available: yes
data_available: yes
license: MIT code; CC BY-SA 4.0 benchmark datasets
known_limitations:
  - source repo and dataset availability verified, but protocol/results still need full source-note upgrade
canonical_sources:
  - ../papers/stubs/beyond-a-million-tokens-benchmarking-and-enhancing-long.md
  - ../products/mem0.md
  - ../products/archives/past-dev-overview.md
implementation_sources:
  - https://github.com/mohammadtavakoli78/BEAM
dataset_sources:
  - https://huggingface.co/datasets/Mohammadta/BEAM
  - https://huggingface.co/datasets/Mohammadta/BEAM-10M
confidence: medium
memory_modules:
  - evaluator-benchmark
  - context-packer
last_revised: 2026-12-29
---

# BEAM

## What It Measures

[BEAM](https://arxiv.org/abs/2510.27246) tests memory over long conversations.
The catalog tracks how vendors use different input scales while the underlying
protocol awaits full review.

## Dataset / Scale

Mem0 reports 1M and 10M variants. The past.dev summaries also cover 100K and
500K. The official BEAM repository and Hugging Face datasets are logged as
canonical source links, but the benchmark source note must still be upgraded
before BEAM supports ImpactReport-grade conclusions.

## Protocol

The [past.dev harness](https://github.com/pastdotdev/benchmarks/blob/6c754d56ea9dea3669b15fbc620c0be15887a62b/beam/README.md#L3-L8)
ingests conversations and waits for processing before asking questions.
Alignment of prompts, judges and dataset revisions across vendors remains
unverified.

## Metrics and Judging

Mem0 reports absolute scores and tokens per query. The past.dev harness
reports per-split micro-averages and names the same model for answering
and judging. Mem0 judge details need source verification.

## Baselines and Reported Results

The [ledger](claims/claims.yaml) has three rows from two vendor reports.
Two earlier rows split the [same Mem0 report](../products/archives/mem0-blog-state-of-2026.md)
by context size. The [past.dev report](../products/archives/past-dev-overview.md#beam-evidence)
covers four splits in one row. We checked the arithmetic of its saved category
means. Neither report has an independent rerun here.

## Validity / Contamination / License Caveats

BEAM remains candidate quality until the source paper and benchmark protocol are
normalized. Code is MIT-licensed and the logged Hugging Face dataset cards state
CC BY-SA 4.0, but score claims remain non-independent unless backed by a
separate reproduction.

## Comparability Notes

BEAM is useful as a scale-stress placeholder, not yet as a normalized ranking
surface.

## Related Papers

- [`../papers/stubs/beyond-a-million-tokens-benchmarking-and-enhancing-long.md`](../papers/stubs/beyond-a-million-tokens-benchmarking-and-enhancing-long.md)

## Related Products

- [`../products/mem0.md`](../products/mem0.md)
- [past.dev](../products/past-dev.md)

## Impact Use

- Ready for ImpactReport: no
- Recommended use: backlog item for million-token memory scale evaluation.
