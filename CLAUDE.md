# 当前项目简介

基于开源项目 Open Design 改造而来的本地优先设计系统技能，按使用目的重组为独立 Claude Code Skill。技能源码位于 `src/design-system/`，内置系统提示词分层、150+ 品牌 DESIGN.md 设计系统库、30+ 功能型技能、可渲染模板和 craft 规则，支持从设计语言选择到最终文件产出的全流程。

# 上游同步信息

- 上游项目名称：Open Design
- 上游仓库地址：https://github.com/nexu-io/open-design
- 上游官网：https://open-design.ai/
- 同步方式：手动同步，按使用目的重组资源，保留本项目自定义改造
- 上游已检查完的版本号：初始引入
- 上游已检查完的 commit：初始引入
- 改造说明：未整包搬运原仓库，按 system-prompts、design-language、skill-system、template-system、prompt-templates、agent-runtime 六大模块重组，所有必要资源内置在 `src/design-system/references/` 中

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
- 同步上游 Open Design 时按上游新增 commit 逐条手动校验，禁止整包覆盖原仓库改动

# 必读文档

- 技能入口：`src/design-system/SKILL.md`
- 资源索引：`src/design-system/references/resource-index.md`
