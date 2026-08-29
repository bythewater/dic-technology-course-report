# Codex Skills 包

本项目在克隆到新设备后，可用本目录直接安装可用的技能。

## 内容

- `agents/` — 自装技能：`awesome-literature-review`、`docx`、`pdf`、`pptx`、`xlsx`、`research-writing-assistant`、`skill-creator`、`find-skills`
- `system/` — Codex 内置系统技能：`imagegen`、`openai-docs`、`plugin-creator`、`skill-installer`、`review-agent`、`skill-creator`（一般新装 Codex 会自带，此处作备份）
- `install_skills.ps1` / `install_skills.sh` — 一键安装脚本

## 安装（新设备）

1. 克隆仓库：
   ```bash
   git clone <本仓库地址>.git
   cd <仓库目录>
   ```
2. 运行安装脚本：
   ```powershell
   # Windows / PowerShell
   .\codex-skills\install_skills.ps1
   ```
   ```bash
   # macOS / Linux
   bash codex-skills/install_skills.sh
   ```
3. 重启 Codex。

## 安装脚本作用

- 把 `agents/` 复制到当前项目 `.agents/skills/`
- 把 `system/` 复制到 `~/.codex/skills/.system/`

## 说明

- 插件缓存技能（`browser`、`visualize`、`documents`、`pdf`、`presentations`、`spreadsheets`、`excel-live-control`、`template-creator`）随 Codex 插件自动提供，无需手动安装。
- 本目录只是技能的**可分发副本**，源码位置仍是 `.agents/skills` 与 `~/.codex/skills/.system`，可据此改动后重新运行安装脚本同步。
