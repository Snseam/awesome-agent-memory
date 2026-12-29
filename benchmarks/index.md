---
title: Benchmark catalog — agent-memory evaluation protocols
date: 2026-12-29
status: seed
language: zh-CN
---

# Benchmark Catalog

This directory is the benchmark layer of `awesome-agent-memory`. It sits beside
[`../papers/`](../papers/) and [`../products/`](../products/): paper notes own
scholarly claims, product notes own product behavior and vendor claims, and
benchmark notes own evaluation protocol, dataset shape, metrics, caveats, and
cross-source usage evidence.

## Scope

Include benchmarks that evaluate long-term memory, multi-session agent behavior,
personalization, forgetting, temporal reasoning, or memory-layer cost/quality
trade-offs. Adjacent RAG, long-context, and general agent benchmarks enter this
catalog only when memory papers or memory products use them for comparison.

Stub-quality paper entries can seed this index, but claims, score comparisons,
and recommendations must point to a full note, product archive, original paper,
official repository, dataset card, or independent reproduction.

## Seed Inventory

| Benchmark | Status | Origin | Task family | Capabilities | Primary local anchor | Claim coverage |
|---|---|---|---|---|---|---|
| LongMemEval | full | paper-origin | long-term chat memory | retrieval / update / temporal / abstention | [`longmemeval.md`](longmemeval.md) | yes |
| LongMemEval-V2 | seed | paper-origin | customized environment experience | state / workflow / gotchas / premise awareness | [`longmemeval-v2.md`](longmemeval-v2.md) | origin and derived factual-recall study |
| LoCoMo | seed | paper-origin | very long-term conversational memory | retrieval / temporal / causal | [`locomo.md`](locomo.md) | yes |
| MINTEval | seed | paper-origin | evolving long-horizon memory | revised facts / interference / aggregation | [`minteval.md`](minteval.md) | origin only |
| InMind | seed | paper-origin | implicit-association memory | indirect retrieval / knowledge bridge / routing | [`inmind.md`](inmind.md) | origin only |
| ConvoMem | full | paper-origin | conversational memory scaling | multi-evidence / preference / abstention | [`convomem.md`](convomem.md) | yes |
| MemoryAgentBench | seed | paper-origin | incremental multi-turn agent memory | retrieval / learning / long-range / forgetting | [`memoryagentbench.md`](memoryagentbench.md) | yes |
| GateMem | seed | paper-origin | multi-principal shared memory governance | utility / access control / active forgetting | [`gatemem.md`](gatemem.md) | backlog |
| MUMBench | seed | paper-origin | multi-user memory operations | visibility / retrieval / creation / update / deletion | [`mumbench.md`](mumbench.md) | origin only |
| StructMemEval | seed | paper-origin | structured memory organization | structure selection / state tracking / task-specific organization | [`structmemeval.md`](structmemeval.md) | yes |
| DyadMem | seed | paper-origin | relationship-aware multi-session memory | capture / update / recall / deletion / full pipeline | [`dyadmem.md`](dyadmem.md) | origin only |
| TAGGRAPH | seed | paper-origin | controlled graph memory retrieval | graph retrieval / extraction quality / baseline control | [`taggraph.md`](taggraph.md) | origin only |
| U-Fuzz | seed | paper-origin | persistent memory failure testing | memory-use failures / query mutation / state mutation | [`ufuzz.md`](ufuzz.md) | origin only |
| BEAM | candidate | paper-origin | million-token memory scale | long-scale recall / temporal degradation | [`beam.md`](beam.md) | yes |
| MemoryRewardBench | candidate | paper-origin | reward models for memory management | memory-quality judging / reward-model calibration | [`memoryrewardbench.md`](memoryrewardbench.md) | yes |
| Fact-based memory vs long-context | candidate | paper-origin | memory-vs-context cost analysis | cost / accuracy / break-even turns | [`fact-based-memory-vs-long-context.md`](fact-based-memory-vs-long-context.md) | yes |
| RealMem | candidate | paper-origin | real-world memory-driven interaction | multi-source / real-world interaction | [`../papers/stubs/realmem-benchmarking-llms-in-real-world-memory-driven.md`](../papers/stubs/realmem-benchmarking-llms-in-real-world-memory-driven.md) | backlog |
| CloneMem | candidate | paper-origin | AI clone memory | identity continuity / personalization | [`../papers/stubs/clonemem-benchmarking-long-term-memory-for-ai-clones.md`](../papers/stubs/clonemem-benchmarking-long-term-memory-for-ai-clones.md) | backlog |
| KnowMe-Bench | candidate | paper-origin | lifelong digital companion memory | person understanding / personalization | [`../papers/stubs/knowme-bench-benchmarking-person-understanding-for-lifelong.md`](../papers/stubs/knowme-bench-benchmarking-person-understanding-for-lifelong.md) | backlog |
| PersonaMem-v2 | candidate | paper-origin | implicit persona memory | personalization / user modeling | [`../papers/stubs/personamem-v2-towards-personalized-intelligence-via.md`](../papers/stubs/personamem-v2-towards-personalized-intelligence-via.md) | yes |
| LoCoBench-Agent | candidate | paper-origin | long-context coding agents | software task memory / long-horizon context | [`../papers/stubs/locobench-agent-an-interactive-benchmark-for-llm-agents-in.md`](../papers/stubs/locobench-agent-an-interactive-benchmark-for-llm-agents-in.md) | backlog |
| MemoryArena | candidate | paper-origin | interdependent multi-session agent tasks | conflict resolution / shared memory | [`../papers/stubs/memoryarena-benchmarking-agent-memory-in-interdependent.md`](../papers/stubs/memoryarena-benchmarking-agent-memory-in-interdependent.md) | yes |
| MemBench | candidate | paper-origin | memory of LLM-based agents | write / manage / memory mechanism | [`../papers/stubs/membench-towards-more-comprehensive-evaluation-on-the.md`](../papers/stubs/membench-towards-more-comprehensive-evaluation-on-the.md) | yes |
| DynamicMem | seed | paper-origin | evolving multi-app user profile memory | profile reconstruction / temporal update / retrieval at scale | [`dynamicmem.md`](dynamicmem.md) | yes |
| MEMPROBE | seed | paper-origin | hidden user-state memory artifact audit | hidden-state recovery / full-store vs top-k probing | [`memprobe.md`](memprobe.md) | yes |
| MemSyco-Bench | seed | paper-origin | memory-induced sycophancy | scope / conflict resolution / update / valid personalization | [`memsyco-bench.md`](memsyco-bench.md) | yes |
| MemLeak | seed | paper-origin | multimodal deletion leakage | deletion compliance / provenance / residual image leakage | [`memleak.md`](memleak.md) | yes |
| MemDelta | seed | paper-origin | memory-evaluation baseline control | component delta / model-family sensitivity / write-path cost | [`memdelta.md`](memdelta.md) | yes |
| MERIT | seed | paper-origin | instrumented tool-use memory utility | task success / recall / leakage / cost | [`merit.md`](merit.md) | origin only |
| DolphinBench | seed | paper-origin / affiliated | agent-memory Pareto benchmark | task completion / cost / latency | [`dolphinbench.md`](dolphinbench.md) | origin only |
| MemCalib | seed | paper-origin | memory-use calibration | overuse / underuse / retrieved-memory calibration | [`memcalib.md`](memcalib.md) | origin only |
| Correlated Promotion Benchmark | seed | paper-origin | shared-memory admission | source lineage / correlated evidence / false-belief containment | [`correlated-promotion-benchmark.md`](correlated-promotion-benchmark.md) | origin only |
| MemProbe Stability-Plasticity | seed | paper-origin | cognitive memory diagnostics | interference / misinformation / consolidation / reconsolidation | [`memprobe-stability-plasticity.md`](memprobe-stability-plasticity.md) | origin only |
| TWIST | seed | paper-origin | conversational memory intervention | contradiction detection / hard negatives / sensitive recall | [`twist.md`](twist.md) | origin only |
| Bemula | seed | paper-origin | explicit memory unlearning | exact deletion / preservation / relearning / extraction resistance | [`bemula.md`](bemula.md) | origin only |
| MemCut | seed | paper-origin | residual disclosure after forgetting | native / residual recovery | [`memcut.md`](memcut.md) | origin only |
| FrontierMemory | seed | product-research-origin | trajectory-to-memory downstream utility | procedural memory / continual learning / no-memory control | [`frontiermemory.md`](frontiermemory.md) | origin only |
| WorldMemArena | seed | paper-origin | multimodal memory lifecycle | writing / maintenance / retrieval / use | [`worldmemarena.md`](worldmemarena.md) | origin only |
| Ledger-QA | seed | paper-origin | accumulated state tracking | incremental updates / aggregation / memory reuse | [`ledger-qa.md`](ledger-qa.md) | origin only |
| COLLABMEM | seed | paper-origin | collaborative multi-agent memory | sharing / access / provenance / conflict | [`collabmem.md`](collabmem.md) | origin only |
| TimlMemBench | seed | paper-origin | governed dialogue memory | revocation / supersession / privacy / restraint | [`timlmembench.md`](timlmembench.md) | origin only |
| MemFail | seed | paper-origin | memory pipeline failure diagnosis | summarization / storage / retrieval / adversarial stress | [`memfail.md`](memfail.md) | origin only |
| WK-Drift | seed | paper-origin | procedural memory maintenance | supplied drift events / update cost / recovery | [wk-drift.md](wk-drift.md) | origin only |
| VibeMemBench | seed | paper-origin | cross-task coding memory | repository history / executable task resolution | [vibemembench.md](vibemembench.md) | origin only |
| StaleBench | seed | paper-origin | retrieval of changing facts | current versions / stale statements in top-k / reader accuracy | [stalebench.md](stalebench.md) | origin only |
| DejaVuBench | seed | paper-origin | experience transfer over long task streams | continual learning / self-improvement / policy change / seed variability | [dejavubench.md](dejavubench.md) | origin only |
| DC-Bench | seed | paper-origin | decision-critical memory | information recovery / decision use / paired accuracy | [dc-bench.md](dc-bench.md) | origin only |
| Uproot | seed | paper-origin | forgetting and re-derivation | deletion / collateral deletion / residual retrieval | [`uproot.md`](uproot.md) | origin only |
| My Mom Is Not Your Mom | seed | paper-origin | context-dependent reference | scope / speaker isolation / false merge | [`mymom-not-your-mom.md`](mymom-not-your-mom.md) | origin only |
| Losing Track of Sources | seed | paper-origin | source revocation | revocation / over-retention / support sets | [`losing-track-of-sources.md`](losing-track-of-sources.md) | origin only |
| LangState | seed | paper-origin | multilingual correction retention | correction / unchanged facts / temporal branches | [`langstate.md`](langstate.md) | origin only |

