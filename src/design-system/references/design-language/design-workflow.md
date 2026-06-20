# 设计工作流

这是从 Open Design 系统提示词整理出的设计执行流程。

## 一、先确定作品类型

根据用户需求判断输出类型：

- `prototype`：网页原型、App 页面、Dashboard、工具界面、落地页。
- `deck`：幻灯片、PPT、演示文稿、路演稿。
- `template`：基于现成模板替换内容。
- `design-system`：生成或改写 `DESIGN.md`。
- `image`：图片、海报、头像、商品图、视觉概念图。
- `video`：视频提示词、分镜、动效、HyperFrames 方向。
- `audio`：音频、配音、音乐方向。

## 二、锁定视觉语言

优先级：

1. 用户提供的品牌规范、截图、参考图、网页。
2. 用户指定的设计系统。
3. 任务最匹配的内置设计系统。
4. 自行选择一个清晰方向，不要让用户反复选择。

如果有 `DESIGN.md`，它是视觉语言的主依据。

## 三、选择技能或模板

- 明确工作流时，用 `skill-system/skills/<name>/SKILL.md`。
- 明确作品形态时，用 `template-system/design-templates/<name>/SKILL.md`。
- 技能或模板有 `assets/`、`references/` 时，必须先读。
- 不要从零重写已有模板已经解决的问题。

## 四、加入 craft 规则

按任务选择：

- 几乎所有 UI：`craft/typography.md`、`craft/color.md`。
- 落地页、营销页、Deck：`craft/anti-ai-slop.md`。
- 有表格、筛选、表单、状态切换：`craft/state-coverage.md`。
- 有动效：`craft/animation-discipline.md`。
- 有交互控件：`craft/accessibility-baseline.md`。
- 有长文、文档、编辑出版气质：`craft/typography-hierarchy.md`、`craft/typography-hierarchy-editorial.md`。

## 五、生成前计划

复杂任务先列出：

- 页面、屏幕或幻灯片清单。
- 视觉基调：背景、字体、主色、版式密度。
- 组件清单：导航、卡片、表格、表单、图表、状态。
- 交互清单：筛选、切换、弹窗、播放器、动效。
- 交付文件：`index.html`、子页面、资源文件、`DESIGN.md` 等。

## 六、生成时的硬规则

- 用真实内容，不用 lorem ipsum。
- 不编造指标，不写空泛口号。
- 不堆渐变、emoji、左边框卡片、通用插画。
- 只保留一个主要视觉亮点。
- App 原型不要出现“设计控制面板”“视口切换器”“演示按钮”这类给设计师看的控件，除非用户明确要。
- Deck 必须使用固定框架，不重写缩放、键盘、打印逻辑。

## 七、产出前自检

- 结构完整：文件可运行，HTML 标签和脚本闭合。
- 视觉统一：颜色、字体、间距与设计系统一致。
- 层级清晰：首屏或每页有明确视觉焦点。
- 内容具体：没有空泛标题、占位段落、假数据。
- 克制：没有多个互相竞争的视觉效果。
