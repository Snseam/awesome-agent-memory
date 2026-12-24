# Evidence cards / 证据卡

这里提供教程与研究地图共用的最小可机器读取层。论文仍以 `papers/` 为目录记录，产品仍在 `products/`，基准结果仍在 `benchmarks/claims/claims.yaml`。本目录不是另一份产品榜单，也没有批量认证现有目录。入口：[研究地图](../docs/research-atlas/README.md)。

本轮快照：2026-12-25；25 个经原始页面核查的来源、72 条主张、13 个教学概念、22 条关系。阅读范围在每个 source 的 `read_scope`，摘要核查不表示全文精读。原目录中的 `seed/full` 是笔记成熟度，**不代表证据强度、实验质量或独立复现**。来源选择与检索范围见[选择日志](../docs/research-atlas/selection-log.md)。

## 三个文件

- [concepts.json](concepts.json)：教学定义，以及保留作者原分类的 crosswalk。教学概念 ID 是稳定接口；不能用它覆写论文分类。
- [claims.json](claims.json)：来源登记、原子主张与有条件的关系。canonical_path 只是导航；每条主张的证据是 `source_refs` 所指具体原文，不继承旧笔记的全部陈述。
- [research-map.json](research-map.json)：8 个研究转折点、7 条局部谱系边、8 项争议，以及 14 章课程的人工交叉检查；通过稳定 ID 引用主张，不另造可信度评分。

## 内部 schema 1.0

`concepts.json` 的必要顶层字段：`schema_version`、`snapshot_date`、`concepts`、`source_taxonomies`。每个 concept 有唯一 `id`、`label`、`definition`、`kind=teaching_concept`。crosswalk 保留 `source_id`、`locator`、`axes`、`mapping`、`mapping_note` 和教学 ID。

`claims.json` 的必要顶层字段：`schema_version`、`snapshot_date`、`review_scope`、`sources`、`claims`、`relations`。

| 对象 | 必填信息 |
|---|---|
| source | `id/title/url/version/evidence_class/canonical_path/read_scope/checked_at`；canonical_path可为null |
| claim | `id/statement/status/claim_type/source_refs/concept_ids/question_ids/scope/limitations/causal_proof/independently_reproduced/review` |
| source_ref | 已登记`source_id`和非空`locator`；定位到摘要句、章节、表或页，不用“全文”代替 |
| relation | `id/from/type/to/source_refs/scope/comparability/causal_proof` |
| review | `state/checked_at/method`；只记录做过的核查 |

`status` 枚举：

| 值 | 允许使用 | 不允许升级为 |
|---|---|---|
| `source_checked` | 已核查某原文确实描述该分类、方法或范围 | 方法有效、结论真实或独立复现 |
| `author_report` | 原作者在指定条件下报告的结果 | 本仓库或第三方复跑 |
| `curator_hypothesis` | 有来源动机但尚待检验的维护者假说 | 已观察结果或因果证明 |
| `repository_note_only` | 仅定位到本地笔记，供发现与核查 | 直接写入教材的方法或结果结论 |

`claim_type`：`descriptive/methodological/comparative/mechanistic/causal/hypothesis`。`claim_type=causal`表示主张提出因果解释，不表示已证实。若未来登记因果主张，须附`causal_design`：`intervention/comparator/outcome/identification_assumptions`。本版没有因果证明，`causal_proof`必须为false。

关系枚举：`cites/similar_to/precedes/motivates/qualifies/distinguishes/supports/contradicts/depends_on/extends/tests/reproduces`。本版使用引用、明确组件沿用、限定、动机或概念区分；没有登记支持、直接矛盾或因果证明边。新增`supports/contradicts`必须附`comparison_basis`（task、population、outcome、budget、design）；对假说的动机用`motivates`，不是`supports`。`reproduces`须附`run`（artifact_path、target_source_id、result、conditions、provenance），教学fixture只可用`tests`。

`independently_reproduced=true`须提供同样的独立run记录。现有数据全部为false。review状态只允许`source_checked/hypothesis/repository_only`。不保存虚构的reviewer姓名或量化可信分。

`research-map.json` 的必要顶层字段为 `schema_version/snapshot_date/scope/selection/milestones/lineage_edges/debates/course_checks`：

| 对象 | 内容与限制 |
| --- | --- |
| selection | 选择 ID、source_id（可为 null）、URL、included/background/deferred、理由、日期及发现方式；不是完整数据库筛选账本 |
| milestone | 唯一 ID、标题、首次公开年份、precursor/agent_system/evaluation、source_ids、claim_ids 与边界；首发年份与所读版本分开 |
| lineage_edge | 起止 milestone、chronological/cites/explicitly_builds_on、原文定位、限定范围；causal_proof 必须为 false |
| debate | 问题及 RQ IDs、各立场的 claim_ids 与条件、counterclaim_ids、task/data/model/budget/metric/design 六项比较条件、裁定与未决问题 |
| course_check | lesson_id、claim_ids、already_bounded/revised/open_gap、教学边界与动作；是文本交叉检查，不是学员验证 |

