# 教程验证记录

验证日期：2026-12-25（Asia/Shanghai）。范围：本地课程首版、标准库 MemoryLab 和研究地图结构。**已执行的是离线机制验证；真实 LLM 效果、真实学员试学和论文独立复现均未执行。**

## 已执行

| 检查 | 结果与范围 |
| --- | --- |
| 最低支持版本 | macOS 上 CPython 3.10.9 实跑；独立审阅另在 3.14.7 运行 |
| 全部实验 | 01–14 均通过，两次全量运行的 16 个 JSON 文件逐字节一致 |
| 行为回归 | 30 个 MemoryLab 测试通过，覆盖时间、隔离、重放、来源撤销、评分与产物边界 |
| 证据校验 | 16 个校验器测试通过；13 个概念、25 个来源、72 条主张、22 条关系通过结构检查 |
| 研究图谱校验 | 4 个回归测试通过；25 条来源选择、8 个里程碑、7 条谱系边、8 项争议、14 章交叉检查通过；不认证内容为真 |
| 课程结构校验 | 19 个隔离测试通过，覆盖先修循环、概念引用、重复路径、越界和围栏伪标题；15 单元、14 实验、354 个本地引用通过 |
| 证据导航与发布门禁 | 14 个导航回归、15 个门禁回归通过；共 98 个 Python 测试，统一入口的 13 个阶段完成全部实验、摘要、评分控制与重复运行检查 |
| 试学准备 | 10 份协议、任务、评分与空白记录材料已完成；尚无参与者与实测结果 |
| 原目录检查 | 全仓计数与本地链接通过，原 Ruby 验证器的 7 个回归案例通过 |
| 阅读预览 | ego lite 中检查本地 Markdown 渲染：初版课程目录桌面／390px 手机宽度、第 07 章折叠答案、关系图与方案 Mermaid；本轮新增谱系图 8 节点／7 条边及争议表格桌面预览；不是 GitHub 发布页验收 |
| 课程示例 | 独立审阅执行正文中的 13 段 Python 示例，并逐章对照运行字段 |
| 综合练习 | reference 为 12/12；故意未完成的 starter 为 1/12；都是公开案例，不是未见考试 |
| 评分反例 | full_history 在预算为 0 时，离线评分为 0/7；运行失败不能冒充正确拒答 |
| 交叉审阅 | 写作者之外的代理复核原文分类、课程与实现、未来来源、gold 隔离、跨主体及多来源撤销；本轮另选查 19 个原始来源的高风险段落、7 条谱系边、8 项争议和 14 章文本边界 |

实验不使用 API key、网络模型或 GPU。预测产物不含 gold；评分与预测分开。代码校验和包括 MemoryLab 的 Python 文件，fixture 校验和涵盖两个公开数据集：

```text
fixture_hash: 831de7473cdb8bf7142d0f2f1673e5a48a71717d0efb461d1f143116a1fedcb0
code_hash: 48f0be8f1be715a5f6857dd0062f4d21cb65b6fe57a2988446d9f1df9ddf5ab2
```

完整运行产物由下面命令重新生成；每个实验 JSON 保存配置、输入、结果、限制、fixture/code/content hash，manifest 保存文件摘要。修改源码或数据后旧摘要不再代表新版本。

维护者可用 `python scripts/check_learning_release.py` 一次运行完整的离线学习／证据检查；该入口不读取 PDF 归档，完整目录计数仍需单独运行 Ruby 校验。

## 复跑

在仓库根目录运行。输出目录必须不存在或为空；需要重跑时换一个目录名。

```bash
python -m unittest discover -s labs/memorylab/tests -v
python -m unittest discover -s scripts -p 'test_*.py' -v
python scripts/verify_evidence_atlas.py
python scripts/verify_learning_path.py
python scripts/verify_research_map.py
python -m labs.memorylab run all --output /tmp/memorylab-verify-a
python -m labs.memorylab run all --output /tmp/memorylab-verify-b
diff -r /tmp/memorylab-verify-a /tmp/memorylab-verify-b
python -m labs.memorylab grade --implementation reference --output /tmp/memorylab-grade-reference
python -m labs.memorylab grade --implementation starter --output /tmp/memorylab-grade-starter
python -m labs.memorylab predict --fixture development --strategy full_history --budget 0 --output /tmp/memorylab-zero
python -m labs.memorylab score --fixture development --predictions /tmp/memorylab-zero/predictions.json --output /tmp/memorylab-zero-score
```

`starter` 低分是练习起点。学员修改它以后，应保存新运行记录，按[评价标准](rubric.md)解释为何有效，并自行设计不同实体、时间和撤销关系的案例。

## 本次交叉验证纠正了什么

- 修复派生记忆提前使用尚未生效的来源、预测产物携带标签、oracle 错选同值旧来源的问题。
- 修复预算失败被离线评分当成正确空答案，以及微型参数实验损失和梯度不一致的问题。
- PR 前复审进一步修复练习评分只比较 ID、测试案例间复用被修改输入的问题；现在逐条核对完整事件，并为每个案例提供新输入。畸形来源阅读范围会返回校验错误，不再使校验器崩溃。
- 校正综述的“表示形式／功能／动态过程”，保留另一综述摘要五类与正文六类的不一致，停止把两者强行归一。
- 研究假说保持未执行状态；引用边、启发关系和机制依赖不能升级为因果效果。
- 本轮回源纠正 LongMemEval 笔记的作者、S 集会话规模、题型、评分器，以及将答案拒答写成检索必须为空的要求；撤回未核实的人类差距、误差区间与子集名。
- 为 StaleBench 结果补齐 reader、日期与呈现顺序条件；Reflexion 引用边只绑定 v4，不能倒推首版继承。压缩实验先冻结持久摘要再解封问题，查询感知压缩另在查询时执行。
- 14 章研究交叉表有 12 项 `already_bounded`、2 项 `revised`；08、11 已补充压缩信息条件和共享身份解析边界。独立审阅修正图谱中将分段粒度与查询感知压缩混为一组的标签。

这些修正说明反例可以检验教材和代码的一致性；它们不证明一般系统的安全或效果。

## 尚未执行

| 项目 | 状态 | 需要的证据 |
| --- | --- | --- |
| 真实初学者试学 | `not_run`，安排为 `deferred_by_maintainer` | 后续再安排；按先修能力招募，记录预测、操作阻碍、独立迁移任务与掌握证据 |
| 真实模型效果 | `not_run` | 固定模型与版本、预算、任务、提示、评分器和完整运行产物 |
| 官方 benchmark／论文复现 | `not_run` | 遵循原协议，记录版本差异、有效样本与偏离，不以教材 fixture 替代 |
| 外部独立复跑 | `not_run` | 本次协作之外的执行者提供环境、配置和结果 |
| 全文献系统综述 | `not_run` | 完整检索式、筛选账本、排除理由、双人编码与覆盖审计 |

本版研究地图是有边界的专题综合；小图不是覆盖整个领域的引用网络。课程首版已完整编写和代码实跑，教学效果仍需真实学习过程检验。

[返回课程](README.md) · [研究方法](../research-atlas/methodology.md) · [建设方案](../repository-upgrade-plan.md)
