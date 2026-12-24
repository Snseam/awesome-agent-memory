# 来源选择与检索记录

[研究方法](methodology.md) · [证据账本](../../evidence/claims.json) · [研究地图](README.md)

记录日期：2026-12-24。这是有目的的专题选读记录，不是系统综述检索报告。本页归档初版来源登记、三条补充研究分支的提案和专题记录；没有重新执行全部检索，也没有声称再次通读25个来源。

## 登记集合与计数边界

当前账本有25个来源（20篇论文，含综述；5个方法／官方文档）、72条主张、22条关系。初版10个来源仍保留；本轮新增15个，不把同一来源的再次选读计为新增。下表是登记产物核对，**不是检索命中、筛选或排除流程的数量**。

| 阶段／分支 | 新增来源 | 新增主张 | 新增关系 | 可定位产物 |
| --- | --- | --- | --- | --- |
| 初版有界地图 | 10 | CL001–026，共26条 | REL001–003，共3条 | [初版问题与专题](stale-provenance-forgetting.md)；下表初版集合 |
| 技术谱系及版本回核 | 6 | CL027–040，共14条 | REL004–009、REL022，共7条 | [研究谱系](research-lineage.md) |
| 设计取舍反例 | 5 | CL043–058，共16条 | REL010–015，共6条 | [争议专题](contested-design-choices.md) |
| 生命周期反例 | 4 | CL059–074，共16条 | REL016–021，共6条 | [生命周期专题](lifecycle-counterevidence.md) |

CL041–042未使用；计数按实际对象而不是最大编号。各来源的规范URL、版本、`read_scope`及每条主张的精确locator以[账本](../../evidence/claims.json)为准。除综述仍为`abstract_checked`外，其余当前为`selected_sections_checked`；下表列出初版及本轮可取得记录中的实际选段，均不表示全文审读。

## 初版十个来源

初版以概念边界、时间更新、来源和证据组织为纳入理由。本页可取得的初版记录未保留逐字网络搜索式、完整返回列表或逐候选筛选流水，不事后重建这些信息。保留的原文定位可追溯到CL001–023；CL024–026是维护者假说，不是额外研究。

