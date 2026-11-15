# 新建设计通用流程

## 确定交付

按已选场景明确作品范围、核心用户目标、内容来源、目标设备与运行方式。只有缺项会影响实施时才询问；已经指定内容、风格或技术栈时不重复索取。

已有代码库中的界面工作采用[现有项目改造](existing-project.md)。纯方案请求只输出设计方案；场景指引决定作品形态，不默认把所有交付做成网页。

## 选择设计依据

1. 读取用户提供的参考与品牌资料，再检索本地案例或真实产品参考。记录可见的版式、字体、配色、密度和交互，不凭品牌名称推测细节。
2. 有项目规范时沿用；无规范时按[设计系统使用](design-system.md)选取一个主参考，只采用与任务相关的特征。
3. 需要现成结构时按[模板使用](template-use.md)选择本地示例，复用已解决的结构，不照搬营销文案或演示数据。
4. 用一句话说明选定方向和主要取舍。没有关键分歧就继续，不将每个视觉决定变成确认问题。

## 组织内容

先安排用户完成任务所需的信息与操作，再决定布局。复杂作品列出页面或画面、主要组件、必要素材和交付入口；简单作品直接实现，不强制生成计划文件。

按任务读取相应质量规则：

| 需要解决的问题 | 读取 |
| --- | --- |
| 字体与配色 | [typography](../library/craft/typography.md)、[color](../library/craft/color.md) |
| 控件与键盘操作 | [accessibility-baseline](../library/craft/accessibility-baseline.md) |
| 数据与异常状态 | [state-coverage](../library/craft/state-coverage.md) |
| 表单 | [form-validation](../library/craft/form-validation.md) |
| 模板化装饰 | [anti-ai-slop](../library/craft/anti-ai-slop.md) |
| 动效 | [animation-discipline](../library/craft/animation-discipline.md) |
| 长文与文档 | [typography-hierarchy](../library/craft/typography-hierarchy.md)、[editorial](../library/craft/typography-hierarchy-editorial.md) |
| 双向文字 | [rtl-and-bidi](../library/craft/rtl-and-bidi.md) |

规则只作用于对应内容，不为完成检查清单添加无关功能。

## 实现与检查

- 沿用用户指定的工程、媒介与尺寸。独立网页原型且没有工程约束时才优先自包含 HTML，不另建第二套前端工程。
- 先完成一个可检查的代表性部分，再扩展到授权范围。反复出现的视觉语义使用一致 token，交互控件有真实作用或明确原型边界。
- 用户文件按项目约定命名和保存；只创建交付所需文件，不在 Skill 目录生成作品。
- 按所选场景的检查项与[设计评审](review.md)核对结构、视觉、内容和行为，至少覆盖一个相关边界。
- 使用代码时运行相应检查；能实际渲染时检查布局、字体、素材与主要操作。只能静态检查时明确报告，不把它称为视觉验证。
