# 上游设计技能：借鉴与取舍



本轮固定引用仓库修订并阅读文件。版本来源为 Git 远端引用或发布标签。静态比对足以说明资料组织和工作流，效果仍需用任务试跑。所有方案保持本技能的描述与参考边界。

| 上游与固定版本 | 实际阅读到的结构 | 可借与暂不纳入 |
|---|---|---|
| [Anthropic Frontend Design](https://github.com/anthropics/skills/blob/e4bb5d960d87126ff3b3a8af1a104b7db67560ba/skills/frontend-design/SKILL.md) · `e4bb5d960d87126ff3b3a8af1a104b7db67560ba` | 在决定视觉方向前整理用途、语气、约束、记忆点；后续从排版、颜色、动效、空间组织、背景与细节检查前端。 | 借从用途选“一个明显主导方向”和检查细节是否一致。既有规范、用户范围和工具型界面的易用性优先。制作指令和某些字体、流行组合的硬性反模式不纳入纯描述。 |
| [Impeccable 入口](https://github.com/pbakaus/impeccable/blob/2fc5e1459efbbf06d92c7306517c286bf12490cf/.pi/skills/impeccable/SKILL.md) · `2fc5e1459efbbf06d92c7306517c286bf12490cf`，另读 [Operate](https://github.com/pbakaus/impeccable/blob/2fc5e1459efbbf06d92c7306517c286bf12490cf/skill/reference/operate.md) 与 [Document](https://github.com/pbakaus/impeccable/blob/2fc5e1459efbbf06d92c7306517c286bf12490cf/skill/reference/document.md) | 用 Persuade / Experience / Operate / Read 调节同一套原则的权重。Document 将视觉现状记录为可读原则与令牌，初始判据重视已有界面的视觉事实。 | 借针对“说服、体验、操作、阅读”的场景选择案例，按对应场景写状态或内容。现有作品要先看参考版本与实际状况。纯描述任务不生成 DESIGN.md，不运行脚本或应用设计变更。 |
| [UI UX Pro Max v2.15.0](https://github.com/nextlevelbuilder/ui-ux-pro-max-skill/releases/tag/v2.15.0) · `a38d04c3d5c298c851dbe5e6ee1965ee3de42cb5`，另读 [styles.csv](https://github.com/nextlevelbuilder/ui-ux-pro-max-skill/blob/a38d04c3d5c298c851dbe5e6ee1965ee3de42cb5/.claude/skills/ui-ux-pro-max/data/styles.csv) 与 [design_system.py](https://github.com/nextlevelbuilder/ui-ux-pro-max-skill/blob/a38d04c3d5c298c851dbe5e6ee1965ee3de42cb5/.claude/skills/ui-ux-pro-max/scripts/design_system.py) | 维护含关键词、应用、样式与提示的可检索 CSV，并按产品目标与风格等域综合多个结果；tag 说明 active / supplemental / deprecated。 | 借词表支持搜索、同义词和可组合的检索结构，以及将相近词写出边界。Swiss Style 与 Minimalism 合并、统一圆角/时长/颜色和模板化提示，会在任务间造成误读。保持关系写法，略过配方、自动推荐、安装和默认设计系统生成。 |
| [The-Gabri design-skills](https://github.com/The-Gabri/design-skills/tree/20f17af590087bb0149124650f19092d72bf6336) · `20f17af590087bb0149124650f19092d72bf6336`，另读 [Y2K](https://github.com/The-Gabri/design-skills/blob/20f17af590087bb0149124650f19092d72bf6336/skills/y2k/SKILL.md) 与 [Primer](https://github.com/The-Gabri/design-skills/blob/20f17af590087bb0149124650f19092d72bf6336/skills/primer/SKILL.md) | 入口把运动或美学、编辑印刷、特定产品语言拆目录。Y2K 文档从材质到组件给了细节，同时含二手归因和强制性标志；Primer 文档示例详细到状态和令牌。 | 借用大量术语做发现、逐个回源，针对时代与媒介词增加描述精度。避开固定字体配方、强制有铬面才算 Y2K、把特定软件界面当作可重现样式。风格标题自带的流行度、年代、用法不能直接当历史证据。 |
| [小红书视觉导演](https://github.com/ziguishian/xhs-visual-director-skill/blob/5c730c688f2c7e64f798d611608997ffba43813d/docs/style_system.md) · `5c730c688f2c7e64f798d611608997ffba43813d` | 读 style_system 中按主题、印象、画面组织风格与图像提示的写法。适用其小红书封面和图文产物。 | 借中文口语检索和把感觉拆成具体视效的表达方式。小红书图文传播配方和封面制作环节超出网页/界面语言范围；不引入任何发帖、抓取或安装流程。 |


既有 taste-skill、garden-skills 与 awesome-claude-design 的查阅记录继续保留在 [品味资料来源](../taste/sources.md)，不把前一轮已查内容重复算作本轮新增研究。
