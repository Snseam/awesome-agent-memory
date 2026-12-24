# 06｜检索到，不代表放得进去

上一章：[检索](05-retrieval.md) · 下一章：[更新与遗忘](07-updates-and-forgetting.md) · [课程目录](README.md)

本章结束时，你应能手算一个上下文装包过程，区分检索结果与实际使用的证据，说明预算单位，并设计同预算的对照。我们的实验没有调用 LLM，检查的是装包机制与证据覆盖，不是语言生成质量。

## 三条有用记录，也会互相挤占空间

假设问题需要 Alice 的城市与饮品偏好。候选有三条：

| 渲染后的文本 | 教学计数成本 | 对此问题的作用 |
| --- | --- | --- |
| `alice city: Berlin` | 3 | 必要 |
| `alice drink: tea` | 3 | 必要 |
| `alice project: learn python with examples` | 6 | 本问题不需要 |

预算是 6 时，先放项目记录会用完空间，两个必要事实都被丢弃；先放城市和饮品则刚好够用。保存的数据没有变，检索候选也没有变，最终输入却不同。因此“检索召回率为 100%”不能证明回答器拿到了全部证据。

我们先用一种容易看清的规则：按给定顺序遍历，能放就放，不能放就跳过。它没有搜索全局最优组合，也不理解哪些事实共同支持答案。简单并不意味着错误，但必须知道哪些职责由排序器承担，哪些职责由装包器承担。

## 先说清楚预算单位

MemoryLab 的 `words` 使用正则表达式 `\w+` 计数，输出字段叫 `budget_words` 和 `used_words`。这是**教学代理单位**，不是模型 tokenizer，也不是计费 token。英文词、标点和中文连续文本在这个规则下的处理，与真实模型分词可能差很多。

真实调用还需要给系统指令、用户问题、工具描述、消息格式与输出预留空间。本章的预算只计算记录渲染文本。若以后接入模型，应改用对应 tokenizer 和完整请求结构测量，不能拿这里的“6”直接换算延迟或费用。

## 代码讲读：顺序如何进入结果

下面的代码直接使用 [core.py](../../labs/memorylab/core.py) 的 `pack_context`：

```python
from labs.memorylab.core import Event, pack_context

city = Event("c", "demo", "alice", "city", "Berlin", 1, 1, "source-c")
drink = Event("d", "demo", "alice", "drink", "tea", 1, 1, "source-d")
project = Event("p", "demo", "alice", "project", "learn python with examples",
                1, 1, "source-p")
bad = pack_context([project, city, drink], budget=6)
good = pack_context([city, drink, project], budget=6)
assert [e.id for e in bad["events"]] == ["p"]
assert [e.id for e in good["events"]] == ["c", "d"]
assert bad["used_words"] == good["used_words"] == 6
```

读函数中的 `used + cost <= budget`：相等时允许放入；放不下的记录进入 `dropped_ids`，程序继续看后面的记录，不是立刻停止。可以手算预算 4：若项目在第一条，它放不下；随后城市被放入，用掉 3，饮品仍放不下。

输出保存完整 Event 对象，因此还可以追溯来源。然而 `render` 的简化文本只包含主体、键和值，没有把来源 ID 写入文字。若要给模型提供可引用的证据，应另行设计并计入来源标记的成本；当前实验不能据此宣称已经实现引用正确性。

## 同预算对照，比多塞一点更能说明问题

比较上面两种顺序时，候选、计数方式和预算相同，只改变顺序，因此能够把差异定位到装包行为。如果同时把预算从 6 改成 20、换排序器又换输入，则无法知道改善来自哪一步。

对本例，必要证据是 `{c,d}`。`bad` 的证据覆盖为 `0/2`，`good` 为 `2/2`，但它们都花了 6 个代理单位。若换成询问项目的问题，结论可能反转。不存在脱离任务的永远正确顺序。

还应保留完整历史或全部候选作为诊断对照，但超过同一预算的方案不能直接进入等成本排名。它可以帮助回答“所需信息原本是否存在”，不能悄悄获得更多输入后再宣称算法更好。

## 实验：预测 → 运行 → 对照 → 迁移

先用开发 fixture 中的渲染文本计算每条成本，预测哪些 ID 被保留、哪些被丢弃，再运行：

```bash
python -m labs.memorylab run 06 --output /tmp/memorylab-06
python -m json.tool /tmp/memorylab-06/lesson-06.json
```

查看 `packed` 中的 `events`、`used_words`、`dropped_ids` 与 `budget_words`；再对照 `candidate_ids`。默认候选为 d3、d6、d2，预算 6，保留前两条并丢弃 d2。检查 `used_words <= budget_words`，但不要把容量不变量当作质量合格：空装包也满足它。`full_history.status` 为 `budget_exceeded`，表示教学 harness 拒绝装入超预算的完整历史，不是某款真实模型运行失败；这里没有测试其压缩或截断方案。

**迁移变体（公开练习）**：用上面的代码把预算依次改成 0、3、4、6，再把项目改成长得多的文本。先手算，后运行。随后让同伴换一个需要两条证据的新问题，并重排候选；在不知道正确顺序的情况下解释你的选择。若设计“按最短文本优先”，必须同时构造一个长记录才是唯一证据的反例。

## 练习与参考答案

1. 装包没有超过预算，但必要证据被丢掉，哪个指标会揭示问题？
2. 为什么简单截断整段字符串可能比跳过一整条记录更难审计？
3. 把中文换成英文后代理计数变小，能否说调用费用降低？

<details>
<summary>参考答案</summary>

1. 必要证据覆盖、下游任务结果及 dropped IDs。预算合规只是容量条件。
2. 截断可能切掉主体、时间或否定词，形成含义不完整的事实；整条保留或丢弃更容易追溯。但整条装包也会浪费剩余空间，属于明确取舍。
3. 不能。需用实际模型 tokenizer 计算完整请求，并依据相应计费规则；这里没有测费用。

</details>

## 常见误解与掌握标准

“最多放满才算最好”忽略任务效用；“词数等于 token 数”混淆计量；“找到了就用上了”漏掉装包阶段。掌握标准是独立手算保留与丢弃 ID，解释边界预算，并为一种排序策略提出会失败的新题。

## 出处与证据卡

- MemGPT 的有限上下文与外部记忆层级为本章问题提供背景，但本实验只实现确定性装包，不复现其控制流程。[原论文 v2](https://arxiv.org/abs/2310.08560v2)、[本仓索引笔记](../../papers/stubs/memgpt-towards-llms-as-operating-systems.md)。
- 本仓[生命周期评测设计](../memory-lifecycle-evaluation.md)提供成本与效用的比较要求；[MemoryLab 源码](../../labs/memorylab/core.py)是这里计数规则的实际依据。
- [研究 Atlas](../research-atlas/README.md)证据卡须写明预算单位、排序、实际装包内容和遗漏证据；不要将代理计数标成模型实测成本。

下一章回到记忆库本身：当事实被纠正或撤销时，我们该如何改变可读取的状态？
