# Adoption / Reporting Playbook

## User Adoption 拆法

优先判断 adoption 的目标是哪一类：

| 目标 | 关注点 | 输出 |
|---|---|---|
| 首次使用 | 用户是否知道入口、能不能完成第一步 | onboarding、权限检查、first-use guide |
| 持续使用 | 是否嵌入日常工作流 | usage cadence、repeat scenario、feedback loop |
| 覆盖证明 | 谁用了、覆盖哪些 team / workflow | coverage table、active users、use case map |
| 价值证明 | 是否节省时间、降低返工、提升响应速度 | saving time、ROI、before/after、case evidence |
| 向上汇报 | 老板需要看到进展、风险、ask | executive update、monthly summary、decision ask |

## 1v1 AI-native Onboarding

- 使用参与者自己的真实复杂任务和设备，完成一次可审查的工作阶段；培训材料只承担引导，不替参与者操作。
- 默认路径：先找可复用 Skill → 与 AI 澄清问题 → 比较路径 → 人确认范围与验收标准 → Agent 执行一个阶段 → review 后决定下一步。
- 人负责目标、取舍、质量标准和是否继续；Agent 负责检索、分析、产物生成和自检。
- 一次 session 的成功标准是参与者能把这套起手方式迁移到下一个任务，而不是记住功能清单或 prompt 模板。

## 向上汇报结构

默认结构：

1. 一句话结论：本阶段 AI Eco / AI PMO 产生了什么进展或价值。
2. Coverage：覆盖了哪些用户、team、workflow、产品能力。
3. Value：saving time、效率、质量、可复用资产、业务案例。
4. Blocker：权限、产品依赖、数据口径、adoption 阻力。
5. Next ask：需要老板决策、资源、协调或认可什么。

## Evidence-first Decision Review

- 先列全部适用维度，再给综合建议；不要只输出总分。
- 每个关键判断标记 evidence status：Confirmed、Partially Verified、Unconfirmed 或 Missing。
- 同时展示 rationale、caveat、confidence 和 recommendation，让领导能复核判断链。
- Weak evidence 降低 confidence 或限制推荐强度，不自动否决；核心 winning rationale 不能只依赖无法验证的 claim。
- Awards / Incentives 的具体 rubric、权重和 verification 使用 `cncb-ai-award-judge`，不要复制到本 skill。

## Nomination / Evidence Packaging

- 可见 nomination 文案先说明产品或项目是什么、解决什么痛点、交付了哪些具体工作流或资产、带来什么 period-scoped 结果；用自然、business-first 的语言，不把 audit log 直接贴进表单。
- Source、时间窗、口径和 unresolved caveat 放在 cell notes 或 supporting evidence，保留审计能力且不挤占主叙事。
- Usage、session、trace 证明 adoption signal，不自动等于完成任务数或 L3 business value。量化价值需要 before/after baseline、同一期间的 task volume、net human review effort 与可归因范围。
- 低分诊断分开判断 writing quality、evidence packaging 与 project weakness，再决定改文案、补证据或保持原评分。

## Audit / Tracker Status Wording

- 报告 weekly tracker 或 PMO audit 时，明确区分 `preflight blocked`、已完成 source/domain/live audit、已完成 writeback / publication。
- `preflight blocked` 只能说明本轮没进到完整审计或写回，不是“部分完成发布”。
- PIC reviewed 的行刷新 O `Last Updated`；未闭环项在 L `Latest Evidence` 保留 PIC 的真实原因。

## Monthly Tracker Transfer

- 用户说“搬运”“同步”或沿用上月的做法时，先读取上月已验证的 source-to-target row mapping，再同步 C 列以后的完整字段，包括新增项目、描述、Owner、status、ETA 和 narrative。
- 当前 target 中已有的 Cancelled / Suspend 项目同步真实状态；source 中新增但已取消或暂停的项目，按用户指令排除新行。
- 保留仍有效的 target email formatting、历史 Project ID、PMO PIC 和 first-registration month；source 空值不能自动清掉已确认的历史值。
- 把最新 narrative 标为 `Latest project progress:`，避免与 Status 混淆。
- 用户手工修改金额或公式后，重新读取当前 target 再计算 totals；不得复用写回前的缓存数值。
- 写回后分别 readback 字段、公式和相邻保护范围；遇到 invalid format run 时先修正范围再写。

## Portfolio Impact / H1-H2

- 比较项目组合的半年投入与结果时，把每个项目的最新 impact 回填到其项目开始月份所属的 H1 / H2。用户确认采用最新 impact 反映当前组合，不使用历史 PMO 表在各季度当时记录的 impact。
- 项目有明确开始月份时按开始月份分组；没有开始月份时，使用首次进入 tracking 的月份。H1 / H2 描述项目进入批次，不能写成 release 批次或上线时间。
- 累积 impact / valid project 排除 Cancelled / Suspend；WIP impact / project 保留这些项目。两份数字的差异用于解释预期 impact 最终未实现或项目未进入 valid，不把它命名为现金空烧。
- 汇总要求持续随源表刷新时，用 Google Sheets 公式关联源数据，不复制静态结果。Top N 汇总按有效排名、Impact > 0 和状态过滤生成，并同时给出项目数、Impact 与 contribution ratio。
- 分别标注 Actual、Estimated 与两者混合的总量；valid 改名只表达状态范围，不会把估算值升级为实际结果。
- 检查 H1/H2、project count、impact 与 BI effort（person-months）是否来自同一分组口径。显示精度不足时保留小数并修正 label，避免把 8.4 person-months 显示为 8 人。

## Plan / Decision Boundary

- Roadmap 文案分别表达 ongoing operations、停止新需求、冻结增量维护、锁定 future release commitments 和 migration；计划日期与 TBC 不等于已交付。
- 会议中的开放讨论、理解与愿意继续讨论，不等于已决定规则或已承诺 ETA。后续沟通写清议题、当前状态和待确认动作。
- 口头或自动生成的支持信号降低不确定性，但不会跨过正式确认门；薪酬、职级、地点、汇报关系或治理权限以正式结果为准。

## Impact / KPI Explanation

- 解释 adoption / impact 时写清公式、source value 和 derived value。
- `/`、`-`、blank 是 placeholder，不要当作 0 或有效分母。
- 推导型 conversion rate、impact delta 或 coverage ratio 如果缺少源定义，要标注为 inference，不当成 authoritative source metric。
- 跨市场或跨 function 比较时先确认指标。只有 project count 时写 project mix，不能直接断言 impact 较低；已有按 domain 的实际 impact 数据时，优先使用对应 impact 视图。

## Delivery Friendly 化

把 AI 能力讲给用户时，避免“平台能力堆叠”。改成：

- 用户现在要完成什么工作。
- 以前哪里费时、重复、容易漏。
- AI 现在帮他完成哪一步。
- 用户需要怎么开始。
- 如果失败，去哪里求助。

## 业务文案 / 推广话术

把 AI PMO notice、appreciation、course 或产品推广、newsletter 邀请写成 send-ready 文案时：

1. 先肯定具体成果：引用可观察的结果，不写空泛表扬。
2. 再点出趋势或需求：说明为什么现在需要共建、参与或行动。
3. 最后给请求动作：明确希望对方做什么，以及下一步。

避免：

- 空泛 `持续落地`、`持续提升` 这类没有信息量的结论。
- 反复出现 `Newsletter` 或同一产品名。
- 讨好式赠礼措辞，例如过度感谢或道歉。
- 把 slide 标题推荐写成既定事实；标题类推荐要标注为推荐。
