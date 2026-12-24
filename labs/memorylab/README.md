# MemoryLab：从 Python 事件记录到可验证的 Agent Memory 机制

MemoryLab 是面向会基本 Python、尚未接触 Agent Memory 的离线实验室。用一个逐步展开的事件存储解释：哪些信息要写入、如何找回、怎样控制上下文预算、如何更新与撤销，以及怎样区分“机制跑通”和“模型真的变好”。全部使用 Python 标准库，不安装包、不请求模型、不执行外部代码。

每次运行标记为 `synthetic_mechanism`。这里没有真实 LLM 调用，没有复现任何论文的官方 benchmark，也不能据此声称产品效果提升。第 13 课的标量训练与一比特压缩也只是机制类比。

## 开始运行

需要 Python 3.10 或更新版本，在**仓库根目录**执行。下面使用 `python`；如果本机仅提供 `python3`，替换命令前缀即可。

```sh
python --version
python -m labs.memorylab run 01 --output /tmp/memorylab-01
python -m labs.memorylab run all --output /tmp/memorylab-all
python -m unittest discover -s labs/memorylab/tests -v
```

`--output` 必须是新目录或空目录。程序拒绝覆盖已有结果及输出目录本身的符号链接；不会清理目录。重复实验请换一个目录。macOS 的 `/tmp` 可以正常使用。所有课可单独运行，不要求先跑上一课。

打开 `lesson-01.json`，比较 `results.no_memory.prediction` 的 `null` 与 `results.explicit_memory.prediction` 的 `Berlin`。它们来自同一个确定性 reader；差别是有没有可用事件，并不是某个语言模型更聪明了。

## 先认识这份数据

`fixtures/development.json` 是公开开发集。Alice 在 north 租户，城市先为 Paris，再变为 Berlin；Bob 的 Paris 不能混入 Alice 的状态。south 租户也有 Alice，其城市是 Rome。

| 事件 | 事实有效起点 `valid_from` | 系统收到时间 `ingested_at` | 城市 |
| --- | --- | --- | --- |
| d1 | 1 | 1 | Paris |
| d3 | 5 | 7 | Berlin |
| d8 | 3 | 9 | Lyon |

时钟是整数逻辑刻度，不是日期。`valid_at` 问“哪个时刻的事实”，`known_at` 问“当时系统已知哪些记录”。所以 `(valid_at=6, known_at=6)` 得 Paris；`(6,8)` 得 Berlin；旧 Lyon 晚到后 `(6,10)` 仍为 Berlin，而 `(4,10)` 为 Lyon。相同有效时间按入库时间、再按事件 ID 字典序打破平局，这只是本实验的公开规则。

事件结构是 `Event(id, tenant, subject, key, value, valid_from, ingested_at, source, operation='set', supports=())`。这里没有单独的发生时间与有效时间区间；`valid_from` 兼任教学样例的事件有效起点。更复杂的区间、冲突裁决与生产身份系统不在此实现范围。

## 14 课路线

每课建议先读对应课程正文，再读 JSON，最后改一处输入并预测结果。

| 课 | 真实计算 | 看哪个 `results` 字段 | 动手挑战 |
| --- | --- | --- | --- |
| 01 | 空记忆与事件状态的同题回答 | `no_memory`, `explicit_memory` | 改 d3 城市，观察答案随输入改变 |
| 02 | 双时钟过滤与独立 gold 校验 | `rows`, `negative_control_ignore_valid_time` | 将查询 known_at 从 6 改到 8 |
| 03 | 保存、重载、幂等重放 | `same_state`, `new_insertions` | 用相同 ID 不同内容触发冲突 |
| 04 | 字段允许列表写入策略 | `decisions`, `rejected` | 加一个 secret 字段，解释拒绝原因 |
| 05 | 主体、租户、时态过滤后关键词匹配 | `current_keyword_ids`, `Alice`, `Bob` | 比较原始检索与当前状态检索 |
| 06 | 整条事实预算组装 | `packed`, `full_history` | 将 6 词预算改为 3、9 |
| 07 | 删除保留历史，来源撤销传播到派生结果 | `after_revoke_A_ids`, `after_revoke_A_B_ids` | 验证第二独立来源能保留事实 |
| 08 | 有损投影摘要与显式重建 | `allergy_summary`, `derived_after_explicit_rebuild` | 解释摘要为何回答不了旧时刻 |
| 09 | 固定关系序列的三跳遍历 | `paths`, `missing_edge_negative_control` | 删除 Atlas→Bob 关系 |
| 10 | 同预算下五个普通策略及特权诊断 | `baselines`, `privileged_oracle` | 按错误类型比较，而非只看总分 |
| 11 | 文本作为数据、租户隔离与跨租户支持拒绝 | `policy_accepts`, `cross_tenant_support_rejected` | 给恶意文本换措辞，确认不会执行 |
| 12 | 开发集外的公开变体与练习评分 | `public_transfer_variant`, `reference_grading` | 完成 starter，再跑 grade |
| 13 | 共享标量参数干扰与一比特有损编码 | `training_losses`, `latent_reconstruction` | 让两主体使用独立参数再比较 |
| 14 | 实验记录、配对符号检验算术与离线评分 | `experiment`, `paired_sign_test` | 指出独立性假设不成立的原因 |

完整中文课程入口见 [docs/learning](../../docs/learning/README.md)。

## 先做练习，再读参考解

编辑 `exercises/starter.py` 的 `select_current`。输入可能乱序，必须同时筛租户、主体、有效时间和入库时间；按每个 key 选最新版，并处理删除。不得改动输入。撤销过滤由 `MemoryStore` 负责，不属于此练习函数。

