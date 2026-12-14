---
title: "DC-Bench: Does Agent Memory Keep What Decisions Depend On?"
benchmark_id: "dc-bench"
name: "DC-Bench"
aliases:
  - DC-Bench
status: "seed"
origin_type: "paper_origin"
origin_source: "https://arxiv.org/abs/2612.01503"
first_public_date: "2026-12-01"
domain: "decision_critical_memory"
modality: "text/tool"
task_grain: "counterfactual_trajectory_pair"
capability_axes: ["information_recoverability", "decision_use", "paired_accuracy"]
dataset_size: "800 trajectory pairs across eight domains, per primary abstract"
data_nature: "author_constructed_agent_memory_tasks"
metrics: ["L1_paired_accuracy", "L2_paired_accuracy"]
judge_type: "check"
code_available: "check"
data_available: "check"
license: "check"
known_limitations: ["Project-page code and dataset links were observed but their contents, licenses and executable controls were not audited.", "Abstract-level protocol note; no independent reproduction"]
canonical_sources: ["https://arxiv.org/abs/2612.01503"]
confidence: "medium"
memory_modules: ["evaluator-benchmark"]
last_revised: "2026-12-14"
---

# DC-Bench

## Protocol and evidence

Each trajectory pair keeps the task and current observation fixed while changing earlier information and the correct next action. L1 tests recoverability through a fixed reader; L2 tests action selection through a fixed policy. Both members must be correct for paired credit. The authors also introduce DC-Ledger; its comparisons remain author-affiliated results. [Primary paper](https://arxiv.org/abs/2612.01503)

## Limits

Project-page code and dataset links were observed but their contents, licenses and executable controls were not audited. Origin-only ledger entry; no scores or independent performance claims are promoted.

## Decision relevance

**Maintainer inference.** Separate recoverable facts from facts that actually change a downstream action; retain paired controls.
