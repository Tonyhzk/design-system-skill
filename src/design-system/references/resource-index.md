# 共享资源索引

## 场景入口

已明确作品类型时，直接从 [SKILL.md](../SKILL.md)进入对应场景索引，再选择具体设计指引。本页只解决跨场景的资源查找，不增加必经路由层。

| 资源职责 | 位置 | 使用规范 |
| --- | --- | --- |
| 品牌与视觉语言 | [design-systems](library/design-systems/) | [设计语言与 DESIGN.md](foundations/design-system.md) |
| 通用设计质量 | [craft](library/craft/) | [按问题选择规则](foundations/design-process.md#组织内容) |
| 专项知识与外部条目 | [全部子技能分类与用途](library/skills/README.md) | [专项参考使用](foundations/resource-use.md) |
| 版式与交互示例 | [templates](library/templates/) | [模板使用](foundations/template-use.md) |
| 图片提示词 | [image-prompts](library/image-prompts/) | [媒体提示词资源](foundations/media-prompts.md) |
| 视频提示词 | [video-prompts](library/video-prompts/) | [媒体提示词资源](foundations/media-prompts.md) |

资源按职责只保留一份，由多个场景引用；不把所有素材复制到每个场景目录。

## 本地检索

将 `<Skill目录>` 替换为本技能的绝对路径，可从用户项目目录执行，不需要切换目录。

```bash
python3 "<Skill目录>/scripts/resource_catalog.py" search "后台" --kind template --limit 5
python3 "<Skill目录>/scripts/resource_catalog.py" search "linear-app" --kind design-system --json
python3 "<Skill目录>/scripts/resource_catalog.py" search "typography" --kind skill --limit 5
python3 "<Skill目录>/scripts/resource_catalog.py" search "infographic" --kind image --limit 3
python3 "<Skill目录>/scripts/resource_catalog.py" stats --json
```

支持 `design-system`、`skill`、`template`、`image`、`video` 五类。查询匹配 ID、名称、描述、标签等元数据，不是语义搜索；默认最多返回 5 项，可指定 1–50 项。结果路径相对 Skill 根，不是相对用户项目。

先看 `status` 和描述，再读取一到两个相关结果。精确 ID 优先；没有结果时改用更具体的品牌 ID 或中英文关键词，不递归读取全部正文。

- `bundled-reference`：本地有正文，但不保证配套脚本、外部服务或所有依赖已经可用。
- `external-reference`：只有来源介绍或目录条目，不能代替实际工作流，不自动安装。

检索只读本地资源，不下载、不上传、不执行条目，也不修改文件。统计的目录桩比例以全部有效资源为分母；需要判断功能技能的可用性时，另看 `skill` 与 `external-reference` 的计数。

Python 不可用时，用文件检索定位已知 ID，或在对应类型的 `DESIGN.md`、`SKILL.md`、JSON 中搜索关键词，再读单个结果；无需为查资料安装第三方依赖。

## 常用品牌入口

以下 ID 与实际目录一致；它们是整理后的参考，不是品牌官方最新规范。

| ID | 设计定义 |
| --- | --- |
| `apple` | [Apple](library/design-systems/apple/DESIGN.md) |
| `linear-app` | [Linear](library/design-systems/linear-app/DESIGN.md) |
| `material` | [Material](library/design-systems/material/DESIGN.md) |

其他品牌通过检索选择，不用展示名推测文件夹名。

## 研究资料

研究原应用实现或维护本 Skill 时才读取[上游提示词来源](upstream/prompt-stack.md)与[运行适配说明](upstream/agent-runtime.md)。日常设计使用场景指引与共享基础流程，不从原应用源码推导当前环境的权限和工具。
