---
title: Agent memory taxonomy — cross-walk of three external frameworks
date: 2026-05-19
last_revised: 2026-12-25
status: working-spec
language: zh-CN
---

# Agent memory taxonomy

这页对照三份外部来源的分类方法，帮助读者区分**原作者的分类**与**本仓的工程映射**。
它们回答的问题、分类粒度和层级不同，不能逐项互换，也不代表领域只有这三套框架。

**复核范围（2026-12-25）：** A 的 arXiv v2 摘要、分类章节与相关边界段落；
B 的 arXiv v1 §3；C 的固定提交 README Overview。本页没有逐篇重新验证这些
来源收录的方法、实验或全部引用。来源版本与定位见下文。

外部来源索引见 [`meta-surveys.md`](meta-surveys.md)，维护者综合见
[`agent-memory-survey.md`](agent-memory-survey.md)；从头学习可进入
[`learning/README.md`](learning/README.md)，按研究问题查阅可进入
[`research-atlas/README.md`](research-atlas/README.md)。

> **想给自己的 memory kernel 起模块名？** 分类轴不是模块清单。
> 具名模块的工程参考见
> [`ymem-binding/taxonomy-modules.md`](ymem-binding/taxonomy-modules.md)；其中映射
> 应视为项目设计选择，不能反向归因给论文作者。

## 三套主流 taxonomy

沿用此标题以保留旧链接；下列是本页选择的三个来源，不作“主流程度”排名。

### A. "Memory in the Age of AI Agents"(arXiv 2512.13564)

