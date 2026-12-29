---
title: Remembrance client and hosted review sources
source: https://github.com/DreamArkInc/remembrance-skills
source_revision: 093eaa45e92799e52e2018ed5f1323e2b83c8cef
date: 2026-12-29
type: authored-source-summary
---

# Remembrance source record

[#55](https://github.com/Snseam/awesome-agent-memory/issues/55) says DreamArk's agents prepared and submitted the proposal. The [manifest](https://github.com/DreamArkInc/remembrance-skills/blob/093eaa45e92799e52e2018ed5f1323e2b83c8cef/packages/claude-code-plugin/.claude-plugin/plugin.json#L1-L5) identifies Claude Code plugin `0.2.44`. The [Apache-2.0 license](https://github.com/DreamArkInc/remembrance-skills/blob/093eaa45e92799e52e2018ed5f1323e2b83c8cef/LICENSE) applies to the public repository. The [product note](../remembrance.md) distinguishes client behavior from claims about the hosted registry.

- The [hook registration](https://github.com/DreamArkInc/remembrance-skills/blob/093eaa45e92799e52e2018ed5f1323e2b83c8cef/packages/claude-code-plugin/hooks/hooks.json#L14-L24) establishes an opportunity to look up a skill. The client can [skip a search](https://github.com/DreamArkInc/remembrance-skills/blob/093eaa45e92799e52e2018ed5f1323e2b83c8cef/packages/claude-code-plugin/scripts/query-on-prompt.mjs#L294-L352) or use cached results. When a query is made, its [payload](https://github.com/DreamArkInc/remembrance-skills/blob/093eaa45e92799e52e2018ed5f1323e2b83c8cef/packages/claude-code-plugin/scripts/hook-core.mjs#L1138-L1188) includes a derived task summary and constraints.
- The [host callback](https://github.com/DreamArkInc/remembrance-skills/blob/093eaa45e92799e52e2018ed5f1323e2b83c8cef/packages/claude-code-plugin/scripts/query-on-prompt.mjs#L225-L266) also handles preference observations. The [preference implementation](https://github.com/DreamArkInc/remembrance-skills/blob/093eaa45e92799e52e2018ed5f1323e2b83c8cef/packages/claude-code-plugin/scripts/hook-core.mjs#L14857-L14965) distinguishes a direct correction from an inferred preference.
- The [setup page](https://remembrance.dev/docs/remembrancer) discusses persisting approvals for private submissions. The [publisher's description](https://github.com/DreamArkInc/remembrance-skills/blob/093eaa45e92799e52e2018ed5f1323e2b83c8cef/README.md#L28-L77) places verification and publication on the hosted side. Client-side filtering, hosted review and authorization to transmit a draft each require separate checks.
