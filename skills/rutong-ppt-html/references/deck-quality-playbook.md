# Deck Quality Playbook

## Rutong 的 Deck 偏好

- 先读源 deck，不要凭空设计。
- 内容别改时，只做 layout / visual preview。
- Deck、TOC、页码、hidden slides、speaker notes 要同步。
- 标题 answer-first，页面只承载一个主结论。
- 英文标题用具体业务名词和直接动词，如 reduce、improve、launch、need、propose、recommend；审批、支持请求和问题页明确表达所需动作或问题，备份页保留清晰的事实标题。
- 少写“不是 X，而是 Y”；直接写“X 应该服务 Y”或“当前结论是 X”。
- 视觉强调要帮助阅读，不要做 AI 感装饰。
- 用户提供 screenshot / template 后，优先跟随其视觉系统；不要继续维护风格不一致的早期方案。

## 页面质量闸门

- 一页围绕一个主结论建立清晰阅读路径；主结构可由互相对应的矩阵、流程和证据组构成。
- 支撑信息数量由论证需要决定：摘要只保留关键机制，重复证据用统一编号、尺寸和对齐组织；优先保证正常展示尺寸下的可读性。
- 表格必须服务比较、owner、scorecard、stage gate 或 operating model，不能只是装 prose。
- 箭头只用于真实 sequence、dependency 或 handoff。
- 可见文字必须是 audience-facing，不要出现 prompt residue 或内部推理。
- 如果 slide 需要隐藏但未来可能恢复，用 hidden / data-hidden 方式处理，不要删除。

## 图表与导出约束

- 需要新建 chart asset 时，不要默认 Python plotting libraries 存在。
- 当前 Codex 运行时优先用 SVG + bundled Node `sharp` 产出 PNG，再检查尺寸和渲染结果。
- 没有最终 render 检查时，不要把 chart 视为已交付。
- Google Slides 写入要基于 fresh revision，写后 readback，并检查 rendered thumbnail；只有 API success 或本地 HTML 不算 native slide 完成。
- Copy proposal、source inspection、实际文件编辑和 delivery-ready QA 是不同状态；没有 source mutation、lint / render 和视觉检查时，只能报告 proposal 或 review。

## 常用 Archetype

- `workflow bridge`：current workflow -> AI capability -> output。
- `capability stack`：底层数据 / 中层 skill / 上层用户体验 / 侧边 governance。
- `value stream ribbon`：阶段、owner、output、gate。
- `decision matrix`：owner、decision right、status、risk。
- `roadmap`：horizon、milestone、owner、risk。
- `screenshot evidence`：大截图 + 2-3 个 callout。
- `executive flow`：把大型工程图压缩为 3-4 步用户结果链；原始技术图留在 appendix / source，不直接塞进老板页面。
- `organization co-build`：团队特点映射落地优势，再用角色 × 阶段矩阵说明主导权转移；后续页连接共享底座、使用证据和业务能力生产。详见 `organization-cobuild-patterns.md`。
