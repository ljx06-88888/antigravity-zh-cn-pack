Set WshShell = CreateObject("WScript.Shell")
Set fso = CreateObject("Scripting.FileSystemObject")
scriptDir = fso.GetParentFolderName(WScript.ScriptFullName)
patcherPath = scriptDir & "\auto_patch_zh.py"
appExe = WshShell.ExpandEnvironmentStrings("%LOCALAPPDATA%") & "\Programs\antigravity\Antigravity.exe"

' 无黑框静默执行：先秒级检测并自动补丁，再启动 Antigravity
WshShell.Run "pythonw """ & patcherPath & """", 0, True
WshShell.Run """" & appExe & """", 1, False
