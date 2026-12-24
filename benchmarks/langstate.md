---
title: "LangState: Evaluating What Multilingual Agent Memory Keeps After a Correction"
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
dataset_size: "48 held-out EN/HI/ES source-text episodes plus 48 EN-HI temporal branches from four timelines"
data_nature: "author_constructed multilingual episodes"
metrics: ["updated-fact answer pass", "unchanged-fact answer pass", "all-boundary temporal-branch pass"]
judge_type: "Held-out: automated Claude/Gemini majority; temporal: fixed-reference alias-aware scorer"
code_available: "Experiment code on author request; artifact release announced without a direct URL"
data_available: "Cases, scored outputs and offline verifier announced in v1.0.0; not accessed"
license: "check"
known_limitations: ["Targeted protocol excerpts checked; not a full-paper audit", "No independent reproduction"]
canonical_sources: ["https://arxiv.org/abs/2612.21429"]
confidence: "medium"
memory_modules: ["evaluator-benchmark", "correction"]
last_revised: "2026-12-24"
---

# LangState

LangState tests both corrected facts and preservation of facts that should not
change across 48 held-out English, Hindi and Spanish source-text episodes. A
separate 48-branch English-Hindi probe uses four timelines; each branch must
answer all before/at/after-boundary questions and an unrelated property correctly.
The metric labels above summarize the rubrics rather than naming API fields.
[Protocol, sections 3.1–3.2](https://arxiv.org/pdf/2612.21429)

## Limits

The reader answers in English; the four timelines and one draw per branch do
not establish a general language ranking. The paper announces cases, scored
outputs and an offline verifier as v1.0.0, with experiment code on request;
no direct artifact URL was present in the inspected abstract or availability
section. Artifacts and licenses were not audited; no independent rerun was made.
