# 通用教学与发布指南

## 一句话心智模型

`Google Sheet（数据） → Code.gs / 代码.gs（读取和计算） → index.html（展示和交互） → Web App deployment（权限和稳定链接）`

Apps Script 是 Google 托管的小型 Web 应用。后端读取 Sheet 并返回普通对象，前端把结果渲染成网页。

## 开始前：让用户二选一

### A. 提供目标输出模板（推荐）

请用户提供：

1. Raw Data 链接和 tab；
2. 目标输出截图、目标 Sheet tab、示例网页或简单线框图；
3. 页面受众、关键筛选和指标。

读取两边后，先给出一页以内的数据契约：

- 哪些源字段对应哪些展示字段；
- 指标公式、日期口径和总计规则；
- 页面实际返回多少行；
- 预计每次刷新需要扫描多少行。

### B. 先跑通基础版

直接使用 `assets/starter`，发布一个最多返回 500 行的可搜索只读表格。闭环通过后，再加入指标卡、图表和自定义样式。

### 最多两轮的短版确认

- **第一轮**：Raw Data 在哪里？目标输出是什么？谁使用并做什么决定？
- **第二轮（仅在必要时）**：日期、总计、空值/0、权限或刷新频率如何定义？

第二轮后输出明确方案并开始实现。复杂目标先选择一个可验收的日期、切片或指标作为最小闭环。

## 第一次教学：30 分钟最小闭环

### 1. 看数据和目标，5 分钟

- 打开源 Sheet，确认 tab 名、第一行表头和一行代表什么。
- 从 URL 取 spreadsheet ID；`gid` 是 tab 的数字 ID，代码通常使用 tab 名。
- 选定最小输出：一张可搜索表格，或目标模板中的一个日期/切片。
- 记录原始行数、使用列和预计返回行数。

### 2. 建立 Apps Script，5 分钟

1. 在 Sheet 中打开 **Extensions（扩展程序）→ Apps Script**。
2. 给项目命名。
3. 在 `Code.gs（代码.gs）` 中粘贴 starter 后端代码，配置：
   - `SPREADSHEET_ID`
   - `SHEET_NAME`
   - `REPORT_TITLE`
   - `MAX_ROWS`
   - `OWNER_CONTACT`
4. 点击 **Save（保存）**。

### 3. 验证后端，3 分钟

1. 保持在 `Code.gs（代码.gs）`。
2. 在函数下拉框选择 `getTableData` 或项目定义的数据函数。
3. 点击 **Run（运行）**。
4. 由用户本人完成首次 Google 授权。
5. 等待 **Execution completed（执行完毕）**。

这一步证明 Apps Script 能读取并处理 Sheet；它尚未证明网页可以打开。

### 4. 新增网页，5 分钟

1. 点击左侧 **Files（文件）** 旁的 `+`。
2. 选择 **HTML**，文件名输入 `index`，系统显示为 `index.html`。
3. 粘贴 starter 前端代码并 **Save（保存）**。
4. 从 `index.html` 切回 `Code.gs（代码.gs）`。
5. 在函数下拉框选择 `doGet`，点击 **Run（运行）**。
6. 等待 **Execution completed（执行完毕）**。

这一步证明 `Code.gs` 能找到并生成 `index.html`；实际浏览器交互仍需部署后验证。

### 5. 首次部署，7 分钟

第一次发布直接选择：

**Deploy（部署）→ New deployment（新建部署）→ Select type（选择类型）齿轮 → Web app（Web 应用）**

填写：

- **Description（说明）**：例如 `v1 - basic working version`
- **Execute as（执行身份）**：部署者或访问者
- **Who has access（有访问权限的人员）**：按真实受众选择

部署前用一句话确认：

> 这个页面允许【受众】访问，代码以【部署者/访问者】身份读取 Sheet，因此数据权限来自【谁】。

确认后点击 **Deploy（部署）**，完成授权并复制 `/exec` URL。

首次正式部署前打开 **Test deployments（测试部署）** 会提示先创建 Web app deployment。测试部署适合首次正式部署完成后的迭代，不作为新手首发步骤。

### 6. 验收，5 分钟

- 页面标题、表头或汇总结果正确。
- 搜索、清除或刷新有效。
- 修改 Sheet 一格后刷新页面，结果按设计更新。
- 使用另一个符合授权范围的账号打开 `/exec`。
- 记录首次加载和手动刷新耗时。

最小闭环通过后，再修改 HTML 颜色、布局、图表和更多指标。

## 大数据：返回少不等于计算快

需要分别看两个量：

1. **扫描量**：`Code.gs` 每次读取、遍历和计算多少行。
2. **返回量**：后端最终传给浏览器多少行或多少 KB。

在后端把 40,000 行聚合成 40 行，可以减少网络传输、浏览器渲染和明细暴露；如果每次刷新仍重新扫描 40,000 行，用户仍会等待后端计算。

### 处理顺序

