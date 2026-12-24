# Agent Memory 从入门到研究

面向**会基础 Python、尚不了解 Agent Memory** 的学习路径。围绕跨会话助理，从失败案例出发，逐步实现持久化、检索、更新、遗忘与评测，再把实验结论写成可追溯的研究主张。

正文为中文；[English guide](README.en.md) 提供英文入口。十二章核心课程聚焦**外部可编程记忆**，两章进阶讨论参数／潜在状态和研究复现。每章都有讲解、运行步骤、练习与参考答案。

## 开始学习

先完成 [环境与学习方法](00-setup.md)，按 01 → 12 推进，再选择或完成两个进阶分支。用 [评价标准](rubric.md) 检查掌握程度，查阅 [术语表](glossary.md) 和 [参考来源](references.md)。

```bash
python -m labs.memorylab run 01 --output /tmp/memorylab-01
python -m unittest discover -s labs/memorylab/tests -v
```

从仓库根目录运行，要求 Python 3.10+，不需要 API key、GPU 或付费服务。实现与数据见 [MemoryLab](../../labs/memorylab/README.md)。

## 全部课程

| 单元 | 学习产物 |
| --- | --- |
| [00 环境与学习方法](00-setup.md) | 第一份预测与运行记录 |
| [01 边界与术语](01-boundaries.md) | 区分上下文、检索、外部记忆与参数／潜在状态 |
| [02 数据与时间](02-data-and-time.md) | 查询时可见的事实与证据，防止未来信息泄漏 |
| [03 持久化与重放](03-persistence.md) | 可恢复、可追溯的状态 |
| [04 写入策略](04-write-policy.md) | 全量与选择写入的对照 |
| [05 检索与排序](05-retrieval.md) | 分离召回失败与回答失败 |
| [06 上下文预算](06-context-budget.md) | 有预算、带出处的上下文 |
| [07 更新、冲突与遗忘](07-updates-and-forgetting.md) | 当前与历史查询、删除影响检查 |
| [08 压缩与巩固](08-consolidation.md) | 信息损失与派生依赖分析 |
| [09 结构与多跳](09-structure.md) | 图结构与扁平存储的对照 |
| [10 评测与消融](10-evaluation.md) | 公平基线、配置与误差报告 |
| [11 可靠性与治理](11-governance.md) | 主体隔离、信任与来源撤销检查 |
| [12 综合实战](12-capstone.md) | 独立实现与新案例证据包 |
| [13 表示与学习进阶](13-representation-track.md) | 显式存储、参数更新与潜在状态对照 |
| [14 研究路线](14-research-track.md) | 可复核协议及有边界的研究结论 |

各课对应 `python -m labs.memorylab run NN --output /tmp/memorylab-NN`。机器可读先修关系与概念映射见 [curriculum.json](curriculum.json)。

## 每章怎么学

**先预测 → 运行基线 → 定位失败 → 修改一个机制 → 换一个新例子 → 解释边界。**

先独立作答，再打开折叠答案。保存预测、产物和解释，说明失败属于写入、检索、组装还是读出。从第一课维护证据卡：`判断 / 条件 / 来源位置或实验产物 / 反例 / 未验证事项`。

## 实验与掌握的边界

默认模式 `synthetic_mechanism` 使用合成数据与确定性算法，验证状态转换和机制解释。**没有真实 LLM 调用，不是官方 benchmark 或论文效果复现。** 微型参数／状态实验也不等于训练大模型。

参考解通过不等于学员学会。公开 challenge 是迁移练习，不是保密考试。真实学员试学、模型效果和外部复跑分别记录，见 [验证记录](verification.md)。没有运行证据时保留“未执行”，不要用教材示例补造实测。

## 组织试学与维护

组织真实学习者试学时，使用[试学材料包](pilot/README.md)中的任务、评分说明和空白记录。它是验证准备材料，不是已经取得的学习效果。维护者可运行 `python scripts/check_learning_release.py` 检查课程与实验的一致性。

## 与研究地图联动

从 [问题地图](../research-atlas/problem-map.md) 找争议与缺口，从 [过时事实、来源与遗忘专题](../research-atlas/stale-provenance-forgetting.md) 看证据怎样支持限定结论。[结构化证据](../../evidence/README.md) 与课程共享概念，学生实验先进入待审队列，不自动提高学术证据等级。

完整建设路线见 [仓库升级方案](../repository-upgrade-plan.md)；待完成事项与验收条件见[后续建设清单](../next-steps.md)。
