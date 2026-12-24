---
title: LongMemEval — Benchmarking Chat Assistants on Long-Term Interactive Memory
arxiv_id: 2410.10813
source: arXiv:2410.10813
date: 2024-10
domain: eval
core_claim: |
  以500个经人工筛改的问题评价五类长期记忆能力，并分析 indexing /
  retrieval / reading 的设计选择；结果属于作者在指定协议下的报告。
evidence_level: author_report
code_available: yes (https://github.com/xiaowu0162/LongMemEval)
license: MIT (check)
local_pdf: pdfs/longmemeval.pdf
memory_modules:
  - evaluator-benchmark
  - retriever-reranker
  - dream-consolidator
status: full
last_revised: 2026-12-25
---

# LongMemEval(arXiv 2410.10813,ICLR 2025)

本轮按 [v2 原文](https://arxiv.org/html/2410.10813v2) §3.2–3.4、§4–5 与附录 E.4 做选段复核。`full` 是笔记成熟度，不表示独立复现。撤回旧版未定位的人类差距、误差范围与未确认子集名称。

## 问题陈述

Di Wu / Hongwei Wang / Wenhao Yu / Yuwei Zhang / Kai-Wei Chang / Dong Yu
(UCLA + Tencent AI Lab Seattle + UCSD)2024 年 10 月、ICLR 2025 接收。PDF 第
1 章指出已有长对话历史评测，但其交互真实性与能力覆盖仍有限；本文针对跨会话信息提取、推理、更新、时间与拒答构建评测。不能将这一动机写成此前几乎没有 chat memory 评测。

## 核心 claim

500个问题经过人工筛改，对话构建结合模型生成与人工编辑。能力与题型见 v2 §3.2：

- **5 core memory abilities**:
  - **IE — Information Extraction**:从对话中抽取并保留事实。
  - **MR — Multi-session Reasoning**:跨多个 session 整合证据。
  - **KU — Knowledge Update**:能识别新陈述覆盖旧陈述。
  - **TR — Temporal Reasoning**:跨时间窗推理("两个月前我说过…")。
  - **ABS — Abstention**:在没有证据时拒绝回答,而非编造。
- **7 question types**:single-session-user / single-session-assistant /
  single-session-preference / multi-session / knowledge-update /
  temporal-reasoning / abstention（v2 §3.2；Figure 1）。

并给出两个 context scale:
- LongMemEval_S — 每题约115k tokens的多session历史（v2 §3.4：约50个sessions）。
- LongMemEval_M — 每题500个sessions,~1.5M tokens。

## 方法 / 框架

PDF §4 提出 3-stage memory framework × 4 control point,把"对话助手如何记
忆"拆成可单独评测的子模块:

- 3 stages:**indexing → retrieval → reading**。
- 4 control points:**value(memory 存什么) / key(用什么 key 索引) /
  query(检索时怎么 reformulate) / reading(怎么把检索到的 chunk 喂给生成
  模型)**。

§3.4 的长上下文对照是完整历史与仅提供证据会话的 oracle，不是人类成绩。§5 的结果受模型、值粒度与查询处理条件影响，不能扩大为所有记忆系统的结论。

## 评估 / benchmark

本文即为 benchmark 的提出方;评测协议:

- 人工标注 ground truth + LLM-as-Judge（v2 §3.3：gpt-4o-2024-08-06）。
- 按能力分层报告,而非单一 overall。
- 本仓教学fixture不是官方子集，也不是官方协议复现。

> Benchmark record: [`../benchmarks/longmemeval.md`](../benchmarks/longmemeval.md);
> usage ledger: [`../benchmarks/claims/claims.yaml`](../benchmarks/claims/claims.yaml)。

其他论文的批评应回到原始协议，并保留批评者身份；相关使用事件见台账。本轮未复核 ConvoMem 全文，不沿用旧笔记的具体误差范围，也不将其写成已确认的效度结论。

## 决策相关性 / Decision relevance

- **直接驱动 `evaluator-benchmark` 模块的 v0**:5 类能力 × 7 题型构成 kernel
  回归套件的最小子集。
- **KU 与 ABS** 分别要求核对知识更新与答案级拒答（v2 §3.2）。检索阈值或返回空集是实现选项；ABS 并不要求检索结果为空，而要求缺少回答依据时不编造。
- **TR** 提醒实现者声明事实、记录与查询的时间语义；`valid_from / valid_to` 是工程选择，不是论文强制的字段协议。
- **3-stage × 4 control point 框架**与 kernel 内部 read 路径设计高度同构,
  `retriever-reranker` 输出 schema 应给 host 暴露 value / key / query 三个
  维度的元信息。

## 优劣 / 注意事项

优势与使用边界：
- 能力、题型与系统阶段提供可检查的组织方式；同行评审不等于新任务上的有效性。
- S 与 M 规模不同，不能省略设置就比较成绩。
- 检索命中与答案正确分开评价，并记录模型、提示、预算和评分器版本。
- 子组不确定性、评分器偏差与污染都需检查；本笔记不为未运行的分析填写误差范围，不宣称已验证污染。

## 待跟进

- 回源比较 ConvoMem 的任务、数据、模型和评价单位，不从总分直接推导互补性。
- LongMemEval_M 的 1.5M token 子集对 host 侧 long-context model 的 latency /
  cost profile 影响,需在 host app 集成时实测。
- 中文 / 多语种扩展:host 侧的 zh-CN 场景需自行构造 LongMemEval-zh
  子集,目前 PDF 未提供。

---

> *Ymem 项目对本笔记决策相关性的具体绑定见
> [`../docs/ymem-binding/relevance-index.md`](../docs/ymem-binding/relevance-index.md)。*
