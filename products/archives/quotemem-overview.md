---
title: QuoteMem 0.6.9 history and forgetting sources
source: https://github.com/QuoteMem/QuoteMem/releases/tag/v0.6.9
date: 2026-12-29
type: authored-source-summary
source_revision: 32ac2d8c44694619792badbc325e277f3f600e90
---

# QuoteMem source record

The author disclosed AI assistance in [#60](https://github.com/Snseam/awesome-agent-memory/issues/60). The [December 27 release](https://github.com/QuoteMem/QuoteMem/releases/tag/v0.6.9) points to `32ac2d8c`. The [submitted revision](https://github.com/QuoteMem/QuoteMem/compare/32ac2d8c44694619792badbc325e277f3f600e90...24c99ea2991ec6ae8a21aabd351413a3d4922840) is one commit later and changes a README illustration. The [product note](../quotemem.md) uses tagged sources under the [repository license](https://github.com/QuoteMem/QuoteMem/blob/32ac2d8c44694619792badbc325e277f3f600e90/LICENSE).

The [history reader](https://github.com/QuoteMem/QuoteMem/blob/32ac2d8c44694619792badbc325e277f3f600e90/src/quotemem/publication/history.py#L1-L24) describes revision and replacement links. The [remainder logic](https://github.com/QuoteMem/QuoteMem/blob/32ac2d8c44694619792badbc325e277f3f600e90/src/quotemem/core/forget_remainder.py#L1-L31) describes how withheld spans affect readable text. The [documented limits](https://github.com/QuoteMem/QuoteMem/blob/32ac2d8c44694619792badbc325e277f3f600e90/docs/forgetting.md#L561-L576) include missed copies and collateral removal.

The [Codex adapter](https://github.com/QuoteMem/QuoteMem/blob/32ac2d8c44694619792badbc325e277f3f600e90/integrations/codex/README.md#L3-L17) and [Claude Code adapter](https://github.com/QuoteMem/QuoteMem/blob/32ac2d8c44694619792badbc325e277f3f600e90/integrations/claude-code/README.md#L3-L18) document background capture and recall. The [provider disclosure](https://github.com/QuoteMem/QuoteMem/blob/32ac2d8c44694619792badbc325e277f3f600e90/README.md#L261-L276) says configured models can receive relevant text even with local storage. Automatic masking can miss sensitive data. No binaries were installed and no model requests, partial deletions or restore scenarios were exercised.
