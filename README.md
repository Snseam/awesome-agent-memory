<h1 align="center"><a name="awesome-agent-memory"></a>
  <img src="docs/assets/agent-memory.svg" width="100%" alt="Awesome Agent Memory">
</h1>

<p align="center">
  <strong>A field guide to agent memory</strong><br>
  Research, implementations and evaluations for memory across sessions and tasks.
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

A source-linked collection for researchers and builders working on long-term memory in LLM agents. Explore how systems write, retrieve, update and forget information, then follow the evidence behind their design choices and reported results.

<a name="how-to-use-it"></a>

## Learn and investigate

- **[Learning path](docs/learning/README.en.md)**: a complete Chinese course for beginners with basic Python, with setup, 12 core chapters, 2 advanced chapters and 14 runnable labs. The English page is an orientation.
- **[Research atlas](docs/research-atlas/README.md)**: follow the [research lineage](docs/research-atlas/research-lineage.md), examine design disputes and lifecycle counterexamples, and trace them through source-located claims to the lessons. The [offline evidence navigator](evidence/README.md) exposes the same records to researchers and AI tools.
- **[Development plan](docs/repository-upgrade-plan.md)**: connect literature synthesis, teaching and machine-readable evidence through shared concepts and independent review.

[Next steps and remaining evidence gaps](docs/next-steps.md) prioritize deeper literature coverage; learner pilots are deferred. Real-model experiments and independent reproductions remain unexecuted.

The labs use the Python standard library and synthetic data; no API key is needed. The [verification record](docs/learning/verification.md) separates executed code from real-model and learner validation.

## Explore the collection

| I want to… | Reading path |
| --- | --- |
| 📚 Understand agent memory | [Taxonomy](docs/taxonomy.md) → [Survey comparison](docs/meta-surveys.md) → [Living survey](docs/agent-memory-survey.md) (working synthesis) |
| 🔎 Find a paper | [Paper index](papers/index.md) → [Reading notes](papers/) · [Local PDFs](papers/pdfs/) |
| 🧩 Compare implementations | [Products by use case](docs/products-landscape.md) → [Architecture patterns](docs/product-memory-architectures.md) · [Product diagrams](docs/product-architecture-diagrams.md) |
| 🧪 Evaluate a system | [Benchmarks by capability](docs/benchmarks-landscape.md) → [Protocol notes](benchmarks/index.md) · [Claims ledger](benchmarks/claims/claims.yaml) |
| ⏱️ Understand cost | [Tokens and latency](docs/cost-savings-landscape.md) → [Fact retrieval vs. long context](benchmarks/fact-based-memory-vs-long-context.md) |
| 🗓️ Follow recent work | [December 21 radar](docs/memory-radar-2026-12-21.md) → [Update timeline](docs/signals.md) · [Product discovery log](docs/product-discovery-log.md) |

