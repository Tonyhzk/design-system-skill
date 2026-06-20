# SKILL.md 协议

`SKILL.md` 决定具体任务的工作流。它不是视觉系统，而是告诉设计代理该按什么步骤处理用户需求、读取哪些资料、产出什么文件。

## 目录结构

一个技能目录通常包含：

```text
<skill-name>/
├── SKILL.md
├── assets/
└── references/
```

- `SKILL.md`：技能入口，包含 frontmatter 和执行流程。
- `assets/`：运行时需要直接使用的素材。
- `references/`：详细说明、案例、提示词、协议、示例文件。

## frontmatter 字段

常见字段：

- `name`：技能名，应和目录名一致。
- `description`：技能用途，写清楚什么时候使用。
- `version`：技能版本。
- `od.mode`：作品类型，可为 prototype、deck、template、image、video、audio、design-system。
- `od.surface`：目标表面，例如 web、mobile、slide、poster。
- `od.craft.requires`：需要注入的 craft 规则列表。
- `od.design_system.requires`：是否需要读取设计系统。
- `od.preview`：预览入口或示例文件。

## 使用流程

1. 先读目标技能的 `SKILL.md`。
2. 如果技能包含 `assets/` 或 `references/`，按 `SKILL.md` 要求读取。
3. 如果技能声明 `od.craft.requires`，从 `design-language/craft/` 读取对应规则。
4. 如果技能声明需要设计系统，读取用户指定或任务匹配的 `DESIGN.md`。
5. 如果技能要求固定模板，不要从零重写模板已解决的结构。
6. 产出前检查技能要求的文件名、交互、尺寸和交付格式。

## 技能选择

- 功能型任务优先用 `skill-system/skills/`。
- 视觉输出已有固定形态时，优先看 `template-system/design-templates/`。
- 需要品牌语言时，优先读取 `design-language/design-systems/`。
- 需要图像或视频提示词时，优先读取 `prompt-templates/`。

## 编写原则

- `SKILL.md` 保持简洁，详细材料放到 `references/`。
- 技能要说明任务边界、输入、步骤、输出和自检要求。
- 不把大量源码、长示例、模板正文塞进 `SKILL.md`。
- 技能中引用文件使用相对路径。
- 用户只要分析时不创建文件；用户要交付时直接创建或修改文件。
