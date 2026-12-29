---
date: 2026-12-29
title: Benchmarks landscape — agent memory evaluation by capability and evidence
status: seed
language: zh-CN
---

# Benchmark 全景:按能力 × 证据等级

这页回答一个具体问题:**agent memory 领域哪些 benchmark 最常被论文和产品拿来
互相衡量?这些使用是论文评测、厂商自报、独立复现,还是仅仅 survey 提及?**

数据源是 [`../benchmarks/`](../benchmarks/) 和
[`../benchmarks/claims/claims.yaml`](../benchmarks/claims/claims.yaml)。本页不
做混合总榜,因为 LoCoMo、LongMemEval、ConvoMem、BEAM 等 benchmark 的任务、
模型、judge 和样本量不可直接平均。

## 12 月 29 日社区评测记录

BEAM 台账有三行，来自两份厂商报告。历史记录把 [Mem0 同一篇文章](../products/archives/mem0-blog-state-of-2026.md)的 1M 和 10M 分列两行。本次按[计数规则](../benchmarks/claims/index.md#counting-rules)将 [past.dev 的四档结果](../products/archives/past-dev-overview.md#beam-evidence)合记一行。[ALFWorld 案例](../benchmarks/archives/adaptive-agent-memory-alfworld.md)使用已有环境，单列一条关联方评测。两者都只复算了发布数据，未独立重跑。[评测目录](../benchmarks/index.md#seed-inventory)仍为 51 行。

## 12 月新增协议

| 基准 | 观测对象 | 证据边界 |
|---|---|---|
| [DejaVuBench](../benchmarks/dejavubench.md) | 跨任务经验迁移与同任务重试 | 摘要级协议；代码和任务仍标为待发布 |
| [DC-Bench](../benchmarks/dc-bench.md) | 同一观察下，历史差异是否改变正确动作 | 配对恢复/决策指标；作者评测，未独立复现 |
| [Uproot](../benchmarks/uproot.md) | 忘却后是否仍可沿其他路径重新推导事实 | origin-only；泄漏与附带删除，后端控制待复核 |
| [My Mom Is Not Your Mom](../benchmarks/mymom-not-your-mom.md) | 不同说话者的上下文指代是否被错误合并 | origin-only；措辞混淆与两项审计待复核 |
| [Losing Track of Sources](../benchmarks/losing-track-of-sources.md) | 来源撤回后的过保留、过度删减与 support set | paper-author origin-only；无独立复现 |
| [LangState](../benchmarks/langstate.md) | 多语种修正、未变事实保留与时间边界 | origin-only；artifact 与 license 待审计 |

## A. 分类地图

| 领域 | Benchmark | 主要测什么 | 当前证据状态 |
|---|---|---|---|
| 长程对话记忆 | [`LongMemEval`](../benchmarks/longmemeval.md) | information extraction / knowledge update / temporal / abstention | full,多产品自报引用 |
| 环境经验记忆 | [LongMemEval-V2](../benchmarks/longmemeval-v2.md) | 轨迹中的状态、工作流与环境经验 | seed，已记录在网页轨迹上构造配对事实问答的派生用法 |
| 长程对话记忆 | [`LoCoMo`](../benchmarks/locomo.md) | factual recall / temporal / causal / multi-session | seed,产品横评最常见 |
| 动态干扰 | [`MINTEval`](../benchmarks/minteval.md) | revised facts / multi-target aggregation under interference | seed,origin protocol only |
| 隐式关联 | [`InMind`](../benchmarks/inmind.md) | query-to-memory knowledge bridge / retrieval routing | seed,125-task diagnostic;license pending |
| 对话记忆规模曲线 | [`ConvoMem`](../benchmarks/convomem.md) | long-context vs block extraction vs RAG crossover | full,同时批评 LongMemEval/LoCoMo |
| agent 记忆能力维度 | [`MemoryAgentBench`](../benchmarks/memoryagentbench.md) | retrieval / test-time learning / long-range / forgetting | seed,适合定义能力轴 |
| shared-memory governance | [`GateMem`](../benchmarks/gatemem.md) | utility / access control / active forgetting | seed,6 月新增治理 benchmark |
| 结构化记忆组织 | [`StructMemEval`](../benchmarks/structmemeval.md) | structure selection / state tracking / task-specific organization | seed,FeishuLuo survey 查漏后新增;primary arXiv + working-paper repo |
| 长上下文规模 | [`BEAM`](../benchmarks/beam.md) | 100K 至 10M 的记忆表现 | candidate，Mem0 与 past.dev 各自报告，未对齐协议 |
| memory evaluator | [`MemoryRewardBench`](../benchmarks/memoryrewardbench.md) | reward model judging for long-term memory management | candidate,评估 reward models 而非 end-agent memory |
| memory vs long-context economics | [`Fact-based memory vs long-context`](../benchmarks/fact-based-memory-vs-long-context.md) | cost / accuracy / break-even turns | candidate,meta-protocol/成本分析,不是独立新数据集 |
| 真实交互 / persona | RealMem / CloneMem / KnowMe-Bench / PersonaMem-v2 | real-world memory, identity continuity, companion personalization | candidate,先列入 backlog |
| agent 任务 / 多 agent | LoCoBench-Agent / MemoryArena / MemBench | coding agent, shared memory conflict, write/manage 评测 | candidate,需升级 source note |
| evolving profile memory | [`DynamicMem`](../benchmarks/dynamicmem.md) | 15-month multi-app histories / profile reconstruction / temporal update | seed,origin paper logged; protocol/results not normalized |
| auditable memory artifact | [`MEMPROBE`](../benchmarks/memprobe.md) | hidden user-state recovery from memory stores / full-store vs top-k probing | seed,origin paper logged; protocol/results not normalized |
| memory-induced sycophancy | [`MemSyco-Bench`](../benchmarks/memsyco-bench.md) | whether retrieved memory should influence factual reasoning, conflicts, updates, and personalization | seed,origin paper logged; results/resources not normalized |
| multimodal deletion leakage | [`MemLeak`](../benchmarks/memleak.md) | residual recovery after deletion via correlated text and retained images | seed,origin paper logged; image/data/setup not normalized |
| baseline-control methodology | [`MemDelta`](../benchmarks/memdelta.md) | component-controlled memory-vs-RAG/full-context evaluation and write-path cost discipline | seed,methodology event logged; not an end-agent leaderboard |
| multi-user memory governance | [`MUMBench`](../benchmarks/mumbench.md) | private/shared visibility plus retrieval, creation, update, and deletion | seed,origin protocol only; paper-origin metrics |
| tool-use memory utility and cost | [`MERIT`](../benchmarks/merit.md) | downstream task success, updated-fact recall, leakage, corruption, and token/dollar cost | seed,origin protocol only; release artifacts unchecked |
| action/cost Pareto frontier | [`DolphinBench`](../benchmarks/dolphinbench.md) | task completion / cost / latency / Pareto frontier | seed,Mem0-affiliated origin; not independent evidence |
| memory-use calibration | [`MemCalib`](../benchmarks/memcalib.md) | overuse / underuse / retrieved-memory calibration | seed,origin protocol only; metrics not normalized |
| shared-memory admission | [`Correlated Promotion Benchmark`](../benchmarks/correlated-promotion-benchmark.md) | source lineage / correlated evidence / false-belief containment | seed,origin protocol only; admission metrics not normalized |
| stability-plasticity diagnostics | [`MemProbe Stability-Plasticity`](../benchmarks/memprobe-stability-plasticity.md) | interference / misinformation / consolidation / reconsolidation profiles | seed,origin protocol only; distinct from MEMPROBE hidden-state benchmark |
| conversational intervention quality | [`TWIST`](../benchmarks/twist.md) | contradiction recall / hard-negative specificity / attribution / sensitive recall | seed,origin protocol only; proposed benchmark artifacts unchecked |
| relationship-aware memory lifecycle | [`DyadMem`](../benchmarks/dyadmem.md) | capture, update, recall, deletion, and full-pipeline behavior across multi-session relationships | seed,origin protocol only; paper-origin metrics |
| controlled graph retrieval | [`TAGGRAPH`](../benchmarks/taggraph.md) | graph retrieval versus lexical/raw-input baselines under controlled extraction | seed,origin protocol only; paper-origin metrics |
| persistent-memory failure testing | [`U-Fuzz`](../benchmarks/ufuzz.md) | query/state mutation for confirmed memory-use failures through an output-only interface | seed,origin protocol only; paper-origin findings |
| explicit memory unlearning | [`Bemula`](../benchmarks/bemula.md) | exact deletion / preservation / relearning / extraction resistance | seed,origin protocol only; paper results not normalized |
| residual forgetting evidence | [`MemCut`](../benchmarks/memcut.md) | native vs residual recovery through disclosure trails | seed,origin protocol only; paper results not normalized |
| continual learning through memory | [`FrontierMemory`](../benchmarks/frontiermemory.md) | whether trajectory-derived memory improves later memory-dependent tasks over a no-memory control | seed,Letta-origin protocol; gated corpus and affiliated leaderboard caveats |
| multimodal lifecycle diagnosis | [`WorldMemArena`](../benchmarks/worldmemarena.md) | writing / maintenance / retrieval / use | seed,461 in v2 PDF/data card versus 400 in landing abstract; answer-only metrics differ |
| accumulated state tracking | [`Ledger-QA`](../benchmarks/ledger-qa.md) | incremental state / aggregation / query-agnostic memory | seed,origin protocol; frozen test split and code licensing unresolved |

## 11 月新增协议

| 观测对象 | 基准 | 测量单位 |
|---|---|---|
| 多人协作时谁能取得、共享和使用记忆 | [COLLABMEM](../benchmarks/collabmem.md) | 带角色与权限的协作任务 |
| 用户撤回、更正或限制信息的用途 | [TimlMemBench](../benchmarks/timlmembench.md) | 对话中的记忆决策 |
| 记忆处理在哪个阶段出错 | [MemFail](../benchmarks/memfail.md) | 对摘要、存储和检索的诊断 |
| 原有操作知识在环境变化后是否仍可用 | [WK-Drift](../benchmarks/wk-drift.md) | 漂移后任务表现及维护代价 |
| 同仓库历史经验能否帮助通过代码测试 | [VibeMemBench](../benchmarks/vibemembench.md) | 111 个经过参考设置筛选的目标任务，按可执行测试判断是否解决 |
| 排在前面的证据中混入多少过期陈述 | [StaleBench](../benchmarks/stalebench.md) | 892 个发生更新的事实，分别观察当前版本命中、前五项过期信息及读者回答 |

## 2026-10-05 radar note

The October radar adds three paper-origin benchmark protocols. They widen the
evaluation surface without adding independent score evidence:

- **DyadMem** adds relationship-aware capture/update/recall/deletion behavior at
  multi-session scale.
- **TAGGRAPH** makes graph retrieval comparisons more controlled by fixing the
  base graph and retaining lexical/raw-input baselines.
- **U-Fuzz** tests unsafe or incorrect use of persistent memory, complementing
  answer-quality benchmarks with failure discovery.

## B. 初始交叉统计

这些计数来自 seed ledger,只用于指导下一轮精读优先级。

### B1. Raw mentions / usage events

| Benchmark | Raw events | Notes |
|---|---:|---|
| LongMemEval | 7 | Origin, three vendor uses, ConvoMem critique, MEMOIR and AgentMemRec |
| LongMemEval-V2 | 2 | Origin and one derived factual-recall study |
| LoCoMo | 10 | Seven earlier records plus the Becos, MEMOIR and AgentMemRec evaluations |
| MINTEval | 1 | origin protocol only; no independent result normalized |
| InMind | 1 | origin diagnostic only; artifact/license caveats remain |
| ConvoMem | 2 | origin + baseline comparison |
| BEAM | 3 | Two Mem0 claims and one past.dev report covering four splits |
| ALFWorld | 1 | Affiliated evaluation outside the seed inventory |
| MemoryAgentBench | 2 | origin + survey mention |
| GateMem | 1 | origin paper logged; metrics/results not yet normalized |
| StructMemEval | 1 | origin paper logged; protocol/results not yet normalized |
| MemoryRewardBench | 1 | origin paper logged; evaluator benchmark only |
| Fact-based memory vs long-context | 1 | source-paper cost analysis over existing benchmarks |
| PersonaMem-v2 | 2 | Hy-Memory + TencentDB Agent Memory self-claims |
| MemBench | 1 | survey mention |
| MemoryArena | 1 | survey mention |
| DynamicMem | 1 | origin paper logged; metrics/results not yet normalized |
| MEMPROBE | 1 | origin paper logged; metrics/results not yet normalized |
| MemSyco-Bench | 1 | origin paper logged; memory-induced sycophancy protocol not yet normalized |
| MemLeak | 1 | origin paper logged; multimodal deletion-leakage protocol not yet normalized |
| MemDelta | 1 | methodology event logged; use for claims discipline, not direct benchmark ranking |
| MUMBench | 1 | origin protocol logged; paper-reported operation metrics not normalized |
| MERIT | 1 | origin protocol logged; paper-reported utility/cost results not normalized |
| DolphinBench | 1 | origin protocol logged; Mem0-affiliated Pareto claims not independently reproduced |
| MemCalib | 1 | origin protocol logged; memory-use calibration metrics not normalized |
| Correlated Promotion Benchmark | 1 | origin protocol logged; shared-memory admission metrics not normalized |
| MemProbe Stability-Plasticity | 1 | origin protocol logged; behavioral-profile diagnostics not normalized |
| TWIST | 1 | origin protocol logged; intervention-quality tracks not normalized |
| DyadMem | 1 | origin protocol logged; relationship-aware lifecycle metrics not normalized |
| TAGGRAPH | 1 | origin protocol logged; graph-versus-lexical results not normalized |
| U-Fuzz | 1 | origin protocol logged; failure findings not independently reproduced |
| Bemula | 1 | origin protocol logged; explicit forget-request results not normalized |
| MemCut | 1 | origin protocol logged; residual-recovery results not normalized |
| FrontierMemory | 1 | origin protocol logged; affiliated leaderboard results not normalized |
| WorldMemArena | 1 | origin protocol only; explicit source-count discrepancy |
| Ledger-QA | 1 | origin protocol only; training data is not a verified frozen test split |
| COLLABMEM / TimlMemBench / MemFail / WK-Drift / VibeMemBench / StaleBench | 1 each | Origin protocol in the claims ledger |


### B2. Evaluation uses / baseline comparisons

| Benchmark | Eval-use events | Evidence class |
|---|---:|---|
| LoCoMo | 4 | Mem0, Becos, MEMOIR and AgentMemRec authors’ evaluations |
| LongMemEval | 2 | MEMOIR and AgentMemRec authors’ evaluations |
| LongMemEval-V2 | 1 | Task-conditioned utility authors’ evaluation on derived tasks |
| ALFWorld | 1 | Adaptive Agent Memory Research, fixed examples with three controls |
| ConvoMem | 1 | Origin paper baseline comparison against Mem0-style RAG; useful for protocol/crossover analysis |
| Fact-based memory vs long-context | 1 | Source-paper comparison of fact-based memory against long-context inference; useful for cost/accuracy trade-off analysis, not independent reproduction |

### B3. Vendor claims

| Benchmark | Vendor-claim events | Actors |
|---|---:|---|
| LoCoMo | 3 | Mem0 blog, Zep, MemoryOS |
| LongMemEval | 3 | Mem0 blog, Hindsight, Hy-Memory |
| BEAM | 3 rows / 2 reports | Mem0 (two splits), past.dev (one four-split report) |
| PersonaMem-v2 | 2 | Hy-Memory, TencentDB Agent Memory |

### B4. Independent reproductions

| Benchmark | Independent reproduction events | Notes |
|---|---:|---|
| LongMemEval / LoCoMo / BEAM / PersonaMem-v2 | 0 | Hindsight claims external reproduction, but no normalized independent source is in this repo yet |
| ConvoMem | 0 | Current rows are origin-paper protocol and baseline comparison, not third-party reruns |
| ALFWorld | 0 | The arithmetic check used published rows from the same run |

### B5. Product-used benchmarks

| Benchmark | Products currently using/claiming it | Evidence class |
|---|---|---|
| LoCoMo | Mem0, Zep, MemoryOS and Becos (research configuration), plus a Graphiti foundation mention | Vendor reports and affiliated paper evaluations |
| LongMemEval | Mem0, Hindsight, Hy-Memory | vendor claims, Hindsight claims external reproduction but source not normalized |
| BEAM | Mem0, past.dev | vendor self-reports only |
| PersonaMem-v2 | Hy-Memory, TencentDB Agent Memory | vendor self-claim only |

### B6. Paper-origin reuse

| Benchmark | Reuse events outside origin | Reuse shape |
|---|---:|---|
| LoCoMo | 9 | Six earlier uses plus Becos, MEMOIR and AgentMemRec |
| LongMemEval | 6 | Four earlier uses plus MEMOIR and AgentMemRec |
| LongMemEval-V2 | 1 | Web-agent trajectories used to derive paired factual-recall tasks |
| MINTEval / InMind | 0 each | Origin protocols only |
| BEAM | 3 rows / 2 reports | Mem0 and past.dev vendor claims, source note still candidate |
| PersonaMem-v2 | 2 | Hy-Memory and TencentDB Agent Memory vendor claims |
| MemoryAgentBench | 1 | Survey mention only |
| DynamicMem | 0 | Origin protocol only |
| MEMPROBE | 0 | Origin protocol only |
| MUMBench | 0 | Origin protocol only; no outside reuse logged |
| MERIT | 0 | Origin protocol only; no outside reuse logged |
| DolphinBench | 0 | Origin protocol / affiliated launch only; no outside reuse logged |
| MemCalib | 0 | Origin protocol only; no outside reuse logged |
| Correlated Promotion Benchmark | 0 | Origin protocol only; no outside reuse logged |
| MemProbe Stability-Plasticity | 0 | Origin protocol only; no outside reuse logged |
| TWIST | 0 | Origin protocol only; no outside reuse logged |
| Bemula | 0 | Origin protocol only; no outside reuse logged |
| MemCut | 0 | Origin protocol only; no outside reuse logged |
| FrontierMemory | 0 | Origin protocol only; no independent rerun logged |
| DyadMem / TAGGRAPH / U-Fuzz | 0 each | No outside-origin reuse logged |
| WorldMemArena / Ledger-QA | 0 each | No independent reproduction or outside-origin reuse logged |


### B7. Independent or methodological pressure

| Benchmark | Pressure source | Interpretation |
|---|---|---|
| LongMemEval | ConvoMem critique | sample-size and filler-source critique, not a rerun |
| LoCoMo | ConvoMem critique and the Becos authors’ matched runs | Small sample, prompt sensitivity, judge sensitivity and tuning on the evaluation conversations |
| ConvoMem | own baseline comparison | strong protocol for cost/accuracy crossover, but synthetic data and Mem0-only RAG baseline caveat |
| ALFWorld | [Affiliated four-condition study](../benchmarks/archives/adaptive-agent-memory-alfworld.md) | Compare retrieval with examples of the same task type at both early and final step budgets |

## C. What Counts As Evidence

| Evidence class | Use in this repo |
|---|---|
| `primary_pdf` | Can support benchmark protocol claims when the local note is full or source is directly cited. |
| `primary_product_page` | Can support "vendor claims X"; cannot support independent performance conclusions. |
| `affiliated_evaluation` | Results from a team evaluating its own method, system or protocol. Recomputing its summaries leaves the evaluation affiliated. |
| `archived_page` | Audit mirror for a product claim; not an independent source. |
| `independent_report` | Needed before a claim becomes independent reproduction. |
| `survey_mention` | Useful for discovery and prioritization, not score/ranking evidence. |

## D. FeishuLuo Survey Intake (2026-06-24)

The [FeishuLuo companion list](https://github.com/FeishuLuo/Evolving-LLM-Agent-Memory-Survey)
for **From Storage to Experience** is useful as a discovery source, but it is not
primary evidence. This intake keeps source classes explicit before any row
enters the catalog.

| Decision | Candidate | Handling | Caveat |
|---|---|---|---|
| add | [`StructMemEval`](../benchmarks/structmemeval.md) | Core structured-memory benchmark candidate. | Primary source is arXiv 2602.11243; supplementary repo calls it a working paper. |
| add | [`MemoryRewardBench`](../benchmarks/memoryrewardbench.md) | Evaluator benchmark for memory-management reward models. | Not direct end-agent memory quality. |
| add | [`Fact-based memory vs long-context`](../benchmarks/fact-based-memory-vs-long-context.md) | Meta-protocol for cost/accuracy comparison against long-context inference. | Not a standalone new dataset; pricing assumptions drift. |
| adjacent | HELMET(arXiv 2410.02694) | Keep out of core catalog unless a memory paper/product uses it as a baseline. | General long-context benchmark. |
| watchlist | arXiv 2510.17132 | Track only under the primary title, "Do LLMs Recognize Your Latent Preferences?" | Feishu row title is mismatched; do not import as "LLM Self-Awareness via Internal Circuits." |
| reject label | "LLM Self-Awareness via Internal Circuits" / 2510.17132 | Reject the title/link pairing as-is. | Likely intended self-awareness paper is a different arXiv ID. |

## E. Next Upgrade Queue

1. Upgrade StructMemEval because it is the most direct new benchmark for memory
   structure selection and organization.
2. Upgrade LoCoMo from seed to full because it is the most product-used
   benchmark in current notes.
3. Review the BEAM protocol, split revisions and judging setups before using the Mem0 or past.dev claims in any decision.
4. Upgrade PersonaMem-v2 because TencentDB Agent Memory and Hy-Memory both cite
   PersonaMem-style claims.
5. Upgrade MemoryRewardBench only when reward-model judging becomes an evaluator
   priority.
6. Promote MemoryArena and MemBench if multi-agent conflict or write/manage
   evaluation becomes a kernel priority.
7. Upgrade DynamicMem if evolving user-profile memory becomes a product or kernel
   evaluation priority.
8. Upgrade MEMPROBE if auditable memory artifact quality or over-retention
   becomes a kernel evaluation priority.
9. Upgrade GateMem if shared-memory governance or enterprise scoped recall becomes
   a kernel priority.
10. Upgrade MUMBench if multi-user visibility, revocation, or scoped CRUD becomes
   a kernel priority.
11. Upgrade MERIT if tool-use memory utility and cost accounting become a kernel
   evaluation priority.
12. Upgrade DolphinBench only after separating paper protocol from Mem0
   vendor-affiliated leaderboard claims.
13. Upgrade MemCalib if memory-use calibration becomes part of acceptance.
14. Upgrade Correlated Promotion Benchmark if shared-memory admission, source
   lineage, or false-belief containment becomes a kernel priority.
15. Upgrade MemProbe Stability-Plasticity if update-vs-preserve diagnostics
   become a consolidation-policy priority; keep it distinct from MEMPROBE.
16. Upgrade TWIST if conversational memory intervention and hard-negative
   governance become product acceptance criteria.
17. Add independent reproduction rows only when the source gives enough setup
   detail to distinguish reruns from marketing summaries.
18. Normalize LongMemEval-V2 tiers/judge, MINTEval splits/license, and InMind
    release artifacts before treating origin results as comparable evidence.

19. Pin WorldMemArena data/adapter revisions and Ledger-QA generation/scoring before reproduction; distinguish data terms from code terms.
20. For FrontierMemory, separate memory-generation repetitions from task attempts, preserve matched no-memory controls, and disclose unavailable hosted traces.

The [proposed lifecycle evaluation plan](memory-lifecycle-evaluation.md) connects these protocols to scoped, temporal, forgetting, and downstream-utility tests. No proposed run is a completed ledger event.

## F. Maintenance Contract

- New benchmark protocol -> add or update `../benchmarks/<slug>.md`.
- New product score -> add a `vendor_claim` event, not a leaderboard row.
- New paper rerun -> add `uses_for_eval` or `baseline_comparison`.
- New third-party rerun -> add `independent_reproduction`.
- New methodological objection -> add `critique`.
- Any chart or "most used" statement must show `independence_class`.
