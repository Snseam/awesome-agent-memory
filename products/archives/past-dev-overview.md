---
title: past.dev API and vendor evaluation sources
source: https://past.dev/docs/memory-api/overview
date: 2026-12-29
type: authored-source-summary
---

# past.dev source record

[#51](https://github.com/Snseam/awesome-agent-memory/issues/51) was submitted on behalf of the past.dev team. The [product note](../past-dev.md) uses the documentation available on December 29. The [connector list](https://past.dev/docs/memory-api/connectors) includes automation apps, framework packages and coding-agent plugins. The submission's broad connector limitation needs to be checked for the particular data source and integration.

## Service contract

The [ingestion guide](https://past.dev/docs/memory-api/sending-data) distinguishes a correction under the same source ID from a new observation. The [access guide](https://past.dev/docs/memory-api/access-control) describes audience reset on a resend. The [OpenAPI document](https://past.dev/openapi.json) identifies itself as Memory API 1.0.0. In the inspected copy (SHA-256 `5d4e4e9be289ad731a1826948ac7519bd298fe55243aebeda64398cee6d5ffe3`), the single-source delete response accepts work for background purge. Evidence excerpts can be partial. Live access control, purge completion and provider retention were outside the review.

## BEAM evidence

The [MIT license](https://github.com/pastdotdev/benchmarks/blob/6c754d56ea9dea3669b15fbc620c0be15887a62b/LICENSE) covers the public harness. Its [published results](https://github.com/pastdotdev/benchmarks/blob/6c754d56ea9dea3669b15fbc620c0be15887a62b/beam/README.md#L10-L36) are vendor evidence. The four September 29 summaries name the same answer and judge model, `openai/gpt-5.6-luna`. The 10M split uses a different dataset revision from the other three.

| Split | Questions | Reported micro-average |
|---|---:|---:|
| [100K](https://github.com/pastdotdev/benchmarks/blob/6c754d56ea9dea3669b15fbc620c0be15887a62b/beam/results/100k/summary.json) | 400 | 92.08% |
| [500K](https://github.com/pastdotdev/benchmarks/blob/6c754d56ea9dea3669b15fbc620c0be15887a62b/beam/results/500k/summary.json) | 700 | 89.63% |
| [1M](https://github.com/pastdotdev/benchmarks/blob/6c754d56ea9dea3669b15fbc620c0be15887a62b/beam/results/1m/summary.json) | 700 | 90.65% |
| [10M](https://github.com/pastdotdev/benchmarks/blob/6c754d56ea9dea3669b15fbc620c0be15887a62b/beam/results/10m/summary.json) | 200 | 85.03% |

Within each split, weighting the category means by their question counts recovers the published micro-average to the displayed precision. This checks summary arithmetic only. Retrieval, generation and judging were not rerun. The [ledger](../../benchmarks/claims/claims.yaml) records one vendor event, `past-dev-beam-2026-09`, for this results document.
