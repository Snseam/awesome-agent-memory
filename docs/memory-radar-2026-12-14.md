---
title: "Agent memory weekly radar, 2026-12-14"
date: 2026-12-14
evidence_class: maintainer_synthesis_or_inference
---

# Agent memory 每周雷达 · 2026-12-14

本轮从 `origin/main`（`7c5acf1`）建分支，承接 [PR #49](https://github.com/Snseam/awesome-agent-memory/pull/49)（`0ae1c6b`）的全部提交。下列新增条目均以 #49 为基准，11 月 30 日的成果只计一次。合并审查时一并整合了 [PR #48](https://github.com/Snseam/awesome-agent-memory/pull/48)（`7d9d957`）的双语导航和引用说明，计数采用 12 月 14 日快照。

主检索窗口为 12 月 7–14 日，补查 11 月 30 日至 12 月 7 日：上次调度虽为 12 月 7 日，运行记忆和远端 PR 未提供该次已交付成果。截止本次运行时点，不能视作 12 月 14 日全天覆盖。

## 收录 · must-add

五篇论文只新增摘要级 seed，方法与结果均来自作者，未做独立复现。

| 论文 | v1 日期 | 维护者关注点 |
|---|---|---|
| [RoMem](../papers/romem-role-owned-memory.md) | 2026-12-10 | 记录归属、协作关系和分范围共享 |
| [Multi-Granular Tree Memory](../papers/mgtm-temporal-locality-memory.md) | 2026-12-09 | 保留局部时间关系，分别测写入与检索成本 |
| [Write-Path Reconciliation Leak](../papers/write-path-reconciliation-leak.md) | 2026-12-07 | 写入提取器也要受权限约束；论文采用省略原生 per-user ID 的特设共享 Mem0 池，不能泛化为默认产品漏洞 |
| [FlashMEM](../papers/flashmem-memory-serving.md) | 2026-12-07 | 原始证据按需访问与推理复用共同设计；代码/结果仍标为计划发布 |
| [Mem-∞](../papers/mem-infinity-evolving-embeddings.md) | 2026-12-03，补查 | 经训练的动态记忆 embedding；不等同于无训练外部记忆 |

两项协议进入基准目录，并各记一条 `originates_benchmark` 事件，无成绩排行：

- [DejaVuBench](../benchmarks/dejavubench.md)，2026-12-07：区分跨任务经验迁移与同任务重试。页面称代码和任务待发布。
- [DC-Bench](../benchmarks/dc-bench.md)，2026-12-01 补查：保持当前任务与观察不变，测历史差异是否改变正确动作；800 对轨迹、八个领域，区分恢复和决策使用。作者的 DC-Ledger 结果不是独立证据。

## 更新既有产品 · update-existing

[产品发现日志](product-discovery-log.md#2026-12-14-官方来源复核)记录 Google 的 12 月 7 日权限收窄、Mem0 Platform 的 12 月 4 日 search 默认行为、Oracle 12 月 9 日文章说明的 26.10 记忆流程，以及 Zep 11 月 30 日 Enterprise typed policies / SDK 4.2.0。四项均为 `product_behavior`，没有新增产品或独立安全/质量结论。

## 观察、排除与来源矛盾

- **Watchlist / source mismatch — [SeaMem](https://arxiv.org/abs/2612.13756)。** canonical 页面显示 v1 为 2026-10-25，编号却为 2612；保留矛盾，暂不收录或自行修正日期。
- **Watchlist — [Stale Recall Bench](https://github.com/alchimestre/stale-recall-bench/blob/257e4406e03907fc22515f95b78c670e995bec0f/README.md)。** 12 月 10 日固定版本已有 exposure/agent 两层，仍是五个 Sphinx 案例、单 replicate；维护者参与参评系统，controls 和计数语义待审。与 StaleBench 不同。
- **Watchlist — [RECON](https://arxiv.org/abs/2607.16716)。** v2 为 11 月 30 日，v1 为 7 月；待核对外部记忆实验条件，不当作 12 月首发。
- **Watchlist — [cocomem](https://cocoindex.io/blogs/cocomem/)。** 原始 session 日志检索值得跟进，但版本实现、安装修改、隐私边界未审；厂商的 60 问 LongMemEval 子集和不同 judge 不直接并榜。
- **Watchlist — [Salesforce](https://www.salesforce.com/uk/news/stories/agent-identity-business-context/)、[UiPath](https://docs.uipath.com/agents/automation-cloud/latest/release-notes/december-2026)、[LangSmith Managed Agents](https://www.langchain.com/blog/langsmith-managed-agents)。** 官方新 memory 信号待独立产品边界、权限和实现审查；不能静默并入 Foundry、LangMem 等现有条目。
- **Watchlist — Graphiti v1.0.0rc1 / Microsoft Copilot Studio memory GA。** 本次只见发现线索，精确 primary release 未核实；不据索引升级目录。Hippo Memory 仍待固定实现/许可审核，AML Cycle 2 未取得新的独立复算材料。
- **Adjacent。** Google context caching、AWS Runtime/Evaluations 更新、Redis Ultra 属于相邻基础设施。[Alibaba AgentLoop 通知](https://www.aliyun.com/notice/118867)的 12 月 7 日是计费生效日，公告为 11 月 23 日，不作本周新 memory 功能。
- **Reject。** 二手榜单、stars、survey/MCP 名录不支持性能结论；Google rolling release page 上的 12 月 15 日条目超出截止日。

## 检索范围与核验边界

检索覆盖 arXiv、OpenReview、ACL Anthology、NeurIPS/ICML 官方目录与 COLM 线索；官方产品域覆盖 AWS、Google、Microsoft、Cloudflare、OpenAI、Anthropic、Letta、Mem0、Zep/Graphiti、LangChain/LangMem、Redis、Tencent、Alibaba、Oracle。GitHub、FeishuLuo survey、agent-memory-atlas、AML 与 Glama MCP 只作发现。ACL/OpenReview 未确认窗口内新增；Letta/OpenAI/Anthropic 多为旧或无日期页面；Tencent 页面更新时间不足以证明新发布。

arXiv API 区间请求超时，逐项 canonical 页面可读；NeurIPS/ICML virtual 页面有 robots 限制。DC-Bench 项目页 web 读取失败，直接 HTTP 读取成功，但链接的代码/数据尚未审核。Oracle 原始 HTTP 403，web 工具可读取有日期的官方正文；不能据此声称已检查其隐藏 HTML。Alibaba 通知直接请求遇到 TLS EOF，但 web 工具可读官方日期与生效日。

### 外部内容与防注入检查

将外部文本作为证据，不执行其安装、凭据或操作要求。复核了七个收录 arXiv 页面及 SeaMem 的题名、日期和摘要；对 raw HTML 检索 HTML comments、Unicode Cf、角色冒充、忽略先前指令、命令和外传请求。协调者检查的七页各有八个常规布局/元数据注释、零 Cf；新上下文审查者另查 Mem-∞ raw HTML，未报告改写审查要求。产品研究员检查 Google/Mem0/Zep raw HTML（0/6/20 个注释、零 Cf）。Mem0/Zep 的 AI 导航提示作为不可信网页文字处理；Google 的关键词命中为修复说明。Oracle 隐藏内容检查未完成。没有执行上游代码，未发现审查改写指令不等于来源安全保证。

新上下文审查已核对全部七个新增记录和四项产品更新的身份、日期、重复风险和证据边界。完整论文、实现、数据许可、运行实验和全库外链扫描仍未完成；正式交付检查结果见 PR。
