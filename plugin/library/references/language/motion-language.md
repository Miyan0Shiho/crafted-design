# 如何描述动效

动效是状态发生变化的过程。先说它让人知道什么，例如动作已经受理、对象移到哪里、两个视图是什么关系，或者哪一刻值得注意。之后描述空间、时间、注意力和控制权。动效还可以表达产品气质，说明出现频率与主任务的关系。 [Apple HIG Motion](https://developer.apple.com/design/human-interface-guidelines/motion.md) · [IBM Carbon Motion](https://www.carbondesignsystem.com/building-blocks/foundations/motion/overview)

## 五层描述

| 层 | 可观察的问题 | 写进简报 |
|---|---|---|
| 意图 intent | 用户需要察觉反馈、变化、去向、原因，还是读懂新的层级？ | “用于确认选中的图片成为详情页主图。图像承担身份连续，背景帮助区分前后” |
| 空间 space | 从哪来、往哪去、相对于谁？哪个边缘、触点或对象保持不动？谁移动、遮挡、缩放、展开或进入镜头？ | “以卡片图像的可见边界为起态，沿短路径扩成首图。保留图像主体，底层列表不随之放大” |
| 时间 time | 何时感觉到输入已收到，何时识别目的地，何时可继续操作，何时完全停止？ | “按下立即改变边界，释放后容器启动。到位前标题可辨，主要动作可用。剩余阴影变化仅负责收尾” |
| 注意力 hierarchy | 这一刻应先看哪一个变化，其他变化是引导、承托还是背景？先后表达什么因果或阅读关系？ | “先建立活动对象的去向，次要说明跟入。底层界面保持稳定，避免同时出现第二个运动焦点” |
| 控制与失效 | 时间由指针、手势、滚动、状态变更或系统时钟推动？快按、反向、中断、请求失败、来源离开视野时怎样继续？ | “拖拽期间由手势直接控制，松手才结算。未越过移除边界时回到原槽位。中途改目标从当前可见姿态继续” |

功能性反馈可以集中在触点或正在处理的对象，表达性运动可以用在较少发生的关键时刻。是否加动效由对象和任务决定。异步时区分输入受理、结果到达与动画到位，等待中的动静以真实任务状态为依据。 [IBM Carbon Motion](https://www.carbondesignsystem.com/building-blocks/foundations/motion/overview) · [Motion with Meaning](https://alistapart.com/article/motion-with-meaning-semantic-animation-in-interface-design/)

## 时间语言与可见结果

| 术语 | 应当说清什么 |
|---|---|
| 起止姿态 key poses，锚点 anchor，路径 path | 写可见起态、中间关键姿态、终态。锚点是应追踪的参照，变换原点是缩放或旋转的几何中心，路径是移动轨迹。同一条直线可以有截然不同的速度变化 |
| 延迟 delay，时长 duration，缓动 easing | 区分动作到视觉响应的等候、某阶段花的时间、过程中的速度变化。写“立即有按下反馈，浮层快速离开起点，接近目标时明显减速”，比只写一个毫秒数更清楚。使用线性映射时也要说明用途，如进度比例跟随拖动 |
| 编排 choreography，分阶段 staging，错峰 stagger，先行/跟随 lead/follow | 编排说明对象间的时空关系。分阶段将不同的变化依次建立，错峰通常是同类对象依序错开，各阶段仍可重叠。先行对象告诉人去哪，跟随对象补足层级。长列表的末项不因用统一错峰而总要等很久 |
| 主次动作 primary/secondary action，运动重音 accent，静止 hold | 点明哪次变化承担主要信息，哪些继续或适时停住。多个元素可以同时响应，各自的位移、明暗、时机与幅度共同影响读者先看哪里。“按内容阅读顺序逐个飞入”常需要说明为什么值得等待 |
| 弹簧 spring，过冲 overshoot，阻尼 damping，收敛 settling | 说明能否跨越目标边界、是否可见回摆、多久进入稳定范围。弹簧参数只在采用这种模型时调节。没有弹簧也可以做微量过冲。改变目标时，区分只承接当前姿态，或连当前运动速度也承接，以免肉眼可见的停顿和跳变 |
| 惯性 inertia / decay，边界弹性 rubber banding，吸附 snap | 分别指松手后保留速度并衰减、越界时位移被逐步压缩并回到边界、靠近或释放后对齐到合法目标。吸附可发生在拖动中或松手后，须写明触发、进入与脱离条件、远近与快慢怎样影响落点、取消返回哪儿 |
| 预备 anticipation，跟随收尾 follow-through，挤压拉伸 squash and stretch | 预备用于酝酿即将发生的变化，输入受理仍应及时。跟随收尾是主体停下后从属部分稍晚稳定。挤压拉伸是形变语言，可用于柔软的标记或插图。写明变形部位，保护文字、图像主体、输入区域和结构对齐 |

“轻快”可以是启动快、路径短、一次稳定，也可以是少量过冲带来的回弹。“有重量”可能是起步有渐进、松手保留速度、接近接触时迅速制动，也可能靠拖动阻力表达。用所需要的可见因果替代抽象词。传统动画的术语可解释运动感，界面还要能及时反馈、可中断和可恢复。 [Lasseter 1987](https://users.cs.northwestern.edu/~animation/Lasseter_1987.pdf) · [Jetpack Compose Animation](https://developer.android.com/develop/ui/compose/animation/customize)

## 连续性、形变与层叠

- **共享元素 shared element / 容器变换 container transform。** 对象在两个姿态中代表同一个实体时，选一个可追踪的识别线索，例如封面、标题或外轮廓。写它从哪个实际位置开始，变成哪里、变化过程中哪些内容保形、遮挡或换入。多个实例、原卡片离开视野、目标图尚未载入时，约定回退位置或取消共享元素。不同页面用了同一图案不自动表示同一对象。Web 的 View Transitions 是一种实现方式。 [Android Material Motion](https://developer.android.com/codelabs/material-motion-android) · [W3C CSS View Transitions](https://www.w3.org/TR/css-view-transitions-1/)
- **共轴 shared axis / 淡出后淡入 fade through / 交叉淡化 crossfade。** 共轴为有关联的导航或进程提供方向，在前进和返回时映照。先淡出才淡入有时适合没有连续对象的两个状态，可以降低正文重叠。交叉淡化允许两层内容同时半透明，需看是否产生文字重影。写清视觉上并存的时段和可操作的对象。 [Android Material Motion](https://developer.android.com/codelabs/material-motion-android)
- **轮廓变形 morph / 缩放 scale / 揭示 reveal。** 轮廓变形改变形状，例如圆形展开为圆角矩形。缩放按比例或轴向改变大小。遮罩揭示改变可见区域，可以让内部文字维持原尺寸。说清“从按钮长成面板”究竟是在移动边界、裁剪内容、形变轮廓，还是用淡化交接。复杂图形若有多条路径，给出需保持的边缘、折点或标记，并检查中间姿态是否可辨。 [UX in Motion](https://medium.com/ux-in-motion/creating-usability-with-motion-the-ux-in-motion-manifesto-a87a4584ddc)
- **叠层 overlay / 遮挡 occlusion / 景别变化。** 浮层盖住下面的内容是前后关系，平移全场景给人的感受接近视点移动，单个对象放大更可能表示靠近或选中。写清哪一层能继续操作、是否只有活动层能接收输入、关闭怎样回到来源。相同导航关系下保持一致的空间语义。 [Motion with Meaning](https://alistapart.com/article/motion-with-meaning-semantic-animation-in-interface-design/)
- **滚动触发 scroll-triggered / 滚动驱动 scroll-driven / 视差 parallax。** 进入视区后启动定时渐变属于触发。进度和滚动距离或对象相对可见范围保持关联属于驱动。不同深度层相对于同次滚动产生不同位移才构成视差。说明滚动容器、区间、前后层的位移关系、快速跳过和反向如何表现、初次进入中段应呈现什么。保留原本阅读或操作顺序。 [W3C Scroll-driven Animations](https://www.w3.org/TR/scroll-animations-1/) · [W3C Understanding Animation from Interactions](https://www.w3.org/WAI/WCAG22/Understanding/animation-from-interactions.html)

## 可中断和减少动态

1. **指定控制阶段。** 指针或手势接管时从当前可见状态继续。松手结算可参考距离和速度，取消使用适用的返回姿态。明确什么时候可以再次点击或键入。
2. **保持状态同步。** 选中项、焦点、阅读位置和真实任务结果要在合适时刻更新。不要让动画完成事件成为能否响应后续操作的唯一条件。异步结果乱序时，实际控件状态应符合有效的请求。
3. **保留表意。** 减少动态版本保留选中、层级、焦点、错误与到达结果，通过位置稳定的即时更新、轮廓、文字或合适的低运动形式表达。页面上的装饰性大位移、视差或视角变化可省去，阅读滚动本身和内容入口可以保留。对 Web 合规级别有要求时查对应条款。 [W3C Understanding Animation from Interactions](https://www.w3.org/WAI/WCAG22/Understanding/animation-from-interactions.html) · [Val Head：Designing Safer Web Animation](https://alistapart.com/article/designing-safer-web-animation-for-motion-sensitivity/)

## 产品的运动语言

整套产品需要描述时，从常见动作中找共性。把同类入口、确认、返回和等待放在一起看，找出可重用的空间语义、速度习惯和表达出现的频率。再把这些决定留给简单语句或样片。比如“高频工具面板沿调用边缘展开，提示在所属对象旁就地出现。任务完成较少发生，配一次短而清楚的收束”。真实项目已有动效时收集可播放片段比较，及时发现两种都好看却说出不同去向的动作。 [Val Head：Designing Interface Animation，第 9 章](https://alistapart.com/article/designing-interface-animation/) · [Alla Kholmatova：Integrating Animation into a Design System](https://alistapart.com/article/integrating-animation-into-a-design-system/)

## 一段交接举例

“点击封面后，当前条目的图像成为详情首图。遮罩边界从原图位置过渡到详情的图框，主体比例保持稳定，正文保持原字形，在标题位置建立后出现。返回从当前可见姿态接回原条目并恢复阅读位置。源条目因筛选离开时，用层级变化收起详情，焦点落到列表中稳定的入口。减少动态时直接切换，仍通过同一图像、标题和焦点指向对应对象。”

先写视觉关系和验收目标。规范中的时长、路径或弹簧参数可以作为现有系统的起点。候选参数注明适用对象、距离、库与待试内容。看静帧只能描述关键姿态，看剪辑只能确认它展示的时序。打断、触摸与减少动态要靠针对性操作检查。

## 从感觉选择运动组合

将“机械、黏手、轻轻呼吸”等口语展开时查[运动手感组合](motion-palettes.md)。同一对象可分别给浏览、精确定位和编辑分配惯性、步进和吸附。先写可见因果和控制权，再按具体平台选择参数；完整出处见[组件与运动来源](sources-objects.md)。

## 检索词

| 中文 | 英文 |
|---|---|
| 过渡的语义、时间层级、动效编排、错峰 | semantic animation, temporal hierarchy, motion choreography, stagger |
| 动效放置、分阶段、主运动与附属运动 | animation staging, motion hierarchy, primary and secondary animation, follow-through |
| 弹簧收敛、过冲、可打断、速度连续 | spring settling, overshoot, interruptible animation, velocity continuity |
| 共享元素转场、容器变换、共轴、淡化交接 | shared element transition, container transform, shared axis, fade through |
| 变形、剪切遮罩、滚动映射、视差 | shape morphing, clipping mask reveal, scroll-driven animation, parallax |
| 拖动惯性、边界橡皮筋、吸附、减少动态 | gesture deceleration, rubber banding, snapping, reduced motion |

查动画原理时加入对象与使用条件，例如 `interruptible drag animation snap with velocity`，找设计系统时查用法与示例，查依赖时区分规范、具体实现与平台支持。实际制作接续 [交互与动效](../../workflows/motion.md)。
