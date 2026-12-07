# Portfolio Impact Review

## 用途

用于基于 Reg LLM 月度项目源生成季度、半年或管理层项目组合分析。它不是月度提交、审计或平台审批的替代流程。

## 数据来源

- 月度项目源：用户本次提供的月份工作簿，项目 tab 为 `2.2 Projects List`；通过 `Agenda` 的 History version 定位历史月份。
- 项目身份：优先使用稳定 Project ID；名称为辅助匹配。
- 组合分析工作簿：在用户提供的当前文件中直接整理，沿用原有列结构和简写风格。

## H1 / H2 口径

- 把每个项目的最新 impact 回填到其开始月份所属的 H1 / H2。用户确认按最新 impact 反映当前项目组合。
- 有明确开始月份时按开始月份分组；没有开始月份时，使用项目首次进入 tracking 的月份。
- H1 / H2 是项目进入批次，不代表 release 批次或上线时间。

## Valid / WIP

- 累积 valid project / impact 排除 Cancelled / Suspend。
- WIP project / impact 保留 Cancelled / Suspend。
- 两者差异用于解释预期 impact 最终未实现或项目未进入 valid；使用事实描述，不把差异命名为现金空烧。

## 动态汇总

- 源表或项目状态会继续更新时，用 Google Sheets 公式关联源数据，不把结果固化为静态数字。
- Top N 汇总按有效排名、`Impact > 0` 和状态过滤生成，同时展示项目数、Impact 与 contribution ratio。
- Direct、Indirect、TTL 分别计算并核对相加关系。
- 分别标注 Actual、Estimated 与两者混合的总量。valid 是状态范围，不会把 Estimated 升级为 Actual。

## 数据质量检查

- H1/H2、项目数、Impact 与 BI effort 使用同一项目范围与分组口径。
- BI effort 的单位是 person-months，标签保留小数；不要把 8.4 person-months 显示成 8 人。
- 检查 Top N 与完整项目列表的项目名称、Project ID、impact 位数和排名是否一致。
- 先区分 source value、derived value、placeholder 和真实零值，再计算合计或比例。
- 历史 tracking 缺少 start month 时明确使用首次出现月份，保留来源与限制。

## 展示边界

- 跨市场或跨 function 比较时使用实际对应指标。只有 project count 时写 project mix；已有 impact heatmap 或金额时使用 impact 证据。
- 项目数量、投入人月和 impact 金额分别说明；范围差异不能直接解释为个人或团队绩效差异。
- 用户要求截图可读的管理层摘要时，优先提供一张归因卡或对比视图，完整项目贡献可放在可展开明细。
