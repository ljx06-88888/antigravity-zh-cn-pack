$ErrorActionPreference = "Stop"
Write-Host "=== Google Antigravity 简体中文汉化包 一键安装工具 ===" -ForegroundColor Cyan

$scriptRoot = Split-Path -Parent $MyInvocation.MyCommand.Path
$pluginSrc = Join-Path $scriptRoot "plugin"
$pluginDst = Join-Path $env:USERPROFILE ".gemini\config\plugins\zh-cn-pack"

# 1. 复制插件文件到全局插件目录
Write-Host "[1/3] 正在安装全局中文插件到: $pluginDst" -ForegroundColor Yellow
New-Item -ItemType Directory -Path $pluginDst -Force | Out-Null
Copy-Item -Path (Join-Path $pluginSrc "*") -Destination $pluginDst -Recurse -Force

# 2. 注入客户端 UI 汉化补丁
$patcherPy = Join-Path $pluginDst "patcher\auto_patch_zh.py"
Write-Host "[2/3] 正在为 Antigravity 客户端注入简体中文界面补丁..." -ForegroundColor Yellow
python $patcherPy

# 3. 更新桌面与开始菜单快捷方式为按需自愈启动器（0 后台常驻）
Write-Host "[3/3] 正在配置桌面与开始菜单快捷方式（零性能开销自愈启动）..." -ForegroundColor Yellow
$WshShell = New-Object -ComObject WScript.Shell
$icoPath = "$env:LOCALAPPDATA\Programs\antigravity\Antigravity.exe,0"
$vbsLaunch = Join-Path $pluginDst "patcher\launch_antigravity_zh.vbs"

$shortcuts = @(
    "$env:USERPROFILE\Desktop\Antigravity.lnk",
    "$env:APPDATA\Microsoft\Windows\Start Menu\Programs\Antigravity.lnk"
)
foreach ($scPath in $shortcuts) {
    if (Test-Path $scPath) {
        $sc = $WshShell.CreateShortcut($scPath)
        $sc.TargetPath = "wscript.exe"
        $sc.Arguments = "`"$vbsLaunch`""
        $sc.IconLocation = $icoPath
        $sc.WorkingDirectory = "$env:LOCALAPPDATA\Programs\antigravity"
        $sc.Save()
        Write-Host "  [√] 已更新快捷方式: $scPath" -ForegroundColor Green
    }
}

Write-Host "`n[√] 安装完成！请完全退出 Antigravity（托盘右键 Quit）后重新双击桌面图标打开。" -ForegroundColor Green
