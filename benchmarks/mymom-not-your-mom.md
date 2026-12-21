---
title: "My Mom Is Not Your Mom: False-Merge Benchmark"
benchmark_id: "mymom-not-your-mom"
name: "My Mom Is Not Your Mom"
aliases: ["My Mom Is Not Your Mom"]
status: "seed"
origin_type: "paper_origin"
origin_source: "https://arxiv.org/abs/2612.25673"
first_public_date: "2026-12-16"
domain: "context_dependent_reference"
modality: "text"
task_grain: "paired_two_speaker_histories"
capability_axes: ["scope", "speaker_isolation", "false_merge"]
dataset_size: "120 paired histories"
data_nature: "preregistered synthetic dialogue pairs"
metrics: ["false_merge_rate"]
judge_type: "check"
code_available: "Apache-2.0 repository"
data_available: "CC-BY-4.0 generated data; audits open"
license: "mixed; verify artifacts"
known_limitations: ["Wording-change confound noted by authors", "No independent reproduction"]
canonical_sources: ["https://arxiv.org/abs/2612.25673", "https://github.com/jarkeeper/my-mom-is-not-your-mom"]
confidence: "medium"
memory_modules: ["evaluator-benchmark", "scope-isolation"]
last_revised: "2026-12-21"
---

# My Mom Is Not Your Mom

The protocol pairs histories for two speakers whose references look similar but
should remain separate. It measures false merges in memory systems and is a
focused test of scope and identity isolation. [Primary paper](https://arxiv.org/abs/2612.25673)

## Limits

The linked repository records two open audits and a wording-change confound.
Origin-only evidence is retained; product rates are not entered as comparable
leaderboard scores.
