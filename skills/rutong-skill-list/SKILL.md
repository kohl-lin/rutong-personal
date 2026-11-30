---
name: rutong-skill-list
description: Rutong 的个人 skill 分层导航。用于查找适合任务的协作方法、PMO/BI 方法、PPT/HTML 表达、Shopee 品牌规范、沟通与本地工具；区分 OV 方法库和 Codex 本地能力，按任务选择最少必要入口。
---

# Rutong Skill List

## 选择方式

目标明确时直接选择最贴近任务的主入口。跨领域任务按需要组合方法、品牌与工具；读取具体 skill 后再执行。目录记录的是能力位置，工具权限、来源可用性和实时状态按当前环境核实。

## 个人方法与规则

| 层级 | 任务 | 主入口 |
|---|---|---|
| 协作 | 工作方式、目标澄清、源材料与证据边界 | `rutong-working-style` |
| 业务方法 | PMO、adoption、ROI、领导汇报 | `rutong-ai-pmo` |
| 业务方法 | BI / SQL、指标、grain 与数据分析 | `rutong-bi-sql` |
| AI PMO | Reg LLM 月度提报、impact 核验与审计准备 | `reg-llm-pmo-submit` |
| 表达与交付 | PPT / HTML 的内容组织、正文布局与制作流程 | `rutong-ppt-html` |
| 表达与交付 | 讲稿、培训、逐页 speaker notes | `rutong-script` |
| 表达与交付 | 敏感职场沟通、催办、请求与边界 | `rutong-tactful-comms` |
| 表达与交付 | 会议决定、action、Owner、期限和跟进草稿 | `meeting-to-action` |
| 品牌与视觉 | Shopee / CNCB logo、橙黑色、标题与 summary 外观、模板 | `cncb-deck` |
| 品牌与视觉 | UI / 网页等视觉层级与文案取舍的辅助参考 | `rutong-visual-design` |

普通写作沿用用户给定文案和 `rutong-working-style`；会议跟进先用 `meeting-to-action` 自带参考，涉及敏感沟通再结合 `rutong-tactful-comms`。

PPT / HTML 先用 `rutong-ppt-html` 决定表达和结构。Shopee / CNCB 汇报结合 `cncb-deck` 确定品牌呈现。用户指定源稿和已认可样例具有优先级。

## Codex 本地与插件能力

- `google-drive-link-reader`：用户给定 Google 链接的读取入口。
- `brainstorming`、`grill-me`：按用户需要讨论设计、追问假设；沿用本地版本的调用方式。
- `ai-eco-pmo`：连接当前 AI Eco 工作区与正式治理来源。
- `ai-eco-weekly-update`、`macro-desktop-pmo-audit`：依赖实时来源的专项治理与审计。
- `neat-freak`、`project-loader`：项目知识整理与上下文定位。
- `di-*`、`datasuite-studio-bridge`、`shopee-connector`：当前平台工具和共享依赖。
- `gmail`、`seatalk-local-reader`、`skill-seatalk`、`wechat.skill`：按实际安装与授权使用的连接器或本地工具。
- 文档、表格、PPT、PDF、图示：选择当前可用的 documents、spreadsheets、presentations、pdf、next-ai-draw-io 等格式工具。

这些能力从当前 Codex 安装和工具列表获取；OV 的导航记录不代表已迁移其执行环境。

## 专项与完整目录

评奖、AI proposal、指定受众汇报、Apps Script 等按需能力，以及全部本地 skill 的分层与导入范围，见 `references/skill-pool-catalog.md`。仅在用户查看技能库或现有主入口不足时读完整目录。

已有能力的同名本地副本优先。OV 方法版保留可复用规则；本地脚本、实时业务来源和账号配置在实际执行时按当前环境解析。
