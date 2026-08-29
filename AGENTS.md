# 项目概览

这是一个研究生课程项目仓库，主要涉及：

## 项目内容
- **DIC（数字图像相关）技术** — 智能检测技术课程分享报告
- **滞回环数据处理** — MTS793 拉压疲劳试验机输出的 `.dat` 文件处理
- **学术报告/论文** — 生成 Word 文档格式的课程报告

## 技术栈
- Python (数据处理 + 文档生成)
- python-docx / docx-js — Word 文档生成
- Node.js — 部分辅助脚本

## 文档生成规范
- 输出格式优先使用 **.docx** (Word)，而非 Markdown
- 英文/数字/公式使用 **Times New Roman** 字体
- 中文使用 **宋体**
- 公式中的 `_` 下标标记（如 `n_eff`、`λ_B`）应渲染为 Word 下标格式

## 目录结构
- `滞回环数据处理/` — MTS793 数据处理脚本
- `研究生智能检测技术课程分享报告_DIC技术.docx` — 课程报告
- `chapters/` — 论文章节
- `scripts/` — 辅助脚本
- `images/` — 图片资源
- `codex-skills/` — Codex 技能分发包（`.agents/skills` 与 `~/.codex/skills/.system` 走 git，见 `codex-skills/README.md`）
