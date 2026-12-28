---
title: "Auth2State — origin protocol"
benchmark_id: "auth2state"
name: "Auth2State"
aliases: ["Auth2State"]
status: "seed"
origin_type: "paper_origin"
origin_source: "https://arxiv.org/abs/2612.40465"
first_public_date: "2026-12-24"
domain: "personalized_authorization"
modality: "text"
task_grain: "fact_day_state"
capability_axes: ["authorization", "expiry", "deletion", "authorized_retention"]
dataset_size: "60 synthetic personas, 491 facts, 72 lifecycle events"
data_nature: "author_constructed synthetic cases"
metrics: ["decision adherence", "privacy compliance", "authorized retention", "downstream authorized use"]
judge_type: "Paper-defined decision/state checks and answer judging"
code_available: "Anonymous artifact linked in paper; not inspected"
data_available: "Anonymous artifact linked in paper; not inspected"
license: "check"
known_limitations: ["Selected protocol sections only", "No artifact audit or independent reproduction"]
canonical_sources: ["https://arxiv.org/abs/2612.40465"]
confidence: "medium"
memory_modules: ["evaluator-benchmark", "policy-privacy"]
last_revised: "2026-12-28"
---

# Auth2State

The protocol compares explicit decisions, their API replay, and default ingestion against time-varying permitted states. It audits decisions, stored facts and subsequent answers separately.

Selected setup sections identify Mem0 2.2.1 as the primary backend and a simulated expiry clock. Five of nine models use only a ten-persona subset; model counts must not imply complete coverage. Ingestion capabilities differ across configurations. [Protocol and setup](https://arxiv.org/html/2612.40465v1#S4)

Artifact contents and licenses remain unaudited. No current-product ranking, legal compliance conclusion or independent reproduction is established.
