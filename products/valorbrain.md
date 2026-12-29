---
title: ValorBrain
type: product
source: https://valorbrain.com.br/
source_revision: 09a768923d6703ba19d1652f9f3a49132797d341
date_first_seen: 2026-12-07
last_revised: 2026-12-29
domain: team-memory
business_model: hosted memory service
code_available: https://github.com/ValorBrain/valorbrain-cli
license: MIT for the public CLI, hosted engine outside that license
status: seed
evidence_class: product_behavior
evidence_level: medium
core_claim: A team can keep a dated fact separate from the documents explaining it.
method_summary: Keyed snapshots carry authority and effective dates. Corrections and usage feedback have separate paths.
required_assumptions: A workspace with appropriate grants, an agreed fact key and a known approval policy.
benchmark_used: none assessed
cost_complexity: Hosted storage, client calls and human review of disputed updates.
memory_modules: [ingest-adapter, retriever-reranker, security-privacy]
archive: archives/valorbrain-overview.md
---

# ValorBrain

Suppose a team changes its retry limit. An older design document can still be the best text match. ValorBrain documents two ways to preserve the decision. A dated fact holds the applicable value. A separate record explains the choice. [Team memory guide](https://github.com/ValorBrain/valorbrain-docs/blob/09a768923d6703ba19d1652f9f3a49132797d341/content/docs/en/guides/shared-memory-for-multi-agent-mcp-teams.mdx#L36-L40) · [Source record](archives/valorbrain-overview.md)

## Who can change the answer?

- **Recall.** A lookup by key and date returns the latest eligible snapshot. The documented order is human, designated, import, then agent. A conflicting prose result yields to the keyed fact. [Correctability](https://docs.valorbrain.com.br/en/docs/concepts/correctability)
- **Update.** Under the documented default, an agent proposing a different value for a human-held key creates a pending proposal. The service distinguishes an instruction matched to a recorded human turn from one relayed by an agent. Rejecting unverified orders requires a workspace setting. Separately configured keys for measured facts can accept newer supporting evidence automatically. [Governance policy](https://github.com/ValorBrain/valorbrain-docs/blob/09a768923d6703ba19d1652f9f3a49132797d341/content/docs/en/guides/agent-governance-checklist.mdx#L55-L72)
- **Audit.** A client can declare which records it used and flag a correction. The correction operation can affect stale prose. Reversing that demotion leaves the keyed fact in place. The CLI describes its forget operation as a soft deletion from search. [Tool semantics](https://docs.valorbrain.com.br/en/docs/mcp/tools) · [CLI operations](https://github.com/ValorBrain/valorbrain-cli/blob/9e62e8775831bdc97a6bc8db0975d62a54dcc480/README.md#L137-L143)

## What to verify

Read the same key from a fresh session before and after an approval. Record the effective fact, the supporting document and the pending proposal separately. A usage receipt alone cannot establish which value a later agent used. Server enforcement and erasure were outside this source review.

The optional connector can transmit prompts on supported hosts. Full transcript upload has a separate opt-in. [Host-specific data flow](https://docs.valorbrain.com.br/en/docs/concepts/what-leaves-your-machine)
