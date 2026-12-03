---
name: zh-cn-ui-navigator
description: >-
  Google Antigravity 简体中文全量界面字典、设置项翻译对照、斜杠命令指南及客户端 UI 汉化辅助技能。
  当用户询问 Antigravity 某个英文菜单是什么意思、如何配置某项英文设置、如何汉化 Antigravity IDE 或 Antigravity 2.0 界面时激活此技能。
---

# Google Antigravity 简体中文界面导航与汉化技能

本技能提供 Google Antigravity 平台（包括 **Antigravity 2.0 桌面端**、**Antigravity IDE** 及 **Antigravity CLI (`agy`)**）的完整中英文界面对照词典，以及针对不同客户端的底层 UI 汉化操作指南。

---

## 一、 客户端 UI 汉化实现方案

当用户希望将软件本身的英文菜单/按钮转换为中文时，请根据用户当前使用的客户端提供对应方案：

### 1. Antigravity IDE（基于 VS Code 架构的独立 IDE）
Antigravity IDE 基于 VS Code 内核构建，原生支持 VS Code 的语言包生态：
1. **安装官方中文语言包**：
   - 按下快捷键 `Ctrl+Shift+X`（macOS 为 `Cmd+Shift+X`）打开扩展视图（Extensions），搜索 `Chinese (Simplified)`（或 `MS-CEINTL.vscode-language-pack-zh-hans`）并安装。
   - 或者在终端执行命令安装（若 `agy` / `code` CLI 在 PATH 中）：
     `agy --install-extension MS-CEINTL.vscode-language-pack-zh-hans`
2. **切换显示语言 (Configure Display Language)**：
   - 按下 `Ctrl+Shift+P`（macOS 为 `Cmd+Shift+P`）打开命令面板。
   - 输入并选择 `Configure Display Language`（配置显示语言）。
   - 选择 `zh-cn`（简体中文），然后按提示重启 Antigravity IDE。
3. **手动配置 `locale.json`（备用方案）**：
   - 在用户的配置目录中创建或编辑 `locale.json`，写入 `{"locale": "zh-cn"}` 并重启 IDE。

### 2. Antigravity 2.0（独立桌面端 Electron 应用）
Antigravity 2.0 独立桌面端的侧边栏与设置面板目前采用固定英文词条渲染，尚未开放内置的多语言切换下拉框：
- **Agent 层全量汉化**：通过本插件（`zh-cn-pack`）中的 `rules/AGENTS.md` 规则，已实现所有 AI 交互、思考过程摘要、代码注释、文档制品（Artifacts）及错误提示的 **100% 简体中文化**。
- **界面菜单对照**：对于界面上的固定英文按钮与设置项，请参考下方的《Antigravity 2.0 界面与设置全量中英对照字典》进行精确指导。

---

## 二、 Antigravity 2.0 界面与设置全量中英对照字典

### 1. 左侧边栏 (Left-hand Sidebar)
| 英文界面名称 | 简体中文译名 | 功能说明 |
| :--- | :--- | :--- |
| **New Conversation** | 新建对话 | 开启一个新的 Agent 聊天会话 |
| **Projects** | 项目 / 工作区 | 管理和切换不同的代码仓库或本地工作区目录 |
| **Scheduled Tasks** | 计划与定时任务 | 定义、监控和运行周期性后台任务（Cron）或单次倒计时任务 |
| **Skills & Customizations** | 技能与自定义扩展 | 查看和管理当前生效的技能（Skills）、规则（Rules）、插件（Plugins）和 MCP 服务器 |
| **Settings** | 设置 | 配置应用偏好、模型选择及安全权限 |

### 2. 右侧辅助面板 (Auxiliary Pane / Side Pane)
| 英文标签页 | 简体中文译名 | 功能说明 |
| :--- | :--- | :--- |
| **Subagents** | 子智能体 | 查看当前派生的并行子智能体（如 `research`、`browser`、`self`）及其运行状态 |
| **Background Tasks** | 后台任务 | 监控正在后台执行的终端命令、守护进程（Daemons）及任务日志 |
| **Artifacts** | 制品库 | 查看 Agent 生成的结构化文档（如实施计划、分析报告、图表及交互式 UI） |
| **Files Changed** | 变更文件 | 查看当前会话中 Agent 新增、修改或删除的文件列表及 Diff 对比 |
| **Terminals** | 终端 | 查看和管理会话关联的持久化终端窗口 |

