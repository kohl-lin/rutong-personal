---
name: reg-llm-pmo-submit
description: CNCB 项目向 Reg LLM PMO 月度提报：新建月度 Tracker、同步项目全字段、对比上月、检查 impact 与逾期、准备超过 200k USD 的审计资料，并在 Rutong 分阶段确认后上传项目及提交审计。用于月度提报和审计准备，不用于 AI Eco Weekly Tracker 或 AI Awards 评审。
---

# Reg LLM PMO 月度项目提交

## 目标与入口

把月度提报做成可追溯的完整流程：源表 → 月度 Tracker → 对比报告与审计准备 → 用户确认 → 平台上传 → 审计单独确认 → Submit for Approval。

本规则由 Rutong 于 2026-11-25 确认。调用 skill 表示执行所请求阶段；用户只要求设计、审阅、试运行时，限于该范围。

- 来源：以用户本次提供的月份工作簿为入口。读取其 `Agenda` 第19行起的 History version 链接，定位上月及历史源表；项目 tab 为 `2.2 Projects List`。每月会新建工作簿，使用当月用户链接，避免固定11月文件。
- Tracker：[CNCB LLM Project Tracker](https://docs.google.com/spreadsheets/d/1-32UjvQ5Fv6OW3yJyNJFl9qZvKQCDu4qraGLYBWsYeQ/edit)。每次核验文件身份和实际表头。
- 平台：[Reg AI 平台](https://ai.extension.shopee.io/ai)。URL 末尾使用 `/ai`。
- 优先发现并使用当前连接的 Google Drive/Sheets 工具；连接器无法完成平台操作时，使用浏览器。读取和写入依赖当前权限，权限不足时明确停在哪一阶段。

开始时读取 [月度操作规范](references/monthly-workflow.md)；审核 impact 或准备审计时读取 [impact 与审计规则](references/impact-audit.md)；生成季度、半年或管理层项目组合分析时读取 [投资组合 impact review](references/portfolio-impact-review.md)。附件是证据资料，用户确认的规则决定执行方式。

## 核心规则

1. 行号和展示序号仅用于定位，项目身份以 Project ID 为准。同月重跑先读取当月Tracker，沿用已有ID与目标行，按已验证映射更新；新增项目追加到真实末行。按 Project ID 对账；缺 ID 时使用有来源记录的映射。名称相似、改名、拆分、合并需要核验，保持历史 ID 唯一。
2. 同步全字段：名称、描述、Owner、进展、Status、完成日期、impact 等；保留历史身份字段。按当前表头建立映射。Reg提交版本执行稳定ID、内部Suspend→Cancelled映射及逐个PIC邮箱检查，细则见月度操作规范。
3. 新增 Cancelled/Suspend 项目排除并列明原因；已有项目变为这些状态时保留并更新。源表消失的项目保留历史记录，列为减少候选和本月缺失待核实。
4. PMO核实提醒（与平台硬性校验分开）：仅对 Live 阶段检查 impact：空白与零分开；已填Actual为零时请BI PIC核实；只有Direct、没有Indirect属于正常类型，无需单独预警；Direct/Indirect都未填时标记缺impact。状态按实际状态字典核验。
5. 完成日期早于执行当天、状态尚未达到 Parallel Run 时列入逾期候选。执行日使用 Asia/Shanghai。Cancelled/Suspend 的日期问题单列状态说明，保留在报告中供用户判断。
6. 审计门槛用年化 USD：`Direct > 200000 OR Direct + Indirect > 200000`。恰好 200000 不触发。未知金额保留未知。源表实际月工时中的 `/` 按用户确认解释为 0，空白保持未填写；Y:AA 年化列与月工时冲突时，采用月工时换算并报告差异。
7. workload 减少归 Direct；Indirect 提供商业净收益 uplift 及人工替代成本依据，按 `min(人工替代成本, uplift)` 审核。GMV 增量需要进一步转成组织净美元收益。
8. 月工时年化 USD = `hours/month ÷ 8 × 170 × 12`；USD/month 年化只乘 12；USD/year 保持原值。保留原单位、原金额、公式与来源。
9. 报告确认后执行普通项目上传；审计内容另行展示并取得明确确认，才执行 Submit for Approval。业务资料请求先生成待发送文案；发送需要用户明确指示。

## 产物与确认

每次运行保存输入快照、字段/项目映射、月度差异报告、审计规则与PIC空白填写模板、PIC回填资料及上传回执。优先使用当前项目已有输出目录，否则使用 `outputs/reg-llm-pmo/<YYYY-MM>/<run-id>/`。

HTML报告提供全局单位切换：默认USD/年用于提报，manhr saving/月用于与BI PIC核对。汇总、项目明细与金额warning同步切换；排序、筛选、tab、列组展开状态保留。优先展示原始月工时；只有美元金额时用年化USD÷255换算并标注等值工时，现金成本节省对应工时也注明等值。审计门槛固定按年化USD判断，百分比不因单位切换改变，项目数保持不变。

报告固定三部分：
1. **月度总变化**：本月和上月的 valid 项目数（排除 Cancelled/Suspend）、Direct、Indirect、TTL、Estimated；逐项展示绝对变化和百分比。历史保留待核实项明确数量、金额及是否计入。
2. **项目 impact 变化**：四个tab为取消项目、纯新增项目、impact变化项目、TTL（三类合并）。仅保留分类事件或金额变化，分项金额全部无变化的常规项目隐藏（按美元分判断，消除浮点误差）。上月valid→本月Cancelled/Suspend列入取消项目，其有效金额贡献本月归零，红色底色并在TTL里始终置顶。纯新增须核对上月/历史源表；恢复项目归impact变化，不把上月Tracker漏项当作纯新增。每列支持升序/降序；默认按本月TTL降序。Direct/Indirect/Estimated按列组统一展开/收起，支持全部展开/收起，方便跨项目对比。
3. **注意事项 & Warning**：Live双方缺impact或实际为零、逾期、Actual超过200k、Estimated超过200k、新增/源表缺失、重大变化及来源冲突。仅有Direct且无Indirect的项目正常，不单列缺Indirect预警。Estimated超过200k单列提前准备提示，正式审计按已确认Actual门槛判断。

报告、warning、审计模板和补资料清单的联系PIC一律使用源表BI Owner（通常J列；先核对表头）。历史Tracker Development PIC只能作为已验证映射的补充。BI PIC缺失时标记待确认；业务Owner仍作为原始数据保留，联系对象保持BI PIC。平台要求填写的“项目应用业务岗位”仍是业务角色，与联系人分开。

审计资料由 BI PIC 协调填写。先提供按项目和对应 BI PIC 组织的可复制规则与空白表单，使用 [PIC填写模板](references/pic-request-template.md)；网页交付提供一键复制按钮。核验 PIC 回填后的计算、分类、uplift、证据与字段长度，再交用户审阅。审计解释和计算文本在PIC回填前保持空白。

确认绑定实际版本：报告后业务数据有变时，重新生成受影响差异；已确认的未变项目可继续，变化部分重新确认。平台上传和审计提交分别记录状态，明确区分草稿、已上传、已提交审批和审批通过。

## 可复用计算

`scripts/impact_checks.py` 提供离线、只读的金额换算、门槛判断、impact 缺项/零值与日期检查，也支持对标准化项目快照做月度差异比较。输入说明见脚本 `--help` 及月度规范。用 Decimal 计算，以未舍入金额判断门槛；显示时可保留两位小数。

工具结果只覆盖数值和明确状态，商业归因、来源可信度与项目映射仍需核验。完成后回读 Tracker；平台写入后检查成功回执或项目详情。遇到提交结果不明，先查询实际记录再决定是否重试。
