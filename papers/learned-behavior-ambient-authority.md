---
title: "Learned Behavior as Ambient Authority: Confining Cross-Context Disclosure Drift in Self-Evolving LLM Agents"
arxiv_id: "2612.07857"
source: arXiv:2612.07857v2
date: 2026-12-04
domain: memory-security
evidence_class: primary_paper
code_available: true
license: MIT (code)
status: seed
last_revised: 2026-12-28
urls:
  - https://arxiv.org/abs/2612.07857
  - https://github.com/yagobski/EvoPrivacy
---

# Learned Behavior as Ambient Authority: Confining Cross-Context Disclosure Drift in Self-Evolving LLM Agents

Author-submitted seed. The authors study self-evolving agents that write
procedures and memory notes from their own interactions and reuse them on
later requests. Because nothing restricts a lesson learned in one
authorization context to that context, learned behavior acts as ambient
authority. With no attacker, no poisoned data, and feedback rewarding task
completion only, they report that six generations of learning multiplied
policy-denied cross-context releases by 1.7–3.2× across six open models
(7B–32B), with 59–79% of the final increase already present after the first
consolidation into memory notes.

The proposed mechanism, policy-key confinement, binds each learned artifact
to the policy key of its source episode (authenticated role, declared
purpose, consent state), derives labels by intersection, and filters by
label before ranking. The authors report confined agents matched the
pre-learning agent in all 3,672 comparisons outside learned keys, at a cost
of 2–8 points of raw task completion from giving up cross-context transfer.

**Maintainer inference to check:** scope labels on learned artifacts need
enforcement at selection time, not only recording at write time, if
authorization boundaries are to survive consolidation.

This is an abstract-level, author-reported seed, not independent
reproduction. Full-paper review of the learning lineages, task construction,
model coverage, and the MIMIC-IV / PKDD'99 follow-up runs remains open, as
does any check of the released code beyond its stated MIT license.

[Primary abstract](https://arxiv.org/abs/2612.07857) · [Code](https://github.com/yagobski/EvoPrivacy)
