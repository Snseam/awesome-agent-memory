---
title: Selvedge
type: product
source: https://github.com/masondelan/selvedge
source_revision: 3005433ee033bb06206541e434c2672d62893c7f
date_first_seen: 2026-12-25
last_revised: 2026-12-29
domain: coding-agent-memory
business_model: OSS local CLI and stdio MCP server
code_available: https://github.com/masondelan/selvedge
license: MIT
status: seed
evidence_class: product_behavior
evidence_level: medium
core_claim: A later coding session can retrieve a recorded decision, the rejected alternatives and conditions for revisiting it.
method_summary: Explicit events attach to code entities in SQLite. A revision can link back to a specific earlier decision.
required_assumptions: The decision was recorded under a recognizable entity and the next client queries the same store.
benchmark_used: Decision Lab design reviewed, no outcome assessed
cost_complexity: Local SQLite and explicit recording effort. Core writes and reads need no LLM call.
memory_modules: [ingest-adapter, retriever-reranker, memorydiff-generator]
archive: archives/selvedge-overview.md
---

# Selvedge

Why did a team reject an export format, and does the original constraint still apply? Selvedge stores decisions and their rationale against code entities. Its CLI and local stdio MCP server use the same project SQLite store. An agent or person must record the relevant decision. [Release overview](https://github.com/masondelan/selvedge/blob/3005433ee033bb06206541e434c2672d62893c7f/README.md#L23-L36) · [Package and source checks](archives/selvedge-overview.md)

## Revisiting a decision

1. An explicit change can record what was tried and why, with conditions for expiry or reconsideration. A later change can identify the decision it supersedes. [Write interface](https://github.com/masondelan/selvedge/blob/3005433ee033bb06206541e434c2672d62893c7f/selvedge/server.py#L218-L245) · [Revisit and supersession fields](https://github.com/masondelan/selvedge/blob/3005433ee033bb06206541e434c2672d62893c7f/selvedge/server.py#L339-L391)
2. The client can query entity history. Retrieving a rejection supplies a reason to check whether its assumptions still hold. [History lookup](https://github.com/masondelan/selvedge/blob/3005433ee033bb06206541e434c2672d62893c7f/selvedge/server.py#L585-L611)
3. In supported native Agent Trace transfers, the decoder resolves explicit targets within a complete batch. Ambiguous links fail. The receiving store checks for overlapping history on affected paths in the write transaction. [Decoder](https://github.com/masondelan/selvedge/blob/3005433ee033bb06206541e434c2672d62893c7f/selvedge/exporters/agent_trace.py#L692-L743) · [Import guard](https://github.com/masondelan/selvedge/blob/3005433ee033bb06206541e434c2672d62893c7f/selvedge/cli.py#L2572-L2578) · [Transaction](https://github.com/masondelan/selvedge/blob/3005433ee033bb06206541e434c2672d62893c7f/selvedge/storage.py#L862-L900)

These checks protect link consistency. They cannot authenticate the decision or merge arbitrary histories.

## Separating recall from task success

The publisher's [Decision Lab](https://github.com/masondelan/selvedge/blob/840f79ca68c9352ed6bb3ca0f2d163337488c49c/examples/decision-lab/README.md#L24-L41) offers the same facts in a plain file. Its synthetic task changes one export requirement while preserving existing behavior. A useful comparison records the facts retrieved before editing and the implementation checks afterward. Client activation and effects on real coding tasks remain open.
