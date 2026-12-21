---
title: "Uproot: Re-Derivation Routes for Fact Forgetting"
benchmark_id: "uproot"
name: "Uproot"
aliases: [Uproot]
status: "seed"
origin_type: "paper_origin"
origin_source: "https://arxiv.org/abs/2612.21492"
first_public_date: "2026-12-14"
domain: "forgetting_and_rederivation"
modality: "text/tool"
task_grain: "fact_forgetting_audit"
capability_axes: ["deletion", "rederivation", "residual_retrieval"]
dataset_size: "Requires full protocol review"
data_nature: "author_constructed_forgetting_cases"
metrics: ["forgotten_fact_recovery", "route_coverage"]
judge_type: "check"
code_available: "linked; not audited"
data_available: "check"
license: "check"
known_limitations: ["Abstract-level protocol note", "No independent reproduction"]
canonical_sources: ["https://arxiv.org/abs/2612.21492", "https://github.com/SalmanAlfarisi5/uproot-aaai27"]
confidence: "medium"
memory_modules: ["evaluator-benchmark", "forgetting"]
last_revised: "2026-12-21"
---

# Uproot

Uproot tests whether a supposedly forgotten fact can be re-derived through
alternate graph or server paths. It is useful for separating retrieval-level
cleanliness from deletion completeness. [Primary paper](https://arxiv.org/abs/2612.21492)

## Limits

The abstract does not establish exact task counts, backend controls or license
coverage. No independent rerun is promoted.
