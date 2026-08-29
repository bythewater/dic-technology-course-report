# DIC 智能检测技术课程项目

研究生课程项目仓库，主要涉及 **DIC（数字图像相关）**、**MTS793 滞回环数据处理**、以及 **学术报告/论文**（Word / docx 生成）。

## 技术栈

- Python（数据处理 + docx 生成）
- python-docx / docx-js —— Word 文档生成
- Node.js —— 部分辅助脚本

## 目录结构

- `滞回环数据处理/` —— MTS793 `.dat` 数据处理脚本
- `chapters/` —— 论文章节
- `scripts/` —— 辅助脚本
- `images/` —— 图片资源
- `codex-skills/` —— Codex 技能分发包

## 在新设备使用本仓库（代码 + 技能）

```bash
git clone <本仓库地址>.git
cd <仓库目录>
```

安装 Codex 技能（可选，Windows）：

```powershell
.\codex-skills\install_skills.ps1
```

或（macOS / Linux）：

```bash
bash codex-skills/install_skills.sh
```

克隆后即可获得全部代码、脚本、文档与可用技能。

## 关于对话/会话迁移

Codex 会话（thread）与技能文件不同：会话历史保存在**本机** `~/.codex/sessions/` 下的 rollout 文件里，属于本地文件，**不会**因为登录同一账号而在另一台设备自动出现，Git 也不会自动搬运它。

- 若只是要“代码 + 技能”：克隆本仓库即可。
- 若要保留某次 **Codex 对话**到另一台设备：需将对应 `~/.codex/sessions/.../*.jsonl` 放回目标设备同路径，或用对话的可读转写新建对话。

账户登录带来的是模型访问与额度（自动生效），不包含本机会话历史与技能文件。
