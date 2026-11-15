# Design System Skill

基于 Open Design 设计知识改造的独立 Skill，源码位于 `src/design-system/`。按主要交付物与用户目标分类，通过 `SKILL.md → 场景 INDEX.md → 具体设计指引 → 共享参考` 逐层读取；覆盖产品界面、网站、演示文稿、品牌系统、平面设计和媒体。新建、改造、评审为跨场景工作方式，原始设计资源集中共享。

## 上游同步信息

- 上游项目名称：Open Design
- 上游仓库地址：https://github.com/nexu-io/open-design
- 上游官网：https://open-design.ai/
- 同步方式：手动同步，按使用目的重组资源，保留本项目自定义改造
- 资源重建基线：`0.11.0`，`36f57d5f9c44d39c869f3d6b30a55a279ab0c1ff`，初始导入资源经哈希核对一致；不等同于已审查所有后续提交
- 最新收藏位置、逐项取舍和原文参考见 `0_Doc/upstream-sync.md`；收藏更新与 Skill 资源同步分开记录
- 改造说明：按场景组织设计指引，设计资产集中共享，上游运行时源码只作为研究资料；分类与维护边界见 `0_Doc/architecture.md`

## Git 服务器

- 平台：GitHub（https://github.com/Tonyhzk）
- 认证方式：SSH（已配置 SSH Key）
- 默认分支：main

## 通用习惯

- 保持对每次小改动进行 commit 的习惯
- 小更新也要更新 VERSION 文件中的版本号
- 每次 commit 时检查是否需要同步更新 README.md 和 CHANGELOG.md
- README 遵循 `program-github` 技能中的 README 写作规范
- CHANGELOG 遵循 `program-github` 技能中的 CHANGELOG 写作规范
- LICENSE 使用 Apache 2.0

## 本项目习惯

- 技能源码统一放在 `src/design-system/`，不在项目根目录直接开发技能文件
- `src/design-system/SKILL.md` 是技能入口，`src/design-system/references/` 是详细资源
- 修改技能内容时先读 `src/design-system/references/resource-index.md`，再按需读取对应模块
- 对外发布时把 `src/design-system/` 整体打包或软链到目标 skills 目录
- 同步上游 Open Design 时按上游新增 commit 逐条手动校验，禁止整包覆盖原仓库改动

## 必读文档

- 技能入口：`src/design-system/SKILL.md`
- 资源索引：`src/design-system/references/resource-index.md`
- 分类架构：`0_Doc/architecture.md`
- 上游记录：`0_Doc/upstream-sync.md`
