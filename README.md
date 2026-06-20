# Design System Skill

基于开源项目 [Open Design](https://github.com/nexu-io/open-design) 改造而来的本地优先设计系统技能，封装为可独立分发的 Claude Code Skill。

## 项目简介

本仓库把 Open Design 的设计能力整理为一个独立 Skill，按使用目的重新组织资源结构，不再依赖原仓库整包。技能内置系统提示词分层、完整 DESIGN.md 设计系统库、功能型技能、可渲染设计模板和 craft 规则，支持从设计语言选择到最终文件产出的全流程。

Open Design 是开源的 Claude Design 替代方案，官网 https://open-design.ai/。本仓库从其源码中提取设计能力，重组为单一 Skill 便于在 Claude Code 中即装即用。

核心定位：

- **HTML 是工具，不是固定媒介** — 做幻灯片时像幻灯片设计师，做 App 时像产品设计师，做海报时像视觉设计师
- **本地优先** — 所有资源内置，不依赖外部服务或在线 API
- **设计系统驱动** — 优先套用已有 DESIGN.md，不从零随意编视觉风格
- **可即用产出** — 输出可直接预览、复制、运行或继续编辑的文件

## 主要能力

- 生成 HTML 设计稿、网页原型、落地页、控制台、Dashboard、App 界面
- 生成幻灯片、Deck、PPT 风格网页演示
- 建立或套用品牌设计系统、视觉语言、组件规范
- 内置 150+ 品牌设计系统（Apple、Notion、Linear、OpenAI、Claude、Material、Stripe、Vercel、Spotify、Airbnb 等）
- 内置 30+ 功能型技能（UI/UX 设计、数据报告、营销心理、设计简报、设计评审等）
- 内置可渲染设计模板库（落地页、仪表盘、周报、线框图等）
- 生成图片、视频、音频方向或视觉概念提示词
- 内置 craft 通用设计质量规则（排版、色彩、动画、无障碍、状态覆盖等）

## 与上游 Open Design 的关系

- **资源来源**：基于 Open Design 项目整理、重组、精简而来
- **结构变化**：未整包搬运原仓库，而是按使用目的重组为 system-prompts、design-language、skill-system、template-system、prompt-templates、agent-runtime 六大模块
- **独立性**：本仓库不依赖原仓库运行，所有必要资源已内置在 `src/design-system/references/` 中
- **改造目的**：把分散的设计能力收敛为单一 Skill，便于在 Claude Code 中即装即用

## 项目结构

```
design-system-skill/
├── src/
│   └── design-system/              # 技能源码目录
│       ├── SKILL.md                # 技能入口
│       └── references/             # 详细资源
│           ├── resource-index.md   # 资源总索引（先读它）
│           ├── system-prompts/     # 系统提示词分层与源码
│           ├── design-language/    # 设计语言、DESIGN.md 库、craft 规则
│           │   ├── design-systems/ # 150+ 品牌设计系统
│           │   └── craft/          # 通用设计质量规则
│           ├── skill-system/       # SKILL.md 协议与功能型技能库
│           ├── template-system/    # 设计模板协议与可渲染模板
│           ├── prompt-templates/   # 图片/视频提示词模板
│           └── agent-runtime/      # Agent 适配与运行参考
├── 0_Doc/                          # 项目文档
├── 0_Backup/                       # 备份文件
├── 0_Reference/                    # 参考资料
├── 0_Release/                      # 发布产物
├── 1_Script/                       # 辅助脚本
├── assets/                         # 静态资源
├── .gitignore
├── CLAUDE.md                       # Claude Code 项目配置
├── CHANGELOG.md                    # 更新日志
├── VERSION                         # 当前版本号
├── LICENSE                         # Apache 2.0
└── README.md
```

## 安装使用

### 方式一：软链接（推荐，便于同步更新）

```bash
ln -s $(pwd)/src/design-system ~/.claude/skills/design-system
```

### 方式二：复制安装

```bash
cp -a src/design-system ~/.claude/skills/design-system
```

安装后在 Claude Code 中直接触发设计类任务，技能会按工作流自动加载所需模块。

## 工作流程

1. **判断作品类型** — prototype、deck、template、image、video、audio 或 design-system
2. **读取资源索引** — `references/resource-index.md`，确定本次需要哪些模块
3. **选择设计语言** — 从 `design-language/design-systems/` 中选择对应品牌 DESIGN.md
4. **选择功能技能** — 按任务读取 `skill-system/skills/` 中对应技能
5. **套用设计模板** — 从 `template-system/design-templates/` 选择可渲染模板
6. **提升设计质量** — 按需读取 `design-language/craft/` 中的规则
7. **产出前自检** — 结构完整、视觉统一、内容具体、效果克制、文件可运行

详细工作流程见 [`src/design-system/SKILL.md`](src/design-system/SKILL.md)。

## 设计原则

- 优先使用已有 `DESIGN.md`、技能和模板，不从零随意编视觉风格
- 使用真实、具体的内容，避免空泛指标、占位段落、廉价渐变和通用 emoji 图标
- 每个作品只保留一个主要视觉动作或亮点，不堆装饰
- 产出需要能直接给用户查看、复制、运行或继续编辑

## 配置说明

- `.gitignore` — 通用忽略规则
- `CLAUDE.md` — Claude Code 项目配置
- `VERSION` — 当前版本号
- `CHANGELOG.md` — 更新日志
- `LICENSE` — Apache 2.0

## 致谢

本项目基于开源项目 [Open Design](https://github.com/nexu-io/open-design) 改造整理。感谢原项目提供的设计系统提示词分层、DESIGN.md 规范和设计模板资源。

## 许可证

Apache License 2.0