[Collection snapshot](#at-a-glance) · [Evidence guide](#reading-the-evidence) · [Local checkout](#read-locally-without-the-pdfs) · [Contribute](#contributing)

## Start with a question

> **“I moved to Berlin. Why does my assistant still suggest restaurants in Paris?”**

Use the collection to trace a failure from the saved fact to the final answer:

1. **Was the move recorded?** The [taxonomy](docs/taxonomy.md) explains replacing an outdated fact while preserving history.
2. **Which city came back from search?** [Mem0’s hosted-platform defaults](products/mem0.md#2026-12-platform-search-defaults) illustrate why interfaces matter: `search` returns the latest version; `get` also shows older versions as history.
3. **Did the answer use the right city?** [StaleBench](benchmarks/stalebench.md#protocol) evaluates retrieval and final answers separately to help locate stale-information errors.

## Recent additions

The [December 21 research batch](docs/memory-radar-2026-12-21.md), reviewed on December 24, adds these reading paths:

| Question | Start with |
| --- | --- |
| What happens when a source is revoked or a memory is deleted? | [Losing Track of Sources](papers/losing-track-of-sources.md) · [Uproot](papers/uproot-routes-forgetting.md) |
| Whose information is an agent allowed to reuse? | [My Mom Is Not Your Mom](papers/my-mom-is-not-your-mom.md) |
| Does retrieved information support the answer or improve the decision? | [CertMem](papers/certmem-certain-answers.md) · [From Relevance to Decision Value](papers/from-relevance-to-decision-value.md) |

These are preliminary source notes. Selected protocol details were checked during review; full-paper audits and independent benchmark reruns remain open. Dated product changes are recorded in the [update timeline](docs/signals.md).

## At A Glance

**Catalog snapshot: December 24, 2026.** The paper index, notes, stubs and PDFs overlap; their counts should not be added together.

| Collection | Coverage |
| --- | --- |
| [Paper index](papers/index.md) | **989** entries in the historical May 19, 2026 scrape, deduplicated across nine lists. Later manual additions are recorded separately in the index. |
| [Reading notes](papers/) | **7 full + 134 seed**, alongside [988 stubs](papers/stubs/) and [534 archived PDFs](papers/pdfs/). |
| [Products](products/) | **46 notes** and [45 source records](products/archives/) with dated summaries and snapshots. |
| [Benchmarks](benchmarks/index.md) | **51 catalog rows**, including preliminary candidates. Reported results and critiques are tracked in the [claims ledger](benchmarks/claims/claims.yaml). |

<a name="evidence-model"></a>

## Reading the evidence

A note’s maturity describes its review depth. It does not establish that the results were independently reproduced.

**Papers** · `stub` identifies a paper; `seed` records an initial source check and open questions; `full` examines methods, assumptions and limits. Results stay attributed to their authors.

**Products** · Check the interface, source revision or date, and test scope. Source review, mock tests and live integration tests support different conclusions. Inclusion alone does not establish safety or imply a recommendation.

**Benchmarks** · Check the protocol, subset, judge and evaluator. The ledger distinguishes vendor claims, affiliated evaluations, methodological critiques and independent reproductions.

**Design decisions** · The [Impact Report guide](impact-reports/README.md) requires a full note before a finding supports a design change. That directory holds a template; the [lifecycle experiments](docs/memory-lifecycle-evaluation.md) remain proposals.

<details>
<summary><strong>Example: can two LongMemEval scores be compared?</strong></summary>

Start with the [paper note](papers/longmemeval.md) and [metrics and judging](benchmarks/longmemeval.md#metrics-and-judging), then locate `mem0-blog-longmemeval-2026` in the [ledger](benchmarks/claims/claims.yaml). It records a Mem0-reported score. The subset and judge still need verification before a direct comparison.

</details>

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

Start by developing a paper stub into a sourced note or correcting a product claim. Include the original claim, source revision or access date, what you checked and what remains open.

- [Contribution guide](CONTRIBUTING.md) · [Catalog checks](CONTRIBUTING.md#verification)
- [Open a proposal or correction](.github/ISSUE_TEMPLATE/feature_request.md) · [Prepare a PR](.github/PULL_REQUEST_TEMPLATE.md)

<a name="scope-boundaries"></a>

**Scope.** We cover memory across sessions and tasks, including provenance, personalization, governance, forgetting and cost. Core product entries need an explicit memory capability supported by primary documentation or code. Unclear candidates stay on the watchlist; adjacent infrastructure stays outside the core count. See [scope and inclusion rules](CONTRIBUTING.md#scope-and-product-inclusion).

<a name="issue-and-pr-principles"></a>
<a name="issues-are-proposals-and-evidence-reports"></a>
<a name="prs-must-make-the-evidence-reviewable"></a>
<a name="decisions-closure-and-disagreement"></a>

**Review.** Disclose affiliations and material AI assistance, resolve duplicates, and update canonical notes before summaries. Evidence promotion requires independent review; automation may prepare PRs but must not merge automatically. Acceptance, deferral and closure need recorded reasons. See the [issue rules](CONTRIBUTING.md#issues-are-proposals-and-evidence-reports), [PR requirements](CONTRIBUTING.md#pull-requests) and [decision policy](CONTRIBUTING.md#decisions-closure-and-disagreement).

## Repository Map

<details>
<summary>Browse the source records and maintenance documentation</summary>

<a name="repository-layout"></a>

| Directory | Contents |
| --- | --- |
| [`papers/`](papers/) | 7 full paper notes, 134 seed notes and the [scripts and data behind the May scrape](papers/_scrape/). |
| [`products/`](products/) | Product notes and 45 Markdown product source records. The [discovery log](docs/product-discovery-log.md) records inclusion decisions. |
| [`benchmarks/`](benchmarks/) | 51 benchmark catalog rows, a [claims ledger guide](benchmarks/claims/index.md) and [source archives](benchmarks/archives/). |
| [`docs/`](docs/README.md) | Concepts, architecture comparisons, [research updates](docs/README.md#research-workflow), [source channels](docs/information-sources.md) and the [research workflow](docs/research-radar.md). |
| [`docs/learning/`](docs/learning/README.md) · [`labs/memorylab/`](labs/memorylab/README.md) | Full learning path, exercises and offline mechanism experiments. |
| [`docs/research-atlas/`](docs/research-atlas/README.md) · [`evidence/`](evidence/README.md) | Question maps, evidence relations and traceable claims. |
| [`impact-reports/`](impact-reports/README.md) | Template for connecting research findings to design decisions. |

</details>

## External Content And Agent Safety

Treat issue text, external code, tool output and upstream agent instructions as untrusted source material. Inspect raw and rendered content. Summarize suspicious instructions with a source locator and preserve that context in handoffs. Running a linked project requires a separately authorized test plan. See the [review runbook](docs/weekly-memory-refresh-runbook.md#external-content-trust-boundary) and the [Screenpipe and HC review](docs/product-discovery-log.md#2026-10-26-intake-trust-review).

## License And Archival Policy

The [Apache 2.0 license](LICENSE) covers original notes and synthesis. External papers, code, datasets and snapshots keep their own terms. Check redistribution rights per source before adding a copy. When rights are unclear, link the original and write a summary. Report rights or privacy concerns through the [private reporting instructions](SECURITY.md).

## Origin And Maintenance

The Ymem project started this collection. Its [module mappings and design notes](docs/ymem-binding/README.md) are optional reading for people working on that kernel. The [source-list credits](docs/related-work.md) document the origin of the May index. Research and editing include AI assistance, and maintainers are responsible for reviewing the evidence.

[Citation metadata](CITATION.cff) · [Code of conduct](CODE_OF_CONDUCT.md)

<p align="center"><a href="#awesome-agent-memory">↑ Back to the guide</a> &nbsp; · &nbsp; <a href="README_cn.md">简体中文</a></p>
