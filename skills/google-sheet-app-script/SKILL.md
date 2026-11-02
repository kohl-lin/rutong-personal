---
name: google-sheet-app-script
description: 把真实 Google Sheet 转成可交互的 Google Apps Script Web App，并安全完成需求确认、教学、原型、部署、权限设置和性能优化。用于“Sheet 做成网页/看板”“发布 Apps Script 链接”“教别人 Sheet 到 Web App”或用 AI/clasp 配置 Apps Script；静态 HTML 且不读取 Sheet 时不需要此 skill。
---

# Google Sheet → Apps Script Web App

目标是交付一个可验证的 `/exec` 页面：输出目标明确、数据口径正确、交互有效、访问范围清楚、刷新性能可接受、更新路径可复用。

## 先让用户选择入口

每次开始时提供两个选项：

1. **提供目标输出模板（推荐）**：用户提供 Raw Data 与目标网页截图、目标 Sheet tab、示例链接或线框图。先锁定输出和数据契约，再做最小闭环。
2. **先跑通基础版**：先发布最多 500 行的可搜索只读表格，确认 `Sheet → Code.gs → index.html → /exec` 闭环，再调整 HTML 和指标。

两条路径都遵循：`确认输出目标 → 跑通最小闭环 → 验证数据 → 再修改 HTML 细节`。

## 最多两轮的短版需求确认

优先直接读取用户提供的 Raw Data 和目标输出。第一轮只确认：

- Raw Data 链接、tab、表头、行粒度和大致行数；
- 目标输出形式，以及页面帮助谁做什么决定；
- 展示字段、筛选项、指标和日期口径。

只有计算、权限或刷新要求仍不明确时才进入第二轮，确认：总计规则、空值/0、访问者、执行身份、更新频率。第二轮结束后给出明确的数据契约和实现路径，开始最小闭环。

## 三个设计判断

1. **Output**：页面是明细搜索、汇总看板，还是提交/回写工具？目标模板优先于口头描述。
2. **Access**：谁可以打开页面？代码以部署者还是访问者身份读取 Sheet？部署前用一句话复述并取得确认。
3. **Scale**：确认使用列、日期范围、计算量和返回量。扫描量与返回量分别评估。

## 工作流

1. 读取真实 Sheet，记录 spreadsheet ID、gid 对应的 tab 名、表头、行粒度、日期字段、空值和重复行。
2. 写清数据契约：展示字段、筛选字段、指标公式、日期口径和总计规则。比例指标使用 `sum(numerator) / sum(denominator)`。
3. 选择路径：
   - 第一次教学或单人原型：Sheet → **Extensions（扩展程序）→ Apps Script**。
   - 团队维护、AI 生成或版本管理：使用 `clasp` 和本地文件。
4. 从 [assets/starter](assets/starter) 复制最小模板；先跑通真实数据，再修改样式和复杂计算。
5. 保持职责清晰：`Code.gs（代码.gs）` 负责读取、校验、标准化、筛选/聚合；`index.html` 负责展示与交互。
6. 验证函数、部署和访问权限。代码更新后编辑同一个 deployment，保持 `/exec` URL 稳定。
7. 使用另一个符合授权范围的账号验收权限、数据刷新和错误提示。

## 数据量与刷新性能

- 返回少量数据只减少浏览器传输和渲染成本；每次扫描数万行仍会产生后端等待时间。
- 明细小于约 5,000 行且返回内容明显低于 1 MB：限定返回行数，可在浏览器内搜索。
- 原始数据较大但只展示汇总：在 `Code.gs` 聚合，只返回页面需要的结果。
- 每次刷新仍需扫描大量数据：依次采用必要列/日期范围、`CacheService`、预计算 summary tab。
- 数据持续增长、并发用户增加或需要秒级响应：使用数据库、Data API 或 BI 工具承担计算，Apps Script 只做轻量展示。

在交付前说明预期刷新时间。页面刷新超过约 3–5 秒时，把性能优化作为上线条件，而不是 HTML 美化问题。

## 权限模型

- **Execute as me（以我身份执行）**：使用部署者的 Sheet 权限。适合统一只读看板；访问者可能看到自己没有源 Sheet 权限的数据。
- **Execute as user accessing（以访问者身份执行）**：使用访问者自己的 Google/Sheet 权限，更贴近继承源 Sheet 权限；访问者可能需要单独授权。
- Apps Script 的访问范围通常是账号级、组织级或公开范围，不提供逐个邮箱名单。部分人访问可使用访问者身份 + Sheet 共享名单、组织支持的 Google Group，或在代码中维护邮箱 allowlist。
- 修改位置：**Deploy（部署）→ Manage deployments（管理部署）→ 选择 deployment → Edit（编辑）**，调整执行身份和访问范围后发布新版本。

## 硬规则

- 先读真实 Sheet 和目标输出，再写计算逻辑；数据可访问时使用真实表头和口径。
- 默认只读 scope；用户明确要求写回 Sheet 后才增加写权限，并单独确认提交行为。
- OAuth token、Cookie、密码、OTP、私钥始终保留在授权系统中。
- 页面使用 Google 托管或稳定的 HTTPS 资源。
- 空值、真实 0 和计算失败分别表示。
- `doGet()` 返回友好错误页，日志保留诊断细节。
- 部署前明确复述：访问者范围、执行身份、数据实际由谁的权限读取。
- 发布后交付 `/exec`；`/dev` 只用于编辑者测试。

## 何时读取详细指南

- 第一次教学、两种入口、UI 发布、权限设置、性能分级、clasp 和故障处理：读 [references/teach-and-deploy.md](references/teach-and-deploy.md)。
- 只需一个能跑的基础版：复制 [assets/starter](assets/starter)，按其中的 `README.md` 操作。

## 完成标准

- 页面显示正确 tab 的真实表头或经确认的汇总结果。
- 搜索、筛选、刷新中至少一项交互可见有效。
- 页面返回量受控，大数据刷新时间经过实测并符合预期。
- Sheet 改动后，页面能按设计刷新或在缓存到期后更新。
- 另一位符合授权范围的同事可以打开 `/exec`。
- 记录 spreadsheet ID、script ID、deployment ID、owner、backup owner 和更新方式。
