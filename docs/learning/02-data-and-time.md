# 02｜先定义数据，再回答“现在”

上一章：[记忆的边界](01-boundaries.md) · 下一章：[持久化与重放](03-persistence.md) · [课程目录](README.md)

本章结束时，你应能区分事件时间、入库时间和问题所指的时间，解释为什么旧消息晚到不应覆盖新事实，并在开发之前划分练习数据与未见变体。这里讨论的是合成事实记录，不要求理解数据库术语。

## 同一条事实有不止一个时钟

为避免日期解析分散注意力，MemoryLab 使用整数逻辑时间：10 比 20 早，但不规定它们相隔几分钟。看下面三条教学记录：

| 记录 | 内容 | 生效时间 `valid_from` | 系统收到时间 `ingested_at` |
| --- | --- | --- | --- |
| A | Alice 住在 Paris | 10 | 10 |
| B | Alice 搬到 Berlin | 20 | 20 |
| C | Alice 住在 Paris 的旧记录 | 15 | 30 |

在时间 35 问 Alice 现在住哪里，按照这些记录，答案是 Berlin。C 最近进入系统，却描述更早的状态。若问“时间 18 住哪里”，答案又变成 Paris。**最新到达、最近生效、问题所指时点不是同一回事。**

`valid_from` 在这个简化模型里表示事实开始有效的时间；`ingested_at` 表示系统何时获知；查询的 `valid_at` 表示想了解哪个时点。历史回放还要规定 `known_at`：允许使用信息的截止时间。例如回放时间 25 的系统状态，不能偷偷使用到 30 才入库的 C，即便 C 的内容描述时间 15。

现实记录还会区分发生时间、计划时间、持续区间及不确定日期。这里将确定性状态变更简化为一个生效点，下一次变更结束上一条状态。整数方便手算，不等于课程已经解决时区或自然语言时间理解。

## 一条记录需要表达什么

打开 [core.py](../../labs/memorylab/core.py)，找到 `Event`：`id` 标识事件；`tenant` 标识隔离空间；`subject` 标识被描述的人或对象；`key/value` 是事实；`source` 让事实能回到输入来源。`operation` 和 `supports` 后面用于删除和派生依赖。

不能用相同城市代替相同主体，也不能用“看起来合理”代替来源。Bob 的 Paris 记录再相关，也不能回答 Alice 的住所。来源身份回答“这个值从哪一条消息来”，不是在答案后随便附一个网址。直接陈述、推测和程序派生的结果也不应在解释时混为一谈。

## 代码讲读：先过滤，再比较新旧

下面直接使用实验包的接口，可在仓库根目录的 Python 中运行：

```python
from labs.memorylab.core import Event, select_current

rows = [
    Event("A", "demo", "alice", "city", "Paris", 10, 10, "message-A"),
    Event("B", "demo", "alice", "city", "Berlin", 20, 20, "message-B"),
    Event("C", "demo", "alice", "city", "Paris", 15, 30, "message-C"),
]
now = select_current(rows, "demo", "alice", valid_at=35, known_at=35)
past = select_current(rows, "demo", "alice", valid_at=18, known_at=35)
assert now[0].id == "B"
assert past[0].id == "C"
```

函数先排除主体不匹配、尚未生效、尚未入库的记录，再对同一个 `key` 比较 `(valid_from, ingested_at, id)`。这里 `id` 是确定性的平局处理，不是证据可信度；两条同一时点的矛盾陈述由它选出一条，并不能说明事实争议已经解决。第七章会区分这种机械规则与真正的冲突处理。

手算 `past`：B 在 20 才生效，所以不可用；C 在 15 生效，比 A 的 10 新。若保持 `valid_at=18`，把 `known_at` 改为 25，C 尚未入库，应改选 A。两者的值虽然都是 Paris，所依赖的来源不同，这正是只看答案会漏掉的差异。

## 在调试前划分数据

