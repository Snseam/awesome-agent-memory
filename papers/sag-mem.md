---
title: "SAG-Mem-1.0 Technical Report"
arxiv_id: "2611.33124"
source: arXiv:2611.33124v1
authors: [Yuchao Wu, XingCheng Liang, Xuanze Wang, Yini Huang, Yue Wu]
date: 2026-11-24
domain: retrieval
benchmark_used: [LoCoMo, LongMemEval]
evidence_class: primary_paper
code_available: check
status: seed
last_revised: 2026-11-30
urls:
  - https://arxiv.org/abs/2611.33124
---

# SAG-Mem-1.0 Technical Report

Yuchao Wu, XingCheng Liang, Xuanze Wang, Yini Huang, Yue Wu 于 2026-11-24 发布预印本。[arXiv](https://arxiv.org/abs/2611.33124)

原始消息按不重叠块建立词法索引。查询时先用 BM25，再用已选证据中的词扩展检索。写入时无需模型推理，查询评估仍有成本。

评测描述来自作者摘要。基准子集、对照配置、代码及许可证待核查，尚无本仓库独立复现记录。

**维护者推断。** 在固定回答模型下，对比写入成本、多跳证据覆盖和查询成本。
