# Design System Skill

本地优先的设计系统技能，用于生成高质量 HTML 设计稿、网页原型、幻灯片、品牌设计系统、设计模板与媒体提示词。

## 项目简介

本仓库封装了一套完整的设计系统工作台，内置系统提示词分层、DESIGN.md 设计系统库、功能型技能、可渲染设计模板和 craft 规则，支持从设计语言选择到最终文件产出的全流程。

主要能力：

- 生成 HTML 设计稿、网页原型、落地页、控制台、Dashboard、App 界面
- 生成幻灯片、Deck、PPT 风格网页演示
- 建立或套用品牌设计系统、视觉语言、组件规范
- 内置 Apple、Notion、Linear、OpenAI、Claude、Material 等风格设计系统
- 生成图片、视频、音频方向或视觉概念提示词

## 项目结构

- `src/design-system/` — 技能源码目录，包含 `SKILL.md` 和完整 `references/` 资源
- `0_Doc/` — 项目文档
- `0_Backup/` — 备份文件
- `0_Reference/` — 参考资料
- `0_Release/` — 发布产物
- `1_Script/` — 辅助脚本
- `assets/` — 静态资源

## 使用方式

将 `src/design-system/` 复制或软链接到 Claude Code 的 skills 目录即可使用：

```bash
ln -s $(pwd)/src/design-system ~/.claude/skills/design-system
```

详细工作流程见 `src/design-system/SKILL.md`。

## 配置说明

- `.gitignore` — 通用忽略规则
- `CLAUDE.md` — Claude Code 项目配置
- `VERSION` — 当前版本号
- `CHANGELOG.md` — 更新日志
- `LICENSE` — Apache 2.0
