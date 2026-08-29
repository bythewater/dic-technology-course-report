#!/usr/bin/env pwsh
# 在新设备 clone 本仓库后，把技能安装到 Codex 可识别的位置。
# 用法：powershell -ExecutionPolicy Bypass -File .\codex-skills\install_skills.ps1

$ErrorActionPreference = "Stop"

$here = Split-Path -Parent $MyInvocation.MyCommand.Path          # codex-skills
$repoRoot = Split-Path -Parent $here                             # 仓库根
$codexHome = if ($env:CODEX_HOME) { $env:CODEX_HOME } else { Join-Path $env:USERPROFILE ".codex" }

# 1) 用户技能 -> 当前项目 .agents/skills
$agentsDst = Join-Path $repoRoot ".agents/skills"
New-Item -ItemType Directory -Force -Path $agentsDst | Out-Null
Get-ChildItem -Path (Join-Path $here "agents") -Directory | ForEach-Object {
    Copy-Item -LiteralPath $_.FullName -Destination (Join-Path $agentsDst $_.Name) -Recurse -Force
    Write-Host ("用户技能: {0} -> {1}" -f $_.Name, (Join-Path $agentsDst $_.Name)) -ForegroundColor Green
}

# 2) Codex 系统技能 -> ~/.codex/skills/.system
$sysDst = Join-Path $codexHome "skills/.system"
New-Item -ItemType Directory -Force -Path $sysDst | Out-Null
Get-ChildItem -Path (Join-Path $here "system") -Directory | ForEach-Object {
    Copy-Item -LiteralPath $_.FullName -Destination (Join-Path $sysDst $_.Name) -Recurse -Force
    Write-Host ("系统技能: {0} -> {1}" -f $_.Name, (Join-Path $sysDst $_.Name)) -ForegroundColor Green
}

Write-Host ""
Write-Host "技能安装完成。重启 Codex 即可看到。"
