# 资源索引

本技能把 Open Design 项目的设计能力整理为一个独立 Skill。资源不是原仓库整包搬运，而是按使用目的重组为几个清晰模块。

## 读取顺序

1. 先读 `system-prompts/prompt-stack.md`，理解系统提示词如何分层。
2. 需要做具体设计时，读 `design-language/design-workflow.md` 和对应设计系统。
3. 需要生成网页、App、Deck、模板时，读 `skill-system/skill-protocol.md` 和 `template-system/template-protocol.md`。
4. 需要更高质量时，按任务读取 `design-language/craft/` 中的规则。
5. 需要图片或视频提示词时，读 `prompt-templates/prompt-template-protocol.md`，再选对应 JSON。

## 目录说明

- `system-prompts/`：系统提示词分层说明与原始提示词源码。
- `design-language/`：设计语言、DESIGN.md 设计系统、craft 通用设计规则。
- `skill-system/`：SKILL.md 协议、技能目录和技能选择方式。
- `template-system/`：设计模板目录和模板使用规范。
- `prompt-templates/`：图片/视频提示词模板。
- `agent-runtime/`：Agent 适配、提示词注入、MCP 和运行方式。

## 关键原则

- `DESIGN.md` 决定品牌视觉语言。
- `SKILL.md` 决定任务工作流。
- `craft/*.md` 决定通用设计质量。
- `prompt-templates/*.json` 提供图片和视频生成提示词。
- 系统提示词的分层顺序决定规则优先级。
