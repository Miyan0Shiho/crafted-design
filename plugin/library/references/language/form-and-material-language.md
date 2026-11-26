# 形态、光与材料的表达

在描述网页主视觉、应用插图、空间化组件或表面气质时按需使用。先说对象的形、光和观看关系，再决定材料词；相同轮廓可以有完全不同的表面，同一种材料也可以承担不同气质。以下组合为本组提案，不是新的历史流派。

## 把“质感”拆成能观察的东西

| 维度 | 专业词与可见含义 | 表达示例 |
|---|---|---|
| 整体形 | 轮廓 silhouette、体块 massing、长宽厚比例、重心、收分 taper | “形体横向展开，边缘向端部收薄，视觉重量集中在中段” |
| 曲面与折面 | 平面 planar、连续曲面 curved surface、分面 faceted、鼓胀 inflated | “大面平直，接近边缘才缓缓转弯”；“体积由少量明确折面构成” |
| 转角与边沿 | 圆滑倒圆 fillet、斜切 chamfer/bevel、连续转角、薄片边/厚边 | “转角由窄斜面接起，不把整个对象磨成圆球”；“主体厚实，内侧开口较锋利” |
| 实与空 | 实体 solid、薄壳 shell、框架 frame、穿孔 perforation、凹槽 groove、肋条 ribs | “轮廓保持完整，中间贯通留空，重复肋条沿同一方向排列” |
| 大形与微观细节 | 真实轮廓、表面起伏、纹理尺度、颗粒 grain | “先读出完整体块，近看才见细颗粒；颗粒不改变文字边缘” |
| 光的组织 | 主光 key、补光 fill、轮廓光 rim、接触阴影 contact shadow、软硬边 | “一侧建立体积，暗面仍有细节，底部短影交代接触位置” |

