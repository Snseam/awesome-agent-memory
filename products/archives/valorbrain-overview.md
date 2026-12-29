---
title: ValorBrain team memory and connector sources
source: https://docs.valorbrain.com.br/en/docs/concepts/correctability
date: 2026-12-29
type: authored-source-summary
source_revision: 09a768923d6703ba19d1652f9f3a49132797d341
---

# ValorBrain source record

The contributor to [#50](https://github.com/Snseam/awesome-agent-memory/issues/50) disclosed working on ValorBrain at Valor Digital. The [product note](../valorbrain.md) uses two public repositories with different roles.

- **Service contract.** The [team guide](https://github.com/ValorBrain/valorbrain-docs/blob/09a768923d6703ba19d1652f9f3a49132797d341/content/docs/en/guides/shared-memory-for-multi-agent-mcp-teams.mdx#L145-L150) describes the ordinary approval path. The [governance checklist](https://github.com/ValorBrain/valorbrain-docs/blob/09a768923d6703ba19d1652f9f3a49132797d341/content/docs/en/guides/agent-governance-checklist.mdx#L55-L72) distinguishes relayed orders from verified ones and documents exceptions for measurements. The [correction guide](https://github.com/ValorBrain/valorbrain-docs/blob/09a768923d6703ba19d1652f9f3a49132797d341/content/docs/en/guides/correct-a-fact.mdx#L12-L36) separates a factual update from reporting use of an older document.
- **Client distribution.** At `9e62e8775831bdc97a6bc8db0975d62a54dcc480`, the [CLI license](https://github.com/ValorBrain/valorbrain-cli/blob/9e62e8775831bdc97a6bc8db0975d62a54dcc480/LICENSE) covers the public client. The [connector options](https://github.com/ValorBrain/valorbrain-cli/blob/9e62e8775831bdc97a6bc8db0975d62a54dcc480/packages/connect/index.mjs#L180-L202) describe prompt transmission as on by default for supported prompt hooks, with transcript sharing controlled independently. The hosted engine was unavailable for inspection.

The publisher documents [typed writes and usage receipts](https://docs.valorbrain.com.br/en/docs/concepts/memory) and [retrieval](https://docs.valorbrain.com.br/en/docs/concepts/how-retrieval-works). Neither the published tool list nor the client establishes effective tenant isolation, approval enforcement or recall quality.