| 场景 | 推荐做法 |
| --- | --- |
| 小于约 5,000 行的简单明细 | 限制返回行数，浏览器内搜索 |
| 大量 raw data，只展示少量汇总 | `Code.gs` 只读必要列和日期范围，服务端聚合 |
| 同一汇总被多人频繁刷新 | 使用 `CacheService`，缓存 key 包含日期和筛选条件 |
| 每次仍需重扫大量历史数据 | 用定时任务预计算到 summary tab，网页只读 summary |
| 并发高、数据持续增长、要求秒级响应 | 数据库、Data API 或 BI 工具负责计算 |

页面刷新超过约 3–5 秒时，先优化读取和计算，再投入 HTML 动效和视觉细节。缓存必须提供合理的过期时间；需要强制刷新时，显式区分“读取缓存”和“重新计算”。

## 权限怎么修改

进入：

**Deploy（部署）→ Manage deployments（管理部署）→ 选择现有 deployment → Edit（编辑）**

修改 **Execute as（执行身份）**、**Who has access（有访问权限的人员）** 或版本，然后发布。继续编辑同一个 deployment，`/exec` URL 保持不变。

### 常见权限选择

- **Execute as me**：网页使用部署者权限读取 Sheet。访问者不需要原 Sheet 权限，但可能通过网页看到部署者有权读取的结果。
- **Execute as user accessing**：网页使用访问者自己的权限，更接近继承 Google Sheet 权限。访问者没有 Sheet 权限时读取失败，并可能需要完成授权。
- **部分人访问**：Apps Script 部署页通常按账号、组织或公开范围控制，不提供逐个邮箱名单。优先选择访问者身份，并在 Sheet 共享设置里授权指定人员；组织支持时使用 Google Group。以部署者身份执行且仍需精确名单时，在后端增加邮箱 allowlist，并验证组织登录身份可可靠取得。

修改权限后使用一个允许账号和一个不允许账号分别验收。

## 理解前后端握手

- 浏览器加载页面时执行 `google.script.run.getTableData()` 或自定义数据函数。
- `Code.gs` 读取 Sheet，返回可序列化对象。
- `index.html` 收到结果后渲染页面。
- 浏览器内搜索只处理已返回数据；大数据筛选应把条件传回 `Code.gs`。

## 用 AI + clasp 做团队可维护版本

UI 路径适合第一次教学；`clasp` 适合代码审查、版本管理和 AI 批量修改。

首次准备：

```bash
node --version
npx --yes @google/clasp@2.4.2 login
npx --yes @google/clasp@2.4.2 login --status
```

用户在 `https://script.google.com/home/usersettings` 打开 Google Apps Script API。Google 授权由用户本人完成；`.clasprc.json` 包含有效凭证，必须加入 `.gitignore`。

新建 standalone project：

```bash
npx --yes @google/clasp@2.4.2 create --title "Sheet Web App" --type standalone --rootDir .
npx --yes @google/clasp@2.4.2 push -f
npx --yes @google/clasp@2.4.2 deploy --description "v1 initial release"
```

更新现有页面：

```bash
npx --yes @google/clasp@2.4.2 push -f
npx --yes @google/clasp@2.4.2 deploy -i <DEPLOYMENT_ID> -d "<CHANGE_DESCRIPTION>"
```

复用同一个 deployment ID，`/exec` URL 保持稳定。登录、授权、权限设置和新建外部可访问 deployment 由用户本人完成或明确确认。

## 常见故障

| 现象 | 根因 | 处理 |
| --- | --- | --- |
| `Script function not found: doGet` | 缺少 `doGet()` 或部署类型错误 | 检查 `Code.gs` 并重新部署 Web app |
| `doGet` 找不到 `index` | HTML 文件名不一致或尚未保存 | 文件命名为 `index.html`，保存后切回 `Code.gs` 再运行 |
| 测试部署要求先部署 | 项目还没有 Web app deployment | 直接走 New deployment 完成首次发布 |
| 同事打不开，部署者可以 | 访问范围、执行身份或 URL 错误 | 检查 deployment；发送 `/exec`，并用第二账号测试 |
| 改代码后页面没变化 | 只保存/推送，没有更新 deployment 版本 | 编辑同一个 deployment 并发布新版本 |
| 页面一直是旧数字 | 浏览器或服务端缓存 | 检查缓存 TTL；提供明确的强制刷新 |
| 页面白屏 | 前端 JavaScript 出错 | 检查浏览器 console 和返回对象 |
| 页面加载慢 | 每次请求扫描或计算的数据量过大 | 限定列与日期、缓存、预计算 summary |
| 执行超时 | 单次处理超过 Apps Script 限制 | 拆分计算或迁移到数据服务 |
| 授权不断出现 | scope 变化或账号错误 | 核对登录账号与 manifest scope，再由用户重新授权 |

## 从基础版升级

按这个顺序增加能力：

1. 服务端筛选和聚合。
2. 性能测量、缓存或预计算。
3. 指标卡和目标状态。
4. 趋势图与时间口径。
5. 友好错误页、owner 与 backup owner。
6. 版本管理、稳定 deployment ID 和非部署账号验收。
