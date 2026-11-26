# 研究依据与阅读边界

保留《00-前端设计研究总档案.md》0.1 的来源登记。以下为历史证据，不因本轮重构而成为新的阅读、复现或效果验证。当前方法是研究转译提案，其稳定效果仍需同题作品验证。

## 12. 来源登记与阅读边界

以下 40 项均在 2026-11-13 检索或打开核查。E 仅指下列“采用内容”获得相应来源支持；P/V 仍需本项目验证。网页和默认分支可能更新；除有版本号的标准报告外，本轮没有固定源码提交，也没有下载运行这些设计 Skill。

### 12.1 设计 Skill 与 AI 工作方法

| 编号 | 原始来源 | 采用内容 / 阅读边界 |
|---|---|---|
| S01 | Anthropic：[frontend-design / SKILL.md](https://raw.githubusercontent.com/anthropics/skills/main/skills/frontend-design/SKILL.md) | 主题、视觉选择与默认趋同；读取当前公开文本，非效果复现 |
| S02 | OpenAI：[Frontend App Builder](https://github.com/openai/plugins/blob/main/plugins/build-web-apps/skills/frontend-app-builder/SKILL.md) | 概念、系统提取、实现保真；查阅正文相关段落，未运行 |
| S03 | pbakaus：[Impeccable](https://github.com/pbakaus/impeccable) | 定向设计命令、评审与检查机制；README，不代表全源码审计或效果排名 |
| S04 | Leonxlnx：[Taste Skill](https://github.com/Leonxlnx/taste-skill) | 公司网站分类、逐屏计划与检查；README，未验证运行或效果 |
| S05 | nextlevelbuilder：[UI UX Pro Max](https://github.com/nextlevelbuilder/ui-ux-pro-max-skill) | 检索与设计系统组织；README，未核查全部数据库或执行生成器 |
| S06 | Vercel：[Web Interface Guidelines](https://vercel.com/design/guidelines) | 交互与界面细节检查词汇；项目实践建议，不能代替标准逐项核对 |
| S07 | OpenAI：[Designing delightful frontends with GPT-5.4](https://developers.openai.com/blog/designing-delightful-frontends-with-gpt-5-4) | 真实内容、明确约束与参考输入；官方实践文章，不构成本项目效果保证 |
| S08 | Anthropic：[Harness design for long-running application development](https://www.anthropic.com/research/harness-design-long-running-apps) | 自评偏差、评审标准、反馈与中间版本；作者实验报告，未复现实验 |
| S25 | Emil Kowalski：[Agents with Taste](https://emilkowal.ski/ui/agents-with-taste) | 用理由、示例和具体规则表达品味；个人实践，具体数值不作为通用标准 |
| S39 | Anthropic：[Improving frontend design through Skills](https://claude.com/resources/articles/improving-frontend-design-through-skills) | 默认趋同与定向指导的历史说明；2025 年文章，与当前文本分别看待，不照搬字体禁用清单 |

S39 是此前讨论的来源之一，本轮补做核查。其对默认趋同的解释是作者提出的机制说明；本文没有独立分析模型训练分布来验证这一因果解释。

### 12.2 组件制作、数学与实现手段

| 编号 | 原始来源 | 采用内容 / 阅读边界 |
|---|---|---|
| S09 | Robb Böhnke / Linear：[A Linear spin on Liquid Glass](https://linear.app/now/linear-liquid-glass) | 定制形状、距离场、法线与材质的联系；作者实现笔记，不是本项目复现 |
| S10 | Emil Kowalski：[Building a toast component](https://emilkowal.ski/ui/building-a-toast-component) | Sonner 的连续重排和手势细节；作者制作过程，本轮未操作演示 |
| S11 | Emil Kowalski：[Building a drawer component](https://emilkowal.ski/ui/building-a-drawer-component) | Vaul 的速度、阻力、滚动衔接及样式计算问题；实例经验，不泛化为所有实现 |
| S12 | Apple：[Displaying live data with Live Activities](https://developer.apple.com/documentation/ActivityKit/displaying-live-data-with-live-activities) · [Markdown 正文](https://developer.apple.com/documentation/activitykit/displaying-live-data-with-live-activities.md) | 同一活动的多种呈现；通过官方 Markdown 读取，平台行为不直接映射网页 |
| S13 | Motion：[React transitions](https://motion.dev/docs/react-transitions) | 弹簧、惯性与速度配置区别；官方文档，具体接口随版本变化 |
| S14 | D3：[d3-quadtree](https://d3js.org/d3-quadtree) | 二维索引、邻近查询与点位更新约束；文档能力，不是本项目性能结果 |
| S15 | MDN：[SVG path](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Element/path) | 自定义路径这一实现入口；不据此声称任意复杂形变都能低成本执行 |
| S16 | Emil Kowalski：[The Magic of Clip Path](https://emilkowal.ski/ui/the-magic-of-clip-path) | 裁切与显露的构造案例；不同形状与浏览器的性能仍须测量 |
| S17 | Rive：[State Machine Overview](https://rive.app/docs/editor/state-machine/state-machine) | 状态、转移、输入与动画连接；能力示例，不预选 Rive 为技术栈 |

### 12.3 完整体验、艺术指导与感知

| 编号 | 原始来源 | 采用内容 / 阅读边界 |
|---|---|---|
| S18 | Design Council：[Framework for Innovation](https://www.designcouncil.org.uk/resources/framework-for-innovation/) | 发散、收敛和迭代的过程框架；不是规定产量的流水线 |
| S19 | Google Design：[Expressive Design: Google's UX Research](https://design.google/library/expressive-material-design-google-research) | 多方法研究情绪、注意与使用；官方综合文章，不将最大个案改善量当作整体效果 |
| S20 | Google Research：[Usability Hasn't Peaked](https://research.google/pubs/usability-hasnt-peaked-exploring-how-expressive-design-overcomes-the-usability-plateau/) | 48 人、10 应用研究摘要；本文所述 33%/20% 来源于摘要，未复核原始数据 |
| S21 | GOV.UK：[Map and understand a user's whole problem](https://www.gov.uk/service-manual/design/map-a-users-whole-problem) | 以完整任务理解服务；迁移到工作界面需结合实际流程 |
| S22 | W3C WAI：[Involving Users in Evaluating Web Accessibility](https://www.w3.org/WAI/test-evaluate/involving-users/) | 在评估中结合真实用户与标准检查；本轮没有招募受测者 |
| S23 | W3C：[Requirements for Chinese Text Layout](https://www.w3.org/TR/clreq/) | 中文编排研究入口；访问页标注 2026-11-04 Group Note Draft，不等于浏览器实现保证 |
| S24 | Karri Saarinen / Linear：[Design is more than code](https://linear.app/now/design-is-more-than-code) | 工具约束与发散思考的关系；设计观点文章，不是比较实验 |
| S26 | Pentagram：[MIT Media Lab](https://www.pentagram.com/work/mit-media-lab) | 共同网格扩展身份的案例；采用项目说明，未做完整视觉资产量测 |
| S27 | Tamara Munzner：[A Nested Model for Visualization Design and Validation](https://www.cs.ubc.ca/labs/imager/tr/2009/NestedModel/) | 四层模型与层次对应的验证；读取作者页面摘要，未声称已精读全文 |
| S28 | Mike Bostock：[Object Constancy](https://bost.ocks.org/mike/constancy/) | 用稳定身份追踪对象变化；作者实例说明，不是本项目用户研究 |
| S29 | Heer & Robertson：[Animated Transitions in Statistical Data Graphics](https://idl.uw.edu/papers/animated-transitions) | 转换分类、分阶段变化与实验线索；读取作者实验室摘要和说明，未复核全部实验 |
| S30 | Kelley Gordon / NN/G：[5 Principles of Visual Design in UX](https://www.nngroup.com/articles/principles-visual-design/) | 尺度、层级、平衡、对比和组织的分析词汇；专业指导，不是单一风格方案 |
| S38 | Kate Moran / NN/G：[The Aesthetic-Usability Effect](https://www.nngroup.com/articles/aesthetic-usability-effect/) | 视觉好感可能掩盖操作问题的评估提醒；采用作者的实践讨论，未直接核查其转述的早期原研究 |
| S40 | Dow 等 / Stanford：[Parallel Prototyping Leads to Better Design Results, More Divergence, and Increased Self-Efficacy](https://hci.stanford.edu/publications/2010/parallel-prototyping/ParallelPrototyping2010-final.pdf) | 2010 年图形网页广告实验的摘要与引言；参与者、任务和媒介均不同于 AI 前端生成，迁移效果待验 |

### 12.4 标准、性能与长期系统

| 编号 | 原始来源 | 采用内容 / 阅读边界 |
|---|---|---|
| S31 | Paul Lewis / web.dev：[Rendering performance](https://web.dev/articles/rendering-performance) | 浏览器渲染链路与运行时响应；文档解释，不是当前产品测量 |
| S32 | web.dev：[Interaction to Next Paint](https://web.dev/articles/inp) | INP 的覆盖范围、现场分位与阈值；不能替代连续手势和业务完成时间 |
| S33 | W3C：[WCAG 2.2](https://www.w3.org/TR/WCAG22/) | 拖动替代、目标尺寸、键盘和焦点等要求；本轮核查相关条款，不声称本项目通过完整符合性评估 |
| S34 | W3C WAI：[ARIA Authoring Practices Guide](https://www.w3.org/WAI/ARIA/apg/) | 模式、语义和键盘实践；实践指南与规范性要求分别看待 |
| S35 | MDN：[prefers-reduced-motion](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/At-rules/@media/prefers-reduced-motion) | 识别减少动态效果偏好；产品如何替代动效仍须设计 |
| S36 | DTCG：[Design Tokens Format Module 2025.10](https://www.designtokens.org/tr/2025.10/format/) | 稳定社区组报告中的交换格式；不是 W3C Recommendation。先前打开的 drafts/format 预览页不作为实施依据 |
| S37 | Chrome Developers：[Analyze runtime performance](https://developer.chrome.com/docs/devtools/performance) | 录制与分析运行时性能的官方入口；本轮未对原型录制 trace |

### 12.5 此前资料的复核修正

- 此前的比较表属于方法调研，不能称为这些 Skill 的同题效果实测；源码层面的描述也需按实际阅读范围缩小为具体文档、README 或相关正文。
- Sonner、Vaul 可作工艺研究，不能仅凭它们的流畅表现证明满足原创形态要求。
- 距离场、物理弹簧、空间索引分别解释某些机制，不能以技术名称替代设计证据。
- “后续版本总更好”不成立；保留中间版本和回退依据。
- 更早官方文章中的特定字体、背景与风格建议具有上下文，不做永久禁令；当前设计指导的变化本身说明规则需要更新。
- 本轮修正 DTCG 的检索路径，采用固定版本稳定报告；预览草案单独标识，避免混淆。

### 12.6 2026-11-15 补充阅读：Taste Skill 系列

为「审美判断与风格化」的补充而阅读 Leonxlnx 的公开正文，与 12.1 的 S04 分开登记，不计入前述 40 项。

| 来源 | 本轮观察 | 采用方式 |
|---|---|---|
| [Taste Skill 当前正文，标注 2.5.1](https://raw.githubusercontent.com/Leonxlnx/taste-skill/main/skills/taste-skill/SKILL.md) | 把网站类型、材料、布局、运动与浏览器检查联系起来；同时强制逐屏布局、抽取预设和特定视觉规则 | 借鉴具体决策与实际检查的连接；版式与材料仍按当前任务选择 |
| [Taste Skill v1](https://github.com/Leonxlnx/taste-skill-classics/blob/main/skills/taste-skill-v1/SKILL.md) | 用变化、运动、密度三个轴表达倾向，并给出字体、布局与状态处理 | 把抽象形容词转成可观察的选择；轴由情境决定，具体数值与禁用清单不作通用标准 |
| [Minimalist](https://github.com/Leonxlnx/taste-skill-classics/blob/main/skills/minimalist-skill/SKILL.md) 与 [Brutalist](https://github.com/Leonxlnx/taste-skill-classics/blob/main/skills/brutalist-skill/SKILL.md) | 用连贯的字形、尺度、颜色、边界和材料规则形成可辨识气质 | 学习风格内部的关联；字体、色值与题材继续为当前任务设计 |

阅读边界：仅上述默认分支与 classics 仓库的正文；未安装、未运行其工具或脚本，也未做同题效果比较。默认分支会变化，以上描述对应当次阅读。由此形成的方法（taste-and-style）属于 P 提案，其审美效果是 V，须通过实际作品与用户反馈验证。

### 12.7 2026-11-20 语料与反默认检索

为建立可检索的零件库与交付检查表而做的一轮公开检索。只登记来源与边界，未做同题效果比较。

| 来源 | 观察 | 采用内容与边界 |
|---|---|---|
| [ai-design-tells](https://pypi.org/project/ai-design-tells/)（PyPI v0.4.0） | 27 条 tell，8 个族，带权重与修法；同一页面只改带 tell 的选择，Tell Score 从 77 降到 0 | 采用其分类与权重作为检查表；单一案例、作者自建评分，不能当作独立验证的效果证据 |
| [vibecoded-design-tells](https://github.com/JCarterJohnson/vibecoded-design-tells)（MIT） | Reddit 扫描 46,971 帖命中、3,033 条评论的提及排行 | 采用相对排序；作者明确说明百分比不是精确值，本文不引用为发生率 |
| [Nutlope/hallmark](https://github.com/Nutlope/hallmark)（MIT） | Floor / Reflex / Finish 三层门槛与 8 宽度巡检脚本 | 采用三档结构；星数与脚本行为为当次页面信息，未运行其工具 |
| [VoltAgent/awesome-design-md](https://github.com/VoltAgent/awesome-design-md)（MIT） | 84 个站点的 DESIGN.md，存 6 个样本 | 采用其文件结构作为艺术指导的书写参照；第三方从线上站点提取，可能与现站有差异，不搬品牌身份 |
| [Beautiful UI](https://www.beautifului.dev/) | thinking、streaming、approvals、diffs 等 AI 原生状态零件，MIT | 记入参考名录；未收录源码，未安装运行 |
| [腾讯云社区《Vibe coding 正在杀死前端？》](https://cloud.tencent.com.cn/developer/article/2680453) | YC 内部评审的现场观察：悬停让文字变淡、按钮追鼠标 | 作为现象线索，不是统计数据 |
| 小红书 190 条笔记、B 站 104 条视频（2026-11-20 抓取） | 中文社区以「去文字味、去 PPT 味」为主，前端味占少数 | 只作口味线索；笔记内的星数未经核实，轮播图与字幕未存档 |
| 约 60 个参考站（经 design-inspiration.md 汇总） | 按用途分组：画廊、后台流程、组件细节、配色字体 | 作为选参考的入口；站点可用性会变，引用时记访问日期 |

阅读边界：以上均为公开页面或 API 当次抓取，未安装、未运行其检查器，也未做同题作品比较；语料中的组件源码按上游原样保留，许可见各库 README。趋势类结论（星数、排行）只对应抓取日。

