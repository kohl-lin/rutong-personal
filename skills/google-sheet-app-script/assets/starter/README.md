# Minimal Sheet Web App Starter

目标：先把任意 Google Sheet tab 发布成可搜索、可刷新的只读网页，再调整 HTML 和复杂指标。

开始前选择：

- **A. 提供目标输出模板（推荐）**：同时提供 Raw Data 和目标截图/tab/网页，先确认字段与计算口径。
- **B. 先跑通基础版**：使用本 starter，最多返回 500 行。

## 基础版步骤

1. 在 Sheet 中打开 **Extensions（扩展程序）→ Apps Script**。
2. 用本目录的 `Code.gs` 替换默认代码，配置 spreadsheet ID、tab 名、标题、行数上限和 owner。
3. 保存，在函数下拉框选择 `getTableData`，点击 **Run（运行）**，由用户本人完成授权并等待 **Execution completed（执行完毕）**。
4. 点击 **Files（文件）** 旁的 `+`，新增 HTML 文件 `index`，粘贴 `index.html` 并保存。
5. 从 `index.html` 切回 `Code.gs（代码.gs）`，选择 `doGet`，点击 **Run（运行）**，等待执行完毕。
6. 首次发布直接选择 **Deploy（部署）→ New deployment（新建部署）→ Web app（Web 应用）**。
7. 复述并确认执行身份、访问范围和实际读取数据的账号，再点击部署。
8. 打开 `/exec`，验证搜索与刷新；使用另一个符合权限范围的账号复验。
9. 闭环通过后，再修改布局、图表和更多计算逻辑。

## 大数据提醒

`MAX_ROWS` 控制返回给浏览器的明细量。若 `Code.gs` 每次仍扫描数万行，刷新仍可能缓慢。优先限定列与日期范围，再使用缓存或预计算 summary tab。

## 修改权限或发布新版

进入 **Deploy（部署）→ Manage deployments（管理部署）→ 选择 deployment → Edit（编辑）**。更新同一个 deployment 可保持 `/exec` URL 不变。

`appsscript.json` 使用 owner-only 的安全默认值。需要团队访问时，先明确受众与执行身份，再修改 deployment/manifest。
