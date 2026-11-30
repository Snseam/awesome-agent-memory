---
title: "Composing Independently Distilled Memory and Retrieval Policies for Long-Term Agents"
arxiv_id: "2611.30230"
source: arXiv:2611.30230v1
authors: [Grigorii Davydenko, Artem Sakhno, Igor Pavlov, Julia Belikova, Andrey Savchenko, Maksim Makarenko]
date: 2026-11-23
domain: memory-policy
benchmark_used: [LongMemEval-based evaluation, PersonaMem-v2]
evidence_class: primary_paper
code_available: check
status: seed
last_revised: 2026-11-30
urls:
  - https://arxiv.org/abs/2611.30230
---

# Composing Independently Distilled Memory and Retrieval Policies for Long-Term Agents

Grigorii Davydenko, Artem Sakhno, Igor Pavlov, Julia Belikova, Andrey Savchenko, Maksim Makarenko 于 2026-11-23 发布预印本。[arXiv](https://arxiv.org/abs/2611.30230)

分别从教师轨迹蒸馏记忆写入和顺序检索策略，再将两个 3B 策略与固定回答模型组合。作者在消融中观察到组合兼容性影响结果。

评测描述来自作者摘要。基准子集、对照配置、代码及许可证待核查，尚无本仓库独立复现记录。

**维护者推断。** 升级单个模块时同时复测整个组合，固定回答模型并交叉替换读写组件。
