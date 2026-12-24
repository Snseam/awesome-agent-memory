---
title: Agent Memory — a living survey
maintainer: yyl
last_revised: 2026-12-25
status: seed
language: zh-CN
---

# Agent Memory：问题、方法与证据的持续综合

**Agent memory 的核心问题不是存下更多历史，而是在给定任务和预算中，保留并使用正确的信息，同时能够纠正、撤回和解释它。** 本页串联状态复用、文本检索、经验反馈、组织更新与生命周期控制几条研究分支，再检查它们各自的收益在什么条件下停止成立。它是有目的的文献综合，尚不是覆盖全领域的系统综述。

本轮来源版本、选读范围和选择理由见[研究地图](research-atlas/README.md)、[选择日志](research-atlas/selection-log.md)和[证据台账](../evidence/claims.json)。效果保留 `author_report` 身份；方法描述、维护者假说、教学机制运行和独立复现分别记录。本轮没有真实模型的新实验，也没有独立复现论文。初学者从[完整课程](learning/README.md)进入，研究者可先看[问题地图](research-atlas/problem-map.md)。

## 1. 从“为什么需要记忆”改问“什么改变需要被验证”

一个助理先收到“我住巴黎”，后来收到“我搬到柏林”。当前城市、过去城市和当时已知城市是不同问题；记录来自另一个人、旧消息迟到或某个来源被撤回，又会改变允许使用的证据。把文本全部保存，不能单独决定这些问题的正确答案。

