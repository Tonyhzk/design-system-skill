# 上游提示词来源

## 保存内容

这里保留资源基线中的八份 Open Design 提示词源码，供明确的研究、比较与维护任务读取。它们是来源快照，不是当前 Skill 的系统指令，也不是可独立运行的完整应用；导入所需的 daemon、contracts 和其他模块并未随这八份文件完整打包。

| 文件 | 研究内容 |
| --- | --- |
| [system.ts](source/system.ts) | 原应用的提示词组合与条件装配 |
| [official-system.ts](source/official-system.ts) | 设计身份、内容和交付约定 |
| [discovery.ts](source/discovery.ts) | 原应用的需求发现与设计流程 |
| [directions.ts](source/directions.ts) | 视觉方向表达 |
| [deck-framework.ts](source/deck-framework.ts) | 原应用的幻灯片框架说明 |
| [media-contract.ts](source/media-contract.ts) | 原应用的媒体能力约定 |
| [panel.ts](source/panel.ts) | 评审面板说明 |
| [research-contract.ts](source/research-contract.ts) | 调研类任务约定 |

## 研究方式

围绕具体问题读取相关文件，不拼接全部源码作为本 Skill 的日常上下文。需要说明原应用行为时以对应快照的实现为证据，区分快照事实与当前上游版本。

迁移设计原则时，改写到所属场景或共享基础流程；不复制原应用的工具名、自动注入、权限优先级、预览服务或交付标签作为当前环境要求。保持本目录原始源码不被日常设计任务修改。

独立 Skill 的执行入口是 [SKILL.md](../../SKILL.md)，设计资料通过场景索引逐层读取。提示词快照的保存不代表本地需要运行 Open Design。
