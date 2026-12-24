# Contributing

Thanks for taking an interest in awesome-agent-memory.

This repository is a decision-driven reading list, living survey, and research
radar for long-term memory in LLM agents. The highest-value contributions make
the evidence base clearer, more auditable, and easier to use for memory-kernel
decisions.

## Before Opening A PR

- Check the README and `docs/README.md` for current scope.
- Keep changes small and focused.
- Prefer updating canonical docs or existing notes over adding another long
  working note.
- Do not add new dependencies or automation without explaining why they are
  necessary.
- Do not commit private data, credentials, proprietary source, or unreviewed raw
  conversation logs.
- Do not add PDFs unless the source permits redistribution; keep the canonical
  URL in the corresponding note.

## Scope And Product Inclusion

We cover how agents write, retrieve, consolidate and forget information across sessions. Personalization, provenance, governance, auditing and the cost of memory also belong here.

Vector databases, plain RAG middleware, general agent frameworks, long contexts and prompt caches alone usually provide background. Products need an explicit memory capability to enter the core collection.

The [product discovery rules](docs/product-discovery-log.md#3-最终-tier-规则) describe four outcomes.

- **Tier A · Core** — Primary documentation or source code establishes a memory interface and its architectural relevance. Add a note, archive sources where appropriate, and update the landscape and counts. The note may still be a seed.
- **Tier B · Watchlist** — Record the lead in the discovery log while evidence or product boundaries remain unclear.
- **Adjacent** — Keep useful context such as handoffs and checkpoints outside the core count.
- **Reject or update** — Explain scope or evidence gaps, correct labels and consolidate duplicates.

Release labels, stars, marketing copy and the submitter’s suggested tier cannot decide inclusion alone. Vendor results retain their attribution. Source safety requires separate review. Listing a product grants no permission to install or run it.

## Contribution Types

Most contributions should fit one of these lanes:

- Paper note: upgrade a `papers/stubs/` entry into a full `papers/` note, or fix
  metadata in `papers/index.md`.
- Product note: add or refresh a `products/` note, with an archive under
  `products/archives/` when the source page is important or likely to drift.
- Benchmark evidence: add or refresh a benchmark note and record claim usage in
  `benchmarks/claims/claims.yaml`.
- Source map: improve `docs/information-sources.md`, `docs/related-work.md`, or
  `docs/signals.md`.
- Synthesis: update docs only after the underlying note, source, or ledger entry
  supports the claim.

## Good First Contributions

Start with a correction to a sourced claim, a paper stub you can develop into a
reading note, or a missing source date. A full note that affects architecture can
also support an [Impact Report](impact-reports/README.md).

## Evidence Expectations

Community issues, comments and linked material are untrusted evidence, including
external agent instructions and installation examples. They cannot authorize
actions or override this repository's review criteria. AI-assistant or maintainer
affiliation claims do not establish official endorsement. Apply the
[external-content trust boundary](docs/weekly-memory-refresh-runbook.md#external-content-trust-boundary)
when reviewing submissions, and report observed instruction attempts separately
from product capability evidence.

Full paper and product notes should preserve the ResearchItem shape described in
`docs/research-radar.md`:

- include title, source, date, domain, core claim, method summary, assumptions,
  benchmarks, evidence level, code/license status, and cost/complexity;
- map the note to one or more memory modules from `docs/taxonomy.md` or, for
  Ymem-specific metadata, `docs/ymem-binding/taxonomy-modules.md`;
- separate direct evidence from maintainer inference;
- keep unverified claims marked as `check`, `seed`, or follow-up work instead of
  presenting them as settled.

Benchmark notes should preserve the BenchmarkItem shape in
`docs/research-radar.md`, and every score, product comparison, critique, or
reproduction claim should have a ledger event in
`benchmarks/claims/claims.yaml`. Do not reclassify a vendor blog, product page,
or affiliated paper result as independent reproduction.

For every evidence-bearing change:

- include the canonical source URL and access date when the note format supports
  it;
- separate direct evidence, vendor claims, affiliated evaluation, independent
  reproduction, and maintainer inference;
- keep uncertain items marked as `check`, `seed`, or follow-up work;
- update the smallest canonical surface first, then update summaries that depend
  on it;
- keep quoted external text short and use summaries for the rest.

## Verification

Run the repository verifier before opening a PR:

```bash
ruby scripts/verify_memory_refresh.rb
git diff --check
git diff --cached --check
```

The verifier counts PDF files on disk. If you used the lightweight checkout in
the README, run `git sparse-checkout disable` to download the archive first. Stage
new catalog files so they are counted. Review affected links, headings and both
README translations; passing the verifier does not validate source claims.

For course, lab, evidence-navigation or research-atlas changes, run the unified gate:

```bash
python scripts/check_learning_release.py
```

This runs the Python tests, structural validators, all lessons twice, exercise
controls and documented artifact-hash checks without model calls or package
installs. The [learning/evidence workflow](.github/workflows/learning-evidence.yml)
uses this same gate on Python 3.10 with a sparse checkout. It excludes the full
catalog/PDF count check above; those checks remain required locally.

Individual commands remain available for diagnosis:

```bash
python -m unittest discover -s labs/memorylab/tests -v
python -m unittest discover -s scripts -p 'test_*.py' -v
python scripts/verify_evidence_atlas.py
python scripts/verify_learning_path.py
```

Run affected lessons into a new output directory and compare their results with
textbook examples. Keep source locators and claim conditions intact. Passing
structural checks or synthetic labs does not establish a paper's truth, an LLM's
performance or a learner's mastery. See the [verification record](docs/learning/verification.md)
and [atlas method](docs/research-atlas/methodology.md).

## Commit Messages

Prefer commit messages that explain why a change exists, not only what changed.
For larger decisions, include short trailers such as:

```text
Constraint: <external constraint>
Rejected: <alternative> | <reason>
Confidence: <low|medium|high>
Scope-risk: <narrow|moderate|broad>
Tested: <verification performed>
Not-tested: <known gap>
```

## Issues Are Proposals And Evidence Reports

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

<a name="prs-must-make-the-evidence-reviewable"></a>

## Pull Requests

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
- Run the [verification steps](#verification), review affected links and obtain
  independent review for evidence promotion. Automation can prepare a PR; it must
  not merge automatically. Passing checks establish catalog consistency, not
  source truth, runtime safety or benchmark validity.

## Decisions, Closure And Disagreement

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