争议裁定为 `direct_comparison/conditional_tradeoff/measurement_dispute/insufficient_comparable_evidence`。`counterclaim_ids` 指向限制过宽概括的证据，并不自动表示这些论文彼此矛盾；同文对照仍保留 `author_report`。实验提案标为 `not_executed`。

## 修改与核验

先补原文定位和条件，再改正文。来源更新应保留明确版本，改变主张时在git差异中说明，不能把新版本和旧实验当成两份独立证据。新表述若只来自seed笔记，使用`repository_note_only`并进入核查队列。

```sh
python3 scripts/verify_evidence_atlas.py
python3 scripts/verify_research_map.py
python3 -m unittest discover -s scripts -p 'test_verify_evidence_atlas.py'
```

校验器检查结构、枚举、唯一ID、关系引用、原文定位、本地路径、crosswalk和因果/复现状态约束。它不访问外网，也不证明论文内容真实；来源判断仍需要读原文。

## 离线证据导航 / Offline navigator

在仓库根目录运行；只需要 Python 3.10+ 标准库，无网络、模型或额外依赖。面向人工阅读与 AI 调用，stdout 是确定排序的 JSON；没有时间戳、随机排序或可信度评分。

```sh
python3 scripts/evidence_navigator.py query --question RQ02 --concept retrieval
python3 scripts/evidence_navigator.py query --source src-longmemeval-v2 --status author_report
python3 scripts/evidence_navigator.py show CL004
python3 scripts/evidence_navigator.py impact src-longmemeval-v2
python3 scripts/evidence_navigator.py map --debate D02
python3 scripts/evidence_navigator.py map --milestone M05
python3 -m unittest discover -s scripts -p 'test_evidence_navigator.py'
```

`show` 的参数必须是 claims.json 中实际登记的 claim ID（可先用无过滤的 `query` 找到）。`query` 的 `--question/--concept/--source/--status` 均精确匹配，可重复，所有条件均为 AND，包括同一类内的重复参数。无过滤时返回全部主张；有效条件的空交集返回 `match_count: 0` 和空数组，退出码为 0。未知 ID、状态、无法读取或未通过结构校验的输入返回非零退出码，错误 JSON 写入 stderr，不会忽略错误过滤条件而返回全部内容。

所有命令先调用现有 atlas 与 curriculum 校验器，再读取固定的 `evidence/concepts.json`、`evidence/claims.json` 与 `docs/learning/curriculum.json` 形成导航。CLI 不接受任意输入文件路径；不会读取 source URL、原文或 canonical_path 所指正文，不修改证据或课程文件。结构校验不代表核实学术内容。

`map` 另行读取并校验固定的 `evidence/research-map.json`；无过滤时返回全部图谱记录，`--debate` 或 `--milestone` 只返回指定记录及它明确关联的完整 claims/sources。两个过滤器不能同时使用，未知 ID 报错。过滤结果不自动扩展相邻谱系边、课程或争议；返回的 `traversal` 明示此边界。原 `query/show/impact` 不依赖图谱文件，因此修订研究图谱不会改变它们的查询规则。

输出中的 `claims` 是直接命中项；`relations` 保留其原始关系类型、定位、scope、comparability 与 causal_proof。关系另一端的完整主张放在 `context_claims`，不冒充满足 query 过滤条件的结果。`sources` 包括返回主张与关系所引用的完整来源记录（含 version/read_scope/checked_at），原始 `source_refs` 定位、status、scope、limitations、review 和 causal_proof/independently_reproduced 标志均保留；不把作者报告、摘要核查或假说升级为事实。

`impact SOURCE_ID` 是来源更新时的**保守复核候选集**：

1. `claims` 只包含在自身 `source_refs` 中明确引用该来源的主张。
2. `relations` 包含自身明确引用该来源的关系，以及任一端为上述直接主张的关系；`relation_reasons` 说明具体入选原因。
3. `context_claims` 保留这些关系的端点信息。到此停止，不递归沿边传播，不推导因果或传递支持。
4. `lesson_candidates` 只按上述主张与端点的 concept IDs 和 curriculum 中的 lesson concept memberships 取交集。每项标记 `basis: conservative_concept_based_candidate`、`confirmed_textual_dependence: false`，并列出 matching_concept_ids；这不是已确认的正文引用或必须修改的课程列表。

`impact` 不改变任何状态，也不声称完整覆盖所有文本依赖。输出的 boundary 与 review_scope 会保留导航用途、快照范围和证据边界，供下游工具继续传递。
