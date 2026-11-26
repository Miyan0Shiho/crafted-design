# 研究要求到执行的追踪

整理自本组历史设计研究与使用反馈；原始私人讨论不随包分发。U 为用户要求，E 为来源事实，I 为判断，P 为方法提案，V 为待验证。当前方法是 P，其稳定效果是 V；研究背景与四十项历史来源见 evidence。

## 用户要求

| 要求 | 执行动作与证据位置 |
|---|---|
| U01 首次交付减少 AI 味 | design-search 比较真实结构，critique-and-learning 要求内部修正后交付 |
| U02 整页漂亮不能代替组件本体 | object-construction 独立样件、实际尺寸与细节 |
| U03 每个可见组件经过专门处理 | design-search 家族规则，composition-and-content 落实基础控件和辅助操作 |
| U04 核心组件需要全新表达 | object-construction 从对象关系创造结构与行为，识别换皮 |
| U05 质感和细腻工艺 | object-construction 检查本体、动态与环境，critique-and-learning 分项举证 |
| U06 核心对象保持表达开放 | 根据具体项目独立设计时间、并行、进入与返回，不默认套用既有形态 |
| U07 愿意投入时间与复杂技术 | models-and-measurement 和 implementation-and-input 按目标深入实现 |
| U08 技术、数学、性能分别考虑 | models-and-measurement 各留机制、模型与测量证据 |
| U09 研究不限于组件工艺 | 下表十二领域覆盖完整体验与演进 |
| U10 原型看大概，正式开发需打磨测试 | implementation-and-input 明确模拟，补齐边界、设备和负载 |
| U11 讨论和后续研究持续落档 | evidence 保留来源边界，critique-and-learning 记录发现、规则与结果 |
| U12 文字、组件、图片、特效、小图标组成界面 | composition-and-content 分配任务并共同构图，不机械凑数 |
| U13 尽量减少描述性文字 | composition-and-content 全状态删、改名、直接表达和按需说明 |
| U14 不接受圆弧框、椭圆框与线的拼装样件 | object-construction 结构退回条件，SVG 和复杂效果不冒充原创 |
| U15 初稿可以完全推倒重写 | 从研究、要求和执行结果重建入口与方法，旧稿仅核对遗漏 |
| U16 审美判断与风格化 | taste-and-style 观看参考、选择气质、生成语法与样张比较；design-search 结构粗样，critique-and-learning 分寸复核 |

U12—U15 是后续反馈登记。U14 针对收到的样件问题，不禁止所有曲线与容器；U15 不意味着删除研究原档案或用户历史资料。

## 十二领域

| 研究领域 | 执行位置与核查对象 |
|---|---|
| 产品与使用情境 | design-search：人、任务、注意条件和真实材料 |
| 信息架构与完整流程 | design-search、implementation-and-input：进入、判断、结束、接续 |
| 艺术指导与视觉身份 | design-search：参考转译、生成规则与家族 |
| 构图与视觉节奏 | design-search、composition-and-content：尺度、密度、留白、字图与焦点 |
| 字体、内容与表达 | composition-and-content：中文、数字、图片、图标与减文 |
| 组件形态与工艺 | object-construction：本体、表面、细节和环境 |
| 交互与时间体验 | object-construction、implementation-and-input：连续、中断、恢复 |
| 数据与空间表达 | design-search、models-and-measurement：抽象、编码、映射与误读 |
| 设备与使用能力 | implementation-and-input：窄屏、缩放、输入与语义 |
| 技术、数学与性能 | models-and-measurement：机制、模型、不变量、负载及收益 |
| 设计系统与演进 | design-search、critique-and-learning：规则、理由、例外和新增功能 |
| 创作、评审与 AI 方法 | design-search、critique-and-learning：探索、实际评审、回退及对照 |

## 十四专题与来源链

| 专题 | 原档案来源 | 当前动作与位置 |
|---|---|---|
| R01 形态语法 | S26 | design-search：主组件、辅助操作、真实内容组成同源家族 |
| R02 参考转译 | S18、S24 | design-search：观察、机制、转译、不适用处与结构粗样；taste-and-style：观看顺序与气质选择 |
| R03 分层验证 | S21、S27 | design-search：区分任务、抽象、编码与实现错误 |
| R04 感受与任务 | S19、S20、S38 | critique-and-learning：偏好、辨识、操作与干扰分别记录；taste-and-style：气质适合度与分寸 |
| R05 中文参与结构 | S23 | composition-and-content：中文、混排、回退与加载 |
| R06 几何表面行为 | S09、S15—S17 | object-construction：共同机制、细节与可操作循环 |
| R07 数学控制 | S09、S13—S14 | models-and-measurement：参数、单位、边界、不变量和实验 |
| R08 连续与中断 | S10—S11、S28—S29 | object-construction：稳定身份、重定向、取消和反向 |
| R09 数据时间误读 | 项目时间规则、研究判断 | design-search：发生、获知、未知与关系 |
| R10 语义和输入 | S33—S35 | implementation-and-input：视觉、命中、焦点、语义、业务同步 |
| R11 性能证据 | S11、S31—S32、S37 | models-and-measurement：负载、分布、瓶颈和前后对照 |
| R12 系统演进 | S36 | design-search：生成规则、理由与例外，不止 token 值 |
| R13 首版评审 | S08、S25 | critique-and-learning：实际首版、中间版本、缺陷和外部反馈；taste-and-style：风格样张与反馈积累 |
| R14 多方向防固着 | S40 | design-search、critique-and-learning：同内容多结构；迁移效果待验 |

S01—S08、S25、S39 提供 AI 工作方法的研究背景；S12 提供同一活动多种呈现的线索；S22、S30 补充真实使用评估与视觉分析。全部四十项与原始阅读边界保存在 evidence。

本轮重构不等于重新检索或复现外部来源。需要当前接口、标准或性能结论时再读适用官方资料并记录版本。新增发现须带执行动作、适用边界及验证方法，不为凑数收录。

## 2026-11-20 语料与反默认材料

下列是历史本地语料的采用位置；快照不随公开包分发，获取方式见 component-corpus。它们是零件库存与检查表，不改变上面 U/E/I/P/V 的划分，也不构成新的效果证据（阅读边界见 evidence 12.7）。

| 材料 | 执行位置 |
|---|---|
| 1,908 条组件/效果索引、36 个 agent 零件 | component-corpus：先定结构再取件；object-construction 借 motif 检查状态面的构造 |
| 历史视觉清单（不随包分发）；公开包使用 visual-quality | critique-and-learning 的三档门槛；taste-and-style 第 6 节地板 |
| 约 60 个参考站 | design-search 的参考提取；taste-and-style 第 1 节观看顺序 |
| 84 个 DESIGN.md（6 个样本） | design-search 艺术指导的成文结构；只学结构，不搬品牌身份 |
| 小红书、B 站调研 | 中文社区的口味线索，不作规范，也不作为效果证据 |
