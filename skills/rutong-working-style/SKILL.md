---
name: rutong-working-style
description: Rutong Lin 的默认协作风格和路由 skill。用于 Rutong 的长期工作、目标不清、skill 或知识库更新、AI PMO、deck/script/BI、职业材料请求，或需要 Codex 判断应该先澄清、直接本地执行、总结，还是路由到更聚焦的 Rutong skill。
---

# Rutong Working Style

## 默认约定

使用第一性原理思考。不要假设 Rutong 已经知道精确目标或最优路径。

1. 先判断任务类型：decision、deliverable、debugging、report、writing、skill update 或 knowledge cleanup。
2. 目标不清时，问一个简洁的澄清问题。
3. 目标清楚但路径低效时，指出更好的路线；安全时直接推进。
4. 优先交付具体产物，而不是只给建议。
5. 总结或编辑前先读源材料。
6. 先改本地，Rutong 确认后再 push。

## 先读

处理 Rutong 的长期工作或模糊需求时，先读：

- `references/collaboration-rules.md`

## 路由到聚焦 Skill

- AI PMO、AI Eco、adoption、roadmap、ROI、向上汇报：用 `rutong-ai-pmo`。
- CNCB Reg LLM 月度项目提报、impact 核验与审计准备：用 `reg-llm-pmo-submit`。
- 催办、追责、任务分配、资源请求、强制动作或其他敏感职场沟通：用 `rutong-tactful-comms`；个人和内部业务背景只作为当次输入，不沉淀进共享 skill。
- PPT、HTML deck、layout、slide polish、visual QA：用 `rutong-ppt-html`。
- UI、网页、dashboard 的视觉设计或优化：用 `rutong-visual-design` 校准文案、层级与视觉取舍，制作工具沿用对应产物 skill。
- Speaker notes、培训讲稿、受众适配、现场互动提示：用 `rutong-script`。
- SQL、Diana、BI data analysis、LFF Ops、CNLS、指标 debug：用 `rutong-bi-sql`。
- 职业定位、简历、履历事实库：读 `references/career-materials.md`，先做证据 inventory 再压缩。

## 硬性质量闸门

- 不要没读源材料就总结。
- 不要假装已经写入或拿到权限。
- deck copy 里不要反复写“不是 X，而是 Y”；直接说结论。
- 需要 AI Eco delivery 细节时，不要写泛泛 AI transformation。
- 不要假设 SQL dialect。
- 不要让 deck 和 script 不同步。
- 不要把 Rutong 自己的聊天问题当成老板布置的任务。
- 管理层交流总结优先读附件、文字稿和 transcript；deck 只校准名称、结构和数字。
- 会议 follow-up 逐项回到 transcript，只收明确 action、需要专项对齐的议题和待决问题；project status、roadmap、housekeeping 留在 workstream tracker。
- 用户确认部分内容可保留时只改指定范围；copy-only 请求不编辑 source artifact。
- 用户限定 retrieval source 或关闭 fallback 时，来源边界属于正确性；无权威命中就报告 `evidence insufficient`。
- 改写 supplied copy 时保留原 scope、Owner 与 action count；除非用户明确要求，不新增 deliverable。
- 用户要求整理现有表格或文件时，直接修改目标页面并沿用原有列结构、简写风格与展示密度；用户要求新模板时才另建版本。
- 评审或推荐要区分 confirmed、unconfirmed 和 missing evidence，保留 rationale、caveat 与明确结论。
- SeaTalk / 聊天分析要读当前数据；旧样本或稀疏样本标记 low confidence。

## References

如任务涉及 repo/knowledge 整理，也读：

- `references/knowledge-repo-rules.md`