作者按 `Forms × Functions × Dynamics` 组织综述。以
[arXiv v2（2026-01-13）](https://arxiv.org/abs/2512.13564v2) 为准：

| 维度 | 关注 | 原文一级分类 | 原文定位 |
|---|---|---|---|
| **Forms** | 记忆由什么承载 | token-level / parametric / latent | [§3](https://arxiv.org/html/2512.13564v2#S3) |
| **Functions** | 记忆服务什么用途 | factual / experiential / working | [§4](https://arxiv.org/html/2512.13564v2#S4) |
| **Dynamics** | 记忆怎样形成、演变与调用 | formation / evolution / retrieval | [§5](https://arxiv.org/html/2512.13564v2#S5) |

`episodic / semantic / procedural / workspace` 不是该文 Forms 的一级分类；
`recall / personalization / planning` 也不能替换 Functions 的三个一级类别。
检索本身属于 Dynamics，不能把 Dynamics 简写成“写路径”。更新、合并和遗忘等
操作可以继续往下定位，但应保留其所属层级。

### B. "Memory for Autonomous LLM Agents"(arXiv 2603.07670)

[arXiv v1（2026-03-08）](https://arxiv.org/abs/2603.07670v1) 的 §3 使用
`temporal scope × representational substrate × control policy`：

| 维度 | 原文所问 | 原文分类 | 原文定位 |
|---|---|---|---|
| **temporal scope** | 记忆的时间角色与内容抽象 | working / episodic / semantic / procedural | [§3.1](https://arxiv.org/html/2603.07670v1#S3.SS1) |
| **representational substrate** | 存储载体 | context-resident text / vector-indexed / structured / executable repositories；另讨论 hybrid | [§3.2](https://arxiv.org/html/2603.07670v1#S3.SS2) |
| **control policy** | 由什么机制决定存、取、丢弃 | heuristic / prompted self-control / learned | [§3.3](https://arxiv.org/html/2603.07670v1#S3.SS3) |

这里的 `temporal scope` 不宜自行改写为 TTL 或 short/mid/long 三档；
`control policy` 区分决策机制，不是 `append / overwrite / supersede` 的操作枚举。
这些操作可作为本仓工程字段，不能冒充作者的分类。本文的轴与 A 有重叠，
但没有据此声称它“最先”提出管理维度，或比 A 普遍更细。

### C. TsinghuaC3I/Awesome-Memory-for-Agents

这是一份外部文献清单。复核的是
[README Overview，提交 `bb8a6a3`](https://github.com/TsinghuaC3I/Awesome-Memory-for-Agents/blob/bb8a6a331ded78edc3abdbfc1abe981ef9ea5dc2/README.md#overview)
（提交日期 2026-11-18），其分类是**两层划分**：

| 层级 | 判断依据 | 分类 |
|---|---|---|
| 第一层 | persistence | short-term：单任务上下文内；long-term：跨任务外部持久化 |
| long-term 内的第二层 | 整理是否依赖任务结果 | Experience：由任务结果验证；Memory：不以任务结果为依据 |

因此 `Persistence × Curation` 至多是本仓对这两个判断的速记，不是任意组合的
二维矩阵。这里的 curation 也不是 `select / merge / drop / supersede` 操作表。
其应用导航包括 personalization、learning from experience、long-horizon agentic task。

## 三套对照速查

**下表是维护者的近似对照，不是三方作者共同认可的等价映射。** 同名术语仍需
回到对应来源定义；空白维度不能据此判为论文没有讨论该问题。

| 读者问题 | A: 2512.13564 v2 | B: 2603.07670 v1 | C: 固定 README |
|---|---|---|---|
| 由什么承载？ | Forms | representational substrate（划分粒度不同） | 未作为顶层分类 |
| 为什么需要记忆？ | Functions | 分散于时间角色、机制与应用讨论 | 三类应用导航 |
| 如何形成、演变、检索？ | Dynamics | control policy 说明由谁/何种机制决策；操作另看机制章节 | long-term 内按是否依赖任务结果区分 |
| 持续多久、何时使用？ | working 等功能与 §2.2 时间角色，不能归为 Forms | temporal scope，包含四类认知角色 | short-term / long-term |
| 如何审视工作上下文？ | working 是 Function；与 context engineering 的关系见 §2.3 | working 在 temporal scope 中 | short-term memory |

## 通用 memory kernel 的常见模块切分

下表是**维护者工程设计参考**，用于把问题落到可实现、可测试的职责。它既不是
来源中的标准模块表，也不要求所有系统实现相同组件。

| 通用角色 | 可借用的分类视角 | 典型工作 |
|---|---|---|
| **ingest** | A.Dynamics / formation | 输入转为有来源的候选记录 |
| **parse / chunk** | A.Forms 与 formation；B.substrate | 切分、表示、保留 provenance |
| **dedup** | A.Dynamics / evolution | 识别冗余、选择 canonical 记录 |
| **retrieve / rerank** | A.Dynamics / retrieval | 查询、召回、排序、过滤 |
| **pack / present** | A.retrieval 的后处理；working function | 在预算内组装当前任务上下文 |
| **consolidate** | A.Dynamics / evolution；B.control policy 决定触发机制 | 生成合并、更新、遗忘候选 |
| **diff / audit** | 本仓治理设计 | 将变更记录为可审查 diff |
| **eval / benchmark** | 各轴及其组合 | 检验功能收益、成本与状态变化 |
| **security / privacy** | 跨层约束 | 来源、权限、保留/删除、污染防护 |

安全与隐私不在前三轴的同一层级，不等于来源未覆盖：A 的
[§7.7 Trustworthy Memory](https://arxiv.org/html/2512.13564v2#S7.SS7) 已讨论可信性，
B 的 [§2.3](https://arxiv.org/html/2603.07670v1#S2.SS3) 将 governance 列为设计目标。
本仓选择把治理落实为工程职责；相关外部安全综述及版本提示见
[`meta-surveys.md`](meta-surveys.md)。

## 不在本页讨论的边界

以下是比较系统时的检查问题，而非互斥标签：

- **RAG**：检查系统是否维护交互产生的可更新状态，以及如何决定写、改、删。
  检索架构可成为 memory 的一部分，名称本身不能证明或排除记忆能力。
- **Long-context inference**：扩大窗口不自动解决跨任务保留、更新和遗忘；
  但上下文管理也可实现上述来源中的 working / short-term memory。
- **Vector DB**：是可能的存储与检索组件；仅有向量库不足以说明完整的记忆生命周期。

A 对相关概念的比较见 [§2.3](https://arxiv.org/html/2512.13564v2#S2.SS3)。
产品比较还应逐项查看 [`products-landscape.md`](products-landscape.md) 中的证据。
