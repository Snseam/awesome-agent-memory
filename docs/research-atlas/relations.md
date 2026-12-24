# 关系与谱系：先解释边，再看图

[入口](README.md) · [关系数据](../../evidence/claims.json) · [方法](methodology.md)

这张小图是证据关系图，不是领域全景，也不是因果图。节点是精确主张；每条边都在JSON中有原文定位、适用范围和可比性说明。本版没有声称两篇论文直接互相反驳，也没有从年代先后推导继承。

```mermaid
flowchart TD
    CL006[CL006 时间提取器是作者结果的条件]
    CL025[CL025 有效时间政策假说: 未执行]
    CL011[CL011 reflection保存来源指针]
    CL024[CL024 依赖失效减少陈旧答案假说: 未执行]
    CL009[CL009 queue清出后仍有持久记录]
    CL008[CL008 当前与外部上下文分层]
    CL006 -->|qualifies: REL001| CL025
    CL011 -->|motivates: REL002| CL024
    CL009 -->|distinguishes: REL003| CL008
```

| 边 | 原文定位 | 准确解读 |
|---|---|---|
| REL001 | [LongMemEval v2 §5.4与E.4](https://arxiv.org/html/2410.10813v2) | 时间提取不可靠时，不能无条件接受维护者的时间政策假说；这不是同协议下的直接反证 |
| REL002 | [Generative Agents v2 §4.2](https://arxiv.org/html/2304.03442v2) | 来源指针机制启发依赖失效实验；原论文没有证明H2 |
| REL003 | [MemGPT v2 §2与2.2](https://arxiv.org/html/2310.08560v2) | 同一实现显示当前上下文与外部记录不同；不涉及效果胜负 |

## 如何扩展

- `cites/similar_to/precedes`只帮助发现；保存索引提供方与时间。
- `extends`需要方法或贡献的明确继承证据，不能因为后发表且名字相似就添加。
- `supports/contradicts`需要结果指向明确主张，且比较任务、样本、模型、预算、指标和设计；不做支持关系的传递推断。
- `depends_on`说明假设或派生依赖，不能与软件依赖或因果效果混用。
- `tests`记录实验检验假说；`reproduces`要求真实运行产物、目标来源、条件差异与结果状态。教材fixture不具备后者身份。

AI可以用这张图找到需要查看的原文和条件，但不能沿路径自动生成“已经证明”。可视化布局不编码可信度；缺边表示尚未登记，不表示关系不存在。
