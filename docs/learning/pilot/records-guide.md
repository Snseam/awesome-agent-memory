# 结构化记录约定（v1.0）

复制 [records.template.json](records.template.json) 到本地收集目录。模板的数组为空、状态 `not_run`，**不包含真实或模拟参与者**。填真实记录时新增对象，不把下列字段说明当作已发生事实。不要把原始学员数据直接提交到公开仓库。

UTF-8 JSON；缺失值用 `null`，未发生事件用空数组，不能用 0 代表没有测量。时间用 ISO 8601 含时区，排程日期用 `YYYY-MM-DD`；主动分钟不含休息。匿名 ID 在本研究内唯一，不编码姓名、生日、组织。`artifact` 字段用收集目录内相对路径，不嵌入机器用户名或个人信息。全文原答只存本地文件，这里保存定位。

## study

模板内字段均保留。开始前填 study_id、完整 repo_revision、材料版本、计划人数／日期、冻结的计划文件路径。状态依次为 `not_run`、`running`、`completed` 或 `stopped`；`completed` 意味着已汇总计划任务的完成／缺失情况，绝不意味着所有学员掌握。第二评分状态为 `not_run`／`partial`／`completed`，没有做就不改。

## participants：一人一行

| 字段 | 类型／约束 |
| --- | --- |
| participant_id | 字符串，如匿名编码；唯一 |
| python_readiness | `meets`／`needs_prep`／`unknown`，依据前测 Q1 与先修确认，不伪装已校准门槛 |
| agent_memory_exposure | `none_reported`／`some_reported`／`unknown`；自报类别 |
| enrollment_status | `started`／`completed_course`／`partial_course`／`stopped`／`not_started` |
| completed_units | 字符串数组，实际完成的 `00`–`14`；运行不等于掌握 |
| course_completed_at | ISO 时间或 null；只在 01–14 实际完成后填写；完整课程延迟以此为基点，partial_course 保留 null |
| stop_reason | `null` 或最简相关类别，如 environment、schedule、unknown；不写私人细节 |

## sessions：每次教学或回访一行

| 字段 | 类型／约束 |
| --- | --- |
| session_id, participant_id | 唯一场次 ID、已存在的学员 ID |
| planned_stage | `S1`–`S8`／`D`／`D_partial`；D 是完整课程延迟，D_partial 是部分课程回访；拆分场次可重复 stage、不可重复 session_id |
| started_at, ended_at | ISO 时间或 null，未开始保留 null |
| active_minutes, break_minutes | 非负数或 null，实测值 |
| status | `not_run`／`completed`／`partial`／`environment_blocked`／`stopped`／`missing` |
| units_completed | 本次实际完成单元数组；与总进度一致 |
| log_artifact | 日志相对路径或 null |
| python_version | 实测版本字符串或 null |
| delay_anchor_kind | D 为 `course_completion`；D_partial 为 `last_studied_session`；其他场次或无法确定起点时 null |
| delay_anchor_at | ISO 时间或 null；完整课程等于 participant.course_completed_at；部分课程等于回访前最后一次实际学习场次的 ended_at，不用未完成的 S8 日期代替 |
| delay_anchor_session_id | 部分课程起点所引用的已存在学习场次 session_id；完整课程或非回访场次 null |
| delayed_days | D／D_partial 时为 (started_at - delay_anchor_at) 的实际天数，可小数；任一时间缺失或其他场次为 null，不填 0 代替未测 |
| interim_exposure | D／D_partial 前复习／练习／见题情况的简短类别，自报，未知写 unknown |

D_partial 只回访已学内容，在日志列出已学单元与本次题目版本；可按下表用 lesson-NN 记录章节回访，未冻结单独评分量尺时不填总分。它的间隔以最后实际学习场次为起点，不能与完整课程 D 的分数、分母或第 5–9 天窗口覆盖率合并。若事前为部分回访也安排了窗口，另行记录该计划，不沿用完整 D 名义。期间额外复习／练习仍须填 interim_exposure；这不把该次成绩升级为无复习保持率。