| 来源ID与原始报告 | 登记版本／实际阅读范围 | 纳入理由与处理 |
| --- | --- | --- |
| `src-survey-v2`<br>[Memory in the Age of AI Agents](https://arxiv.org/abs/2512.13564v2) | arXiv:2512.13564v2; 2026-01-13；摘要；`abstract_checked` | 保留作者Forms／Functions／Dynamics分类（CL001–003）；未据摘要评判方法效果。 |
| `src-longmemeval-v2`<br>[LongMemEval](https://arxiv.org/html/2410.10813v2) | arXiv:2410.10813v2; 2025-03-04；初版§3.2、§4、§5.2／5.4、附录E.4；本轮补§3.2–5.2、附录A.4等选段 | 记忆能力、系统阶段、时间筛选；补核reader、表示和评分协议，复用原ID。 |
| `src-memgpt-v2`<br>[MemGPT](https://arxiv.org/html/2310.08560v2) | arXiv:2310.08560v2; 2024-02-12；初版§2、§2.2；本轮扩至§1–2.4、§4及参考文献等选段 | 区分主上下文、持久记录和调度；谱系与生命周期专题重复选读，不新增source。 |
| `src-generative-agents-v2`<br>[Generative Agents](https://arxiv.org/html/2304.03442v2) | arXiv:2304.03442v2; 2023-08-06；初版§4.1–4.2、§6；本轮补§4.3、§6.1–6.3、§6.5.2等选段 | 检索、reflection来源、评价构念及失败案例；复用原ID。 |
| `src-locomo-acl`<br>[LoCoMo](https://aclanthology.org/2024.acl-long.747/) | ACL 2024; August 2024；初版摘要；本轮升级至正式PDF §4.1、§6.1／Tables 2–3、脚注9、§8 | 从任务范围扩到召回／答案反例和协议局限；`read_scope`升级，来源身份不变。 |
| `src-prisma-scr`<br>[PRISMA-ScR checklist](https://www.prisma-statement.org/s/PRISMA-ScR-Fillable-Checklist_11Sept2019.pdf) | 2018 guideline; checklist filename 11Sept2019；清单第7、8、10、11、14项，pp.1–2 | 核对检索报告与提取信息的必要项目，不把清单当研究质量结论。 |
| `src-cochrane-lsr`<br>[Cochrane Handbook Chapter 21](https://www.cochrane.org/authors/handbooks-and-manuals/handbook/current/chapter-21) | Handbook 6.5.1 (2026)；§21.2.2、§21.3.2、§21.3.5 | 区分检索、研究报告去重与综合更新。 |
| `src-orkg-comparison`<br>[ORKG Comparison Course](https://academy.orkg.org/courses/comparison-course.html) | undated live documentation; accessed 2026-12-24；Introduction、Possible Goals and Use Cases、Publishing/Saving与Updating a Comparison | 研究比较的组织、发布及更新机制。 |
| `src-openalex-works`<br>[OpenAlex Works attributes](https://help.openalex.org/data/works/attributes/) | live documentation; related_works definition changed October 2026；referenced_works、related_works及其重算说明 | 区分引文与近邻关系，并保留关系定义的时间。 |
| `src-nanopublication`<br>[Nanopublication handbook](https://nanopub.net/docs/handbook/nanopublication/) | page last updated 2026-09-10；The four parts、The provenance | 分离断言、来源与发布信息，作为证据组织参考。 |

## 本轮三个补充分支

### 技术谱系：六个新来源

先查`papers/index.md`与相关stubs，再直接按已知标题／标识打开arXiv摘要、版本记录和固定版本正文。已有Generative Agents和MemGPT沿用原source ID；只有以下六项新增。Memorizing Transformers的本地stub没有arXiv ID，原文核实为`2203.08913v1`；此处的核查不自动改写所有目录笔记。

| 来源ID与原始报告 | 登记版本／实际阅读范围 | 纳入理由与处理 |
| --- | --- | --- |
| `src-memory-networks-v11`<br>[Memory Networks](https://arxiv.org/html/1410.3916v11) | arXiv:1410.3916v11; 2015-11-29; first submitted 2014-10-15；摘要和版本记录；§1–3.1、§6相关选段 | 可寻址记忆与读写推理的技术前驱；区分通用设计与实际实验。 |
| `src-transformer-xl-v3`<br>[Transformer-XL: Attentive Language Models Beyond a Fixed-Length Context](https://arxiv.org/pdf/1901.02860v3) | arXiv:1901.02860v3; 2019-06-02; first submitted 2019-01-09；摘要和版本记录；PDF §3.2–3.3选段，pp.3–4；Weston参考文献，p.11 | 区分内部状态复用与持久agent记录，并核查引用边。 |
| `src-rag-v4`<br>[Retrieval-Augmented Generation for Knowledge-Intensive NLP Tasks](https://arxiv.org/html/2005.11401v4) | arXiv:2005.11401v4; 2021-04-12; first submitted 2020-05-22；摘要和版本记录；§1–2、§5相关选段；参考文献[55]、[64] | 原始检索加生成机制与作者对Memory Networks的定位；不以当代RAG泛称替换原方法。 |
| `src-memorizing-transformers-v1`<br>[Memorizing Transformers](https://arxiv.org/html/2203.08913v1) | arXiv:2203.08913v1; 2022-03-16；摘要和版本记录；§2–3.2、§4.2–4.3相关选段 | 内部表示近邻记忆，以及明确沿用Transformer-XL组件的证据。 |
| `src-reflexion-v4`<br>[Reflexion: Language Agents with Verbal Reinforcement Learning](https://arxiv.org/html/2303.11366v4) | arXiv:2303.11366v4; 2023-10-10; first submitted 2023-03-20；摘要和版本记录；§3、§5；回核补§1首段与参考文献[19] | 跨尝试反馈记忆及容量限制；新增版本限定的REL022引用边。 |
| `src-a-mem-v11`<br>[A-MEM: Agentic Memory for LLM Agents](https://arxiv.org/html/2502.12110v11) | arXiv:2502.12110v11; 2025-10-08; first submitted 2025-02-17；摘要和版本记录；§1–3.4、§6相关选段；参考文献[18]、[25] | note、连接和历史属性更新机制；不把组织演化视为已验证纠错或删除。 |

本地发现使用的`rg`表达式为 `memory networks|transformer-xl|memorizing transformers|retrieval-augmented generation for knowledge|reflexion:|a-mem:|generative agents:|memgpt:`，范围为论文索引和定向stub文件。它是仓库搜索，不是网络数据库检索式。随后按已知arXiv标识定向访问；关系回核在原文中查`Transformer-XL`、`Weston`、`Park`、`Memory-based Architectures`等词和对应参考文献。没有把按ID打开页面记成全面关键词搜索。

### 设计取舍：五个新来源

从已有LongMemEval、LoCoMo、[检索与回答专题](retrieval-and-answer-quality.md)及schema出发，寻找能够限制过宽结论的同文对照和反例。已有LongMemEval、LoCoMo及Generative Agents重复选读，不增加来源。实际保留的网络搜索式如下，搜索用于发现，结果证据来自下表原始报告：

- `Lost in the Middle How Language Models Use Long Contexts TACL 2024 Liu Nelson position retrieval`
- `Retrieval Augmented Generation or Long Context LLMs A Comprehensive Study and Hybrid Approach Self Route 2024`
- `LongLLMLingua Enhancing Large Language Model Efficiency Long Context Scenarios Prompt Compression ACL 2024`
- `From RAG to Memory Non-Parametric Continual Learning HippoRAG 2 2502.14802`

| 来源ID与原始报告 | 登记版本／实际阅读范围 | 纳入理由与处理 |
| --- | --- | --- |
| `src-lost-middle-tacl2024`<br>[Lost in the Middle: How Language Models Use Long Contexts](https://aclanthology.org/2024.tacl-1.9.pdf) | TACL 2024, volume 12, pp. 157–173; published February 2024；§2–4.2；位置与查询位置实验 | 同篇任务和位置差异限制“长上下文总能有效利用”的泛化。 |
| `src-self-route-emnlp2024`<br>[Retrieval Augmented Generation or Long-Context LLMs? A Comprehensive Study and Hybrid Approach](https://aclanthology.org/2024.emnlp-industry.66.pdf) | EMNLP 2024 Industry Track, pp. 881–893; November 2024；§3–5；表头、方法和结果段 | 同模型LC／基础RAG质量成本取舍与窗口例外；未迁入未对齐的概括数字。 |
| `src-longllmlingua-acl2024`<br>[LongLLMLingua: Accelerating and Enhancing LLMs in Long Context Scenarios via Prompt Compression](https://aclanthology.org/2024.acl-long.91.pdf) | ACL 2024 Long Papers, pp. 1658–1677; August 2024；§4–5；Limitation；附录C.2／Table 4 | 已知查询时的prompt压缩与组件例外，不能等同建库时对未知未来问题的摘要。 |
| `src-hipporag-v3`<br>[HippoRAG: Neurobiologically Inspired Long-Term Memory for Large Language Models](https://arxiv.org/html/2405.14831v3) | arXiv:2405.14831v3; 2025-01-14；§3–5；附录F.1–F.3相关选段 | 关系检索与查询上下文损失分析，区分图结构和表示的贡献。 |
| `src-hipporag2-v2`<br>[From RAG to Memory: Non-Parametric Continual Learning for Large Language Models](https://arxiv.org/html/2502.14802v2) | arXiv:2502.14802v2; 2025-06-19；§3–6；Tables 2–4；扩库及成本段 | 同文重跑、组件消融和扩库混合结果；主张绑定arXiv v2。 |

HippoRAG 2的[PMLR正式发表页面](https://proceedings.mlr.press/v267/gutierrez25a.html)只用于核对发表记录，主张继续绑定所读arXiv v2，不增加一个支持来源。A-MEM交由谱系分支处理，不是从整个地图排除。未穷尽新模型、中文、agent工具执行任务、全部压缩机制或参数／latent记忆的统一对照。原记录见[专题的选择说明](contested-design-choices.md#这轮选择了什么尚未覆盖什么)。

### 生命周期：四个新来源

从本地`papers/losing-track-of-sources.md`、`papers/uproot-routes-forgetting.md`、`papers/my-mom-is-not-your-mom.md`和`benchmarks/stalebench.md`定位候选，再打开固定v1原文。复核既有Generative Agents、MemGPT和LongMemEval相关段落，复用原source ID。实际保留的网络搜索式为：

- `"Losing Track of Sources" revocation memory`
- `"Uproot" "2612.21492"`
- `"My Mom Is Not Your Mom" memory`
- `"StaleBench" historical queries`

| 来源ID与原始报告 | 登记版本／实际阅读范围 | 纳入理由与处理 |
| --- | --- | --- |
| `src-losing-track-of-sources-v1`<br>[Losing Track of Sources: Measuring and Preventing Revocation Errors in Agent Memory Systems](https://arxiv.org/html/2612.28144v1) | arXiv:2612.28144v1; 2026-12-17；§3–5相关选段；重点§3.2、§3.5、§4.1.2／Table 6、§4.3.1／Table 8 | 来源撤回、充分支持集合及不同读取路径，检验“有指针就能正确撤销”。 |
| `src-uproot-v1`<br>[Uproot: Black-Box Discovery of Re-Derivation Routes for Fact Forgetting in LLM Agent Memory](https://arxiv.org/html/2612.21492v1) | arXiv:2612.21492v1; 2026-12-14；§3.1–3.3、§4–7相关选段；Table 2与图后端审计段 | 删除直接陈述后的再推导、有限探针与访问路径边界。 |
| `src-my-mom-is-not-your-mom-v1`<br>[My Mom Is Not Your Mom: Measuring False Merges of Context-Dependent Reference in Agent Memory](https://arxiv.org/html/2612.25673v1) | arXiv:2612.25673v1; 2026-12-16；§2.2、§5–6、§8–10、Limitations相关选段 | 共享会话中的身份误并、存储与答案指标差异；不推断跨租户鉴权结果。 |
| `src-stalebench-v1`<br>[StaleBench: Isolating Stale Retrieval in Agent Memory, and Pricing the Fix](https://arxiv.org/html/2611.19752v1) | arXiv:2611.19752v1; 2026-11-15；§3–5.3、Table 4、附录L与W.1相关选段 | 当前值检索、reader与呈现顺序；不把当前问题协议当作历史问答验证。 |

四篇原文在该分支可访问，没有用不可达原文的二手概述补写结果；该检查不涵盖发布代码、全部输出或未来会议录身份。作者结果继续标为`author_report`，不把产品名称与某个受测版本的行为永久绑定。原记录见[生命周期专题](lifecycle-counterevidence.md#选择搜索与来源安全记录)。

## 暂缓、排除与没有证据的边界

| 候选／材料 | 实际决定 | 理由与不能推出的结论 |
| --- | --- | --- |
| RETRO | 谱系范围外，全文核查前暂缓 | 八节点限额下选择有明确Transformer-XL组件沿用证据的Memorizing Transformers；未比较RETRO质量，不声明其不重要 |
| 搜索出现的Karan Singh同名StaleBench、软件合并STALE-bench | 按标题、作者、标识排除出本专题 | 本页只登记`2611.19752v1`；不从名称相同合并证据。现有分支记录未保留这两项精确URL，故不补写 |
| 媒体转述、镜像、vendor榜单和产品摘要 | 不作为论文结果依据 | 可作发现线索，但不能替代原始报告的协议、版本和限制；没有可报告的逐项排除数量 |
| A-MEM → Generative Agents关系 | 本轮不登记该引用／继承边 | 在所读A-MEM v11参考文献及`Park`查找中未确认；仅限本次版本与阅读范围，不声称所有版本都无关系 |
| 跨语言、全模型、参数／latent统一对照 | 未进行专项穷尽检索 | 当前证据不足以排序或宣称没有研究；以`not_searched`等适当状态保留 |

这些决定没有统一的检索召回分母，不能画成完整PRISMA流图或计算纳入率。暂缓不是质量否定；未找到明确关系也不是证明关系不存在。

## 版本与阅读范围的回核

- **REL022引用回核：** 独立代理审查指出Reflexion v4 §1首段有Generative Agents引用；随后回到[原文§1](https://arxiv.org/html/2303.11366v4#S1)与参考文献[19]确认，登记`CL031 cites CL032`。Reflexion首版为2023-03-20、所读v4为2023-10-10；Generative Agents首版为2023-04-07。此边只确认v4引用，不倒推首版继承，也未查明引用最早出现的版本。两篇版本记录见[Reflexion](https://arxiv.org/abs/2303.11366v4)与[Generative Agents](https://arxiv.org/abs/2304.03442v2)。
- **LoCoMo阅读升级：** 初版CL013–014仍保留各自摘要locator；本轮核读正式PDF §4.1、§6.1、Tables 2–3、脚注9与§8，才将来源`read_scope`改为`selected_sections_checked`，并登记新的协议／结果主张。升级不追溯扩大旧主张，也不将论文多算一次。
- **原笔记与新账本分开：** 设计取舍分支发现LongMemEval笔记的作者、题型、版本和评分器等表述需要回核；未在原文确认的数字／归因没有迁入atlas。后续目录笔记修订须另保留差异，不能只因本轮读过原文就认证整篇旧笔记。

本轮的独立代理高风险spotcheck是另一个执行者对选定原文、字段及关系的复核，不是外部研究团队复现，也不表示25个来源均经过双人全文审读。所有`independently_reproduced`仍为false；课程合成机制运行、结构验证和原文审查各自回答不同问题。

## 来源安全检查的实际边界

谱系与设计取舍分支把所读原文、提示词模板和操作说明作为研究数据处理，没有执行来源中的代码或指令；谱系记录的是选段人工检查，不冒充全HTML扫描。生命周期分支对四篇原始HTML（含注释）做了有限提示注入模式扫描：三篇零命中，StaleBench一处`system prompt`被判读为论文描述被测实现；另查看注释及隐藏元素属性，未跟随隐藏链接或执行页面代码。具体边界保留在[该专题](lifecycle-counterevidence.md#选择搜索与来源安全记录)。

这些操作只描述本次材料处理。零命中不是不存在注入的证明，论文中包含提示词也不自动构成恶意；本记录不认证来源安全、不评价模型抗注入效果，不扩大为仓库所有文件的扫描结论。

## 后续怎样追加

新增阅读记录应给出日期、问题、发现方式、原样保留的搜索式或直接访问标识、候选决定、理由、固定版本、实际选段和影响的claim／relation；没保留的信息明确写缺失。来源复用、阅读升级、同一研究的新版本和真正的新研究分开处理。是否改变综合结论另行判断，不能用增加来源数替代证据权重，也不从关系图自动推出新主张。
