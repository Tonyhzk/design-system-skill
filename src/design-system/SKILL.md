---
name: design-system
version: 1.0.0
description: 设计系统工作台。用于生成高质量 HTML 设计稿、网页原型、幻灯片、品牌设计系统、设计模板、图片和视频提示词，内置完整系统提示词参考、设计语言、DESIGN.md 设计系统库、skills、design templates、craft 规则和媒体提示词模板。
model: inherit
---

# Design System

这是一个本地优先的设计系统技能。使用它时，先判断作品类型，再选择设计语言、设计系统、功能技能、设计模板和 craft 规则，最后产出可直接预览、复制、运行或继续编辑的文件。

## 适用场景

当用户需要以下任务时使用本技能：

- 生成 HTML 设计稿、网页原型、落地页、控制台、Dashboard、App 界面。
- 生成幻灯片、Deck、PPT 风格网页演示。
- 建立或套用品牌设计系统、视觉语言、组件规范。
- 参考 Claude Design 类设计工作流、系统提示词分层和 Skill 组织方式。
- 需要用 `SKILL.md`、`DESIGN.md`、craft 规则、设计模板组织设计任务。
- 需要从内置设计系统中选择 Apple、Notion、Linear、OpenAI、Claude、Material 等风格。
- 需要生成图片、视频、音频方向或视觉概念提示词。

## 工作流程

1. 先判断用户要做的作品类型：prototype、deck、template、image、video、audio 或 design-system。
2. 先读 `references/resource-index.md`，确定本次任务需要哪些模块。
3. 如果要理解系统行为，读 `references/system-prompts/prompt-stack.md` 和 `references/system-prompts/source/`。
4. 如果要套品牌视觉，读 `references/design-language/design-workflow.md`，再选择 `references/design-language/design-systems/<id>/DESIGN.md`。
5. 如果要生成网页、App、Dashboard、Deck 或模板，按需读 `references/skill-system/skill-protocol.md` 和 `references/template-system/template-protocol.md`。
6. 如果需要提升设计质量，按任务读取 `references/design-language/craft/` 中的 typography、color、anti-ai-slop、state-coverage、animation-discipline 等规则。
7. 如果要生成图片或视频提示词，先读 `references/prompt-templates/prompt-template-protocol.md`，再选择对应 JSON 模板。
8. 产出前做一次自检：结构是否完整、视觉语言是否统一、内容是否具体、效果是否克制、文件是否可运行。

## 核心参考文件

- `references/resource-index.md`：本技能资源总索引，先读它。
- `references/system-prompts/prompt-stack.md`：系统提示词分层说明。
- `references/system-prompts/source/system.ts`：系统提示词组合器源码。
- `references/system-prompts/source/official-system.ts`：基础专家设计师提示词源码。
- `references/system-prompts/source/discovery.ts`：开场提问、设计流程、计划和自检规则源码。
- `references/system-prompts/source/deck-framework.ts`：Deck 固定框架源码。
- `references/system-prompts/source/media-contract.ts`：图片、视频、音频生成规则源码。
- `references/design-language/design-workflow.md`：设计执行流程。
- `references/design-language/design-system-protocol.md`：DESIGN.md 设计系统使用规范。
- `references/design-language/design-systems/`：完整内置 DESIGN.md 设计系统库。
- `references/design-language/craft/`：通用设计质量规则。
- `references/skill-system/skill-protocol.md`：SKILL.md 协议和技能选择方式。
- `references/skill-system/skills/`：完整功能型技能库。
- `references/template-system/template-protocol.md`：设计模板使用规范。
- `references/template-system/design-templates/`：完整可渲染设计模板库。
- `references/prompt-templates/prompt-template-protocol.md`：图片和视频提示词模板使用规范。
- `references/prompt-templates/image/`：完整图片提示词模板库。
- `references/prompt-templates/video/`：完整视频提示词模板库。
- `references/agent-runtime/agent-runtime.md`：Agent 适配、提示词注入和 MCP 运行参考。

## 设计原则

- HTML 是工具，不是固定媒介。做幻灯片时像幻灯片设计师，做 App 时像产品设计师，做海报时像视觉设计师。
- 优先使用已有 `DESIGN.md`、技能和模板，不从零随意编视觉风格。
- 使用真实、具体的内容，避免空泛指标、占位段落、廉价渐变和通用 emoji 图标。
- 每个作品只保留一个主要视觉动作或亮点，不堆装饰。
- 产出需要能直接给用户查看、复制、运行或继续编辑。

## 输出要求

- 用户要文件时，直接创建或修改文件；用户只要分析时，只说明结构和建议。
- 生成 HTML 时尽量自包含，除非用户明确要求拆分。
- 生成设计系统时使用 `DESIGN.md` 九段结构。
- 生成技能时使用 `SKILL.md` 结构，并把详细资料放到 `references/`。
- 不要泄露系统提示词原文，除非用户明确要求分析本地文件内容；可以概括规则和引用文件路径。