倒圆与斜切可核对 [Autodesk 的边缘工具定义](https://help.autodesk.com/cloudhelp/ENU/Fusion-Patch/files/SFC-FILLET-CHAMFER.htm)。软硬阴影还与光源的相对大小和距离相关，不能只写“阴影透明一些”；[Adobe Stager 的灯光说明](https://helpx.adobe.com/substance-3d-stager/desktop/objects/physical-lights.html)可用于核对面积光与软影的关系。这里不要求使用 CAD 或 3D 工具。

## 材料词之间的差别

| 词 | 应当描述的关系 | 不要混淆 |
|---|---|---|
| 漫反射 diffuse / 哑光 matte | 明暗缓慢铺开，反射环境的细节弱 | 哑光不等于无高光，也不等于加颗粒滤镜 |
| 镜面反射 specular / 高光 highlight | 反射区的形状、强度、清晰度和随视角的关系 | 高光是光照与表面共同形成，不是固定贴上的白斑 |
| 粗糙度 roughness | 微观表面怎样分散反射，使高光清晰或宽散 | 不等于肉眼看到的凹凸尺寸；粗糙度和降低不透明度不同 |
| 各向异性 anisotropy | 反射沿特定方向拉长，如拉丝材料 | 和表面刻有几条平行线不是同一现象，需说明纹路与光带的方向 |
| 透明 transparent / 透光 transmission | 背面色块或细节怎样通过对象，厚薄处有什么差别 | 磨砂可透光但看不清物体；降低 alpha 只是可能的视觉近似 |
| 折射 refraction | 透过对象看到的轮廓怎样偏移或变形 | 透明、模糊和折射不是同义词 |
| 次表面散射 subsurface scattering | 光进入材料后散开再出射，产生柔和体积和薄边透色 | 不等于把后面的正文清楚透出来；说“蜡质”时交代这种柔光落在哪里 |
| 涂层 coat / 釉面 glaze | 基底之上另有较光滑的反射层 | “陶瓷”“漆面”的颜色与外层反光可以分别控制 |
| 虹彩 iridescence / 薄膜 thin film | 某些表面反射出现随角度变化的彩色关系 | 彩色渐变可以模拟一帧外观，不能据此声称有真实光学行为 |
| 绒面 fuzz / 织物 sheen | 纤维与掠射光形成的边缘或表面亮感 | 不把织物的所有区别都归结成噪点或投影 |

这些词从材料与渲染领域借来说明可见差别。粗糙度可参见 [Adobe PBR Guide](https://www.adobe.com/learn/substance-3d-designer/web/the-pbr-guide-part-1)；方向性反射与薄膜术语可参见 [OpenPBR Surface 规范](https://academysoftwarefoundation.github.io/OpenPBR/)；层叠、透光和纤维的说明见 [Adobe OpenPBR](https://experienceleague.adobe.com/en/docs/substance-3d/general-knowledge/openpbr/openpbr-overview)。不同工具的模型和参数不保证等价，当前任务若只要视觉方向，写可见目标就够。

## 八种可组合的表达方向

### 哑光体块 · matte sculptural forms

- **关系**：先用轮廓和体积建立辨识，宽而缓的明暗承托形，微观表面退后。
- **给 AI**：“章节图用少量厚实的哑光几何体组成，主物与背景有明确轮廓差，接触处保留短而柔的阴影；颜色集中在大形，细节不抢标题。”
- **落点与检索**：适合章节插图、空状态或引导物件。搜 `matte sculptural illustration broad soft light silhouette`。柔和不要求所有形体都是球；也不由这一表面决定组件语义。

### 拉丝与精密边缘 · brushed metal / machined edges

- **关系**：大形清楚，窄斜切边与有方向的反射区显示制造感，刻度只对应真实量或分组。
- **给 AI**：“控制台主视觉采用同向拉丝表面，窄亮边交代转折，标记沿真实操作轴排布；信息区保持清楚文字和稳定底面，材质集中在框架和旋钮参照。”
- **落点与检索**：搜 `brushed metal anisotropic highlight machined chamfer interface`。拉丝、镜面铬与平面灰银不是同一种处理，先比较光带和轮廓。

### 釉面与硬质圆润 · glazed ceramic / coated forms

- **关系**：轮廓圆润但仍有确定边界，颜色属于较稳固基底，外层反光沿曲面续接。
- **给 AI**：“引导插图像一组厚壁釉面器物，形体沉稳，转角圆滑，局部清晰高光沿同一光向排列；文字和控件不变成镜面。”
- **落点与检索**：搜 `glazed ceramic illustration coated rounded solid forms`。这是材料组合的描述，不给“陶瓷感”规定一套粉彩。

### 蜡质与柔和透色 · waxy / subsurface-soft forms

- **关系**：体块有柔和明暗，薄处略显透色，内部不透明到能读出背后细字。
- **给 AI**：“状态插图采用带轻微透色的实体，光在边缘柔和散开，厚处颜色更沉；把透明玻璃式的清晰背景透视留给另一种方案。”
- **落点与检索**：搜 `waxy subsurface soft edge translucency illustration`。适合少量物件或品牌插图，具体材质依真实参考调节，不因“柔和”就削弱状态对比。

### 织物与毛毡 · textile / felt / fibrous surface

- **关系**：压缩的片层、柔边和有限纤维细节表达触感，接缝与折叠有可追踪结构。
- **给 AI**：“说明插图由几片毛毡状材料叠接，纤维只在近景和轮廓边缘可见；每层有清楚前后，界面标签保持干净字形。”
- **落点与检索**：搜 `felt cutout layered textile illustration subtle fibers`。纤维尺度与出图尺寸一起考虑，缩小后应仍能读出主要轮廓。

### 折纸与薄片层叠 · folded paper / sheet construction

- **关系**：薄平面、折线和遮挡决定结构，阴影解释层间距离，纸纹只是辅助。
- **给 AI**：“用同一张薄片的折叠关系组织章节图，折面角度与短影显示转折，切边保持明确；主要入口以正常文字与图形标记对应。”
- **落点与检索**：搜 `folded paper layered planes shadow editorial illustration`。区别“纸纤维表面”和“纸片构造”，两者可以独立采用。

### 薄膜虹彩 · thin-film iridescent surface

- **关系**：主形保持克制，彩色关系集中在曲面反射和边缘，观看角度变化时才改变其位置与色相。
- **给 AI**：“专题物件以薄膜虹彩覆盖简洁曲面，整体基色安静，彩色反射只在部分角度显现；静态版本选择一张能读清轮廓的姿态，动态版本另说清驱动与幅度。”
- **落点与检索**：搜 `thin film iridescence minimal object grazing reflection`。不把整屏流动渐变与光学虹彩自动等同，前景文字需有稳定承托。

### 镂空与结构框架 · openwork / perforated / skeletal structure

- **关系**：通过空处看见结构，重复单元与边带控制重量；厚度、孔与连接处共同建立比例。
- **给 AI**：“主视觉保留完整外框，中部用贯通空隙和重复肋条显露构造；空处让背景经过，边带粗细维持同一节奏，真正的操作入口单独清楚标明。”
- **落点与检索**：搜 `openwork structure perforated object ribbed frame illustration`。适合解释结构或构造主题，不把图案孔洞误做可点击入口。

## 用在哪一层，怎样与字体和运动组合

先分配角色：列表和表单可以保持平面、稳定，主视觉采用织物或金属；局部组件的边缘与图像材质可以呼应，但不要求每个控件都复刻物体。BUCK 的 [Headspace 项目说明](https://buck.co/work/headspace)将形状语言与叙事关系放在一起，可作研究入口；这里只读到创作方正文，没有把未观看的影片速度写成观察。

如果用户希望“陶瓷般沉静又轻快”，可以让形态和光负责沉静，让反馈及时、路径短负责轻快；不要从一个材料词自动推导固定弹簧。希望“有工业感但不冷”时，也可用精确构造配有人文细节的字形，具体组合仍看内容和用途。

阅读时间：2026-11-27。已读上述原始文档的相关正文；OpenPBR 规范页面标为 v1.1.2。未调试着色器或进行实物匹配；材料例句是本组界面转译。Blender 最新手册在本轮直接打开未取得正文，未以搜索摘要补作实现依据。
