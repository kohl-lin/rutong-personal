---
name: rutong-ppt-html
description: 为 Rutong Lin 创建、修改、review 或包装 PPT 和 HTML deck，覆盖 AI PMO、AI Eco、training、executive updates、Shopee internal report template、browser-editable HTML、source sync、visual QA 和 deck-specific quality gates。
---

# Rutong PPT HTML

## 目的

创建或修改能直接使用的 presentation surface：editable PPTX、HTML deck，或可在浏览器打开的 slide preview。不要把这个 skill 当成讲稿写作 skill。

## 默认路由与优先级

- PPT / deck：以 `cncb-deck` 为默认视觉标准，优先使用用户认可的 CNCB/Shopee golden samples；本 skill 负责组织流程与交付检查。
- HTML：以 [交互教材 golden sample](references/interactive-html-golden-sample.md) 为默认参考，包含分组导航、折叠互动和服务理解的 visuals，按网页形式组织阅读与操作。
- 当前明确要求与指定源稿优先；已认可样例优先于通用视觉建议。制作工具按交付格式选用，遵循已确定的风格。
- Storyline 已获批准即可继续制作；用户要求先讨论时，先完成文字讨论。
- 观察到同一 skill 反复引发大幅改写或明确负面反馈时，向用户指出具体 skill、重复问题及建议修订方向，由用户决定调整。区分 skill 规则问题、执行失误与需求变化。
- 只有具备实际使用记录时才报告使用率；没有统计时说明未知。可在自然复盘节点提示有证据的低使用或职责重叠，保留 skill，等待用户决定修改或删除。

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
