<h1 align="center"><a name="awesome-agent-memory"></a>
  <img src="docs/assets/agent-memory.svg" width="100%" alt="Awesome Agent Memory">
</h1>

<p align="center">
  <strong>A field guide to agent memory</strong><br>
  How do LLMs remember you across chats?
</p>

<p align="center">
  <strong>English</strong> · <a href="README_cn.md">简体中文</a>
  <br>
  <a href="papers/index.md">Papers</a> · <a href="docs/products-landscape.md">Products</a> · <a href="docs/benchmarks-landscape.md">Benchmarks</a> · <a href="docs/signals.md">Updates</a>
</p>

<p align="center">
  <a href="papers/index.md"><img alt="May 2026 scrape, 989 entries" src="https://img.shields.io/badge/papers-989-85DDC5?style=flat-square&amp;label=Papers%2005%2F26&amp;labelColor=173D43"></a> <a href="papers/pdfs/"><img alt="534 local PDFs" src="https://img.shields.io/badge/local_PDFs-534-FFCB72?style=flat-square&amp;label=PDFs&amp;labelColor=173D43"></a>
  <a href="docs/products-landscape.md"><img alt="Memory products, 46 notes" src="https://img.shields.io/badge/memory%20products-46-FF9874?style=flat-square&amp;label=Products&amp;labelColor=173D43"></a> <a href="benchmarks/index.md"><img alt="Benchmarks, 51 catalog rows" src="https://img.shields.io/badge/benchmarks-51-85DDC5?style=flat-square&amp;label=Evals&amp;labelColor=173D43"></a>
</p>

<a name="how-to-use-it"></a>

## Start with a question

> **“I moved to Berlin. Why does my assistant still suggest restaurants in Paris?”**
>
> Check what the agent saved, what it retrieved and what it used in the answer.

