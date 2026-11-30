# Crafted Design · 界面设计技能组

把感觉说清楚，让设计进入可用的网页、应用界面与组件。

Design skills for websites, app interfaces and components: visual taste, design language, exploration, implementation, refinement, motion, review and verification.

**当前是设计方法的阶段性成果。技术实现和有效、完整的验收仍有已知缺口，见 [KNOWN_ISSUES.md](KNOWN_ISSUES.md)。** 当前补齐性能执行入口与用户任务验收方法；具体宿主、项目和设备仍需实际验证，方法升级不能追溯证明旧作品通过。

## 十一个入口

| Codex | 用途 | Harness / 共享入口 |
|---|---|---|
| `crafted-design:taste` | 品味、视觉传达、构图、字体、色彩与语境 | `crafted-design-taste` |
| `crafted-design:language` | 把模糊感觉转成风格、组件、动效语言，发现方向并找参考 | `crafted-design-language` |
| `crafted-design:design` | 完整界面的设计、实现与交付 | `design-crafted-frontends` |
| `crafted-design:explore` | 比较信息结构、视觉与交互方向 | `crafted-design-explore` |
| `crafted-design:component` | 独立组件、核心控件与组件家族 | `crafted-design-component` |
| `crafted-design:refine` | 改造已有界面并统一视觉语言 | `crafted-design-refine` |
| `crafted-design:motion` | 状态转换、手势与连续运动 | `crafted-design-motion` |
| `crafted-design:review` | 评价作品、比较取舍，单独评审保持只读 | `crafted-design-review` |
| `crafted-design:performance` | 定位瓶颈、实施性能优化并复测 | `crafted-design-performance` |
| `crafted-design:verify` | 沿用户任务核对功能、保存结果、使用逻辑与恢复 | `crafted-design-verify` |
| `crafted-design:help` | 选择入口、理解分工和安装状态 | `crafted-design-help` |

直接用自然中文即可，例如“想要这种感觉但说不清，帮我描述”“先比较两种交互方向，别实现”“把这个时间轴组件做出来”“只评审别改”。PPT、海报和独立科研图使用各自产物方法。

## 安装

### Codex 插件

在支持插件市场的 Codex CLI 中执行：

```sh
codex plugin marketplace add Miyan0Shiho/crafted-design
codex plugin add crafted-design@crafted-design
```

也可先克隆，再将仓库目录作为本地 marketplace：

```sh
git clone https://github.com/Miyan0Shiho/crafted-design.git
codex plugin marketplace add ./crafted-design
codex plugin add crafted-design@crafted-design
```

不同宿主版本的插件能力可能不同，以当地 CLI 的 `--help` 和实际技能发现为准。

### DeepSeek Harness / 共享技能目录

克隆后，在仓库中执行：

```sh
python3 scripts/install_shared.py --dest ~/.agents/skills --dry-run
python3 scripts/install_shared.py --dest ~/.agents/skills
```

脚本仅创建十一个指向 `plugin/adapters/` 的符号链接，遇到已有不同内容会停止，不覆盖或删除。仓库需保留在原位置，入口和 `library/` 必须保持相对结构。该脚本不配置第三方宿主、不修改全局规则或 API 设置。

同一个 Codex 环境优先使用插件入口，避免同时启用共享适配入口而产生重复；Harness 按其自身技能发现规则读取共享目录。

## 内容与方法

共同知识在 `plugin/library/` 单一维护，但**入口不再是指向 library 的存根**：每个 SKILL.md 由 `scripts/build_skill_entries.py` 内联对应方法的全文（design 约 298 行、taste 约 70 行），调用一次就加载工艺本身，而不是目录。更深材料才按需读取。

这项改动针对一个具体失败模式：入口只写“先读 X”，Agent 读完这一跳就停下，用模型默认审美把工作做完。0.8.0 起，`design` 入口自带视觉传达、构图、字阶、色彩职责、动效时长、反默认清单与交付证据表；`taste` 入口自带五条判断与分析分层。

- 品味基础涉及视觉传达、形式、字形、色彩图像、艺术设计传统和判断案例。
- 设计语言提供风格与方法、中文/拉丁字形、摄影插画、形态材料、组件类型与运动表达，标明专业来源与阅读范围。
- 完整制作与实质视觉改造提高视觉传达和平面设计的优先级，让图像、图形和有意义的运动参与主要表达；每种界面首见可获取重要信息全貌，细节有明确入口，字体字号清楚且符合风格。
- 默认执行两轮不同独立 Agent 的挑刺：完整初版审查、轮间返工与专门视觉打磨、性能检查/修复、最终成品再审。规则在[评审与学习](plugin/library/references/critique-and-learning.md)单一维护；局部小修按范围自查，缺少独立执行渠道时明确待验证项。
- 主功能可用后默认检查性能，按实际瓶颈优化，再走最终版本的完整任务与视觉回归；小改动缩小检查规模。
- “页面卡顿，优化一下”进入性能专项；“像用户一样测试，查使用逻辑”进入实际验收。先复用项目验证技能和功能地图，沿真实入口操作，核对持久化与副作用，按风险探索失败恢复。
- 验收与性能共用运行方法，保持一个交付负责人；只读任务不改产品，制作或修复授权内的问题修正后继续验。
- 只描述、只比较、只评审或只预览时遵守当前阶段；要求成品时不以文案替代作品。

这些是方法要求，其实际执行质量仍需在具体任务中检验。当前 [验证边界](KNOWN_ISSUES.md)保持明确，不因方法升级或包检查而视为所有项目通过。

## 目录与贡献

`plugin/skills/` 是 Codex 入口，`plugin/adapters/` 是共享入口，`plugin/library/` 保存共用方法与出处；`scripts/` 只提供安装和包检查辅助。

修改时优先在共用资料维护同一规则，**改完 workflow 必须重新生成入口**：

    python3 scripts/build_skill_entries.py          # 从 library/workflows/*.md 重新生成 22 个入口
    python3 scripts/build_skill_entries.py --check  # CI：入口过期或缺少必需章节时失败
    python3 scripts/check_package.py                # 包结构、链接与入口数量

`build_skill_entries.py --check` 还会强制：入口不得短于 900 字符（防止悄悄退回存根）、design 入口必须包含“使用前提 / 反默认清单 / 交付格式 / 视觉传达”、taste 入口必须包含“五条判断 / 艺术指导”。这些检查只证明入口内容到位，不测试 Agent 的设计或工程能力。

欢迎提供具体任务、实际产物、复现步骤和反例。请勿把私人数据或未获授权的第三方源码/素材提交进仓库。

## 许可

[MIT](LICENSE)。第三方原作与组件不随本包重新许可，见 [来源与第三方材料](THIRD_PARTY_NOTICES.md)。历史离线语料不随仓库发布，缺少它仍可使用全部技能方法。
