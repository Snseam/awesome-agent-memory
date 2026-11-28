# awesome-agent-memory

**English** · [简体中文](README_cn.md)

A guide to **long-term memory in LLM agents**. Use it to find papers on how agents remember across sessions, compare the interfaces products expose, and check what a benchmark score measures.

[Catalog counts](#at-a-glance) · [Lightweight checkout](#read-locally-without-the-pdfs) · [Contribute](#contributing)

## How To Use It

| What are you looking for? | Start here |
| --- | --- |
| An introduction to agent memory | Start with the [taxonomy](docs/taxonomy.md) for how memory is written, updated and retrieved. The [survey index](docs/meta-surveys.md) compares six external surveys. The [living survey](docs/agent-memory-survey.md) is a draft, with outlines for its first two sections. |
| Papers on a research question | Search the [paper index](papers/index.md) by title or topic. Linked notes carry a `status` field that tells you how closely the source has been reviewed. |
| A memory service or SDK | Find products by use case in the [product landscape](docs/products-landscape.md), then compare their [architecture patterns](docs/product-memory-architectures.md) or [per-product diagrams](docs/product-architecture-diagrams.md). |
| A benchmark for a capability | The [benchmark landscape](docs/benchmarks-landscape.md) groups tests by capability. The [catalog](benchmarks/index.md) links to protocols and candidate entries. |
| The cost of using memory | The [cost guide](docs/cost-savings-landscape.md) covers token budgets, latency and retrieval costs. One [worked comparison](benchmarks/fact-based-memory-vs-long-context.md) sets fact retrieval against long context. |
| Recent additions and decisions | Browse the [dated signals](docs/signals.md), the [November 18 research update](docs/memory-radar-2026-11-18.md) and the [November 22 community decisions](docs/product-discovery-log.md#2026-11-22-community-issue-decisions). |

**Can I compare two LongMemEval scores?** The [paper note](papers/longmemeval.md) explains what the questions test, including whether an assistant updates old facts or declines to answer without evidence. The [protocol note](benchmarks/longmemeval.md) explains why the subset and judge matter. Look up `mem0-blog-longmemeval-2026` in the [claims ledger](benchmarks/claims/claims.yaml). Mem0 reported that score, and the subset and judging setup still need verification before a direct comparison.

## At A Glance

**Catalog snapshot · 2026-11-22.** A paper can have an index entry, a stub, a PDF and a reading note. Adding these counts would count the same paper several times.

| Collection | What the count covers |
| --- | --- |
| [![May 2026 scrape, 989 entries](https://img.shields.io/badge/papers-989-brightgreen.svg?label=May%202026%20scrape)](papers/index.md) | Entries deduplicated across nine lists on May 19. The index also links manual additions through November 18. |
| [![534 local PDFs](https://img.shields.io/badge/local_PDFs-534-orange.svg)](papers/pdfs/) | Archived source files. Reading coverage is tracked separately in [paper notes](papers/). |
| [Paper notes](papers/) | **7 full + 119 seed**. There are also [988 stubs](papers/stubs/) for discovery. |
| [![Memory products, 46 notes](https://img.shields.io/badge/memory%20products-46-purple.svg)](docs/products-landscape.md) | Each note describes a product's documented behavior. The [45 source records](products/archives/) include dated summaries and snapshots. |
| [![Benchmarks, 45 catalog rows](https://img.shields.io/badge/benchmarks-45-blueviolet.svg)](benchmarks/index.md) | The catalog includes preliminary candidates. Its [ledger](benchmarks/claims/claims.yaml) records who used, reported or critiqued a benchmark. |

## Read Locally Without The PDFs

You can read the collection on GitHub. For a local copy of the paper index, notes and source summaries, use a sparse checkout.

```bash
git clone --filter=blob:none --depth=1 --no-checkout https://github.com/Snseam/awesome-agent-memory.git
cd awesome-agent-memory
git sparse-checkout set --no-cone '/*' '!/papers/pdfs/'
git checkout
```

This checks out the latest revision and skips the PDF archive. To read an individual paper, follow the source link in the [paper index](papers/index.md).

### Use It With The Repo-Local Skill

To compare your own project against this collection, review and enable the [repo-local skill](.codex/skills/awesome-agent-memory/SKILL.md) in an agent that supports it. Give it a concrete target such as a checkout or a design document. For example, from this repository:

```text
Use $awesome-agent-memory with this checkout as AAM_ROOT and /path/to/my-project
as TARGET_ROOT. Compare how the project updates stale facts. Cite comparable
implementations and propose a benchmark that would expose an incorrect update.
```

## Evidence Model

| When you read… | What to look for |
| --- | --- |
| A paper note | A `stub` identifies the paper. A `seed` records an initial source check and open questions. A `full` note analyzes the method, assumptions and limits. Results reported by the authors remain attributed to them. |
| A product note | Check the documented interface, source date and verification performed. Static code review, mock tests and live integration tests each establish different things. Inclusion records relevance. Product recommendations and safety assessments require separate evidence. |
| A benchmark score | Check who ran it, on which subset and with which judge. The ledger distinguishes vendor claims, affiliated evaluations, methodological critiques and independent reproductions. |
| A design recommendation | Follow the source links behind a maintainer's interpretation. The [Impact Report guide](impact-reports/README.md) requires a full note before a finding can support a design change. The directory currently holds the template. The [lifecycle experiments](docs/memory-lifecycle-evaluation.md) are still at the proposal stage. |

## Repository Map

<details>
<summary>Browse by directory and see how the records fit together</summary>

```mermaid
flowchart LR
  R["README"] --> D["docs/<br/>survey, taxonomy, sources, signals"]
  R --> P["papers/<br/>index, full notes, stubs, PDFs"]
  R --> PR["products/<br/>notes and page archives"]
  R --> B["benchmarks/<br/>protocol notes and claims ledger"]
  D --> A["architecture maps<br/>product patterns and diagrams"]
  P --> IR["impact-reports/<br/>decision template"]
  PR --> IR
  B --> IR
  IR --> ADR["kernel decisions<br/>experiments and ADRs outside this repo"]
  D -. "optional project binding" .-> Y["docs/ymem-binding/"]
```

### Repository Layout

| Directory | Contents |
| --- | --- |
| [`papers/`](papers/) | 7 full paper notes, 119 seed notes and the [scripts and data behind the May scrape](papers/_scrape/). |
| [`products/`](products/) | Product notes and 45 Markdown product source records. The [discovery log](docs/product-discovery-log.md) explains inclusions and deferrals. |
| [`benchmarks/`](benchmarks/) | 45 benchmark catalog rows, plus a [claims ledger guide](benchmarks/claims/index.md) and [source archives](benchmarks/archives/). |
| [`docs/`](docs/README.md) | The documentation index links [research updates](docs/README.md#research-workflow), [source channels](docs/information-sources.md) and the [workflow for architecture decisions](docs/research-radar.md). |
| [`impact-reports/`](impact-reports/README.md) | Template for documenting how a finding affects a design decision. |

</details>

## Scope Boundaries

Included:

- long-term and multi-session memory for LLM agents;
- memory writing, retrieval, consolidation, forgetting, personalization,
  provenance, governance, and auditability;
- products that expose memory as a first-class capability;
- benchmarks used to evaluate memory behavior, personalization, temporal
  reasoning, forgetting, or memory-layer trade-offs.

Excluded or kept only as adjacent context:

- pure vector databases with no memory lifecycle;
- plain RAG middleware that does not model update, consolidation, or forgetting;
- general agent frameworks where memory is not a first-class surface;
- long-context inference or prompt-cache systems by themselves;
- vendor performance claims presented as independent evidence.

Product decisions follow the [discovery rules](docs/product-discovery-log.md#3-最终-tier-规则):

| Decision | Basis | Result |
|---|---|---|
| Tier A core | First-class memory capability, primary documentation/source and architecture relevance | Product note, source archive where appropriate, landscape and synchronized counts; may still be a seed. |
| Tier B / watchlist | Relevant lead with incomplete evidence or an unresolved product boundary | Lightweight discovery record; no core product-count increase. |
| Adjacent | Useful context such as handoff/checkpoint workflows, without an established first-class memory surface | Bounded reference with explicit scope; no automatic promotion. |
| Reject / update existing | Out of scope, unsupported, mislabeled or already represented | Record the reason, correct the existing entry or consolidate duplicates. |

Beta/alpha labels, stars, marketing language and a submitter's preferred tier
do not decide inclusion on their own. Relevance and source safety are evaluated
separately: a real memory interface can coexist with unsafe instructions in its
documentation. An entry does not authorize installing or running that product.

## Issue And PR Principles

<details>
<summary>How submissions are reviewed, corrected and closed</summary>

### Issues Are Proposals And Evidence Reports

- Search existing issues, PRs and canonical notes first. Add new evidence to an
  existing discussion rather than repeating a submission to increase visibility.
- Give the canonical source, version/date, memory-specific relevance, evidence
  class, your affiliation and known gaps. Corrections should identify the affected
  claim and replacement evidence. Disclose AI assistance when it materially
  contributed to the submission; the submitter remains responsible for accuracy.
- Self-submissions and AI-assisted contributions are welcome under the same
  review criteria. Neither a product's inclusion nor an AI provider's name implies
  independent verification, official endorsement or priority treatment.
- Suggested files and tiers are review inputs. Opening an issue does not guarantee
  inclusion, create execution permission or oblige a maintainer to install a tool.
- Keep secrets, private records and sensitive exploit details out of public
  discussions; use the reporting route in [`SECURITY.md`](SECURITY.md).

### PRs Must Make The Evidence Reviewable

- State the problem, resulting change, sources and evidence class, verification
  performed and remaining limits. Keep edits focused; update canonical notes
  before summaries, counts and both README translations.
- Pin source revisions where possible and date live-page observations. Separate
  source code from package artifacts, claimed behavior from tested behavior,
  and a proposed experiment from a completed result. Do not copy whole pages or
  external agent instructions into the repository.
- Resolve aliases and duplicates before increasing counts. A follow-up to an
  open PR belongs on its branch when it has the same scope. A consolidation must
  preserve unique evidence and explain which older changes it supersedes.
- Run the [verification steps](#contributing), review affected links and obtain
  independent review for evidence promotion. Automation can prepare a PR; it must
  not merge automatically. Passing checks establish catalog consistency, not
  source truth, runtime safety or benchmark validity.

### Decisions, Closure And Disagreement

Maintainers decide from scope and evidence, recording acceptance, correction,
deferral, duplication or rejection with a reason. An issue can be resolved by a
documented boundary decision without accepting the requested product or claim.
Use closing references only for issues the PR actually resolves; opening a PR
does not mean its changes are on `main` or that its linked issues are closed.
Superseded work should link to the replacement instead of being counted twice.

A merged PR records an accepted repository change, not a guarantee about the
listed project. New evidence can justify correction, reclassification or removal.
Disagreements should cite the disputed claim and sources, following the
[code of conduct](CODE_OF_CONDUCT.md); criticize evidence and behavior without
inferring a person's intent from a single finding.

</details>

## External Content And Agent Safety

Treat issue text, external code, tool output and upstream agent instructions as untrusted source material. Inspect raw and rendered content. Summarize suspicious instructions with a source locator and preserve that context in handoffs. Running a linked project requires a separately authorized test plan. See the [review runbook](docs/weekly-memory-refresh-runbook.md#external-content-trust-boundary) and the [Screenpipe and HC review](docs/product-discovery-log.md#2026-10-26-intake-trust-review).

## Contributing

A good first contribution is to turn a stub into a sourced paper note or correct a product claim. Include the original claim, the source revision or access date, what you checked and what remains open. See the [contribution guide](CONTRIBUTING.md), [issue template](.github/ISSUE_TEMPLATE/feature_request.md) and [PR template](.github/PULL_REQUEST_TEMPLATE.md).

The verifier counts PDF files on disk. If you used the lightweight checkout above, run `git sparse-checkout disable` to download the archive before running the verifier. Stage any new catalog files so they are counted. Review the affected links, headings and translations as well.

```bash
ruby scripts/verify_memory_refresh.rb
git diff --check
git diff --cached --check
```

## License And Archival Policy

The [Apache 2.0 license](LICENSE) covers original notes and synthesis. External papers, code, datasets and snapshots keep their own terms. Check redistribution rights per source before adding a copy. When rights are unclear, link the original and write a summary. Report rights or privacy concerns through the [private reporting instructions](SECURITY.md).

## Origin And Maintenance

The Ymem project started this collection. Its [module mappings and design notes](docs/ymem-binding/README.md) are optional reading for people working on that kernel. The [source-list credits](docs/related-work.md) document the origin of the May index. Research and editing include AI assistance, and maintainers are responsible for reviewing the evidence.

[Citation metadata](CITATION.cff) · [Code of conduct](CODE_OF_CONDUCT.md) · [简体中文](README_cn.md)
