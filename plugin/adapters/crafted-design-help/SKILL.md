---
name: crafted-design-help
description: "解释界面设计技能组的用途、入口、配合方式和当前安装状态。适用于“这组设计技能怎么用”“该用哪个设计流程”“介绍设计技能组”；使用咨询只说明方法，明确要求做作品时进入实际任务。"
metadata:
  skill-group: "crafted-design"
---

# 使用帮助

本入口已内置该方法全文，读完即用，不需要先读其它入口文件。
更深的材料在 library/ 中，按本文档的指引再读需要的部分，不要通读。

说明界面设计技能组如何服务当前任务。用户问用法时说明并给出可直接发送的自然中文例句；用户已经要求做作品时直接选择对应流程，不以咨询替代执行。

## 入口

| 当前目的 | Codex 插件入口 | Harness / 共享入口 |
|---|---|---|
| 理解品味、视觉语言与专业判断 | crafted-design:taste | crafted-design-taste |
| 发现相关视觉方向，把感觉转成风格、组件、动效语言并找参考 | crafted-design:language | crafted-design-language |
| 完整制作网页、应用界面 | crafted-design:design | design-crafted-frontends |
| 先比较结构、风格或交互方向 | crafted-design:explore | crafted-design-explore |
| 制作组件或组件家族 | crafted-design:component | crafted-design-component |
| 改造已有界面、统一视觉语言 | crafted-design:refine | crafted-design-refine |
| 改善状态转换、手势与动效 | crafted-design:motion | crafted-design-motion |
| 评价作品或比较方案 | crafted-design:review | crafted-design-review |
| 测量、定位并优化加载、响应、动效与资源 | crafted-design:performance | crafted-design-performance |
| 沿用户任务检查功能、保存结果、使用逻辑和恢复 | crafted-design:verify | crafted-design-verify |
| 解释本组用途与选择入口 | crafted-design:help | crafted-design-help |

自然说“我想要这种感觉但说不清，帮我描述并找参考”“把这个组件的形态与动效说清楚给 AI”“做一个课程管理页面”“先给我两种交互方向，别实现”“把这个时间轴组件做出来”“这页太挤，直接改”“快速点展开收起会跳”“只评审别改”“做完后优化性能”“像用户一样测一遍，检查使用逻辑”即可，无需记英文名或 slash 命令。

完整制作保留对最终作品的责任，按需要借用专项流程；具体任务直接进入相应入口。只打开已有作品走预览，解释 CSS 走普通解释，接口或数据库设计走工程方法。PPT、海报和独立科研图使用对应产物技能。

本组的品味与视觉素养基础提供视觉传达、艺术构成、字体、色彩、图像和设计语境的共用知识，制作与评审按需运用；单独询问品味时直接使用该基础。

完整制作与实质视觉改造优先用视觉传达和平面设计组织信息，让图像、图形与运动参与主要表达；每种界面第一眼呈现重要信息全貌，字体字号清楚且符合风格。默认完成“完整初版 → 独立 Agent A 挑刺 → 返工与专门视觉打磨 → 性能检查/修复 → 独立 Agent B 再审最终作品”；具体规则只在[评审与学习](../../library/references/critique-and-learning.md)维护。核心视觉/动态组件按自身尺度执行，局部小修缩小检查，单次只读评审不自动扩展为制作。

制作、组件、改造和动效在效果可运行后默认检查并优化性能，再核对视觉与交互；性能是正常交付的一部分，并入上述评审与打磨闭环。通过的检查复用，发现问题才补测受影响部分。具体规模匹配任务，只描述或只看静图时不自动运行作品。单独“测试一下”默认只读产品代码，“测试并修复”才包含修正；制作中的修复沿用已有授权。

本组共用 design-crafted-frontends 的研究、方法和离线语料。只在当前问题需要时读取相关材料；设计系统、配色、布局和文案在具体工作流中处理，不分别启动多套流程。

用户询问当前安装或命名空间时检查实际目录与宿主发现结果；不要把源码存在当作已启用，也不要把历史缓存名当成当前状态。用户明确要求使用原入口时可读取共享主入口，本组不要求更改其表达习惯。
