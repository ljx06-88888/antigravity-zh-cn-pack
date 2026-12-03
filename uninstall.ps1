$ErrorActionPreference = "Stop"
Write-Host "=== Google Antigravity 简体中文汉化包 卸载与还原工具 ===" -ForegroundColor Cyan

$asarPath = "$env:LOCALAPPDATA\Programs\antigravity\resources\app.asar"
$backupPath = "$env:LOCALAPPDATA\Programs\antigravity\resources\app.asar.orig.bak"
$appExe = "$env:LOCALAPPDATA\Programs\antigravity\Antigravity.exe"
$pluginDst = Join-Path $env:USERPROFILE ".gemini\config\plugins\zh-cn-pack"

# 1. 恢复原始 app.asar
if (Test-Path $backupPath) {
    Copy-Item -Path $backupPath -Destination $asarPath -Force
    Remove-Item -Path $backupPath -Force
    Write-Host "[√] 已恢复原始英文版 app.asar" -ForegroundColor Green
} else {
    Write-Host "[!] 未找到原版备份文件 app.asar.orig.bak，跳过恢复。" -ForegroundColor Yellow
}

# 2. 恢复快捷方式直接指向 Antigravity.exe
$WshShell = New-Object -ComObject WScript.Shell
$shortcuts = @(
    "$env:USERPROFILE\Desktop\Antigravity.lnk",
    "$env:APPDATA\Microsoft\Windows\Start Menu\Programs\Antigravity.lnk"
)
foreach ($scPath in $shortcuts) {
    if (Test-Path $scPath) {
        $sc = $WshShell.CreateShortcut($scPath)
        $sc.TargetPath = $appExe
        $sc.Arguments = ""
        $sc.IconLocation = "$appExe,0"
        $sc.WorkingDirectory = "$env:LOCALAPPDATA\Programs\antigravity"
        $sc.Save()
        Write-Host "[√] 已还原快捷方式: $scPath" -ForegroundColor Green
    }
}

# 3. 移除全局插件目录
if (Test-Path $pluginDst) {
    Remove-Item -Path $pluginDst -Recurse -Force
    Write-Host "[√] 已移除插件目录: $pluginDst" -ForegroundColor Green
}

Write-Host "`n[√] 卸载还原完成！请重启 Antigravity 客户端。" -ForegroundColor Green
