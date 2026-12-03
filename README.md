# Google Antigravity 简体中文汉化包 (zh-CN Pack)

为 **Google Antigravity 2.0 桌面端** 与 **Antigravity IDE** 提供全量简体中文界面汉化、自适应防更新失效启动器，以及 Agent 全局中文化插件。

## ✨ 核心特性

1. **客户端 UI 全量简体中文汉化（1,523+ 精准词条 + 45+ 动态模板）**
   - 完整覆盖左侧边栏、收件箱/分组管理、对话步骤卡片、右侧辅助面板（子智能体/后台任务/制品库/变更文件/终端）、全量设置页（常规/权限/沙箱/外观/浏览器/模型/通知/快捷键）、命令面板、系统托盘及原生弹窗。
   - 支持动态数字与相对时间翻译（如 `5m ago` → `5 分钟前`、`Thought for 12s` → `已思考 12 秒`、`3 files changed` → `3 个文件已变更`）。
   - 智能穿透 React Portal 与 Shadow DOM，同时严格排除代码块（`<pre>`/`<code>`）、Monaco 编辑器、Xterm 终端与图标字体，绝不破坏代码和界面图标。
2. **零性能开销、更新自动自愈（不占开机自启、无后台常驻）**
   - 一键更新桌面与开始菜单的 `Antigravity` 快捷方式为无黑框按需自愈启动器。
   - 平时 **0 后台进程、0 内存占用**；仅在点击图标启动软件时花约 0.05 秒检查 `app.asar`，如遇软件自动更新覆盖，会自动备份原版并重新注入中文后再打开窗口。
3. **Agent（智能体）全局中文化插件 (`zh-cn-pack`)**
   - 安装全局常驻规则 `rules/AGENTS.md`，确保智能体在对话、实施计划（Artifacts）、Mermaid 图表、新增代码注释与报错诊断中默认使用自然流畅的简体中文。
   - 内置全量界面导航与斜杠命令中文对照技能 `skills/zh-cn-ui-navigator/SKILL.md`。

---

## 🚀 Windows 一键安装

### 环境要求
- Windows 10 / 11
- 已安装 **Google Antigravity** 桌面端
- 已安装 **Python 3**（用于执行 `app.asar` 汉化补丁脚本）

### 安装步骤
1. 下载或克隆本仓库到本地。
2. 双击运行根目录下的 **`install.bat`**（或在 PowerShell 中运行 `.\install.ps1`）。
3. 脚本会自动完成以下操作：
   - 将 `zh-cn-pack` 插件安装到 `%USERPROFILE%\.gemini\config\plugins\zh-cn-pack\`；
   - 自动备份原始 `app.asar` 并为当前客户端注入简体中文界面补丁；
   - 将桌面和开始菜单的 `Antigravity` 快捷方式升级为**按需自愈启动器**（保持原版图标，无黑框）。
4. 完全退出正在运行的 Antigravity（右键系统托盘图标 → **Quit**），再重新双击桌面图标打开即可生效。

---

## 🔄 卸载与还原

如需还原为纯英文原版客户端，双击运行 **`uninstall.bat`**（或执行 `.\uninstall.ps1`），将自动：
- 恢复原始备份的 `app.asar`；
- 将桌面和开始菜单快捷方式恢复为直接启动 `Antigravity.exe`；
- 移除 `%USERPROFILE%\.gemini\config\plugins\zh-cn-pack\` 插件目录。

---

## 📁 仓库结构

```text
antigravity-zh-cn-pack/
├── install.bat                         # Windows 一键安装入口
├── install.ps1                         # 安装脚本（部署插件 + 注入汉化 + 配置自愈快捷方式）
├── uninstall.bat                       # Windows 一键卸载还原入口
├── uninstall.ps1                       # 卸载脚本（恢复原版 asar 与快捷方式）
├── LICENSE                             # MIT 开源协议
├── README.md                           # 说明文档
└── plugin/                             # Antigravity 全局插件本体
    ├── plugin.json                     # 插件清单
    ├── assets/
    │   └── logo.svg                    # 插件图标
    ├── rules/
    │   └── AGENTS.md                   # 智能体全局简体中文交互与注释规范
    ├── skills/
    │   └── zh-cn-ui-navigator/
    │       └── SKILL.md                # 界面菜单与斜杠命令中文导航技能
    └── patcher/
        ├── auto_patch_zh.py            # 自适应 app.asar 汉化补丁引擎
        ├── zh_dict.json                # 1,523+ 全量简体中文 UI 词典
        └── launch_antigravity_zh.vbs   # 无黑框按需自愈启动器（自动适配当前用户路径）
```

## 📄 License

[MIT License](LICENSE)
