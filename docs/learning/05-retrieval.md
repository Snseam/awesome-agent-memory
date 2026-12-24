# 05｜把正确证据找出来

上一章：[写入选择](04-write-policy.md) · 下一章：[上下文预算](06-context-budget.md) · [课程目录](README.md)

本章结束时，你应能手算一个简单检索分数，区分可用性过滤与相关性排序，并用来源记录判断“找到了证据”而不是只判断答案看起来合理。检索是读路径的一步；它不会自动补回第四章已经丢弃的信息。

## 相关，不等于可以使用

问 Alice 的当前城市时，Bob 的 `city=Paris` 与问题共享单词，Alice 的旧 `city=Paris` 也很相关，但两者都不能直接成为当前答案。前者主体不同，后者可能过时。正确读路径是先明确主体和时间，再排序合法候选。

MemoryLab 的两个函数分工不同：`store.current(...)` 处理可见来源、主体和时态；`retrieve(...)` 对传入候选做关键词排序，并再次检查主体。`retrieve` 自己没有 `valid_at` 参数，因此直接把全部原始事件传进去，并不会自动获得完整的时间语义。这是阅读 API 时必须检查的前提。

## 一种能手算的关键词排序

[core.py](../../labs/memorylab/core.py) 中的 `words` 将文字转小写，用正则表达式取出连续单词字符；`retrieve` 把问题与记录的 `key + value` 转成集合，统计交集大小。重复同一个词不会多得分。

| 候选记录 | 问题 `city Berlin` 的交集 | 分数 |
| --- | --- | --- |
| `city: Berlin` | city、berlin | 2 |
| `city: Paris` | city | 1 |
| `drink: tea` | 空 | 0 |

零分记录不返回；同分时比较生效时间，再用事件 ID 保持确定顺序。这不是语义理解：问题写成 `residence`，与 `city` 没有共享词，相关事实可能完全找不到。简洁基线的价值正是容易定位这种失败，而不是假装解决了同义词。

## 代码讲读：连接状态选择和检索

```python
from labs.memorylab.core import Event, MemoryStore, retrieve

store = MemoryStore()
for event in [
    Event("r1", "demo", "alice", "city", "Paris", 10, 10, "message-1"),
    Event("r2", "demo", "alice", "city", "Berlin", 20, 20, "message-2"),
    Event("r3", "demo", "bob", "city", "Paris", 30, 30, "message-3"),
]:
    store.add(event)
eligible = store.current("demo", "alice", valid_at=35, known_at=35)
hits = retrieve(eligible, "city", "demo", "alice", limit=2)
assert [e.id for e in hits] == ["r2"]
```

第一步产生当前可用候选，第二步找相关项。尝试把 `eligible` 换成 `list(store.events.values())`，查询 Alice 的 `city Paris`：旧事实会得到更高词面分。这不是排序函数突然坏了，而是调用者给它的候选范围没有履行时间前提。

还要注意：当前状态只保留每个事实键的一条有效记录。若任务是“比较搬家前后住所”，仅使用 `current` 也不够，需要按历史时点分别查询，或专门检索事件历史。一个为当前事实设计的接口不能直接冒充所有历史问答接口。

## 用证据指标分开定位错误

若某问题需要记录 `{r2, r7}`，检索结果是 `{r2, r8, r9}`，则证据召回率为 `1/2`，精确率为 `1/3`。前者问“需要的找回多少”，后者问“取回的有多少有用”。此处的分母来自人工标注的必要证据集合，不是程序自己挑出来的答案。

提高 `limit` 可能找回 r7，也可能塞入更多噪声，因此不能只报告召回率。下一章还会遇到输入预算：检索到了，不代表最后能放进去。对需要多条证据的问题，命中其中一条通常不够。若任务本来没有可用答案，应另设未知／拒答检查，不能用空 gold 集合的除法掩盖这一类。

这组示例没有 LLM reader，来源命中率不是最终自然语言回答准确率。真实系统至少要分别观察候选、检索结果、组装上下文、回答和引文，才能找到损失发生在哪一步。

## 实验：预测 → 运行 → 对照 → 迁移

先在开发 fixture 中找一个当前事实与一个旧事实，预测关键词排名及主体过滤的结果，再运行：

```bash
python -m labs.memorylab run 05 --output /tmp/memorylab-05
python -m json.tool /tmp/memorylab-05/lesson-05.json
```

对照结果时，先看事件 ID，再看值。默认 `unfiltered_keyword_ids` 为 `["d3", "d8", "d1"]`，`current_keyword_ids` 只剩 `["d3"]`。Alice、Bob 和另一个 tenant 的 Alice 分别得到 Berlin、Paris、Rome；同名主体不代表同一隔离空间。解释未取回记录是主体不匹配、时间不可用、词面零分，还是被 `limit` 截断。仅凭“检索效果不好”无法决定改哪一层。

**迁移变体（公开练习）**：保持数据不变，把查询从 `city` 改成 `residence`，先预测再运行；再新增与 gold 同义但不共享词的表达，讨论关键词基线的边界。提出一种改进，例如有限同义词表，并另外设计一个会被该改进误召回的负例。使用同伴提供的新词检查，不要只展示你亲手添加的词。

## 练习与参考答案

1. 取回五条记录，所需的两条全部在其中，精确率和召回率分别是多少？
2. Bob 的结果相关性最高，能否先保留再让模型决定是否使用？
3. 向量检索能否直接解决所有旧事实问题？

<details>
<summary>参考答案</summary>

1. 精确率 `2/5`，召回率 `2/2=1`。这不代表组装和回答阶段一定成功，也不说明额外三条没有代价。
2. 本任务应先按主体过滤。让后续模型猜归属既增加错误机会，也可能把其他主体数据暴露给不该看到它的路径。
3. 不能。语义相似度没有自动表达事实有效期、入库可知性或来源撤销。可以换排序机制，但可用性条件仍需明确。

</details>

## 常见误解与掌握标准

“命中答案字符串就是找到正确证据”忽略来源；“更强 embedding 可以代替时间逻辑”混淆能力；“返回越多越好”忽略噪声与预算。掌握标准是独立手算交集分数，设计一个同义词漏检和一个旧事实误取反例，并为多证据问题计算召回率与精确率。

## 出处与证据卡

- LongMemEval 将系统分成 indexing、retrieval、reading，适合用来理解阶段诊断。[原论文 v2](https://arxiv.org/abs/2410.10813v2)、[本仓 canonical benchmark](../../benchmarks/longmemeval.md)。这里的词面检索不是对论文方法或分数的复现。
- 本仓[过时事实评测笔记](../../benchmarks/stalebench.md)是继续研究当前／过时证据诊断的入口；其笔记状态与独立运行结果应分别阅读。
- [研究 Atlas](../research-atlas/README.md)卡片应记录候选过滤、排序、`limit`、gold evidence 和题型，不能只留下一个百分比。

下一章将看到：已经检索到的证据，仍可能在上下文组装时丢掉。
