---
title: past.dev
type: product
source: https://past.dev/
date_first_seen: 2026-12-08
last_revised: 2026-12-29
domain: temporal-memory
business_model: hosted memory API
code_available: https://github.com/pastdotdev/benchmarks
license: proprietary service, MIT for the benchmark harness
status: seed
evidence_class: product_behavior
evidence_level: medium
core_claim: Applications can retrieve dated evidence for a reader across multiple sources.
method_summary: A project ingests timestamped data points, derives memories asynchronously and limits reads through audiences.
required_assumptions: Stable source identifiers, application-bound reader identities and explicit audiences on scoped writes.
benchmark_used: BEAM (vendor self-report)
cost_complexity: Metered ingestion and recall, plus application-side identity and deletion tracking.
memory_modules: [ingest-adapter, retriever-reranker, security-privacy]
archive: archives/past-dev-overview.md
---

# past.dev

An application sends timestamped data points to a project. A query can ask what was known at a particular time and return supporting excerpts visible to one reader. The [API overview](https://past.dev/docs/memory-api/overview) describes the workflow. The [source record](archives/past-dev-overview.md) separates the hosted service from the public evaluation harness.

## What survives a correction?

| Operation | Documented effect |
|---|---|
| Add another dated source | The caller can constrain recall by occurrence time and query perspective. Evidence can span several sources. |
| Correct an existing `sourceId` | A changed revision replaces the data point and the memory derived from the prior version. A time filter cannot guarantee access to that superseded content. |
| Resend a restricted data point | Omitting `audience` restores project visibility. The application must preserve the intended audience on each send. |
| Delete one source | Memories supported only by that source leave recall. Other support can keep a memory readable. Physical cleanup may finish later. |

[Replacement, completion and time windows](https://past.dev/docs/memory-api/how-it-works) · [Access control](https://past.dev/docs/memory-api/access-control) · [Deletion contract](https://past.dev/openapi.json)

## Reader identity and evidence

An application binds the reader to the signed-in user. The [account MCP server](https://past.dev/docs/mcp/overview) also allows an identity-free read with console visibility. The end-user server uses the user's identity. These paths need separate permission tests. Source excerpts show selected support and may omit parts of the underlying provenance.

A useful test changes one source while a second source still supports the old value. Compare what each authorized reader sees during processing, after completion and after deletion. The [publisher's BEAM results](../benchmarks/beam.md#baselines-and-reported-results) do not evaluate these guarantees.
