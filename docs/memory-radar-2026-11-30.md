---
title: "Agent memory weekly radar, 2026-11-30"
date: 2026-11-30
evidence_class: maintainer_synthesis_or_inference
---

# Agent memory 每周雷达 · 2026-11-30

本次从 `origin/main` 的 `7c5acf1` 出发，覆盖 11 月 23 日至 30 日的来源发现。新增五篇 arXiv seed，核对范围为官方题名、日期和摘要。

## 收录 · must-add

- [Leto: Utility-Centric Agent Memory](../papers/leto-utility-centric-memory.md) · 把脱离任务的记忆忠实度与有无记忆时的任务结果分别测量。
- [SAG-Mem-1.0 Technical Report](../papers/sag-mem.md) · 在固定回答模型下，对比写入成本、多跳证据覆盖和查询成本。
- [Composing Independently Distilled Memory and Retrieval Policies for Long-Term Agents](../papers/independently-distilled-memory-retrieval.md) · 升级单个模块时同时复测整个组合，固定回答模型并交叉替换读写组件。
- [DualPM](../papers/dualpm.md) · 对照成功与失败经验的效用，并控制记忆容量。
- [HoMe](../papers/home-memory-harness.md) · 用会话版本和执行轨迹定位记忆故障。

## 观察与排除

- **Watchlist.** Hippo Memory 的发布记录描述外部宿主负责整合和连接器写入。纳入产品目录前，仍需固定实现核对存储边界和许可。

- **Watchlist.** Stale Recall Bench 用五个固定的 SWE-bench Verified 任务试测编程 agent 是否召回过期笔记。它与目录中的 StaleBench 是不同协议。作者同时维护部分参评系统，评测脚本及其对照稳定性待核查。[固定版本协议](https://github.com/alchimestre/stale-recall-bench/blob/e65db9b0aeb963afa69c4d922a14f4b165d1c8a8/README.md)
- **来源范围。** 本次检索覆盖 arXiv、ACL Anthology、OpenReview、厂商发布记录、GitHub 基准清单与 MCP Registry。ACL 与 OpenReview 未核实本窗口内的新条目，11 月 30 日仅覆盖运行时点之前。MGMem 的发现日期与 arXiv 首次提交日期不同，列为范围外线索。

- **Watchlist.** Supermemory 的 11 月评测属于厂商证据，待对齐运行版本、样本和裁判。AML Cycle 2 榜单可用于追踪版本，公开仓库未提供足够材料独立复算成绩。[Supermemory](https://supermemory.ai/research/) · [AML Cycle 2](https://github.com/AML-memory/agent-memory-leaderboard)
- **Watchlist.** DolphinBench 已有基准协议记录。近期编程 agent 对照先追踪原作者的运行和成本记录，避免把二手帖子当复现。[现有协议](../benchmarks/dolphinbench.md)
- **Adjacent.** Agentic LongLive 的记忆服务于长视频生成，当前保留为垂直工作流参考。[arXiv](https://arxiv.org/abs/2611.34907)
- **Reject.** GitHub 基准清单和二手榜单中的排名只作检索线索。五篇收录论文的官方题名与 arXiv 号一致。

六个既有产品补记维护方发布的行为变化，见 [产品发现日志](product-discovery-log.md#2026-11-30-官方发布记录)。本轮基准目录没有更新。论文的完整实验、实现与数据许可仍待核查。