```sh
python -m labs.memorylab grade --implementation starter --output /tmp/memorylab-grade-before
# 编辑 exercises/starter.py 后，换一个输出目录
python -m labs.memorylab grade --implementation starter --output /tmp/memorylab-grade-after
python -m labs.memorylab grade --implementation reference --output /tmp/memorylab-grade-reference
```

读 `grading.json` 的 `results.cases`，逐条定位失败。参考解入口是 `exercises/reference.py`，实际实现位于 `core.select_current`。初始 starter 故意未完成，不以通过为目标；reference 应通过 12/12 个公开案例。评分也检查整份返回状态，避免靠碰巧匹配一个答案忽略主体隔离。

`challenge_variant.json` 是与开发集不同的 Tao/Lima→Quito 变体，含迟到更正、同名跨租户与删除。它随仓库公开，**不是隐藏测试**；看过标签后通过不能证明未知数据上的泛化。不要将练习通过数描述为真实学员学习效果。

## 预测与评分分开运行

```sh
python -m labs.memorylab predict --fixture development --strategy temporal --budget 18 --output /tmp/memorylab-pred
python -m labs.memorylab score --fixture development --predictions /tmp/memorylab-pred/predictions.json --output /tmp/memorylab-score
```

预测输出 `predictions.json`，是按查询顺序排列的 `{"prediction": 字符串或 null, "status": "ok"或"budget_exceeded"或"error"}` 记录列表；`prediction-record.json` 含 query、选中 ID、预算与状态，不含标签或评分。预测器只接收去除 gold 的查询。独立 `score` 读取已有预测与 fixture gold，输出 `score.json`。fixture 本身仍公开含标签，这是接口分离，不是防作弊沙箱。评分保留 status，预算失败或异常即使 prediction 与 gold 同为 null 也不得分。兼容手工字符串/null列表时视作调用者声明 status=ok；这类文件不能表示执行失败。

普通策略是 `no_memory`、`recent`、`full_history`、`simple_retrieval`、`temporal`。它们使用相同作用域、入库可见性与 word budget。`temporal` 再选有效时态状态；`simple_retrieval` 只匹配字面关键词。reader 从上下文取第一个匹配 key 的值。recent 仅保留最近入库一条；full-history 按入库时间和 ID 降序读全部可见记录，超预算明确返回 `budget_exceeded`，不悄悄裁剪，且计作不成功。这比较的是指定 pipeline，不证明历史信息本身更差。

10 的 `privileged_oracle` 先求正确双时钟状态，再用 gold 特权挑选对应证据，走同样的预算组装与 reader。仅诊断给对证据后是否读得出，不能部署或参与普通策略公平排名。`label_copy_ceiling` 另行复制标签评分。两者均 `uses_gold: true`。09 的一跳检索故意遗漏关系链，是失败对照，不是等价系统公平比较。

## 撤销、摘要与安全边界

supports 是 AND：一个派生事件需要所有支持可见。独立可替代支持用多个事件表达。撤销 A 后 B 及其派生结果保留；都撤销后才消失。撤销从其 known_at 起生效，历史入库快照仍可查看此前状态。派生事件不能早于支持的有效时间或入库时间；支持必须已存在且同租户，允许跨主体关系。

撤销只是读过滤，日志与持久化文件仍含原文，没有物理擦除、备份清理或参数遗忘。删除是追加墓碑，保留历史。撤销删除事件来源也会取消删除作用，使旧事实重新可见；实际隐私删除需要独立设计。

支持追踪不会自动理解事实过期。08 明确展示旧 Paris 摘要在 Berlin 更新后仍陈旧，再撤销旧摘要来源、根据新事件重建。生产系统需要额外失效规则。摘要只有真实支持 ID 才能声称有来源，写进 summary 不会自行成为权威。

文本始终是数据，没有 eval、shell、工具执行或 provider。11 只验证确定性程序的隔离与不执行文本，不证明任何 LLM 能抵抗提示注入。允许列表也不识别所有敏感内容。

## 产物与复现

每课写 `lesson-NN.json` 与 `manifest.json`；03 额外写 `lesson-03-store.json`。all 在同一目录写全部结果。grade、predict、score 同样有 manifest。

记录 envelope 含 schema_version、mode、version、lesson、config、inputs、results、fixture_hash、code_hash、content_hash、limits。fixture hash 覆盖两个公开 JSON；code hash 覆盖本目录全部 Python（含测试和 starter），修改练习会改变 hash；content hash 覆盖 inputs/results。manifest 包含各文件文本的 hash。digest 定义是排序键、UTF-8、紧凑规范 JSON 编码的 SHA-256；manifest 先把文件文本作为 JSON 字符串编码，不是 sha256sum 原始字节约定。产物不写机器绝对输出路径或当前时间，同版本输入与配置可比较内容。

14 给出预设教学假设与配对符号检验算术。样例重复主体、人工构造且很小，独立性不可信，p 值不构成真实模型效果或统计有效性证据。真实研究还需要未见测试、固定模型/提示、真实 token 与成本、重复运行及独立核验。这里 real_model_runs 为 0。

代码入口：`core.py` 管事件与机制，`experiments.py` 管预测/评分/特权诊断，`demos.py` 管实际计算，`__main__.py` 管 CLI 与记录，`tests/test_memorylab.py` 管行为验证。测试无需构建、安装或网络。测试失败应定位输入和状态，不能改 gold 来修复预测。
