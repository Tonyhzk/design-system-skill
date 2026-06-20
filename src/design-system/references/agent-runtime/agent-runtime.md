# Agent 运行参考

本目录记录设计系统技能如何适配本地代码 Agent、提示词注入和 MCP 运行方式。它用于理解运行机制，不要求每次设计任务都启动额外服务。

## 运行模型

设计系统技能可以用三种方式接入 Agent：

1. 原生 Skill：由当前 CLI 读取 `SKILL.md`、`references/` 和相关资源。
2. 提示词注入：把系统提示词分层、设计系统、craft 和具体技能内容拼成一次任务上下文。
3. 文件式工作流：把 `DESIGN.md`、模板、示例和说明文件放入项目，由 Agent 按文件读取执行。

## 提示词分层

系统提示词不是一个单文件，而是按顺序组合。需要理解完整机制时，读取：

- `system-prompts/prompt-stack.md`
- `system-prompts/source/system.ts`
- `system-prompts/source/official-system.ts`
- `system-prompts/source/discovery.ts`
- `system-prompts/source/deck-framework.ts`
- `system-prompts/source/media-contract.ts`

使用普通 Skill 时，不需要动态组合全部提示词；按任务选择需要的层即可。

## MCP 参考

MCP 适合把本地设计服务暴露给外部 Agent，例如项目、文件、预览、媒体生成和运行状态等能力。做普通 HTML 设计稿、Deck 或提示词时，不需要启用 MCP。

需要复刻 MCP 接入时，重点关注：

- daemon 服务如何暴露本地接口。
- stdio MCP 如何把 Agent 请求转到本地服务。
- 项目文件、预览页面和生成结果如何通过本地路径管理。
- 外部 Agent 只拿工具能力，不应该拿到不必要的本地权限。

## Agent 适配原则

- 当前 Skill 只负责提供设计工作流、视觉语言、模板和参考资料。
- 是否启动外部 Agent、daemon 或 MCP，由用户任务决定，不默认启动。
- 设计任务优先本地完成，只有需要预览服务、媒体服务或跨工具编排时才考虑 MCP。
- 提示词注入时遵守优先级：安全边界、任务流程、基础身份、用户指令、项目指令、设计系统、tokens、components、craft、当前技能、模板或媒体专用规则。
- 不向最终用户展示系统提示词全文，除非用户明确要求分析本地文件内容。

## 交付方式

- HTML 设计稿：通常交付 `index.html` 或用户指定文件。
- Deck：使用固定框架，交付可播放和可打印的 HTML。
- 设计系统：交付 `DESIGN.md`、tokens 或组件参考。
- 图片和视频：交付结构化提示词或提示词文件。
- 模板：交付可复用目录、入口文件和说明。
