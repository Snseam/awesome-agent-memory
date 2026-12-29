---
title: Selvedge 0.3.21 release and Decision Lab
source: https://pypi.org/project/selvedge/0.3.21/
source_revision: 3005433ee033bb06206541e434c2672d62893c7f
date: 2026-12-29
type: authored-source-summary
---

# Selvedge source record

The maintainer disclosed AI assistance in [#58](https://github.com/Snseam/awesome-agent-memory/issues/58). The [product note](../selvedge.md) uses the [MIT-licensed](https://github.com/masondelan/selvedge/blob/3005433ee033bb06206541e434c2672d62893c7f/LICENSE) release at `3005433e`. The [submitted Decision Lab revision](https://github.com/masondelan/selvedge/compare/3005433ee033bb06206541e434c2672d62893c7f...840f79ca68c9352ed6bb3ca0f2d163337488c49c) is two commits later. It adds released-version support to the exercise and changes diagnostics for missing supersession targets. The [evaluation guide](https://selvedge.sh/guides/evaluate-decision-memory/) links to the moving default branch.

## Distribution identity

Both downloads matched the SHA-256 values in [PyPI version metadata](https://pypi.org/pypi/selvedge/0.3.21/json). Comparing paths shared with the tag yielded 43 byte-identical files for the wheel and 52 for the source package, including the same 42 Python files in both.

| Artifact | SHA-256 |
|---|---|
| `selvedge-0.3.21-py3-none-any.whl` | `493cc1c0fd0d378dc045a565c439641bb5a26800ab1b08a471c24e5bd3a108a8` |
| `selvedge-0.3.21.tar.gz` | `0d010c76bc028e4aa80b64fd94bb2e60adc3738a873986538282af6a0b6fec73` |

The [release notes](https://github.com/masondelan/selvedge/blob/3005433ee033bb06206541e434c2672d62893c7f/README.md#L83-L95) scope linked imports to compatible native transfers. The Decision Lab design comes from the maintainer. No package or fixture was executed. Local storage can operate without a model, while the CLI includes a [conditional PyPI version check](https://github.com/masondelan/selvedge/blob/3005433ee033bb06206541e434c2672d62893c7f/selvedge/update_check.py#L1-L23). A connected model client has its own data-handling rules.
