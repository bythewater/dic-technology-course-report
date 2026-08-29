#!/usr/bin/env bash
# 在新设备 clone 本仓库后，把技能安装到 Codex 可识别的位置。
# 用法：bash codex-skills/install_skills.sh
set -euo pipefail

HERE="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
REPO_ROOT="$(dirname "$HERE")"
CODEX_HOME="${CODEX_HOME:-$HOME/.codex}"

mkdir -p "$REPO_ROOT/.agents/skills"
for d in "$HERE/agents"/*/; do
  [ -d "$d" ] || continue
  name="$(basename "$d")"
  cp -rf "$d" "$REPO_ROOT/.agents/skills/$name"
  echo "用户技能: $name -> $REPO_ROOT/.agents/skills/$name"
done

mkdir -p "$CODEX_HOME/skills/.system"
for d in "$HERE/system"/*/; do
  [ -d "$d" ] || continue
  name="$(basename "$d")"
  cp -rf "$d" "$CODEX_HOME/skills/.system/$name"
  echo "系统技能: $name -> $CODEX_HOME/skills/.system/$name"
done

echo ""
echo "技能安装完成。重启 Codex 即可看到。"
