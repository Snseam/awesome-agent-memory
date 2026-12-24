# 关系与谱系：先解释边，再看图

[入口](README.md) · [研究谱系](research-lineage.md) · [原子关系](../../evidence/claims.json) · [研究图谱](../../evidence/research-map.json) · [方法](methodology.md)

**这套图把“谁引用谁”“沿用了什么”“哪些条件限制结论”分开表达。** 它不是因果图，也不把更晚发表、术语相似或分数更高自动画成继承。完整来源定位、适用范围和可比条件以数据记录为准；下面只呈现便于阅读的代表边，不复制整份台账。

## 三层对象，不共用一种箭头

| 层 | 节点与关系 | 可以怎样使用 |
| --- | --- | --- |
| 证据台账 `claims.json` | 原子主张及 `source_refs`；关系带 scope、comparability 和证据身份 | 检查具体原文，区分作者结果、方法描述和待测假说 |
| 研究图谱 `research-map.json` | 里程碑、谱系连接、争论、课程交叉核对 | 从研究问题导航到相关 claim 与课程；不产生新效果结论 |
| 概念映射 `concepts.json` | 作者分类与教学词汇之间的 crosswalk | 解释概念对应程度；`related_to` 不是分类完全相同，也不是实验支持 |

论文级 `cites` 使用代表机制 claim 作端点，是为了连接已有记录；它不表示该 claim 的内容支持另一 claim。图中箭头按关系的 from／to 方向绘制，不统一解释成由旧到新的技术进步。

## 首版机制关系

下面保留最初的局部子图；新增谱系、争论和生命周期关系通过后续表格与专题导航，不把所有边挤成一张全景图。

```mermaid
flowchart TD
    CL006[CL006 时间提取器是作者结果的条件]
    CL025[CL025 有效时间政策假说: 未执行]
    CL011[CL011 reflection保存来源指针]
    CL024[CL024 依赖失效减少陈旧答案假说: 未执行]
    CL009[CL009 queue清出后仍有持久记录]
    CL008[CL008 当前与外部上下文分层]
    CL006 -->|qualifies: REL001| CL025
    CL011 -->|motivates: REL002| CL024
    CL009 -->|distinguishes: REL003| CL008
```

## 谱系边：引用与局部继承

| 代表边 | 原文定位 | 可说与不可说 |
| --- | --- | --- |
| REL004–005：Transformer-XL／RAG `cites` Memory Networks | [Transformer-XL v3 §3.2](https://arxiv.org/pdf/1901.02860v3)；[RAG v4 §1、§5](https://arxiv.org/html/2005.11401v4) | 作者将缓存或文档索引与记忆研究联系；不能据此断定完整方法继承或效果来源 |
| REL006：Memorizing Transformers `extends` Transformer-XL | [Memorizing Transformers v1 §3](https://arxiv.org/html/2203.08913v1#S3) | 明确沿用前段缓存和顺序分段；继承范围限于这些组件 |
| REL007–009：MemGPT、A-MEM 的相关工作引用 | [MemGPT v2](https://arxiv.org/html/2310.08560v2)；[A-MEM v11 §1–3](https://arxiv.org/html/2502.12110v11) | 引用记录可核查；不把调度、组织与文本检索视为同一机制 |
| REL022：Reflexion v4 `cites` Generative Agents | [Reflexion v4 §1首段、参考文献 19](https://arxiv.org/html/2303.11366v4) | 只确认所读 v4 的引用；Reflexion 首版早于 Generative Agents 首版，不能倒推首版继承、影响方向或引用最早出现时间 |

因此，谱系应同时保留首次公开与所读版本。一个较早研究的后续版本引用较晚研究并不矛盾；删掉版本信息、只画年份箭头才会造成误读。A-MEM 与 Generative Agents 的概念相似，也不足以补写本轮未确认的引用边。

## 争论边：反例限制的是哪个命题

REL010–011保留同论文中足以限制概括的例外；REL012强调压缩时查询是否已知；REL014区分相对优势与绝对不退化；REL015区分找回相关 session 与保留充分答案证据。它们的作用是缩小命题适用范围，不是给方法贴永久优劣标签。来源与可比矩阵见[设计争论](contested-design-choices.md)。

REL013另把 HippoRAG 的查询上下文损失与 HippoRAG 2 的统一 backbone 比较联系起来：提醒读者检查表示和链接变化，而不是把新系统全部收益归给图结构。两篇论文的默认条件不同，不能沿这条 `qualifies` 边计算因果贡献。

## 生命周期边：有来源不等于正确撤销

| 边 | 所连接的区别或动机 | 证据边界 |
| --- | --- | --- |
| REL001：CL006 `qualifies` CL025 | 时间提取能力限定有效时间政策假说 | [LongMemEval v2 §5.4、附录 E.4](https://arxiv.org/html/2410.10813v2)；不是假说已经验证 |
| REL002：CL011 `motivates` CL024 | reflection 来源指针启发依赖失效实验 | [Generative Agents v2 §4.2](https://arxiv.org/html/2304.03442v2#S4.SS2)；指针本身不证明正确撤销 |
| REL003／REL018：当前上下文、持久记录与事实再推导不同 | CL009 `distinguishes` CL008；CL063 `distinguishes` CL009 | [MemGPT v2 §2](https://arxiv.org/html/2310.08560v2#S2)；[Uproot v1 §4–7](https://arxiv.org/html/2612.21492v1)；不同操作及验收对象 |
| REL016–017：支持集合区别与条件性正例 | CL059 `distinguishes` CL011；CL061 `motivates` CL024 | [Losing Track v1 §3–5](https://arxiv.org/html/2612.28144v1)；给定精确支持集合不证明自动抽取可靠 |
| REL019：共享人物串线启发隔离诊断 | CL068 `motivates` CL026 | [My Mom v1 §5–10](https://arxiv.org/html/2612.25673v1)；不是已测跨租户越权 |
| REL020–021：当前值与 reader 条件限定时间结论 | CL071 `qualifies` CL025；CL072 `qualifies` CL006 | [StaleBench v1 §3–5.3](https://arxiv.org/html/2611.19752v1)；不能用当前值评测认证历史查询，也不能由排序收益推出回答收益 |

这里的后续工作没有推翻前驱的原始目标。行为模拟中的来源指针、操作系统式队列调度、授权来源撤回和事实遗忘在解决不同问题。把它们放在一起，是为了提出更精确的接口与实验，完整分析见[生命周期反例](lifecycle-counterevidence.md)。

## 新增边的判据

- `cites`、`similar_to`、`precedes` 用于发现；保留来源提供方、版本与时间，不能升级成支持。
- `extends` 要求原文明确说明沿用的方法组件，并在 scope 中写清继承限度。
- `qualifies`、`distinguishes` 说明适用条件或对象不同；不能把条件不匹配包装成直接反驳。
- `supports`／`contradicts` 要指向明确结果主张，并逐项比较任务、样本、模型、预算、指标与设计；支持不沿路径传递。
- `motivates` 表示来源启发了研究方向；`tests` 要有真正执行的检验记录，不能把未运行协议画成已测试。
- `reproduces` 要有运行产物、目标版本、条件偏差及结果状态；教学 fixture 和作者重跑不具备本仓独立复现身份。

本版没有用跨论文 `contradicts` 或因果箭头填充图形。没有边表示尚未登记，不表示关系不存在；可视化距离、节点数量和入度也不编码可信度。AI 可以沿图找到需要核查的原文，不能沿图生成“已经证明”。
