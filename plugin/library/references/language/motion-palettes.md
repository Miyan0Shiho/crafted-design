# 怎么说清一套运动的手感

“像机械一样利落”“有一点黏手”“轻轻呼吸”都可以成为简报的起点。选同一个动作或过程，描述**变化长什么样、速度如何变化、谁在控制、会在哪些场合出现**。下面是可以组合的具体写法。名称用于帮助讨论，英文用于检索观察方法和相应的技术资料。

## 选一种手感展开

### 短程导向、干净停住

直线、固定轴和清楚的终点会让动作像部件沿导轨滑动。适合反复开合的高频工具区域。触发即响应，主要位移短而明确，临近终点收住；可接着改变目标，从当前可见边界折返。若需要机械分度般的切档，另写哪些属性按档跳变，哪些仍连续。检索 `productive motion`、`axis-aligned panel transition`。Carbon 的 productive / expressive 给出了按使用场景分配表现强度的做法。 [IBM Carbon · Motion](https://www.carbondesignsystem.com/building-blocks/foundations/motion/overview)

> 检查器沿与画布相邻的边缘直向展开，标题和字段保留字形，边框抵达最终宽度后稳定。展开中再次按按钮可从当前宽度收起，连续切换属性不触发新的面板入场。

### 松手保留惯性

手势阶段直接控制位置，松手以后沿原方向延续并逐渐减速。用轻扫与快甩对照，说明起始速度怎样影响距离，边缘是直接停下、越界回收，还是进入定位阶段。适合还要浏览较长距离的画布、照片列或序列。精确拖动的把手可在松手时直接停在选定位置。检索 `gesture deceleration`、`velocity-driven fling`。 [Android Developers · Move views using a fling animation](https://developer.android.com/develop/ui/views/animations/fling-animation)

> 时间轴空白区可拖动浏览。松手时视口继承横向速度并逐渐停稳，撞到范围边缘便停止。运动期间重新按住可从可见位置接管。播放头的拖动单独控制，松手就保留所选时间。

### 弹性贴合、落点渐稳

先有一个可预测的终点，动作把离开的对象拉回该处。可选两种写法，“越接近越慢，沿同一侧平稳到位”或“掠过终点一点，马上回位”。拖放时提到接手的是当前姿势还是速度，改目标时再说明反向和回稳。适合放手后需明确归位、落槽或结算的对象。检索 `non-bouncy spring`、`velocity continuity`、`settling`。 [Apple WWDC23 · Animate with springs](https://developer.apple.com/videos/play/wwdc2023/10158/)

> 拖动标记时保持指尖与标记的相对位置。松手后标记带着手势末端的运动趋势落到高亮槽位，悄然收住。若错过目标，标记从实际释放位置归还原槽位。槽位确认后允许马上开始下一次拖动。

### 局部阻力、靠近吸附

“黏住”需要交代是越过边界时拖动距离被压缩，还是靠近对齐目标后出现捕获。两者都可以发生在松手之前，与松手后继续滑行的惯性不同。吸附可让对齐候选先出现，到明确范围才贴合，再往外拖便解除；容易在边缘反复切换时，可分别指定进入与脱离的范围和可见提示。若想让用户精调，写明何时暂时绕过吸附。检索 `elastic drag constraints`、`drag snapping guides`、`snap release threshold`。 [Motion for React · Drag](https://motion.dev/docs/react-drag) · [W3C · CSS Scroll Snap Level 1](https://www.w3.org/TR/css-scroll-snap-1/)

> 拖动片段靠近相邻边缘时先显示一根对齐线，进入贴合范围后片段边缘吸附。拖离时保留短小的脱离区，越过后立即恢复跟手；用户按下精调修饰键时直接拖动。松手固定当前位置。

### 离散步进、按档读数

把“步进”用在有清楚单位的对象上。一级状态、固定帧率或刻度档位分别写清保持阶段、切换条件与反向规则。内容值可离散更新，手柄或预览亦可连续，两者可并存。时间插值的阶梯与业务值的取整独立指定，等待期间维持最后一个实际状态。检索 `step easing`、`frame stepping`、`discrete values`。 [W3C · CSS Easing Functions Level 1 §2.3](https://www.w3.org/TR/css-easing-1/#step-easing-functions)

> 指针移动给出连续位置，画面和时间码每跨过一个完整帧边界才更新一次。反拖按同一帧边界切回，键盘一次移动一帧，停止输入时保留当前帧。用刻度与读数表示合法位置。

### 局部呼吸、平静环境

可用稳定边界内的亮度、透明度或微幅大小变化形成循环，往返都渐进，循环接缝自然。写清运动限定在哪层、是有限次提醒还是状态持续期间才循环，以及离屏、停止、手动关闭和减少动态时怎样表现。表示真实任务时保留常态可读的状态符号或文字；环境效果只承担气氛时可直接静止。检索 `ambient animation`、`breathe symbol effect`、`opacity pulse`。Apple 的 Breathe 与 Pulse 指 SF Symbols 中不同属性的效果。网页自动运动并行展示时，按适用条件检查 WCAG 的暂停、停止或隐藏要求。 [Apple HIG · SF Symbols](https://developer.apple.com/design/human-interface-guidelines/sf-symbols.md) · [W3C · Understanding Pause, Stop, Hide](https://www.w3.org/WAI/WCAG22/Understanding/pause-stop-hide.html)

> 记录工具正在采集时，只有录制图标外沿缓慢明暗起伏。“录制中”文字和经过时间始终清楚，按钮位置固定，暂停或完成后外沿停止。减少动态模式用稳定的实心标记表示正在录制。

## 把方向组合到同一对象

同一时间轴可以让**平移视口**带惯性、让**播放定位**按帧步进、让**编辑片段**在靠近合法位置时吸附。三种运动对应三个不同输入目标，并且各自说明何时移交控制权。若用户想比较“更稳”与“更灵动”，在同一个放手动作里比较一次平顺收住和一次轻微越位回稳，保持对象、目标与输入条件一致。两种方案会呈现真正可见的差别。

看静帧可以确认轴线、起止姿态与亮度范围。看连续过程才能判断收尾、步进和循环。要确认中途再抓、反拖以及无动态替代，请查平台行为文档或对应操作片段。数值等到对象大小、实际距离、输入方式与目标平台都明确后再定。来源的技术与平台范围见[来源台账](sources-objects.md)。
