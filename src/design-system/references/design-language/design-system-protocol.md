# DESIGN.md 设计系统规范

`DESIGN.md` 用来定义品牌视觉语言，是本技能生成界面、幻灯片、海报和模板时的主要依据。

## 读取顺序

1. 用户提供品牌规范、截图、参考图或网页时，优先按用户素材提取视觉语言。
2. 用户指定内置设计系统时，读取 `design-systems/<id>/DESIGN.md`。
3. 设计系统包含 `USAGE.md`、`tokens.css`、`components.html`、`components.manifest.json`、`manifest.json` 时，一并读取。
4. 需要多语言设计说明时，按任务语言选择 `DESIGN-<locale>.md`。
5. 没有合适品牌时，选择最贴合任务气质的内置设计系统，不反复让用户选择。

## 九段结构

生成或改写 `DESIGN.md` 时使用以下结构：

1. 品牌定位：产品气质、适用场景、用户感受。
2. 色彩系统：主色、中性色、语义色、背景色。
3. 字体系统：字体族、字号、字重、行高、数字样式。
4. 间距和布局：栅格、容器宽度、留白密度、响应式规则。
5. 组件风格：按钮、卡片、导航、表单、表格、弹窗。
6. 图像和图标：图片风格、插画边界、图标线性或面性规则。
7. 动效语言：节奏、缓动、进入退出、禁止使用的动效。
8. 内容语气：标题、按钮、状态、错误提示的写法。
9. 禁止事项：不符合品牌的颜色、样式、装饰和交互。

## 使用规则

- `DESIGN.md` 决定视觉语言，`craft/*.md` 决定通用设计质量，两者同时存在时都要遵守。
- `tokens.css` 是可直接使用的变量来源，优先使用已有变量，不重新发明颜色和间距。
- `components.html` 是组件观感参考，不要逐字照搬页面内容。
- `manifest.json` 和 `components.manifest.json` 用于快速理解设计系统资源结构。
- 设计输出必须体现所选设计系统的主色、字体、密度和组件气质。

## 选择建议

- 极简产品、系统设置、设备界面：优先 Apple、Linear、Notion。
- AI、开发者工具、研究工具：优先 OpenAI、Claude、Vercel、GitHub、Linear。
- 企业后台、数据平台：优先 Material、Atlassian、IBM、Salesforce。
- 奢侈品、汽车、视觉海报：优先 Bugatti、Porsche、Nike、Moncler 等强品牌系统。
- 餐饮、零售、生活方式：优先 Starbucks、IKEA、Patagonia 等消费品牌系统。
