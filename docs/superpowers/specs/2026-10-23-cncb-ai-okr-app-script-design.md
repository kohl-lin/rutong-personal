# CNCB AI OKR Raw Data → Apps Script 基础版设计

## 目标

从 `[CNCB AI] OKR` 的 `[BI] res-summary` raw data 计算 Adoption Rate 与 Active App，并通过 Google Apps Script Web App 展示为接近 `[MP deck]` 的部门汇总表。第一版用于教学和口径验证，保持只读、可刷新、容易解释。

## 已确认范围

- Actuals 数据源：`[BI] res-summary`，gid `1356658540`。
- Target 数据源：`[Input] Target`，gid `2025612602`。
- 第一版报告日期：`2026-10-18`，用于逐项核对现有 `[MP deck]`；跑通后再升级为自动最新日期或日期选择器。
- 指标：Adoption Rate、Active App。
- 层级：CNCB All、Cluster total、Cluster/UST 子项、其余 L1 部门。
- 前端功能：指标切换、关键词搜索、清除、刷新。
- 第一版不包含图表、写回 Sheet、外部依赖和历史趋势。

## 为什么在 Code.gs 聚合

`[BI] res-summary` 当前有 41,811 行、5 个业务字段，页面最终只需要约 40 行汇总结果。Apps Script 可以读取这个规模的数据，但前端只承载用户选择查看的结果。

因此 `Code.gs` 一次读取必要列，按报告日期、部门和指标聚合，只向浏览器返回当前页面需要的结果。这样可以：

- 避免把 4 万行 raw data 传给前端后再丢弃绝大多数内容。
- 降低页面加载、JSON 解析和浏览器计算成本。
- 把业务口径集中在后端，避免前端与 Sheet 分别维护公式。
- 限制返回数据范围，减少不必要的 L2 明细暴露。
- 为后续缓存和数据增长保留稳定接口。

这不是“超过 4 万行就无法由 Apps Script 处理”，而是“前端没有必要接收不展示的数据”。

## 数据契约

Raw data 字段：

| 字段 | 含义 |
| --- | --- |
| `grass_date` | 数据日期 |
| `l1_department_short` | L1 部门或特殊汇总记录 |
| `l2_department` | L2 部门 |
| `metrics_name` | 原始指标名 |
| `metric_value` | 原始指标值 |

原始指标：

- `l30d_ai_active_ppl`
- `l30d_ttl_ppl`
- `active_agent_cnt`

计算规则：

- Adoption Rate = `sum(l30d_ai_active_ppl) / sum(l30d_ttl_ppl)`。
- 分母为 0 时返回空值 `–`，保留真实的 0%。
- CNCB All Adoption Rate 汇总适用部门的 numerator 和 denominator；排除专用 Active App 汇总记录。
- Cluster Adoption Rate 汇总 `Cluster` 与 `UST` 的 numerator 和 denominator。
- 普通部门 Adoption Rate 按 L1 汇总。
- CNCB All Active App 读取 `l1_department_short = CNCB All` 的专用 `active_agent_cnt` 记录。
- Cluster Active App 读取 `l1_department_short = cluster all-1012 update` 的专用 `active_agent_cnt` 记录。
- 普通部门 Active App 按 L1 汇总；Cluster/UST 子项按 L2 映射为 EL、Fashion、Lifestyle、FMCG、UST South、UST East。
- Target 从 `[Input] Target` 读取；无 target 时显示 `–`，不补 0。

## 已验证基准

报告日期 `2026-10-18`：

- CNCB All Adoption Rate：`483 / 597 = 80.90%`。
- Admin Adoption Rate：`7 / 16 = 43.75%`。
- BI Adoption Rate：`47 / 50 = 94.00%`。
- CNCB All Active App：专用记录为 `289`；普通部门相加为 `316`，不能替代专用总数。
- Cluster Active App：使用专用汇总记录 `85`。

这些值用于验收 Apps Script 计算结果，不以页面格式化后的整数百分比反推公式。

## 架构与数据流

```text
[BI] res-summary + [Input] Target
               ↓
Code.gs：读取、校验、按日期过滤、聚合、组装结果
               ↓
约 40 行 JSON
               ↓
index.html：指标切换、搜索、表格渲染、刷新
```

`Code.gs` 返回稳定对象：

```text
reportDate
metrics[]
rows[]
sourceRowCount
generatedAt
```

网页不接收 raw rows。

## 错误处理

- 缺少 tab、字段或报告日期时返回可读错误，列出缺失项。
- 分母为 0 返回空值；原始值为 0 保留 0。
- Target 缺失时只显示 `–`，Actual 仍正常展示。
- `doGet()` 提供友好错误页，不暴露 raw stack trace。

## 验收

1. Apps Script 输出与上述五个基准值一致。
2. 页面只返回汇总结果，不包含 41,811 行 raw data。
3. Adoption Rate 与 Active App 可以切换。
4. 搜索、清除和刷新有效。
5. Sheet 数据改变后刷新页面，结果按相同公式更新。
6. 部署前单独确认访问范围与执行身份；发布后用非部署账号验证 `/exec`。

## 教材沉淀

在 `$google-sheet-app-script` 中新增这个案例的手把手教材，覆盖：

1. 识别 raw data 粒度与业务指标。
2. 判断服务端聚合与前端返回范围。
3. 配置 `Code.gs`。
4. 创建 `index.html`。
5. 执行基准值核对。
6. 部署、授权与第二账号验收。