**gold answer** 是期望答案，**gold evidence** 是支持该答案的记录。一个系统可能猜对城市却取错来源，也可能取到了来源但拼错答案。因此两者要分开检查。

[development.json](../../labs/memorylab/fixtures/development.json) 用于观察和调试；[challenge_variant.json](../../labs/memorylab/fixtures/challenge_variant.json) 用于迁移练习。先固定划分，再修改策略。公开课程的 challenge 不是密封测试：看过它并据此调试后，就应标为已见，并让同伴给一个新变体。不能反复针对同一组题修代码，还报告“从未见过的测试全部通过”。

只换城市名能够发现最浅的硬编码；要检查时间机制，还应改变到达顺序、延迟跨度、缺失记录和查询时点。数据变化应围绕要测的能力，而不是随机加很多行。

## 实验：预测 → 运行 → 对照 → 迁移

先为 A、B、C 写出“按到达顺序取最后一条”和“按问题时点过滤后取最新生效事实”的结果，再执行：

```bash
python -m labs.memorylab run 02 --output /tmp/memorylab-02
python -m json.tool /tmp/memorylab-02/lesson-02.json
```

对照 `results.rows` 的逐题查询，而不只看顶层示例 `inputs.query`。默认数据有 7 题：时间策略得到 7 个正确答案，`negative_control_ignore_valid_time` 得到 6 个。找到目标时点为 4、已知截止点为 10 的那一行：期望值为 Lyon，忽略生效时点的策略读到了 Berlin。这个负对照故意少一个条件，用来定位机制，不代表一个公平调优过的生产系统比较。保存 `manifest.json` 与解释；这 7 道公开合成题不能证明统计显著性或泛化。

**迁移变体（公开练习）**：在代码片段中把 B 的入库时间改为 40。分别查询 `(valid_at=35, known_at=35)` 和 `(valid_at=35, known_at=45)`。先预测，再运行。两次可用证据不同，不同答案未必是程序不稳定。你还应解释：系统依据已知记录回答，与现实世界绝对真实的住所是不是同一件事？随后请同伴提供未见的时间和主体组合，检查自己能否独立迁移。

## 练习与参考答案

1. 消息说“我将在时间 50 搬到 Rome”，在时间 40 入库，能立即替换当前住所吗？
2. Alice 没有任何记录时，可以借 Bob 的同名事实补全吗？
3. 两个结果的城市相同但来源不同，评测为何仍要保存来源？

<details>
<summary>参考答案</summary>

1. 不能仅因已入库就替换当前事实；计划与实际变更也应区别。简单的 `valid_from` 模型只适用于已明确约定的状态数据。
2. 不可以。主体属于可用性条件，内容相似不能绕过它。没有证据时返回未知比编造归属更正确。
3. 来源不同可能意味着用了未来信息、跨主体数据或已撤销记录。答案字符串相同会遮住这些链路错误，也会影响后续纠正和删除。

</details>

## 常见误解与掌握标准

“数据库最后一行就是最新事实”混淆两个时间；“历史问题只需过滤生效时间”忽略当时可知性；“答案正确就不必检查来源”会掩盖泄漏。掌握标准是独立手算一个乱序时间线，为新问题写出答案及来源，并诚实说明测试集是否已参与开发。

## 出处与证据卡

- LongMemEval 将知识更新与时间推理列为不同能力；本章合成题不是其官方子集。[原论文 v2](https://arxiv.org/abs/2410.10813v2)、[本仓 canonical benchmark](../../benchmarks/longmemeval.md)。
- 本仓[生命周期评测设计](../memory-lifecycle-evaluation.md)提供乱序事件与查询时点的研究问题。文档中的设计方案与本课程的合成运行须分别标记。
- 在[研究 Atlas](../research-atlas/README.md)证据卡中填入划分、`valid_at`、`known_at` 与 gold 来源；没有这些条件的“时间记忆正确”过于含糊。

下一章将保存这些记录，并检查重启与重放是否改变已经定义好的语义。
