# Design System Skill

将 Open Design 的设计知识整理为一个独立 Skill。通过 **场景索引 → 具体设计指引 → 必要参考资源**，帮助代码 Agent 设计和改造真实程序界面，也支持网站、演示文稿、品牌规范、平面作品与媒体提示词。

不需要启动 Open Design 应用。设计资料在本地；浏览器预览、在线字体、媒体生成等能力是否可用，取决于实际环境与授权。

## 怎样使用

直接描述作品、现有项目和目标，例如：

- “优化这个 React 后台的筛选区和表格，保留现有组件库与接口。”
- “根据这份品牌资料设计产品官网，先给出首页方案。”
- “评审这张移动 App 截图，只列问题，不修改代码。”
- “把这份报告做成 12 页 HTML 演示，数据只使用原文。”

技能先确定场景，再读取对应目录的索引和具体设计指引，不要求模型预读整套资料。

## 场景分类

| 场景 | 主要目标 |
| --- | --- |
| [产品界面](src/design-system/scenarios/product-ui/INDEX.md) | 后台、Dashboard、移动 App、表单与组件 |
| [网站](src/design-system/scenarios/websites/INDEX.md) | 官网、落地页、内容站与文档站 |
| [演示文稿](src/design-system/scenarios/presentations/INDEX.md) | 叙事、汇报、数据表达与 HTML Deck |
| [品牌系统](src/design-system/scenarios/brand-systems/INDEX.md) | 提取、创建和更新设计规范 |
| [平面设计](src/design-system/scenarios/graphic-design/INDEX.md) | 海报、社交卡片、信息图与图解 |
| [媒体](src/design-system/scenarios/media/INDEX.md) | 图片、视频、音频的创作方案与提示词 |

分类依据是交付物与用户目标，而不是文件格式或技术栈。“改后台”和“新建后台”进入同一场景；新建、改造和评审使用共享流程。

例如“优化已有后台”的读取路径是：

```text
SKILL.md
└── scenarios/product-ui/INDEX.md
    ├── dashboard.md                       具体设计方法
    └── references/foundations/            现有项目实施与检查
        └── references/library/           按需选择设计语言、规则和示例
```

上图表示读取关系，不是文件嵌套位置。完整分类依据见[架构说明](0_Doc/architecture.md)。

## 内置资源

当前检索统计包含 518 个资源条目：

| 类型 | 数量 |
| --- | ---: |
| 设计系统 | 150 |
| [功能技能参考与完整用途目录](src/design-system/references/library/skills/README.md) | 155 |
| 设计模板 | 109 |
| 图片提示词 | 46 |
| 视频提示词 | 58 |

其中 86 个功能技能条目只有外部来源介绍，**不是已安装、可执行的完整技能**。检索结果通过 `external-reference` 标明；其余 `bundled-reference` 仅说明本地有正文，也不代表外部工具与脚本依赖已经安装。

原始资源由多个场景共享，不重复复制。品牌库是 Open Design 整理的参考，不是各品牌官方最新版规范；模板预览、在线字体和远程图片也不等于已随包提供的离线资产。

## 资源检索

需要查找品牌或长尾参考时，可使用无第三方依赖的 Python 3 脚本：

```bash
python3 src/design-system/scripts/resource_catalog.py search "后台" --kind template
python3 src/design-system/scripts/resource_catalog.py search "linear-app" --kind design-system --json
python3 src/design-system/scripts/resource_catalog.py search "海报" --kind image --limit 3
python3 src/design-system/scripts/resource_catalog.py stats --json
```

脚本可通过绝对路径从其他工作目录运行；结果路径相对 Skill 根目录。它只读取本地元数据，不下载、安装、上传或执行条目。没有 Python 时也可以按[共享资源索引](src/design-system/references/resource-index.md)直接检索文件。

## 安装

将 `src/design-system/` **整体**软链接或复制到所用 Agent 的 skills 目录，不能只复制 `SKILL.md`。软链接适合跟随源码更新，复制安装需要在更新后重新同步。

在本仓库根目录执行，先把 `<skills目录>` 替换为实际安装目录，并确认目标 `design-system` 尚不存在：

```bash
ln -s "$(pwd)/src/design-system" "<skills目录>/design-system"
```

已有安装时先确认它是软链接还是独立副本及有无自定义改动，不直接覆盖。技能不会自动修改其他安装位置。

## 源码组织

```text
src/design-system/
├── SKILL.md
├── scenarios/                 # 六类场景；INDEX.md → 具体设计指引
├── references/
│   ├── resource-index.md      # 跨场景资源查找
│   ├── foundations/           # 共享设计、实施、评审和使用规范
│   ├── library/               # 设计系统、craft、技能、模板、媒体提示词
│   └── upstream/              # 原应用提示词快照与研究说明
└── scripts/resource_catalog.py
```

## 检查与维护

在仓库根目录执行：

```bash
PYTHONDONTWRITEBYTECODE=1 python3 -m unittest discover -s tests
```

测试检查资源检索、参数与路径边界、场景注册、指引可达性、Markdown 结构和自有指引的本地链接。它们不声称每个上游示例都经过浏览器运行验证；实际设计交付仍按具体场景检查。

当前资源可对应到 Open Design `0.11.0` 的重建基线；收藏项目已更新到当次获取的 `main`，版本 `0.27.2`。本项目保留原始资产，独立重组使用方式并选择适用的上游原则，**不声称已全量同步所有上游提交**。详细证据、选取记录与参考保存位置见[上游记录](0_Doc/upstream-sync.md)。

## 来源与许可

资源来源于 Open Design，按独立 Skill 的使用方式重组。项目采用 Apache License 2.0；资源中单独声明的 MIT、CC-BY 等许可证继续适用，使用具体资产时保留其许可与必要署名。