## Evaluation cases outside the inventory

**ALFWorld** (`benchmark_id: alfworld`) · [Adaptive Agent Memory Research](archives/adaptive-agent-memory-alfworld.md) uses an existing environment to compare goal retrieval with no memory, neutral filler and random same-type examples. This affiliated study contributes one evaluation event. It does not introduce a new memory benchmark.

## Evidence Ledgers

- [`claims/index.md`](claims/index.md) explains the usage-event schema and
  counting rules.
- [`claims/claims.yaml`](claims/claims.yaml) is the first structured ledger for
  benchmark usage, vendor self-claims, paper-origin events, and critiques.

## Counting Rules

Frequency tables must be split by evidence class:

- Raw mentions: all deduplicated benchmark events.
- Evaluation uses: `uses_for_eval`, `baseline_comparison`, and leaderboard use.
- Vendor claims: vendor-controlled product pages, blogs, and repos.
- Independent reproductions: third-party reruns with enough setup detail.
- Product-used benchmarks: benchmarks that memory products report against.
- Paper-origin reuse: paper-origin benchmarks used outside their origin paper.

Do not average scores across different models, splits, judges, or benchmark
subsets unless the setup matches and the comparison caveat is explicit.

## Maintenance

1. Add or update a benchmark note from [`_template.md`](_template.md).
2. Add usage events to [`claims/claims.yaml`](claims/claims.yaml).
3. Update [`../docs/benchmarks-landscape.md`](../docs/benchmarks-landscape.md)
   when the ledger changes enough to affect counts or conclusions.
4. Promote only full benchmark notes into ImpactReport evidence.
