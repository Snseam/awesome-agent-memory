---
title: QuoteMem
type: product
source: https://github.com/QuoteMem/QuoteMem
source_revision: 32ac2d8c44694619792badbc325e277f3f600e90
date_first_seen: 2026-12-28
last_revised: 2026-12-29
domain: personal-workflow-memory
business_model: OSS local service and agent integrations
code_available: https://github.com/QuoteMem/QuoteMem
license: MIT
status: seed
evidence_class: product_behavior
evidence_level: medium
core_claim: A user can inspect a memory's original wording and see how a correction changed it.
method_summary: Local records reference quote spans. The history view combines revisions and linked replacements subject to scope and readability checks.
required_assumptions: Configured service, appropriate user scope and model access for model-assisted paths.
benchmark_used: none assessed
cost_complexity: Local history and indexes, plus provider calls for extraction and review.
memory_modules: [ingest-adapter, memorydiff-generator, security-privacy]
archive: archives/quotemem-overview.md
---

# QuoteMem

QuoteMem keeps a statement and a quotation from the message that supports it. Several tools can share a local store. The default uses one main user across tools, so deployments with separate readers need explicit multi-user configuration. [Source record](archives/quotemem-overview.md) · [User and dataset scope](https://github.com/QuoteMem/QuoteMem/blob/32ac2d8c44694619792badbc325e277f3f600e90/docs/agents.md#L5-L16)

## Correction and history

A revision can change wording within the same memory. An update or correction can also create a new memory linked to a predecessor. The history reader joins both paths, checks each record's scope and can redact content while retaining revision metadata. [History model](https://github.com/QuoteMem/QuoteMem/blob/32ac2d8c44694619792badbc325e277f3f600e90/src/quotemem/publication/history.py#L1-L24) · [Examples](https://github.com/QuoteMem/QuoteMem/blob/32ac2d8c44694619792badbc325e277f3f600e90/README.md#L117-L141)

## What a forget request can leave behind

Two facts may share a sentence. A surviving memory can have a shortened quote or a notice that words were removed. The publisher also documents a case where another memory still needs the whole quote. A by-ID operation can leave unchecked passages. [Shared text](https://github.com/QuoteMem/QuoteMem/blob/32ac2d8c44694619792badbc325e277f3f600e90/docs/forgetting.md#L6-L20) · [ID-based removal](https://github.com/QuoteMem/QuoteMem/blob/32ac2d8c44694619792badbc325e277f3f600e90/docs/forgetting.md#L72-L83)

A useful acceptance check corrects one of two facts in the same sentence and then forgets that fact. Inspect search results, version history, the surviving quotation and the original message. Check that the second fact still answers its own query. This scenario remains untested.

Verification covers the matches inspected. The store can retain sealed records, vectors and keyed digests for subsequent checks. Backups, exports, host transcripts and provider copies have separate lifecycles. [Verification scope](https://github.com/QuoteMem/QuoteMem/blob/32ac2d8c44694619792badbc325e277f3f600e90/docs/forgetting.md#L223-L245) · [Retained data](https://github.com/QuoteMem/QuoteMem/blob/32ac2d8c44694619792badbc325e277f3f600e90/docs/forgetting.md#L467-L503)