但持久记忆也不对所有任务都有收益。若当前输入已完整包含所需信息，新增写入和检索可能只增加维护成本。最小比较应声明信息何时进入系统、什么时候允许被利用，再比较无历史、最近窗口、适用时的完整历史与简单检索。外部存储容量、当前模型输入与参数知识是不同对象，不能用“无限上下文”概括它们。MemGPT 的函数调度及可读回存储为这一区分提供了具体实例；清出当前队列并不等于永久删除（CL008–009、CL033）。[MemGPT v2 §2](https://arxiv.org/html/2310.08560v2#S2)

## 2. 研究分支：读取对象与控制权怎样改变

[研究谱系](research-atlas/research-lineage.md)选取的机制转折，并不是一条由旧到新、分数越来越高的进化链。理解它们先问四件事：保存的是原文、内部状态还是反馈；谁决定写入；读取如何影响下一步；改变是否进入模型权重。

| 分支 | 代表机制及研究问题 | 这条分支留下的边界 |
| --- | --- | --- |
| 可寻址记忆与内部状态 | Memory Networks 把存储与读写模块分开；Transformer-XL 复用前段状态；Memorizing Transformers 在内部 key/value 上做近邻访问（CL027–028、CL030） | 监督信号、文档重置和旧表示是否陈旧都影响使用条件；它们不是已经具备来源撤销能力的用户档案 |
| 检索文本后生成 | RAG 把检索器、外部文档索引与生成器组合（CL029） | 文档可以更新，不代表个人经历已被持续提取、时间冲突已裁决，或派生信息会随来源删除 |
| 反馈改变下一次尝试 | Reflexion 将评价反馈总结为经验，供后续尝试使用而不改权重；Generative Agents 从观察和既有 reflection 形成新记忆（CL031–032） | 任务反馈与经历归纳的信号不同；重试成功和行为可信度也不是同一指标 |
| 上下文调度与记忆组织 | MemGPT 让模型参与层间搬运；A-MEM 让新 note 改变既有 note 的组织属性和连接（CL033–035） | 选择内容、搬运内容和改写内容是不同控制变化；组织更新不自动等于纠错或可追溯删除 |

前两条分支的固定版本分别见 [Memory Networks](https://arxiv.org/html/1410.3916v11#S2)、[Transformer-XL](https://arxiv.org/pdf/1901.02860v3)、[Memorizing Transformers](https://arxiv.org/html/2203.08913v1#S3)与 [RAG](https://arxiv.org/html/2005.11401v4#S2)；后两条见 [Reflexion](https://arxiv.org/html/2303.11366v4#S3)、[Generative Agents](https://arxiv.org/html/2304.03442v2#S4)、[MemGPT](https://arxiv.org/html/2310.08560v2#S2)与 [A-MEM](https://arxiv.org/html/2502.12110v11#S3)。

这组比较显示，外部化、可检索和可更新并不是同一个创新。RAG 检索原文，Memorizing Transformers 检索内部表示；Reflexion 使用任务反馈，Generative Agents 的 reflection 合成经历；MemGPT 控制搬运，A-MEM 改变组织。研究新意应落到这些可观察的差异，不能只用“增加长期记忆模块”描述。

作者原分类也应与这套教学拆解并存。[Memory in the Age of AI Agents v2](https://arxiv.org/abs/2512.13564v2) 的 Forms 为 token-level／parametric／latent，Functions 为 factual／experiential／working，Dynamics 围绕 formation／evolution／retrieval。详见 [taxonomy](taxonomy.md)和[概念映射](../evidence/concepts.json)；不能把本页控制环节替换成作者原分类。

## 3. 读路径的争论：有收益的方法，在哪些条件下会失效

### 3.1 长上下文与检索：是否装得下，和能否用好，是两个问题

Lost in the Middle 的位置实验说明，材料进入窗口并不保证模型同样善于利用各个位置；同文又显示查询位置调整对合成键值任务和真实多文档 QA 的作用不同（CL043–044）。Self-Route 以更晚的模型报告资源充足时 LC 的平均优势，同时保留超窗任务由 RAG 占优的例外（CL045–047）。两者的模型、任务和预算不同，不能写成一篇推翻另一篇。[Lost in the Middle §2–4.2](https://aclanthology.org/2024.tacl-1.9.pdf)；[Self-Route §3–5](https://aclanthology.org/2024.emnlp-industry.66.pdf)

可迁移的结论是实验顺序：先区分窗口内与超窗，再测相关信息位置和多证据需求，最后比较包含路由、索引和查询的质量—成本曲线。一个合成 needle 测试既不能证明复杂推理已解决，也不能证明外部检索永远必要。

### 3.2 压缩：未来信息保留与当前输入去噪不能混比

LongMemEval 的事实／摘要 value 总体损失与多会话题收益并存，session 拆成 round 的表现也受 reader 条件影响（CL007、CL048）。LongLLMLingua 则在已知问题后压缩 prompt，并组合筛选、重排和恢复；其收益不构成未知未来问题的持久摘要无损保证，消融也并非每个子任务都单调改善（CL049–050）。[LongMemEval v2 §5.1–5.2](https://arxiv.org/html/2410.10813v2#S5.SS2)；[LongLLMLingua §4–5、附录 C.2](https://aclanthology.org/2024.acl-long.91.pdf)

因此，压缩实验需要先固定问题何时可见，再分别检查必要支持是否仍然存在、是否被检索、是否进入输入和是否被正确读出。保留原文回查有可能补救信息损失，但应明确为一个有成本的实验条件，不能在某一臂失败后免费补给。

### 3.3 图与结构：关系收益必须与表示和查询处理分开

HippoRAG 作者自己的错误分析指出，实体中心查询会遗漏上下文；HippoRAG 2 的同文统一 backbone 对照又表明，结构增强方法并不普遍胜过强 dense baseline。它的新收益伴随 passage 保留、查询链接和过滤等变化，不能全部归给“用了图”（CL051–053）。扩库时保留相对优势，也不等于绝对性能不下降（CL054）。[HippoRAG v3 附录 F](https://arxiv.org/html/2405.14831v3)；[HippoRAG 2 v2 §4–6](https://arxiv.org/html/2502.14802v2)

下一项有解释力的比较，应固定抽取文本、encoder、reader 和阅读预算，再分别改变关系边与查询表示；真实边、打乱边及具备等价连接能力的平面方法各有用途。打败故意不做连接的单跳负对照，不能证明图数据库普遍优越。

以上争论的条件矩阵、最强反解释与可证伪协议见[设计选择专题](research-atlas/contested-design-choices.md)。其中新协议均为 `not_executed`，不是预测成绩。

## 4. 生命周期：一次答对之后还要验证什么

<a name="41-dream--consolidation-不能自动改主线"></a>

### 4.1 巩固生成新断言，也引入新的依赖

生成摘要、经验或组织属性后，系统不再只保存原始消息。Generative Agents 的来源指针便于追踪，但作者仍观察到漏检、不完整片段和对事实的润饰（CL011、CL039）；A-MEM 的组织质量也受基础模型影响（CL040）。这些结果不证明所有巩固都有害，而是要求区分“存在来源”“来源足够支持”“内容仍然有效”。[Generative Agents v2 §4.2、§6.5.2](https://arxiv.org/html/2304.03442v2)；[A-MEM v11 §6](https://arxiv.org/html/2502.12110v11#S6)

[Claude Dreams 笔记](../products/claude-dreams.md)可以作为工程方案入口，不能替代上述研究条件。更一般的问题是：形成了哪些新断言、何时发布、依赖变更后如何重建，以及重建失败怎样暴露给调用者。

<a name="42-时间与版本是核心"></a>

### 4.2 时间排序不是历史语义，来源撤回也不是事实遗忘

最新入库不必是最新事实；当前城市、过去城市和当时可知城市应分别定义。StaleBench 的当前值实验显示检索新鲜度与 reader 答案可能不同向，年份是否展示也是条件；它没有验收历史查询，不能给 keep-latest 补上历史保证（CL071–073）。[StaleBench v1 §3–5.3](https://arxiv.org/html/2611.19752v1)

Losing Track 区分“任一来源已足够”和“多个来源共同支持”，因此只按写入者删记录既可能误删也可能残留；精确支持集合的正例还受自然文本抽取与融合记录限制（CL059–062）。Uproot 的目标又不同：它检查删掉直接陈述后，剩余关联能否再推导事实，结论限于探针与访问路径（CL063–066）。两种请求有不同的应留／应删集合，不能以“删得更多”评定谁更正确。[Losing Track v1 §3–5](https://arxiv.org/html/2612.28144v1)；[Uproot v1 §4–7](https://arxiv.org/html/2612.21492v1)

<a name="43-graphrag-不是-default"></a>

### 4.3 身份结构与权限结构分别验收

图、表或向量库都可能把同一句关系称呼误认成同一个人。My Mom 的共享 namespace 实验提醒：只按称呼会误并，只增加 speaker 键又可能拆开真正共享的人物；答案偶然正确也可能遮住存储结构错误（CL067–070）。这与跨租户鉴权是不同问题，不能把共享文本实验称为真实权限服务的安全测试。[My Mom v1 §5–10](https://arxiv.org/html/2612.25673v1)

<a name="44-agent-first不是-crud-first"></a>

### 4.4 API、机制和用户可见结果不能互相代替

删除 API 返回成功、普通检索无命中、reader 不再断言、特权检查无残留与模型参数不再保留信息，是不同验收目标。先声明允许的访问者、接口、后端和恢复探针，再解释结果；某版本和调用路径中的缺陷不应永久贴在产品名称上。完整对照与未覆盖项见[生命周期反例](research-atlas/lifecycle-counterevidence.md)，最初的依赖失效假说保留在[陈旧信息专题](research-atlas/stale-provenance-forgetting.md)。

## 5. 评测：一个总分不能代表全部成功条件

LoCoMo 将答案匹配／F1 与 RAG 召回分列；LongMemEval 使用指定 judge 并另报检索指标；Generative Agents 评价行为可信度（CL012、CL055–056）。它们不能组成一个统一进步分数。LoCoMo 同篇的摘要召回与答案脱节、总体改善与 adversarial 类下降，已提供单一代理指标不足的具体例子（CL057–058）。[LoCoMo §4.1、§6.1](https://aclanthology.org/2024.acl-long.747.pdf)；[LongMemEval v2 §3.3](https://arxiv.org/html/2410.10813v2#S3.SS3)

| 结果层 | 应记录什么 | 仍需另外验证什么 |
| --- | --- | --- |
| 写入与组织 | 原始输入、保留断言、实体与支持关系、版本 | 信息抽取和来源判断是否正确 |
| 检索与组装 | 合法候选、召回单位、实际进入输入的完整支持 | reader 是否利用证据，时间限定是否被保留 |
| 回答与评分 | 冻结答案、评分器版本、逐题与题型变化、拒答及失败分母 | 等义改写、无依据猜对和评分分歧 |
| 撤销与删除 | 应删／应留集合、访问路径、探针、残留与误删 | 未测试缓存、备份、其他权限或参数中的影响 |
| 成本与迁移 | 建库、查询、维护、重试及摊销条件 | 同预算上限不等于同实际成本；单数据集不证明跨语言长期收益 |

[检索与回答专题](research-atlas/retrieval-and-answer-quality.md)给出逐题诊断；[benchmark 索引](../benchmarks/index.md)与[使用事件台账](../benchmarks/claims/claims.yaml)保存协议入口。对照需固定模型、可见信息、数据切分、提示和评分，披露无法对齐的部分；特权 oracle 仅作诊断参考，不能混入公平排名。

## 6. 从研究进入课程，再回到未解决的问题

[课程交叉核对](research-atlas/course-crosswalk.md)逐章对应教学简化与研究反条件。课程中的手工支持集合、固定 tenant/subject、规则 reader 和 word proxy 使机制可检查，也明确排除了自然语言支持抽取、身份解析、真实模型质量与完整删除保证。课程 08 与 11 补充了查询前后压缩、共享空间实体归并的边界；正文写清边界不代表这些工程问题已经解决。

下一轮应优先收集能改变结论的证据：在同 reader 和预算下分开检索、组装和读出；测试自动支持抽取是否抵消撤销收益；同时测人物误并与误拆；配对当前、历史及知识截至时点的问题；再扩到跨语言和真实长期工作负载。参数／latent 的统一比较、多模态、多主体协作及生物机制的原领域转译仍有未检索部分。缺口属于[本轮范围](research-atlas/problem-map.md)，不能据此宣称无人研究。

维护时先固定来源版本和精确主张，再更新问题综述、关系及课程。引用、继承、支持和反驳各有不同证据要求，详见[关系规则](research-atlas/relations.md)与[机器图谱](../evidence/research-map.json)。项目特定立场仍在 [Ymem binding](ymem-binding/survey-stance.md)，不代表领域共识；本轮也未重新审计全部历史笔记。
