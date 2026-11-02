---
name: rutong-ppt-html
description: 为 Rutong Lin 创建、修改、review 或包装 PPT 和 HTML deck，覆盖 AI PMO、AI Eco、training、executive updates、Shopee internal report template、browser-editable HTML、source sync、visual QA 和 deck-specific quality gates。
---

# Rutong PPT HTML

## 目的

创建或修改能直接使用的 presentation surface：editable PPTX、HTML deck，或可在浏览器打开的 slide preview。不要把这个 skill 当成讲稿写作 skill。

## 先读

总是先读：

- `references/deck-quality-playbook.md`

## 默认流程

1. 先检查现有 deck 或 source material。
2. 判断 mode：new deck、deck polish、HTML package、single-slide layout preview、executive report、Shopee internal template 或 sync fix。
3. Rutong 说内容不改时，必须保留原内容。
4. 先写清每页要回答的问题和相邻页的递进，再选 page archetype：workflow bridge、capability stack、value stream、matrix、roadmap、screenshot evidence 或 hero statement。组织落地方案可用“试点依据与角色接棒 → 底座、使用证据与能力扩散”双页结构。
5. 检查 deck consistency：TOC、页面顺序、footer 页码、hidden slides、linked speaker notes。
6. 能 render 或 preview 时必须验证。

## Shopee Template Mode

用户明确要求 Shopee template、Shopee internal report、weekly/monthly/quarterly review、browser-editable HTML、批注或 HTML export runtime 时，读：

- `references/shopee-template-mode.md`

该模式支持 native editable PPTX 与 browser-editable HTML。两种格式共用 story / evidence map，但分别原生生成，不互相转换。

## Rutong 专属规则

- 优先使用 answer-first title。
- 避免反复写“不是 X，而是 Y”；直接写结论。
- 标题给主张，摘要解释机制，主体用角色、阶段、证据展开同一主张；关键术语贯穿三层。
- 视觉强调按语义分工：章节、阶段、责任、状态各有稳定样式。优先继承用户源页，颜色、徽标和箭头服务具体信息。
- 信息密度由读者任务决定；机制页可以用多行矩阵与证据组，通过对齐、分区和短句维持可读性。
- 不要把 prompt residue、implementation notes 或 internal reasoning 放进可见页面。
- 如果 slide 需要隐藏但未来可能恢复，用 presentation layer 隐藏，不要删除。
- GitHub 和本地 deck 版本不一致时，确认 source of truth，或遵循用户最新的 source-of-truth 指令。

## 输出约定

返回：

- 修改后的文件路径或本地 preview 路径，
- 简短 change summary，
- 已完成的验证，
- 未验证事项。

## References

涉及 AI PMO / AI Eco deck 时，也读：

- `references/ai-pmo-deck-patterns.md`

涉及组织共建、角色接棒、能力扩散，或学习 Rutong 亲写页面时，也读：

- `references/organization-cobuild-patterns.md`：2026-10-23 实读 CENO 前两页提炼的叙事、版式和验收规则。
