# Agent Memory: a learning path and evidence atlas

For readers with basic Python who are new to agent memory. Complete chapter text is currently in Chinese; this is an English orientation, not a complete translation.

Start with the [course index](README.md) and [setup](00-setup.md). Twelve core lessons develop an external-memory system: persistence, retrieval, temporal updates, forgetting, provenance and evaluation. Two advanced lessons cover representation mechanisms and research reproduction.

```bash
python -m labs.memorylab run 01 --output /tmp/memorylab-01
python -m labs.memorylab run all --output /tmp/memorylab-all
python -m unittest discover -s labs/memorylab/tests -v
```

Run from the repository root with Python 3.10+. The core uses only the standard library, synthetic fixtures and deterministic algorithms. No API key, GPU or network is required. These are teaching-mechanism records, not LLM performance measurements or official benchmark reproductions.

Each lesson asks learners to predict, inspect a baseline, change one mechanism, test a new case and explain limits. Passing reference tests is not evidence of learner mastery. See the [rubric](rubric.md) and [verification record](verification.md).

The [research atlas](../research-atlas/README.md) links questions, source-located claims, comparison conditions and open hypotheses. Its [structured evidence](../../evidence/README.md) shares concepts with the [curriculum](curriculum.json). Read provenance and status before using claims in AI-generated answers.

Maintainers and facilitators can use the Chinese [pilot kit](pilot/README.md), the offline [evidence navigator](../../evidence/README.md), and the [remaining-work checklist](../next-steps.md). These materials do not establish learner or real-model outcomes.
