# BI SQL / Diana Playbook

## 默认判断顺序

1. 先确认工具：Diana、SQL file、dashboard、Sheets、Data Suite、local export。
2. 先确认 engine：Presto、Trino、Spark、Hive。
3. 再看口径：metric definition、grain、join key、date window、partition。
4. 最后看输出：final select、rendered variables、sample rows、duplicate rows。

## SQL 硬规则

- 不要假设 dialect。
- Presto 不要写 Spark/Hive 的 `insert overwrite`、`date_sub`、某些 `to_date` 写法。
- Spark/Hive 不要照搬 Presto 的 `DELETE + INSERT INTO`。
- 日期变量必须看 rendered SQL，不要只看 template。
- destructive SQL 要 archive first，再 delete / insert。
- 如果无法本地跑真实 engine，只能说 static validation。

## Submitted / Production SQL Validation

- 先只读回查当前 saved definition、submission state 和依赖顺序；未经授权不 save、rerun、resubmit 或触发 downstream rebuild。
- Saved SQL 语义正确只支持 static-validation 结论。Runtime success 需要 execution history、logs 或 result evidence；下游表已刷新需要独立 persistence / partition readback。
- 上游 definition 变化后，沿 dependency chain 检查下游 reader 是否需要 rebuild；不要把上游保存成功当成最终指标已更新。
- 区分 adoption attempt 与 successful active use。是否保留失败尝试由业务口径决定，不自动套 success-only filter；session / message / user grain 分别核对。

## Source Replacement / Reconciliation

- 先验证目标时间窗的 partition completeness；缺 partition 时列出缺口并停止解释 metric diff，补齐后再比较。
- 在相同业务 grain 对齐 source-to-target mapping、join key、metric 和 residual keys；common-key metric 一致时仍要报告 old-only / new-only keys。
- Saved definition 和 static check 只证明 SQL 已形成；runtime success 需要实际 replay / execution evidence，downstream persistence 需要独立 readback。
- Shared DWS 出现重复或指标放大时，先证明唯一 grain、producer lineage 和所有 downstream consumers；consumer impact 明确后再决定 production change。

## Owner Attribution / Override Source

- 业务已指定 latest-owner 或其他 override source 时，先检查其 coverage、join key、freshness、唯一性和生成逻辑；不要先在 consumer 增加例外映射。
- 权威 owner source 应在目标 grain 上唯一，例如每个 `app_id` 一行。由 session-detail 直接导出的表可能因重复、行数上限或排序产生截断，缩短时间窗只能临时缓解。
- 根因修复顺序：构建目标 grain 的权威 source → 重建 export / ingestion → 回查关键实体覆盖 → rerun consumers → 验证 downstream partition / output。
- Saved definition、导出配置和 ingestion success 分别属于不同证据层；最终指标刷新需要 consumer runtime 与 persistence readback。
- Source migration 后回查每个 production Scheduler task 的 active definition 与 `inputMarkers`，确认新 source、offset 和 dependency chain 已生效且旧 marker 已移除；manual run success 不能证明未来 schedule 不会等待旧依赖。

## 输出方式

Rutong 通常要两层输出：

1. 直接怎么改：SQL / join / grain / partition / logic。
2. 以后怎么判断：可复用的 metric 或 grain rule。

## 数据汇报

结论前置：

- 数据来源。
- 每件事一句话概括。
- 细节后置。
- 字数少，但 issue 覆盖要全。

## Impact / Adoption Analysis

- 先说明公式，再报结果；区分 source value 和 derived value。
- `/`、`-`、blank 视为 placeholder，不能直接参与分母、排序或环比计算。
- 如果 conversion、impact 或 adoption rate 由多个字段推导出来，要写清推导链，不把推导值冒充成源表原生指标。
- 缺少口径定义时，宁可标注 `inferred` / `needs confirmation`，也不要把估算结果写成 authoritative。

## Sheet Writeback

- 写入前确认输入是 increment 还是 final total，并用 header 与一个具体样例验证口径。
- 使用 metadata-derived sheet ID 和 exact range 做一次 narrow batch update；readback 同时检查全部写入 cells 与相邻保护范围。

## Diana / Data Studio Hybrid Routing

- 已知 SQL、固定模板、scheduled extraction：优先 Data Studio。
- 探索性语义问题、Topic / Skill interaction、multi-turn clarification：优先 Diana。
- SOP、规则和定义：交给 Knowledge / Echo；Sheet、deck、report、email 和 writeback：交给 Macro 上层 artifact / workspace workflow。
- 结果超过约 2k rows 时，优先 materialized table、Data Studio Output、CSV 或 Data Services；LLM 只处理摘要和抽样 QA。
- Data Studio 页面可见或 tab probe 成功不能证明 API 可用；必须用真实 API preflight / execution result 验证 authentication。
- 大范围迁移前，用代表性 case replay 比较 answer consistency、人工补充、端到端耗时、LLM cost 和 failure / permission rate。
