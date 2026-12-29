---
title: Remembrance
type: product
source: https://remembrance.dev/docs/remembrancer
source_revision: 093eaa45e92799e52e2018ed5f1323e2b83c8cef
date_first_seen: 2026-12-19
last_revised: 2026-12-29
domain: coding-agent-memory
business_model: public clients and hosted skill registry
code_available: https://github.com/DreamArkInc/remembrance-skills
license: Apache-2.0 client repository, hosted service undisclosed
status: seed
evidence_class: product_behavior
evidence_level: medium
core_claim: Coding agents can reuse procedures across tasks and record working preferences under a defined scope.
method_summary: Host hooks query a registry, retrieve preference snapshots and separate private drafts from shared skill changes.
required_assumptions: A compatible client and service access. Private flows depend on organization settings and authorization.
benchmark_used: none assessed
cost_complexity: Hook latency, network calls, local drafts and hosted review.
memory_modules: [ingest-adapter, retriever-reranker, context-packer, security-privacy]
archive: archives/remembrance-overview.md
---

# Remembrance

A developer can correct an agent's working preferences without changing a procedure shared with other users. Remembrance exposes separate paths for these decisions. The [client source record](archives/remembrance-overview.md) covers Claude Code plugin `0.2.44`.

## Three different updates

| Record | Evidence and limits |
|---|---|
| Shared procedure | The client can query the registry with a redacted task summary and put relevant results into the agent's context. DreamArk describes model review, quality checks and human review for selected changes before a new version is published. [Query path](https://github.com/DreamArkInc/remembrance-skills/blob/093eaa45e92799e52e2018ed5f1323e2b83c8cef/packages/claude-code-plugin/scripts/query-on-prompt.mjs#L386-L429) · [Hosted review policy](https://github.com/DreamArkInc/remembrance-skills/blob/093eaa45e92799e52e2018ed5f1323e2b83c8cef/README.md#L28-L42) |
| Working preference | With organization credentials and a principal session, the hook can submit an explicit correction with one of four scopes (`project`, `member`, `member_runtime` or `installation`). A later prompt can read a project preference snapshot. [Preference write](https://github.com/DreamArkInc/remembrance-skills/blob/093eaa45e92799e52e2018ed5f1323e2b83c8cef/packages/claude-code-plugin/scripts/hook-core.mjs#L14857-L14965) · [Snapshot read](https://github.com/DreamArkInc/remembrance-skills/blob/093eaa45e92799e52e2018ed5f1323e2b83c8cef/packages/claude-code-plugin/scripts/hook-core.mjs#L12915-L12960) |
| Private lesson | With private automation enabled, local capture creates an encrypted draft. Submission to the organization's review queue is a separate operation. A receipt establishes submission, leaving subsequent skill publication to the service. [Draft lifecycle](https://github.com/DreamArkInc/remembrance-skills/blob/093eaa45e92799e52e2018ed5f1323e2b83c8cef/README.md#L46-L77) |

## When a denial persists

A hook that records a host denial parks that draft locally. A client without such a hook can leave an unsent lesson with no record of the denial. After 24 hours without changes, a later eligible session can submit it by default if the destination still matches and other checks pass. The reviewed path excludes drafts explicitly kept by the user and has separate handling for skill drafts. [Timing](https://github.com/DreamArkInc/remembrance-skills/blob/093eaa45e92799e52e2018ed5f1323e2b83c8cef/packages/claude-code-plugin/scripts/hook-core.mjs#L160-L175) · [Eligibility](https://github.com/DreamArkInc/remembrance-skills/blob/093eaa45e92799e52e2018ed5f1323e2b83c8cef/packages/claude-code-plugin/scripts/hook-core.mjs#L10812-L10873)

To assess an integration, check which host observes refusal and whether the same draft stays local after a session restart. Audit the published skill version separately. The hosted verifier, actual delivery and reuse rates remain unverified.