## attempts：每次原始提交或缺失任务一行

| 字段 | 类型／约束 |
| --- | --- |
| attempt_id, participant_id, session_id | 唯一提交 ID、学员及场次引用；缺席时 session_id 可 null |
| task_id, task_version | `pretest`／`E`／`L`／`R`／`D`／`lesson-NN`；使用的冻结材料版本 |
| kind | `pretest`／`guided_practice`／`independent_initial`／`assisted_retry`／`delayed_transfer` |
| parent_attempt_id | 重做指向原提交，否则 null；不得覆盖原提交 |
| status | `not_run`／`completed`／`partial`／`missing`／`environment_blocked` |
| started_at, submitted_at, active_minutes | 实测值或 null |
| prior_exposure | `unseen_self_reported`／`seen_prompt`／`seen_answer`／`unknown` |
| help_level | 最高 `H0`–`H4`，没有观察记录时 null |
| help_events | 对象数组，每项为 relative_minute、level、prompt_text；无提示为空 |
| tools_used | 实际工具字符串数组；不要照抄允许清单冒充实际使用 |
| independence_basis | `observed`／`self_reported`／`unknown`，并非对完全独立的保证 |
| response_artifact, code_artifact, run_artifacts | 原答／代码相对路径或 null；产物路径数组 |
| response_mode | `written`／`oral_transcribed`／`mixed`／null；代码是否代敲另记提示 |
| item_scores | 对象数组：item_id、score（0/1）、reason、response_locator；按评分指南拆分最小要点 |
| total_score, max_score | 实测总分或 null；pretest=12、E=8、L=12、R=8、D=16；章节练习／部分课程回访未评分可都为 null |
| invariant_flags | 字符串数组，使用评分指南的五个标记；空数组不等于完成全面安全检查 |
| assessor_id, second_assessor_id | 匿名评分者 ID 或 null；没复核保留 null |
| scoring_notes | 争议、口述转录或其他有证据的简短说明 |

若任务未开始（not_run、missing、environment_blocked），`total_score=null`、`item_scores=[]`；保留任务 max_score。已提交但部分未答（partial），每个未答要点计 0 并注明“到时未答”。总分必须等于逐项之和。独立初次／延迟任务若接受 H2–H4，先封存已有尝试，再新增 assisted_retry 并关联 parent；不能把重做计为独立掌握。已见答案与 H0 可以同时成立，需分别记录。

## issues 与 protocol_deviations

`issues` 每项包含 issue_id、participant_id（可 null）、session_id（可 null）、category（environment／reading／concept／implementation／transfer）、evidence_artifact、description、suggested_edit、followup_status。描述只引用观察到的动作，推断明确标明。

`protocol_deviations` 每项包含 deviation_id、participant_id（可 null）、planned_condition、actual_condition、reason（未知保留 unknown）、affected_attempt_ids。改变题目、超时、窗口外回访、用了 AI、先看答案等均在这里保留；不事后改计划掩盖偏离。

## 汇总前核对

- ID 唯一，引用存在；时间先后合理，actual 与 planned 不混填。
- 01–14 的 completed_course 有对应章节产物；完整 D 的 delay_anchor_kind 必须为 course_completion，且 delay_anchor_at 等于 course_completed_at；D_partial 则引用回访前最后实际学习场次，不能填伪造的结课时间。
- 独立 H0/H1、带提示重做、已见题、窗口外回访分组报告，不取个人最高分充初次成绩。
- 未测为 null，缺失不删；分母逐项列出计划、实际参加、有效提交及缺失。
- 题目得分不与前测直接相减；报告范围与[全课程量规](../rubric.md)区分。

基础格式检查可在仓库根目录运行：

```bash
python -m json.tool docs/learning/pilot/records.template.json
```

这只能检查 JSON 语法，不能判断真实数据或上述语义约束。带学者须按字段表人工核对；没有收集数据时保持空模板，不用样例数字填满。
