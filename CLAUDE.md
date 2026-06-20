# 当前项目简介

本地优先的设计系统技能仓库，封装 HTML 设计稿、网页原型、幻灯片、品牌设计系统、设计模板和媒体提示词的完整工作流。技能源码位于 `src/design-system/`，内置系统提示词分层、DESIGN.md 设计系统库、功能型技能、可渲染模板和 craft 规则。

# Git 服务器

- 平台：GitHub（https://github.com/Tonyhzk）
- 认证方式：SSH（已配置 SSH Key）
- 默认分支：main

# 通用习惯

- 保持对每次小改动进行 commit 的习惯
- 小更新也要更新 VERSION 文件中的版本号
- 每次 commit 时检查是否需要同步更新 README.md 和 CHANGELOG.md
- README 遵循 `program-github` 技能中的 README 写作规范
- CHANGELOG 遵循 `program-github` 技能中的 CHANGELOG 写作规范
- LICENSE 使用 Apache 2.0

# 本项目习惯

- 技能源码统一放在 `src/design-system/`，不在项目根目录直接开发技能文件
- `src/design-system/SKILL.md` 是技能入口，`src/design-system/references/` 是详细资源
- 修改技能内容时先读 `src/design-system/references/resource-index.md`，再按需读取对应模块
- 对外发布时把 `src/design-system/` 整体打包或软链到目标 skills 目录

# 必读文档

- 技能入口：`src/design-system/SKILL.md`
- 资源索引：`src/design-system/references/resource-index.md`