### 3. 全局设置 (Global Settings)
| 英文设置项 | 选项 / 取值 | 简体中文对照与详解 |
| :--- | :--- | :--- |
| **Model Selection** | `Gemini Flash` / `Pro` / `Argon` 等 | **模型选择**：切换当前驱动 Agent 的核心大模型 |
| **Tool Execution Policy** | • `always-proceed`<br>• `request-review`<br>• `strict`<br>• `proceed-in-sandbox` | **工具执行策略**（控制终端命令执行前是否需要人工审批）：<br>• **始终继续**：无需确认自动执行所有命令<br>• **请求审查**：敏感命令执行前弹窗请求用户批准<br>• **严格模式**：所有命令均需手动审批<br>• **沙箱内自动继续**：在安全沙箱内自动运行，沙箱外需审批（推荐） |
| **Terminal Sandbox** | `On` / `Off` | **终端安全沙箱**：在受限沙箱环境中运行命令（默认禁止外部网络与越权文件访问，保障安全并免去频繁弹窗确认） |
| **Non-Workspace File Access** | `allow` / `ask` / `deny` | **非工作区文件访问**：控制 Agent 是否可以读写当前项目根目录以外的文件（允许 / 询问 / 拒绝） |
| **Internet Access Policy** | `allow` / `ask` / `deny` | **互联网访问策略**：控制 Agent 是否可以发起外部网络请求（允许 / 询问 / 拒绝） |
| **Permission Grants** | 文件 / 命令 / URL 规则列表 | **权限授权列表**：管理全局已允许或已禁止的特定路径、命令和域名 |
| **Command Allowlist / Denylist** | 命令前缀列表 | **命令白名单 / 黑名单**：指定始终放行或始终拦截的终端命令 |
| **Browser Allowlist** | 域名列表 | **浏览器域名白名单**：限制 `browser` 子智能体允许访问的网站域名 |
| **Notifications** | 开关 | **系统通知**：当后台长耗时任务完成或需要用户确认时发送桌面通知 |
| **Appearance** | Theme / Conversation width | **外观设置**：切换亮色/暗色主题模式，调整聊天画布宽度 |
| **App Settings** | Keep computer awake / Run in background / Auto-check for updates | **应用设置**：防止电脑休眠、允许关闭窗口后在后台运行、自动检查更新 |

### 4. 项目级设置 (Project-Level Settings)
当激活某个具体项目时，可单独覆盖全局设置：
- **File Access Policy** → 项目级跨目录文件访问策略
- **Internet Access Policy** → 项目级网络访问策略
- **Sandbox Mode** → 项目级沙箱开关
- **Auto-Execution Policy** → 项目级命令自动执行策略
- **Permission Grants** → 仅在该项目工作区内生效的专属权限列表

---

## 三、 斜杠命令与 `@` 引用中文速查表

### 1. 内置斜杠命令 (Slash Commands)
在聊天框输入 `/` 即可唤起：
| 斜杠命令 | 中文名称 | 适用场景与用法说明 |
| :--- | :--- | :--- |
| `/plan` | **任务规划** | 处理复杂需求时，让 Agent 先进行分步规划并生成方案，确认后再执行代码修改 |
| `/boost` | **深度增强模式** | 针对高难度编码或研究课题，启用深度思考、多视角分析与严密验证工作流 |
| `/goal` | **目标死磕模式** | 适合长耗时任务（如夜间挂机），让 Agent 极度详尽地持续推进，直到完全达成目标才停止 |
| `/teamwork` | **多智能体协作** | 启动自治智能体团队（Agent Team），协同分工处理大型复杂项目 |
| `/swarm` | **集群协同面板** | 开启共享消息板的智能体集群（Swarm），多 Worker 并行开发与验证 |
| `/browser` | **内置浏览器交互** | 调用内置 Webview 浏览器子智能体，执行网页导航、表单填写、点击交互与前端自动化测试 |
| `/schedule` | **定时/延时任务** | 设置周期性定时指令（Cron）或单次倒计时提醒 |
| `/automation` | **自动化工作流设计** | 交互式引导创建后台定期运行的自动化任务（如“每天早上汇总日志”） |
| `/grill-me` | **方案拷问与对齐** | 通过交互式提问访谈，帮你理清模糊的设计决策，对齐技术方案细节 |
| `/compact` | **上下文压缩** | 当对话过长时，自动总结并压缩历史上下文，释放 Token 窗口空间 |
| `/learn` | **经验固化学习** | 当你纠正了 Agent 的错误或完成了复杂环境配置后，让 Agent 将该经验持久化保存供未来会话复用 |
| `/plugin` | **插件管理与开发** | 启用、禁用、安装、卸载或打包创建自定义插件 |

### 2. `@` 上下文引用菜单 (@ Mentions)
在聊天框输入 `@` 可直接挂载上下文：
- **Files & Folders** → 引用指定文件或文件夹
- **Conversations** → 引用历史对话记录作为背景知识
- **Terminals** → 引用当前终端会话的输出内容
- **Rules** → 显式指定并激活某条规则文件
- **MCP Servers / Tools** → 指定调用某个外部 MCP 服务器或工具

---

## 四、 Antigravity IDE 核心交互与快捷键中文指南

| 核心功能英文名 | 中文名称 | 快捷键 (Windows/Linux \| macOS) | 操作技巧 |
| :--- | :--- | :--- | :--- |
| **Antigravity Tab** | 智能预测补全 | `Tab` 接受 \| `Esc` 取消 \| `Ctrl+→` (`⌘+→`) 逐词接受 | 包含光标处代码补全（Autocomplete）、跨行大块重构弹窗（Supercomplete）、`Tab` 预测跳转（Tab to Jump）及自动导包（Tab to Import） |
| **Inline Command** | 行内指令 | `Ctrl+I` \| `⌘+I` | 选中代码块按快捷键可局部重构、解释或加中文注释；不选中直接按可在光标处生成新代码 |
| **Sidebar Chat & Agent** | 侧边栏聊天与智能体 | 侧边栏面板图标 | 处理跨文件读写、终端编译测试、联网搜索与复杂多步推理 |
| **Inline Code Lenses** | 行内代码透镜 | 代码类/函数上方的悬浮按钮 | 点击函数上方的 `Refactor`（重构）、`Write Tests`（写测试）、`Explain Code`（解释代码）直接触发针对性操作 |
| **Diagnostic Auto-Fix** | 诊断错误自动修复 | 报错波浪线 / Problems 面板悬浮按钮 | 从编译器报错或 Lint 警告处一键触发 Agent 生成并应用修复补丁 |
