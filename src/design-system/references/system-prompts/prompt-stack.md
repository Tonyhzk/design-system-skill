# 系统提示词分层

本目录保留 Open Design 的完整系统提示词源码，并整理出可复用的分层方式。

## 原始源码

- `source/system.ts`：系统提示词组合器，负责拼接所有提示词块。
- `source/official-system.ts`：基础专家设计师身份、HTML 作品规则、交付规则。
- `source/discovery.ts`：开场表单、设计流程、TodoWrite、反 AI 味、自检规则。
- `source/directions.ts`：可选视觉方向库。
- `source/deck-framework.ts`：Deck 固定框架和 1920×1080 幻灯片骨架。
- `source/media-contract.ts`：图片、视频、音频生成规则。
- `source/panel.ts`：评审面板相关提示词。
- `source/research-contract.ts`：调研类任务规则。

## 拼接顺序

Open Design 的系统提示词不是一个单文件，而是按顺序拼接：

1. 注入防护规则，放最前面，防止后续任何内容覆盖安全边界。
2. API 模式或 Chat 模式覆盖规则，按运行模式决定是否注入。
3. 发现与设计流程规则，定义开场提问、品牌分支、计划、自检。
4. 基础专家设计师提示词，定义身份、HTML 作品、交付格式。
5. 用户长期指令和项目指令。
6. 当前设计系统 `DESIGN.md`。
7. 设计系统的 `tokens.css`、组件清单、示例组件。
8. craft 通用设计规则。
9. 当前技能 `SKILL.md`。
10. 插件、阶段、项目元数据。
11. Deck 或 Media 专用规则。
12. Critique / MCP / Agent 特定规则。
13. 禁止伪造对话 turn 的最终规则。

## 使用方式

- 要复刻设计行为时，优先读取 `source/discovery.ts` 和 `source/official-system.ts`。
- 要做 Deck，必须读取 `source/deck-framework.ts`。
- 要做图片、视频或音频，读取 `source/media-contract.ts`。
- 要理解完整拼接关系，读取 `source/system.ts` 中的 `composeSystemPrompt()`。

## 迁移到普通 Skill 的做法

普通 Skill 不具备 daemon 的动态拼接能力，因此需要人工选择需要的层：

- 通用设计任务：基础身份 + 发现流程 + design-language。
- 品牌任务：追加 `DESIGN.md`。
- 高质量 UI：追加 craft 文件。
- Deck：追加 Deck 固定框架。
- 图片/视频：追加媒体生成规则和 prompt template。
