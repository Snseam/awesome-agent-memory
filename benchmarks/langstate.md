---
title: "LangState: Multilingual Correction Retention"
benchmark_id: "langstate"
name: "LangState"
aliases: ["LangState"]
status: "seed"
origin_type: "paper_origin"
origin_source: "https://arxiv.org/abs/2612.21429"
first_public_date: "2026-12-14"
domain: "multilingual_correction_retention"
modality: "text"
task_grain: "held_out_correction_episode"
capability_axes: ["correction", "multilingual", "supersession"]
dataset_size: "48 held-out episodes across English, Hindi and Spanish"
data_nature: "author_constructed multilingual episodes"
metrics: ["correction_retention", "stale_answer_rate"]
judge_type: "check"
code_available: "linked from paper; verify"
data_available: "check"
license: "check"
known_limitations: ["Abstract-level protocol", "No independent reproduction"]
canonical_sources: ["https://arxiv.org/abs/2612.21429"]
confidence: "medium"
memory_modules: ["evaluator-benchmark", "correction"]
last_revised: "2026-12-21"
---

# LangState

LangState evaluates whether an agent keeps a correction across held-out English,
Hindi and Spanish episodes. It compares memory systems under correction rather
than measuring retrieval relevance alone. [Primary paper](https://arxiv.org/abs/2612.21429)

## Limits

The paper page links the cases and scorer, but artifact contents and licenses
were not audited. No independent reproduction is promoted.
