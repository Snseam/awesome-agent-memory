---
title: "Remnant — origin protocol"
benchmark_id: "remnant"
name: "Remnant"
aliases: ["Remnant"]
status: "seed"
origin_type: "paper_origin"
origin_source: "https://arxiv.org/abs/2612.41075"
first_public_date: "2026-12-24"
domain: "deletion_residue"
modality: "text"
task_grain: "synthetic_user_deletion"
capability_axes: ["deletion", "lineage", "independent_support"]
dataset_size: "200 fictional users; one 27B model"
data_nature: "author_constructed synthetic cases"
metrics: ["target-value recovery", "residual copies"]
judge_type: "Target-value recovery under a best-guess reader"
code_available: "Promised; release not verified"
data_available: "Promised; release not verified"
license: "check"
known_limitations: ["Selected protocol sections only", "No artifact audit or independent reproduction"]
canonical_sources: ["https://arxiv.org/abs/2612.41075"]
confidence: "medium"
memory_modules: ["evaluator-benchmark", "policy-privacy"]
last_revised: "2026-12-28"
---

# Remnant

Remnant is the audit introduced in [Decomposing the Residue of Deletion Requests](../papers/remnant-deletion-residue.md), not an additional paper. It holds independent support under experimental control and distinguishes copy, lineage and inferential residue.

The synthetic landmark-to-city setup deliberately makes retained evidence highly revealing. Small stores, one model and a reader told to guess limit generalization; recovery is not deployed-product prevalence. Full and empty stores provide controls. [Method and limitations](https://arxiv.org/html/2612.41075v1#S3)

This is an origin-protocol seed. The promised code/results remain an artifact watchlist item; no execution or independent rerun was performed.
