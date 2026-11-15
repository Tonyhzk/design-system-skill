# Open Design 来源与同步记录

## 资源基线

- 上游：Open Design，仓库 `nexu-io/open-design`。
- 重建的资源基线：`0.11.0`，`36f57d5f9c44d39c869f3d6b30a55a279ab0c1ff`，`fix(analytics): count run artifacts agent-agnostically + emit ACP tool events (#4520)`。
- 核对依据：2026-06-20 本项目首次提交前的上游快照；本项目导入的 3,651 个资源文件与该快照的 Git blob 哈希全部一致。该结果证明资源内容一致，不证明最初复制时使用的 checkout commit 就是这一条。
- 基线内容：设计系统 2,499 个文件、功能技能 289 个文件、设计模板 737 个文件、craft 13 个文件、图片提示词 47 个文件、视频提示词 58 个文件、提示词源码 8 个文件。

| 本项目资源位置（相对 Skill 根） | 上游位置 |
| --- | --- |
| `references/library/design-systems/` | `design-systems/` |
| `references/library/craft/` | `craft/` |
| `references/library/skills/` | `skills/` |
| `references/library/templates/` | `design-templates/` |
| `references/library/image-prompts/` | `prompt-templates/image/` |
| `references/library/video-prompts/` | `prompt-templates/video/` |
| `references/upstream/source/` | `apps/daemon/src/prompts/` |

## 收藏项目

- 本地参考目录：`/Users/hzk/Documents/HZK/github-git/0_AI_音视频图像生成/open-design - 本地优先开源 Claude Design 替代 - 107.7K/`。
- 2026-11-15 从 `1b47e60bd46641469fcd8b69c496c4e3a548bc28` 快进更新到 `59e4f2ae85de7e7318a5e6bdcf3a34584c4b7582`。
- 更新目标：`main`，`package.json` 版本 `0.27.2`；提交标题 `fix(platform): bound Windows stamped process query (#9085)`。这是当次获取到的主分支版本，不将其称为稳定发布版。
- 更新前已确认远程可访问、本地无改动、追踪分支一致、主分支历史可快进；未推送代码。
- 新备份与收藏目录同级：`20261115-open-design - 本地优先开源 Claude Design 替代 - 107.7K.zip`，排除 `.git`、`.DS_Store` 和 `node_modules`；ZIP 完整性检查通过，旧备份已移入系统废纸篓。

## Skill 改造范围

本轮更新收藏项目，并参考上游设计能力优化独立 Skill；不将 Open Design 应用整体移植为 Skill，不整包覆盖已导入资源。

完整资源库仍以重建的 `0.11.0` 基线为来源。基线到最新收藏有 1,472 条提交，尚未全量逐条审查；收藏更新完成不代表这些改动全部进入 Skill。本项目的入口、执行工作流与检索能力独立维护，选取的上游改动在下方逐项记录，不以单个“最新同步位置”掩盖未处理范围。

## 本地目录适配

`src/design-system/references/library/skills/README.md` 已从上游工程说明改写为本项目的完整子技能用途总目录，按主要用途分类，依据各条目 `description` 整理中文描述并标明资源性质。该目录页由本项目维护，不再作为原样来源快照；这项改动没有改写子技能的 `SKILL.md` 正文。

## 逐项取舍

### 0.16.1 · ebcba704ef · 按需发现

- 提交：`ebcba704efbc29e8384388deadd888504b83cf3f`，`feat(prompts): introduce on-demand discovery in SP v2.0 (#6223)`。
- 已读取本提交的变更范围，并核对原始 `core-slim.ts` 中作品类型与需求澄清部分；按任务实际需要提问、已知信息充足即继续的原则适用于独立 Skill。
- 采用：场景路由、按需读取、避免固定开场问卷、文件交付后简短说明。本项目依用户要求进一步组织为“场景索引 → 具体设计指引 → 共享参考”。
- 不采用：应用自有表单协议、提示词优先级、文件系统与 API 两种输出方式的运行时切换、服务端装配与前端配套。它们不是独立 Skill 的依赖。
- 实施位置：`src/design-system/SKILL.md`、`src/design-system/scenarios/` 与 `src/design-system/references/foundations/`。本地资源引用通过结构测试核对。
- 原始资料：[core-slim.ts](../0_Reference/open-design/ebcba704ef/apps/daemon/src/prompts/core-slim.ts)、[discovery.ts](../0_Reference/open-design/ebcba704ef/apps/daemon/src/prompts/discovery.ts)、[system.ts](../0_Reference/open-design/ebcba704ef/apps/daemon/src/prompts/system.ts)。原文由该提交的 Git archive 保存，未以摘要代替；按项目现有规则保存在不进 Git 的 `0_Reference/`，重新克隆本仓库不包含这些参考副本。

### 0.27.2 · 6ca282d8f2 · 保留设计规范元数据

- 提交：`6ca282d8f2f9d2c6c9363437853356ecf8a893ea`，`fix(daemon): preserve DESIGN.md frontmatter when updating design system header (#8794)`。
- 已完整读取该提交对源码和测试的改动，确认问题是修改正文标题时误处理或丢失开头 YAML frontmatter。
- 采用：更新现有规范时保留 frontmatter、未知字段与未改正文，标题编辑仅针对元数据之后的内容。
- 不采用：Open Design daemon 的注册表和更新 API；本 Skill 直接在用户指定项目内编辑规范，不依赖该服务。
- 实施位置：`src/design-system/references/foundations/design-system.md`、`src/design-system/scenarios/brand-systems/update.md`；静态核对了规则与现有项目改造流程的引用。
- 原始资料：[实现](../0_Reference/open-design/6ca282d8f2/apps/daemon/src/design-systems/index.ts)、[测试](../0_Reference/open-design/6ca282d8f2/apps/daemon/tests/design-systems/index.test.ts)。原文由该提交的 Git archive 保存，存储边界同上。

本节仅记录选取的提交，不将未逐条处理的提交标记为已检查。
