# 03｜让记忆跨过一次程序重启

上一章：[数据与时间](02-data-and-time.md) · 下一章：[写入选择](04-write-policy.md) · [课程目录](README.md)

本章目标是验证“保存—关闭—重新载入—得到相同状态”，并理解事件记录与当前状态的区别。学会 `json.dump` 还不够：我们还要检查重复写入、身份冲突、来源以及格式版本。

## 为什么不只保存一个城市变量

`city = "Berlin"` 可以回答当前问题，却没有告诉我们谁住在这里、信息何时生效、过去是什么、谁提供了依据。把变量直接写入文件，重启后虽然还能看到 Berlin，第二章的历史查询仍无法完成。

MemoryLab 保存的是事件集合，查询时再从事件计算当前状态。Alice 的 Paris 和 Berlin 都可以存在；“当前只返回 Berlin”并不意味着 Paris 的事件已被物理删除。这样更容易说明更新过程，也允许按历史时点查询。代价是记录会增加，而且必须明确定义投影规则。

可以把事件看成一摞收据，当前状态看成按某个截止点整理出的账单。收据并不自动保证真实，它只是让计算可追溯。若原始事件本来就是错误陈述，稳定重放只能稳定重现这个错误，不能把它变成事实。

## 身份、幂等和冲突

一次事件在网络重试中可能被提交两次。`MemoryStore.add` 以 `id` 判断是否已经存在：相同 ID、相同内容再次写入，返回 `False`，不增加记录；相同 ID、不同内容则抛出错误。

这个性质称为**幂等**：重复执行同一项写入不会重复产生效果。它不等于“相似句子自动去重”。用户两天说了两遍同一句话，可能是两个不同事件；反过来，一次事件重试时换了新 ID，程序也无法凭空知道它是重试。稳定的事件身份需要由输入处理流程维护。

来源 `source` 与事件 `id` 也不同。一份消息可能派生多条事实，共用一个来源但有不同事件 ID。后面撤销这份来源时，才能检查相关记录，而不是只猜哪个文本看起来相似。

## 代码讲读：保存的究竟是什么

下面直接调用 [core.py](../../labs/memorylab/core.py) 的实际接口，使用临时目录避免覆盖已有文件：

```python
from pathlib import Path
from tempfile import TemporaryDirectory
from labs.memorylab.core import Event, MemoryStore

store = MemoryStore()
event = Event("e1", "demo", "alice", "city", "Paris", 10, 10, "message-1")
assert store.add(event) is True
assert store.add(event) is False

with TemporaryDirectory() as folder:
    path = Path(folder) / "memory.json"
    store.save(path)
    restored = MemoryStore.load(path)
    before = store.current("demo", "alice", valid_at=20, known_at=20)
    after = restored.current("demo", "alice", valid_at=20, known_at=20)
    assert before == after
```

`save` 写出 `schema_version`、事件与撤销记录。`load` 检查版本，再通过 `add` 重建存储，而不是不加判断地把 JSON 当作可信对象。`save` 使用新建模式，目标文件已存在时失败，这让课程实验不悄悄覆盖旧快照。实际修改格式时，需要明确迁移方法；仅把版本数字从 1 改为 2，不会自动转换数据。

这段代码没有调用模型、没有运行训练，也没有“让 LLM 永久记住”。它证明应用能保存并恢复外部状态。若真正接入模型，还需要在每次调用前选择记录并组装上下文。

## 手算一次重放

依次写入 `e1: Paris@10`、`e2: Berlin@20`、再次提交同一个 e1。事件数应为 2，时间 25 的当前值是 Berlin。保存、载入后，事件数和查询结果都应不变。

再考虑把第三次提交改为“ID 还是 e1，值却为 Rome”。若允许它静默替换，历史来源 e1 的含义被改掉，旧运行也无法解释。因此教学实现拒绝这次碰撞。真正的纠正应写成新事件，并表达新的生效时间，而不是偷偷改过去。

如果事件不依赖其他事件，改变输入遍历顺序应不改变查询结果，因为 `select_current` 比较的是时间与 ID，而不是“最后一行”。后面的派生事件则有额外约束：引用的支持事件要先存在，不能把任意乱序重放都当成合法输入。

## 实验：预测 → 运行 → 对照 → 迁移

先写下重复事件会不会增加计数、重启会不会改变当前值、格式版本不支持时应该如何处理，再运行：

```bash
python -m labs.memorylab run 03 --output /tmp/memorylab-03
python -m json.tool /tmp/memorylab-03/lesson-03.json
```

对照保存前后状态与重复写入行为。默认结果的 `events_before` 和 `events_after_replay` 都为 8，`new_insertions` 为 0，`same_state` 为 true；`file` 指向同目录的 `lesson-03-store.json`。打开它与运行清单，把“能读回文件”和“读回后查询语义一致”分开记录。后者才是本章要验证的行为。

**迁移变体（公开练习）**：在上面的代码中增加另一个用户 Bob 的相同城市，然后在重新载入后分别查询 Alice 与 Bob；接着尝试给 e1 换值，确认出现身份冲突。最后，在临时目录里手动把保存文件的 `schema_version` 改成未支持的数字，预测并验证 `load` 的结果。只操作你的临时文件。完成后请同伴提供你没见过的重复与冲突组合，先解释再运行。

## 练习与参考答案

1. 两个事件内容相同、ID 不同，教学实现会保留几条？这一定是 bug 吗？
2. 保存了 100 条事件，当前只返回 6 条，另外 94 条是否丢失？
3. 这段 JSON 保存代码能否证明程序突然断电时仍能恢复？

<details>
<summary>参考答案</summary>

1. 两条。可能代表两次真实观察，也可能是上游未保留稳定身份导致的重复；要看数据语义，不能只比较句子。
2. 不一定。当前状态是按主体、时间和事实键投影的结果。查看事件集合与历史查询，才能判断旧信息是否仍存储。
3. 不能。这里没有事务、原子替换、损坏文件修复或多进程并发控制。正常保存后的重载一致，不等于崩溃恢复保证。

</details>

## 常见误解与掌握标准

“写成 JSON 就等于可靠数据库”忽略并发与故障；“事件不变所以数据永远不能删除”混淆审计方式与保留政策；“文件相同所以语义相同”忽略读取代码与版本。你应能独立展示正常重载一致、重复写入幂等和冲突拒绝三个证据，并说明本实现不保证的故障情形。

## 出处与证据卡

- MemGPT 使用记忆层级与上下文管理组织有限输入；本章仅把它作为理解外部存储与当前上下文不同的研究入口，不声称复现其系统。[原论文 v2](https://arxiv.org/abs/2310.08560v2)、[本仓索引笔记](../../papers/stubs/memgpt-towards-llms-as-operating-systems.md)。索引笔记是 stub，不是独立复现实验。
- 实际机制依据：[MemoryLab 源码](../../labs/memorylab/core.py)、[生命周期评测设计](../memory-lifecycle-evaluation.md)。本章的持久化方案是教学选择，并非上述论文的性能结论。
- 在[研究 Atlas](../research-atlas/README.md)卡片记录格式版本、代码版本、保存前后比较和失败条件。运行清单与文件存在，不应被标成产品级可靠性证明。

接下来我们问一个更难的问题：既然能保存，是否应该把所有输入都保存？
