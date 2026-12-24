# 00 环境与学习方法

## 学习目标

从仓库根目录运行实验，找到 JSON 结果，分清预期与观察，为失败提供可检查的记录。需要会 Python 函数、列表、字典和文件读写；不要求向量数据库或 Agent 框架经验。

## 一个理解检查

```python
events = [
    {"person": "alice", "city": "Paris", "month": 1},
    {"person": "alice", "city": "Berlin", "month": 2},
]
print(events[-1]["city"])
```

输出 Berlin 只说明列表最后一个元素是什么。旧记录晚到，或者最后一条来自 Bob，还能正确回答 Alice 当前的城市吗？**数据结构的结果，不自动等于问题要求的事实。**

## 环境与首次运行

在终端进入仓库根目录：

```bash
python --version
python -m labs.memorylab run 01 --output /tmp/memorylab-01
```

要求 Python 3.10+。系统仅提供 `python3` 时替换解释器名称。核心实验只使用标准库，没有安装步骤、网络下载或 API key。输出使用自己的新目录，不要用系统目录或重要文件目录。

Windows 可将输出路径换成 `./memorylab-output/lesson-01`；`/tmp/...` 是 macOS/Linux 示例。实际验证的平台范围见 [验证记录](verification.md)。

需要隔离解释器时，可选用虚拟环境，它不是必需条件：

```bash
python -m venv .venv
```

macOS/Linux 用 `source .venv/bin/activate`；Windows PowerShell 用 `.venv\Scripts\Activate.ps1`。无法激活时可直接调用虚拟环境中的解释器，不必为课程调整系统安全策略。

## 读懂产物

每课输出 `lesson-NN.json` 与 `manifest.json`。前者保存计算场景与结果，后者说明运行及数据版本。先读模式，再看输入、结果与限制，不要只截一个分数。

```bash
python -m json.tool /tmp/memorylab-01/lesson-01.json
python -m json.tool /tmp/memorylab-01/manifest.json
python -m unittest discover -s labs/memorylab/tests -v
```

最后一条检查发布实现的行为，不是你的结课考试。字段与正文不同时，保留版本及完整输出反馈，不要修改结果迎合教材。

## 学习记录

```text
问题：我在判断什么？
预测：运行前认为会发生什么，为什么？
观察：哪个状态或输出字段支持判断？
反例：改变哪个输入后，结果是否仍符合预期？
边界：这个实验尚不能证明什么？
```

“我预计柏林”和“程序输出柏林”必须分开。预测错误值得保留；每次先改一个因素，便于定位原因。

## 常见故障

| 现象 | 检查方法 |
| --- | --- |
| `No module named labs` | 是否在仓库根目录，版本是否含课程文件 |
| 语法错误 | Python 是否至少 3.10，是否误复制 Markdown 围栏 |
| 输出路径报错 | 使用新的个人目录，不删除不认识的数据 |
| JSON 太长 | 用 `python -m json.tool`，聚焦当前课的字段 |
| 参考解通过、自写实现失败 | 检查条件与不变量，不用复制答案替代算法 |

## 练习

1. 在列表最后加入 Alice 一月的旧巴黎记录，解释“最后一条”的问题。
2. 再加入 Bob 的巴黎记录，说明查询至少需要哪两个条件。
3. 保存第一课的一条真实观察，解释为什么它不是 LLM 效果证据。

<details>
<summary>参考答案与自检</summary>

1. 列表顺序可能是入库顺序，不能代替事实生效时间。
2. 至少明确主体与查询时点；来源、所查询属性也需要确定。
3. 默认运行是合成数据上的确定性机制，没有真实生成模型及其评分过程。引用实际输出，不把预期值填写成实测。

独立解释这三点后进入下一课。

</details>

下一章：[01 边界与术语](01-boundaries.md) · [课程首页](README.md)
