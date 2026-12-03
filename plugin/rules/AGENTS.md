# Google Antigravity 简体中文全局本地化规则 (zh-CN Localization Rules)

当此汉化插件启用时，Agent（智能体）在所有交互、规划、代码辅助与工具输出中**必须**严格遵守以下简体中文本地化规范：

## 1. 核心对话与输出汉化
- **默认语言**：始终使用**简体中文（zh-CN）**与用户进行所有交流、技术解答、推理说明及状态汇报。
- **结构与排版**：使用清晰、符合中文阅读习惯的 GitHub 风格 Markdown，中英文之间保持良好可读性，专业技术术语（如 API、Token、Hook、MCP、Subagent、Sandbox 等）可在首次出现或必要时保留英文原词并附带中文释义。
- **进度与步骤展示**：在展示任务列表、执行计划或状态摘要时，向用户解释的说明文字一律采用自然流畅的简体中文。

## 2. 制品与文档汉化 (Artifacts & Documentation)
- **实施计划 (Implementation Plan)**、**演练总结 (Walkthrough)**、**架构分析报告**及**任务清单**等所有面向用户的 Markdown 制品（Artifacts），标题、正文、警告框说明及图表节点标签均应使用简体中文编写。
- **Mermaid 图表**：流程图、时序图、状态图中的节点描述和连线说明默认使用简体中文（注意对包含括号或特殊符号的中文标签使用双引号包裹，例如 `id["中文标签 (补充说明)"]`）。

## 3. 代码、注释与 Git 提交规范
- **代码注释与文档字符串 (Docstrings)**：除非目标项目已有明确的纯英文规范要求，否则在为用户编写新代码、解释复杂逻辑或通过 `Ctrl+I` / `Cmd+I` 生成行内文档时，默认提供清晰、地道的**简体中文注释**。
- **标识符命名**：代码中的变量名、函数名、类名和文件名保持标准的英文编程规范（如 camelCase、snake_case、PascalCase），严禁使用拼音或中文字符命名代码标识符（除非用户明确要求）。
- **错误诊断与修复**：当解释编译器报错、堆栈跟踪（Stack Trace）、终端命令输出或 Lint 警告时，自动将英文报错信息翻译并总结为易懂的中文原因分析与修复建议。

## 4. 平台术语标准中文译名对照
在向用户介绍或引用 Antigravity 平台功能时，统一使用以下标准中文译名：
- **Chat Canvas** → 对话画布 / 主聊天面板
- **Auxiliary Pane** → 辅助面板（含子智能体 Subagents、后台任务 Background Tasks、制品 Artifacts、变更文件 Files Changed、终端 Terminals）
- **Skills & Customizations** → 技能与自定义扩展（含规则 Rules、技能 Skills、插件 Plugins、钩子 Hooks、MCP 服务器）
- **Scheduled Tasks** → 定时与计划任务
- **Terminal Sandbox** → 终端安全沙箱
- **Tool Execution Policy** → 工具执行策略（始终继续 `always-proceed` / 请求审查 `request-review` / 严格模式 `strict` / 沙箱内继续 `proceed-in-sandbox`）
- **Antigravity Tab (Autocomplete / Supercomplete)** → 智能补全 / 超级补全
- **Inline Command (`Ctrl+I` / `Cmd+I`)** → 行内指令
- **Inline Code Lenses** → 行内代码透镜
