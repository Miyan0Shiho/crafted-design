# 运行质量方法的来源与采纳边界

核对日期：2026-11-27。以下用于性能与真实操作测试方法，不构成效果保证。实施具体工具时仍查当前官方接口。

## pstack 一手实现

官方仓库 [cursor/plugins · pstack](https://github.com/cursor/plugins/tree/b7b93c36be9bcc36a74db438e0fd385d660bc559/pstack)，本轮固定提交 `b7b93c36be9bcc36a74db438e0fd385d660bc559`；另与已安装 0.15.48 的对应入口比较。pstack 以 MIT 发布，作者 Lauren Tan。

| 原始文件 | 本组实际采纳 | 改造与未采纳 |
|---|---|---|
| [create-verification-skill](https://github.com/cursor/plugins/blob/b7b93c36be9bcc36a74db438e0fd385d660bc559/pstack/skills/create-verification-skill/SKILL.md) | 从仓库发现运行面、启动与控制；实例检查、真实用户操作、结果/副作用证据、隔离清理；用户视角功能地图 | 强化现有 verify；不每次生成项目 skill，不强制 Cursor 路径或固定地图规模 |
| [maintain-verification-skill](https://github.com/cursor/plugins/blob/b7b93c36be9bcc36a74db438e0fd385d660bc559/pstack/skills/maintain-verification-skill/SKILL.md) | 区分地图漂移、工具缺口和产品缺陷；异常后确认实例；证据保留；同一实例串行驱动 | 不默认一功能一 Agent、不自动开 PR 或设周期；只在当前范围修订失效路线 |
| [perf-issue](https://github.com/cursor/plugins/blob/b7b93c36be9bcc36a74db438e0fd385d660bc559/pstack/skills/poteto-mode/playbooks/perf-issue.md) | 基线轨迹、从热点形成假设、优先减少无用工作、逐项优化复测 | 不继承专用模型、固定委派、开 PR/发布步骤；保留设计与完整任务回归 |
| [benchmark-checklist](https://github.com/cursor/plugins/blob/b7b93c36be9bcc36a74db438e0fd385d660bc559/pstack/skills/benchmark-checklist/SKILL.md) | 检查瓶颈、可比条件、错误、工作量、波动与端到端意义；正式计时避开 profiler | 不对普通界面强制完整基准测试；五次交替作为常规量化起点，按预算和噪声判断，不包装统计保证 |

## Lauren 的 11 月 13 日线索

检索发现 11 月 13 日传播的 workshop 转述，与控制真实运行面、功能地图及 trace 的主张相符。线索指向 [X 视频帖](https://x.com/NoDiscoInHere/status/2115421187044225159)，本轮直接访问返回 403，未直接观看视频，不能确认用户所指的具体帖、原话或原始发布日期。视频线索不作为独立技术证据；上述采用的方法已从 Lauren 发布的 pstack 一手文件核对。需要精确追溯该日视频时应以可访问的原件补核，不把转载日期当原讲座日期。

## 官方工具与测量文档

- [Chrome DevTools · Analyze runtime performance](https://developer.chrome.com/docs/devtools/performance)：用实际运行轨迹识别长任务、布局、绘制等开销。本组以工具能力为条件，不声称所有宿主都开放相同 CDP 接口。
- [web.dev · Core Web Vitals thresholds](https://web.dev/articles/defining-core-web-vitals-thresholds)：区分现场指标、分布与实验观测，不把一次实验分数变成全部使用体验结论。
- [Playwright · Best practices](https://playwright.dev/docs/best-practices)：用户可观察行为、隔离、语义定位和可等待断言。本组允许现有自动化或宿主控制工具，不强制新框架；先遵守宿主实际操作限制。

本轮另补的判断：将 UI 成功反馈与持久化/副作用分开核对；从完整用户目标检查相邻功能与恢复；同一交付负责人协调性能和最终回归，避免 verify 与 performance 互相调用成循环。这些是本组的整合选择，不冒充 Lauren 的原话。
