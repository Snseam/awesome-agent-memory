---
title: "DejaVuBench: Do Agents Learn from Experience over Ultra-Long Horizons?"
benchmark_id: "dejavubench"
name: "DejaVuBench"
aliases:
  - DejaVuBench
status: "seed"
origin_type: "paper_origin"
origin_source: "https://arxiv.org/abs/2612.10884"
first_public_date: "2026-12-07"
domain: "experience_transfer_over_long_task_streams"
modality: "text/tool"
task_grain: "task_stream_and_repeated_task_attempt"
capability_axes: ["continual_learning", "self_improvement", "policy_change", "seed_variability"]
dataset_size: "Six task suites; exact task counts require full protocol review"
data_nature: "author_constructed_agent_memory_tasks"
metrics: ["task_success", "exploration_cost", "cross_seed_variability"]
judge_type: "check"
code_available: "announced for future release on inspected arXiv page"
data_available: "announced for future release on inspected arXiv page"
license: "check"
known_limitations: ["Code and tasks are announced for future release; exact task counts, judges, licenses and released artifacts were not audited.", "Abstract-level protocol note; no independent reproduction"]
canonical_sources: ["https://arxiv.org/abs/2612.10884"]
confidence: "medium"
memory_modules: ["evaluator-benchmark"]
last_revised: "2026-12-14"
---

# DejaVuBench

## Protocol and evidence

The authors distinguish transfer across related task streams from repeated attempts at one task. Six suites include policy changes and irrelevant interruptions. The abstract compares in-context and external memory and reports unstable benefits across evaluated settings. This does not establish that all memory systems fail. [Primary paper](https://arxiv.org/abs/2612.10884)

## Limits

Code and tasks are announced for future release; exact task counts, judges, licenses and released artifacts were not audited. Origin-only ledger entry; no scores or independent performance claims are promoted.

## Decision relevance

**Maintainer inference.** Measure variability across seeds and compare repeated attempts with independent sampling before attributing gains to memory.
