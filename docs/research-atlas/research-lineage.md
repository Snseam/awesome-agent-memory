# 研究谱系：从可寻址记忆到经验与生命周期控制

[研究地图](README.md) · [关系规则](relations.md) · [证据卡](../../evidence/claims.json) · [检索与回答](retrieval-and-answer-quality.md)

本页选取八个机制转折点，回答“记忆究竟保存什么、谁决定读写、过去的信息怎样影响下一步”。这是有界谱系，不是优先权排名或完整历史。前四项是神经记忆、语言建模和知识增强的技术前驱，不能直接当作今天的 agent memory 系统。表中年份按首次公开，证据按固定版本；首发较早、被引用、方法被沿用是三种不同关系。

## 八个问题转折

机制描述为 `source_checked`；作者观察的失败另标 `author_report`。最后一列同时列出原文限制与本页的适用范围判断，不表示整个领域尚无解决方案。

| 首发／所读版本 | 当时要解决的问题与已有局限 | 具体机制变化 | 仍未解决或不能据此推出 |
|---|---|---|---|
| **Memory Networks，2014／v11（2015）** | 将事实压进隐状态后，难以单独读写、检索支持事实 | 以可寻址槽位及输入、更新、输出、响应四模块组织记忆；具体文本模型检索支持句（CL027） | 该实现训练使用支持句标注；容量满后的遗忘只是提议，未实验验证（CL036）。[§2、§3.1](https://arxiv.org/html/1410.3916v11#S2) |
| **Transformer-XL，2019／v3** | 固定段落切分使上下文断裂，跨段信息不能直接流动 | 缓存前段隐状态作为后段扩展上下文，配合相对位置编码；梯度仍在当前段内（CL028） | 改变的是语言模型状态复用；并未建立用户事实的审计、有效期或删除协议。[§3.2–3.3，PDF pp.3–4](https://arxiv.org/pdf/1901.02860v3) |
| **RAG，2020／v4（2021）** | 参数知识难修改，早期检索增强偏向抽取任务 | 将预训练检索器、Wikipedia索引与生成器结合，对检索文档作潜变量边缘化；区分按序列与按token的两种形式（CL029） | 外部文本可替换不等于对个人经历持续写入、冲突裁决或派生删除。[§2、§5](https://arxiv.org/html/2005.11401v4#S2) |
| **Memorizing Transformers，2022／v1** | 有限局部缓存难直接访问较远输入；重新学习权重成本高 | 保留过去输入产生的key/value，在一层用近邻检索与局部注意力结合（CL030） | §3实现按文档清空外部记忆，训练时旧表示还可能陈旧；不能把它当作跨会话用户档案。[§3.1–3.2](https://arxiv.org/html/2203.08913v1#S3) |
| **Reflexion，2023-03／v4** | agent试错后缺少可供下一次尝试使用的语言反馈 | Actor、Evaluator与Self-Reflection形成循环，把反馈总结留在episodic buffer，改变后续尝试而不更新模型权重（CL031） | 原实现通常只保留1–3条经验；局部最优与反馈可靠性仍有限制，不能据此宣称无限长期学习（CL038）。[§3、§5](https://arxiv.org/html/2303.11366v4#S3) |
| **Generative Agents，2023-04／v2** | 经验流过长，单纯罗列观察难以综合并维持行为连续 | 按最近访问、重要性和相关性检索；reflection作为新记忆回写并保留来源指针（CL032、CL011） | 作者仍观察到漏检、片段不全与事实润饰（CL039，`author_report`）；行为可信度不等于事实可靠性。[§4.1–4.2、§6.5.2](https://arxiv.org/html/2304.03442v2#S4) |
| **MemGPT，2023-10／v2（2024）** | 固定上下文无法同时容纳完整历史和当前任务材料 | 用函数移动主上下文与外部存储的数据，heartbeat串接调用；队列管理器另负责容量预警和清出（CL033、CL008–009） | “虚拟上下文”不取消实际窗口；队列清出后仍可读回，不是永久删除。[§2–2.4](https://arxiv.org/html/2310.08560v2#S2) |
| **A-MEM，2025／v11** | 研究目标转向记忆的组织方式，而非仅追加与取回记录 | 新交互形成含原文和生成属性的note，经近邻筛选与LLM建链；新信息可更新既有note的上下文、关键词、标签（CL034–035） | 作者承认组织质量受基础模型影响（CL040）；连接与改写本身不是事实纠错、时间冲突裁决或可追溯删除的证明。[§3、§6](https://arxiv.org/html/2502.12110v11#S3) |

## 三条分支，四个实质变化

**第一条：把过去的信息变成可操作对象。** Memory Networks的重要切入点是把存储及读写从压缩隐状态中显式分离；但它的通用框架与论文实际验证的文本实现必须分开。Transformer-XL延续的是跨段状态问题。它在§3.2引用Memory Networks来解释“memory”的联系，这只能登记引用；不能把所有跨段缓存视为后者的实现。Memorizing Transformers的§3则明确采用Transformer-XL式缓存和顺序分段，因此可以登记局部方法继承。继承范围仅限这些组件，不能扩张为模型、训练与全部结论都被继承（REL004、REL006）。[Transformer-XL §3.2](https://arxiv.org/pdf/1901.02860v3)；[Memorizing Transformers §3](https://arxiv.org/html/2203.08913v1#S3)。

**第二条：从状态复用到检索后生成。** RAG在相关工作中把文档索引类比为外部记忆，并引用Memory Networks；同时明确区分预训练检索器／生成器与早期任务专用训练。这里可确认的是作者定位及引用，不能据此画“Memory Networks发展成RAG”的单线箭头（REL005）。对研究设计更有用的区别是：RAG读原文片段，Memorizing Transformers读内部key/value。两者的更新单位、可解释程度和失效诊断对象不同；“都有外部检索”不足以建立性能可比性。[RAG §1、§5](https://arxiv.org/html/2005.11401v4#S5)。

**第三条：经验开始改变行动与记忆自身。** Reflexion的反馈对象是一次任务尝试，Generative Agents的reflection对象是积累的观察及既有reflection。二者同用自然语言并不表示同一机制，首发相近也不能证明彼此继承。比较它们至少要区分反馈来源、更新时机、重试预算及评价目标。Reflexion v4的引言明确引用Generative Agents（REL022），本页登记引用关系，不登记方法继承。[Reflexion §3](https://arxiv.org/html/2303.11366v4#S3)；[Generative Agents §4.2](https://arxiv.org/html/2304.03442v2#S4.SS2)。

在这条分支里，**调度与组织又分开了**：MemGPT让模型通过函数参与上下文调度，同时保留系统控制的队列政策；A-MEM让新note影响旧note的组织属性。前者问“什么时候搬哪些内容”，后者问“新经历如何改变旧记录的表示”。A-MEM在相关工作中引用MemGPT与RAG（REL008–009），但这不是对两者的全部方法继承。其Zettelkasten启发来自作者明确陈述；本页没有核查该知识管理传统的历史，因而不再向前绘制继承链。[MemGPT §2](https://arxiv.org/html/2310.08560v2#S2)；[A-MEM §1–3](https://arxiv.org/html/2502.12110v11#S3)。

## 有类型的局部谱系

箭头从当前论文指向被引用／被沿用的方法；不是从旧到新的因果流。节点以代表机制的claim定位，`cites`表示该claim所属论文的文献关系，不表示一个claim支持另一个。`extends`仅指原文明确沿用的缓存与分段组件。年代已在表中给出，不用同一箭头混装时间和继承。

```mermaid
flowchart BT
    subgraph A["可寻址记忆与内部状态"]
        MN["CL027 Memory Networks · 2014"]
        TXL["CL028 Transformer-XL · 2019"]
        MT["CL030 Memorizing Transformers · 2022"]
        TXL -->|"cites · REL004"| MN
        MT -->|"extends · REL006 · 仅缓存与分段"| TXL
    end
    subgraph B["检索与生成"]
        RAG["CL029 RAG · 2020"]
    end
    subgraph C["经验、调度与组织"]
        RF["CL031 Reflexion · 2023-03"]
        GA["CL032 Generative Agents · 2023-04"]
        MG["CL033 MemGPT · 2023-10"]
        AM["CL034 A-MEM · 2025"]
        RF -->|"cites · REL022 · v4 引用"| GA
        MG -->|"cites · REL007"| GA
        AM -->|"cites · REL008"| MG
    end
    RAG -->|"cites · REL005"| MN
    AM -->|"cites · REL009"| RAG
```

REL022来自Reflexion v4的§1首段及参考文献[19]，只证明这一版本引用Generative Agents。Reflexion首版于2023-03-20公开，早于Generative Agents的2023-04-07；所读Reflexion v4则为2023-10-10。不能把后续版本的引用倒推为首版的方法继承，也未核查该引用最早出现在哪个版本。[Reflexion v4 §1](https://arxiv.org/html/2303.11366v4#S1)；[Reflexion版本记录](https://arxiv.org/abs/2303.11366v4)；[Generative Agents版本记录](https://arxiv.org/abs/2304.03442v2)。

A-MEM v11所读参考文献未确认Generative Agents引用，故不因概念相似补边；未来发现其他版本证据，应按版本另行核查。

## 由谱系转成研究问题

本页的综合判断是：新意应落到可观察的控制变化，而非“有了长期记忆”。研究者可以固定相同输入流、生成器与总预算，分别比较状态复用、文本检索、反馈回写与组织更新；保存每次读写及答案来源。不要将语言建模困惑度、沙盒行为可信度、重试后的任务成功和对话问答分数混成一个进步序列。

更具体的缺口是：生成经验是否保留可纠正的证据；新信息改写旧note后，错误会不会被多次传播；队列清出、表示替换与实际删除是否给出不同可见结果。这些是维护者提出的比较方向，不是八篇论文共同证明的结论。可沿[陈旧信息专题](stale-provenance-forgetting.md)设计更新与失效实验，并回到[学习路线](../learning/14-research-track.md)区分教学运行和论文复现。

本轮检索以仓库条目及八个已知候选为起点，再直接核查arXiv固定版本的方法、限制和相关工作；没有数据库穷尽检索。选择Memorizing Transformers而暂不加入RETRO，是为保留一条有明确组件继承证据的状态分支，不代表后者不重要。来源、所读范围与逐边定位随证据卡登记；没有独立复跑，也不使用榜单分数证明谱系。