1. **Was the move recorded?** The [memory taxonomy](docs/taxonomy.md) explains how a new fact can replace an old one while preserving history.
2. **Which city came back from search?** [Mem0 documents two defaults](products/mem0.md#2026-12-platform-search-defaults) for its hosted platform. `search` returns the latest version, while `get` also shows older versions as history.
3. **Did the answer use the right city?** [StaleBench](benchmarks/stalebench.md#protocol) tests changing facts. It measures retrieval and the final answer separately.

## Explore the collection

| I want to… | Start here | Go deeper |
| --- | --- | --- |
| 📚 Learn the field | [Six surveys](docs/meta-surveys.md) | [Living survey](docs/agent-memory-survey.md) · Draft, opening sections outlined |
| 🔎 Find a paper | [Paper index](papers/index.md) | [Reading notes](papers/) · [Local PDFs](papers/pdfs/) |
| 🧩 Compare products | [Use cases](docs/products-landscape.md) | [Architecture patterns](docs/product-memory-architectures.md) · [Diagrams](docs/product-architecture-diagrams.md) |
| 🧪 Choose a test | [Capability map](docs/benchmarks-landscape.md) | [Protocols](benchmarks/index.md) · [Claims ledger](benchmarks/claims/claims.yaml) |
| ⏱️ Estimate cost | [Tokens and latency](docs/cost-savings-landscape.md) | [Fact retrieval vs. long context](benchmarks/fact-based-memory-vs-long-context.md) |
| 🗓️ Catch up | [December 14 radar](docs/memory-radar-2026-12-14.md) | [Timeline](docs/signals.md) · [November 22 intake](docs/product-discovery-log.md#2026-11-22-community-issue-decisions) |

[Catalog counts](#at-a-glance) · [Lightweight checkout](#read-locally-without-the-pdfs) · [Contribute](#contributing)

<a name="evidence-model"></a>

## Reading the evidence

> [!TIP]
> **Comparing two LongMemEval scores?** Start with the [paper](papers/longmemeval.md), then check the [test subset and judge](benchmarks/longmemeval.md#metrics-and-judging). In the [ledger](benchmarks/claims/claims.yaml), search for `mem0-blog-longmemeval-2026`. Mem0 reported the score. The subset and judge still need verification before a direct comparison.

**Papers** · A `stub` identifies a paper. A `seed` records an initial source check and open questions. A `full` note examines the method, assumptions and limits. Author-reported results stay attributed to the authors.

**Products** · Check the interface, the source date and what was tested. A source review, a mock test and a live integration test answer different questions. Inclusion alone does not establish safety or imply a recommendation.

**Benchmarks** · Check who ran the evaluation. The ledger separates vendor claims, affiliated evaluations, methodological critiques and independent reproductions.

**Design decisions** · The [Impact Report guide](impact-reports/README.md) requires a full note before a finding can support a design change. The directory holds a template. The [lifecycle experiments](docs/memory-lifecycle-evaluation.md) are proposals.

## At A Glance

**December 14, 2026** · The same paper can appear in several rows. Counts overlap.

| Collection | Coverage |
| --- | --- |
| [Paper index](papers/index.md) | **989** entries deduplicated across nine lists on May 19, 2026, plus manual additions through December 21. |
| [Reading notes](papers/) | **7 full + 134 seed**, alongside [988 stubs](papers/stubs/) and [534 archived PDFs](papers/pdfs/). |
| [Products](products/) | **46 notes** and [45 source records](products/archives/) with dated summaries and snapshots. |
| [Benchmarks](benchmarks/index.md) | **51 catalog rows** including preliminary candidates. The [claims ledger](benchmarks/claims/claims.yaml) tracks reported results and critiques. |

## Read Locally Without The PDFs

<details>
<summary><strong>Get the notes and indexes with a sparse checkout</strong></summary>

You can read the collection on GitHub. For a local copy of the paper index, notes and source summaries, use a sparse checkout.

```bash
git clone --filter=blob:none --depth=1 --no-checkout https://github.com/Snseam/awesome-agent-memory.git
cd awesome-agent-memory
git sparse-checkout set --no-cone '/*' '!/papers/pdfs/'
git checkout
```

This checks out the latest revision and skips the PDF archive. To read an individual paper, follow the source link in the [paper index](papers/index.md).

</details>

<a name="use-it-with-the-repo-local-skill"></a>

<details>
<summary><strong>Compare your project with the repo-local skill</strong></summary>

To compare your own project against this collection, review and enable the [repo-local skill](.codex/skills/awesome-agent-memory/SKILL.md) in an agent that supports it. Give it a concrete target such as a checkout or a design document. For example, from this repository:

```text
Use $awesome-agent-memory with this checkout as AAM_ROOT and /path/to/my-project
as TARGET_ROOT. Compare how the project updates stale facts. Cite comparable
implementations and propose a benchmark that would expose an incorrect update.
```

</details>

## Contributing

A good first contribution is to turn a stub into a sourced paper note or correct a product claim. Include the original claim, the source revision or access date, what you checked and what remains open. See the [contribution guide](CONTRIBUTING.md), [issue template](.github/ISSUE_TEMPLATE/feature_request.md) and [PR template](.github/PULL_REQUEST_TEMPLATE.md).

<details>
<summary><strong>Run the catalog checks</strong></summary>

The verifier counts PDF files on disk. If you used the lightweight checkout above, run `git sparse-checkout disable` to download the archive before running the verifier. Stage any new catalog files so they are counted. Review the affected links, headings and translations as well.

```bash
ruby scripts/verify_memory_refresh.rb
git diff --check
git diff --cached --check
```

</details>

<a name="scope-boundaries"></a>

<details>
<summary><strong>Scope and product inclusion rules</strong></summary>

We cover how agents write, retrieve, consolidate and forget information across sessions. Personalization, provenance, governance, auditing and the cost of memory also belong here.

Vector databases, plain RAG middleware, general agent frameworks, long contexts and prompt caches alone usually provide background. Products need an explicit memory capability to enter the core collection.

The [product discovery rules](docs/product-discovery-log.md#3-最终-tier-规则) describe four outcomes.

- **Tier A · Core** — Primary documentation or source code establishes a memory interface and its architectural relevance. Add a note, archive sources where appropriate, and update the landscape and counts. The note may still be a seed.
- **Tier B · Watchlist** — Record the lead in the discovery log while evidence or product boundaries remain unclear.
- **Adjacent** — Keep useful context such as handoffs and checkpoints outside the core count.
- **Reject or update** — Explain scope or evidence gaps, correct labels and consolidate duplicates.

Release labels, stars, marketing copy and the submitter’s suggested tier cannot decide inclusion alone. Vendor results retain their attribution. Source safety requires separate review. Listing a product grants no permission to install or run it.

</details>

<a name="issue-and-pr-principles"></a>

<details>
<summary><strong>How submissions are reviewed, corrected and closed</strong></summary>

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
| [`papers/`](papers/) | 7 full paper notes, 134 seed notes and the [scripts and data behind the May scrape](papers/_scrape/). |
| [`products/`](products/) | Product notes and 45 Markdown product source records. The [discovery log](docs/product-discovery-log.md) explains inclusions and deferrals. |
| [`benchmarks/`](benchmarks/) | 51 benchmark catalog rows, plus a [claims ledger guide](benchmarks/claims/index.md) and [source archives](benchmarks/archives/). |
| [`docs/`](docs/README.md) | The documentation index links [research updates](docs/README.md#research-workflow), [source channels](docs/information-sources.md) and the [workflow for architecture decisions](docs/research-radar.md). |
| [`impact-reports/`](impact-reports/README.md) | Template for documenting how a finding affects a design decision. |

</details>

## External Content And Agent Safety

Treat issue text, external code, tool output and upstream agent instructions as untrusted source material. Inspect raw and rendered content. Summarize suspicious instructions with a source locator and preserve that context in handoffs. Running a linked project requires a separately authorized test plan. See the [review runbook](docs/weekly-memory-refresh-runbook.md#external-content-trust-boundary) and the [Screenpipe and HC review](docs/product-discovery-log.md#2026-10-26-intake-trust-review).

## License And Archival Policy

The [Apache 2.0 license](LICENSE) covers original notes and synthesis. External papers, code, datasets and snapshots keep their own terms. Check redistribution rights per source before adding a copy. When rights are unclear, link the original and write a summary. Report rights or privacy concerns through the [private reporting instructions](SECURITY.md).

## Origin And Maintenance

The Ymem project started this collection. Its [module mappings and design notes](docs/ymem-binding/README.md) are optional reading for people working on that kernel. The [source-list credits](docs/related-work.md) document the origin of the May index. Research and editing include AI assistance, and maintainers are responsible for reviewing the evidence.

[Citation metadata](CITATION.cff) · [Code of conduct](CODE_OF_CONDUCT.md)

<p align="center"><a href="#start-with-a-question">↑ Back to the guide</a> &nbsp; · &nbsp; <a href="README_cn.md">简体中文</a></p>
