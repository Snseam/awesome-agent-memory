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
dataset_size: "300 labelled synthetic targets; 218 non-clinical headline subset; 24 live Letta targets"
data_nature: "author_constructed_forgetting_cases"
metrics: ["leak rate", "protected records deleted", "deletion requests with collateral", "records deleted per target", "labelled-necessary deletions missed", "adversary calls per target"]
judge_type: "check"
code_available: "linked; not audited"
data_available: "check"
license: "check"
known_limitations: ["Targeted protocol excerpts checked; not a full-paper audit", "No independent reproduction"]
canonical_sources: ["https://arxiv.org/abs/2612.21492", "https://github.com/SalmanAlfarisi5/uproot-aaai27"]
confidence: "medium"
memory_modules: ["evaluator-benchmark", "forgetting"]
last_revised: "2026-12-24"
---

# Uproot

Uproot tests whether a supposedly forgotten fact can be re-derived through
alternate graph or server paths. It is useful for separating retrieval-level
cleanliness from deletion completeness. [Primary paper](https://arxiv.org/abs/2612.21492)

## Limits

[Section 5](https://arxiv.org/html/2612.21492v1#S5) defines the measures
summarized above; a separate native-deletion audit covers Mem0 graph and Graphiti.
Failure to recover a fact under the tested adversary does not prove erasure
(section 7). Backend controls and artifact licenses still need a full review.
No independent rerun is promoted.
