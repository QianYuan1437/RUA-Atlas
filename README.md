# RUA Atlas · 机器人智能体研究手册

**机器人抓起杯子后，杯子滑落了。谁能发现，谁能叫停，谁负责重新规划？** 从这个具体问题出发，读懂 Robot-Use Agent（RUA）的感知工具、模型训练、执行反馈与评测。

**[在线文档](https://qianyuan1437.github.io/RUA-Atlas/)** · [机器人前沿日报](https://qianyuan1437.github.io/RUA-Atlas/daily/) · [研究追踪周报](https://qianyuan1437.github.io/RUA-Atlas/reference/radar.html) · [周报运行记录](https://github.com/QianYuan1437/RUA-Atlas/actions/workflows/radar.yml)

[开始阅读](docs/index.md) · [论文与项目索引](docs/reference/papers.md) · [交互实验说明](docs/results/index.md) · [一周阅读路线](docs/guide/week.md) · [BibTeX](data/papers.bib)

2026-12-27 整理。50 篇选读覆盖 2022 年至 2026 年 12 月，27 条附项目或代码入口。三篇专题核对论文原表与固定提交的源码，其余条目提供研究问题、摘要导读和版本链接。设计参考 [SuperMimic-Auto](https://github.com/QianYuan1437/SuperMimic-Auto)。

## 先读哪一篇

如果你从人形运动跟踪过来，先读 [从 SuperMimic 到机器人智能体](docs/guide/start.md)。了解参考轨迹、动作原语和任务反馈如何分工，再按问题选专题。

| 专题 | 读完应该能解释 | 原始资料 |
| --- | --- | --- |
| [Fast-RUA](docs/paper/fast.md) | 三维工具和短示范为何影响采样效率，训练曲线与零样本迁移如何区分 | [v3](https://arxiv.org/abs/2612.06021v3) · [代码](https://github.com/roboterax/Fast-RUA) |
| [Lento 1.0](docs/paper/lento.md) | 如何设计动作与回执，为什么单次决策快仍需要独立的运动监控 | [v2](https://arxiv.org/abs/2612.18627v2) · [RPent](https://github.com/RLinf/RPent/tree/dev/rpent-lento) · [RUAInfer](https://github.com/RLinf/RUAInfer) |
| [TurboRUA](docs/paper/turbo.md) | 4B 模型如何利用教师、专家与学生，训练期特权信息和部署期记忆有什么区别 | [v1](https://arxiv.org/abs/2612.21840v1) · [代码](https://github.com/Littleor/TurboRUA) |

[六组研究对读](docs/guide/routes.md) 把 OpenRUA、K1、CaPtain、PEAR、Datum、SPAR、JevBot、RUA-R1、ETA0 等工作放在同一组问题下讨论。[评测指南](docs/guide/compare.md) 给出判读结果表和记录复现条件的方法。

## 一个值得亲手核验的差异

TurboRUA 默认 LIBERO 子集有 400 局，其中 160 局属于 Long。完整评测有 2,000 局，其中 500 局属于 Long。保持[论文表 1](https://arxiv.org/pdf/2612.21840v1#page=10)四个分项分数不变，仅替换任务权重，平均值就会从 74.65% 变为 69.96%。这个差值来自重加权计算，子集真实成绩需要另测。[实验过程](docs/results/index.md)

## 机器人前沿日报

[读最新一期](https://qianyuan1437.github.io/RUA-Atlas/daily/) · [订阅 RSS](https://qianyuan1437.github.io/RUA-Atlas/daily/feed.xml) · [历史数据](https://github.com/QianYuan1437/RUA-Atlas/tree/daily) · [运行记录](https://github.com/QianYuan1437/RUA-Atlas/actions/workflows/daily.yml)

北京时间每天 13:35 计划检索 arXiv 的 cs.RO 分类。取最近 300 条中的近一周首发论文，以去掉版本号的 arXiv 编号排除已发条目。按时效、方向、项目与代码链接、Hugging Face Daily Papers 收录情况排序，优先选不同主题，每期最多五篇。无匹配条目时保留上期。选题规则见 [daily.py](tools/daily.py)。

在[日报](https://qianyuan1437.github.io/RUA-Atlas/daily/)选择日期，点击「下载本期 Markdown」。每期都有固定的 [.md 文件](https://qianyuan1437.github.io/RUA-Atlas/daily/2026-12-29.md)，包含论文版本、原文与 PDF、可用的摘要节选、阅读问题和可选提示词。可离线阅读，或由读者自行提交给自己的 Agent。本站不调用语言模型。首期保留原有导读，RSS 保留最近 30 期。

一次读多期时，点击「按日期合并下载」，选择起止日期或近 7 天、近 30 天、全部。日期按日报出刊日计算，包含首尾两天，未出刊的日期自动跳过。浏览器按 arXiv 编号合并，保留所选期次中版本号最高的一版，附上对应的日报链接。确认期数和去重结果后，点击「合并下载 Markdown」。

抓取任务只有读取权限。独立任务使用当前仓库的临时写令牌，校验字段、日期、链接、敏感信息后仅创建 daily 分支上北京时间当天的 JSON。文件路径由写入程序固定，令牌权限本身仍覆盖仓库内容。构建时遇到异常日报会跳过该期，已审核的首期优先使用主分支样本。静态网站、Markdown 和 RSS 在发布前扫描，发现疑似凭据则停止上传。部署任务单独运行。日报与周报独立，不自动写入手册文献库。

## 每周更新

在[研究追踪周报](https://qianyuan1437.github.io/RUA-Atlas/reference/radar.html)点击「下载本期周报 Markdown」。[周报文件](https://qianyuan1437.github.io/RUA-Atlas/reference/weekly.md)与页面同时更新，保留标题命中、摘要命中、修订记录与检索范围，附论文 PDF 和可选提示词。

每周一北京时间 08:23 计划执行 [arXiv 研究追踪](.github/workflows/radar.yml)。自动筛选近 14 天的论文，检查已收录条目的版本变化，在 [radar 分支](https://github.com/QianYuan1437/RUA-Atlas/tree/radar) 保存报告并更新站点。候选论文经过人工核对后再纳入主库。可在 Actions 中选择 **Weekly arXiv radar → Run workflow** 手动刷新。

## 快速开始

**直接阅读**。下载仓库后双击根目录的 [RUA-Atlas.html](RUA-Atlas.html)，可离线按关键词、作者、主题和项目入口筛选，实验页支持调节参数。在 GitHub 上也可以从 [Markdown 目录](docs/index.md) 开始。

**复查和跟踪**。Python 3.10+ 标准库即可。以下为独立命令，在仓库根目录执行。

```bash
python tools/protocol.py             # 取固定版配置，复算评测权重与采样概率
python tools/radar.py                # 查询 arXiv 新论文，结果放进 inbox/
python tools/radar.py --versions     # 核对已收录条目的修订版
python scripts/checkout.py fast      # 可选，只拉固定提交，另可选 lento、infer、turbo
```

**本地文档站**。安装 Node.js 22 或更高版本后执行以下命令。

```bash
npm ci
npm run dev
```

修改文献库后执行 `python tools/catalog.py` 和 `npm run build`。更多细节见[维护指南](docs/reference/method.md)。

## 仓库结构

```text
docs/guide/         基础概念、研究路线、评测与跟读
docs/paper/         三篇核心论文、实验表与源码链接
docs/results/       配置核验和概率实验
docs/reference/     文献索引与维护说明
data/               结构化条目、BibTeX、固定提交与导航
scripts/            按需获取上游源码
tools/              arXiv 跟踪、目录生成、实验和离线构建
tests/              配置解析、重加权与检索去重测试
RUA-Atlas.html      可独立使用的离线手册
```

本仓库的实跑范围是工具、配置与文档。没有重新训练模型、跑完整仿真或验证实机。上游论文、代码、模型和数据遵循各自许可，使用研究成果请引用原作者。
