# RUA Atlas · 机器人智能体研究手册

如果抓起的杯子滑落了，谁最先知道？谁能叫停？下次决策还会相信“已经抓住”吗？

这三个问题贯穿本手册。以桌面操作为主线，从人形动作跟踪出发，读懂模型、感知工具、控制器与记忆如何协作。2026 年 12 月 27 日整理，覆盖 50 篇选读、3 篇专题和 2 个可复算实验。

[机器人前沿日报](https://qianyuan1437.github.io/RUA-Atlas/daily/) · [查看研究追踪周报](reference/radar.md) · [GitHub 仓库](https://github.com/QianYuan1437/RUA-Atlas)

## 从这里开始

| 你想解决的问题 | 建议入口 |
| --- | --- |
| 我熟悉 SuperMimic，怎么理解 RUA | [一次抓空，五个判断](guide/start.md) |
| 最近这些工作之间有什么关系 | [六组对读](guide/routes.md) |
| 谁真的更快，谁的成功率能比较 | [评测指南](guide/compare.md) · [两个实验](results/index.md) |
| 下周还有新论文，如何接着读 | [一周路线与 arXiv 跟踪](guide/week.md) · [文献库](reference/papers.md) |

## 三篇论文，一次抓取

| 路线 | 把相同的杯子交给它 | 先看哪里 |
| --- | --- | --- |
| [Fast-RUA](paper/fast.md) | 用程序查询三维位置，减少重复计算 | 图 4 的迁移和图 5 的训练曲线 |
| [Lento 1.0](paper/lento.md) | 用语义定位和受限原语动作，移动中持续监控 | 表 4 的接口消融和表 6 的带网时延 |
| [TurboRUA](paper/turbo.md) | 直接预测末端增量，用事件管理历史 | 表 1 的长任务和表 4 的尾延迟 |

**本期观察**。把模型变小、把输出缩短、把运动中止交给独立程序，分别改变单次计算成本、生成长度和错误持续时间。一个决策很慢的模型也可能配有很快的本地监控。想判断机器人是否跟得上环境，最好看目标移动时能否及时纠正。

## 近期值得接着读的五篇

- [RUA-R1](https://arxiv.org/abs/2612.41437v1) 与 [ETA0](https://arxiv.org/abs/2612.40976v1) 分别从跨仿真器在线训练和小规模成功轨迹切入。两者对训练起点的要求有什么不同？
- [JevBot](https://arxiv.org/abs/2612.38446v1) 把下一关键帧变成多个并行选择。它省掉了哪些推理，又把困难转给了谁？
- [RUA-Forget](https://arxiv.org/abs/2612.41181v1) 把抓稳与滑落分开测。两组方向相反时，平均值还能告诉你多少？
- [RUA-Arena](https://arxiv.org/abs/2612.37516v2) 把练习和迁移隔开。读“自我改进”项目时，先核对冻结了什么。

[维护、来源与复现范围](reference/method.md) · [完整文献库](reference/papers.md)
