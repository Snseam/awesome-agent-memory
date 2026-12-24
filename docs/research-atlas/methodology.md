# 研究方法与维护规则

[入口](README.md) · [问题地图](problem-map.md) · [数据契约](../../evidence/README.md)

## 范围与选择

这是2026-12-24完成的有目的小样本核查。选择五个与课程核心概念直接相关的论文来源，以及五个指导可追溯综述的官方来源；没有按日期、数据库和关键词穷尽论文，因此不是系统综述。纳入理由是能回答当前概念边界、时间更新、派生来源或证据组织问题；排除榜单、产品自述和二手概括作为原始研究结果的替代品。

选择记录：survey用于作者分类；LongMemEval用于能力、系统阶段和时间检索；MemGPT用于上下文与持久存储边界；Generative Agents用于reflection来源与行为评价；LoCoMo用于对话构建和任务范围。PRISMA-ScR、Cochrane、ORKG、OpenAlex、Nanopublication用于研究流程和数据组织。每个版本及阅读范围都在[source registry](../../evidence/claims.json)。摘要级核查只支持摘要范围内的陈述。

如果扩大为系统检索，先公开数据库、逐字搜索式、时间／语言／研究类型范围、去重规则、排除理由和停止日期，再运行搜索；不能在得到期望答案后修改规则却不记录。PRISMA-ScR用于检查报告完整性（CL015–016），不作为“结果可信”的徽章。[官方清单](https://www.prisma-statement.org/s/PRISMA-ScR-Fillable-Checklist_11Sept2019.pdf)

## 版本与canonical记录

本地`papers/`、`products/`、`benchmarks/`保持各自目录职责；本目录只附原文定位。论文版本变化与同一研究的多个报告需要关联，不能计作独立支持。Cochrane的持续综述指导明确提醒这个去重问题（CL018）。[Chapter 21 §21.3.2](https://www.cochrane.org/authors/handbooks-and-manuals/handbook/current/chapter-21)

外部URL是来源位置，不是内容永不变化的保证：arXiv使用v2固定版本；官方动态文档保存访问日期和已观察版本。OpenAlex的关系定义曾变更（CL022），因此导入关系需要保留提供方、定义和抓取时间。未取得不可变快照的来源，其旧断言更新时需重新核对。[Works attributes](https://help.openalex.org/data/works/attributes/)

## 提取与审核

1. 先写研究问题与可比较条件，再读来源；记录原文定位和阅读范围。
2. 分类／方法描述标为`source_checked`；效果结果标为`author_report`；自己的机制解释标为`curator_hypothesis`。仅有本地seed/full笔记时标为`repository_note_only`，不得直接升为教材事实。
3. 把原作者分类原样登记，再映射到教学概念。crosswalk中的`related_to`不是`exact_match`；分类轴冲突需回到原文。
4. 对影响综合结论的主张和关系安排独立复核；本版review字段只记录执行lane完成的原文核查，不声称已完成双人全文审读。
5. 运行结构校验，检查正文与claim身份一致。结构校验不能代替学术判断。

## 引用、支持与因果

引用仅证明文献间存在引用；相似度用于发现；年份决定先后。它们都不能自动产生`supports/contradicts/extends`。OpenAlex的引文与近邻定义支持这种数据层区分（CL021），但这里的推理限制是维护者审核规则。[官方属性](https://help.openalex.org/data/works/attributes/)

主张之间的`supports`不传递。`contradicts`必须明确双方研究对象、任务、模型、预算、指标和设计能否比较；不同题型的效果不同不必然是冲突。无显著差异不等于等效，执行失败不等于负效应。因果主张需要干预、对照、结果、识别假设与限制，不能用图上的箭头代替实验。

练习运行首先是`tests hypothesis`。只有对齐目标论文的协议、代码、数据和评价，并公开偏差，才登记`reproduces`；结果为`matched/partial/failed/inconclusive`之一。离线规则fixture不算LLM实验，更不算独立复现论文。

## 维护节奏

发现新资料与更新综合结论分开。每次阅读可加候选记录；只有结论方向、关键条件、证据充分性或新反证改变时，才修订专题并说明理由。没有新增合格证据也可以发布“检索已运行但无更新”的状态。该流程借鉴Cochrane对检索、筛选与综合更新的区分（CL017）。[Chapter 21](https://www.cochrane.org/authors/handbooks-and-manuals/handbook/current/chapter-21)

来源撤回、版本改变或发现定位错误时，保留历史并标记依赖主张需要复核。新版正文应说明哪些结论发生变化。ORKG的冻结比较版本提供了可参考的发布模式（CL020）；本仓库通过Git记录维护，不要求接入外部平台。[ORKG文档](https://academy.orkg.org/courses/comparison-course.html)
