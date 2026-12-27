# 两个不用 GPU 的实验

2026-12-27 在 Windows 用 Python 3.15 实跑。第一个读取上游配置，第二个验证概率公式。没有加载模型或执行机器人任务。网页里的滑块可调整假设，Markdown 离线阅读时直接看下表。

## 实验一　只换任务比例，分数会变多少

[TurboRUA 评测入口](https://github.com/Littleor/TurboRUA/blob/b7115ec9687b4e04f605bbb5826a62b00cd95cb0/examples/eval/README.md) 提供[默认子集](https://github.com/Littleor/TurboRUA/blob/b7115ec9687b4e04f605bbb5826a62b00cd95cb0/turborua/envs/libero/configs/subset_400.json)和[全集](https://github.com/Littleor/TurboRUA/blob/b7115ec9687b4e04f605bbb5826a62b00cd95cb0/turborua/envs/libero/configs/libero_all.json)。我把每份 JSON 展开成 `(suite, task_id, trial_id)`，检查是否重复，再按套件计数。子集的 400 个初态全部包含在全集中。

| 配置 | Spatial | Object | Goal | Long | 总数 |
| --- | ---: | ---: | ---: | ---: | ---: |
| 默认 | 80 | 80 | 80 | 160 | 400 |
| 全集 | 500 | 500 | 500 | 500 | 2,000 |
| [表 1](https://arxiv.org/pdf/2612.21840v1#page=10) RL 分项成功率 | 86.0% | 95.4% | 66.0% | 51.2% | — |

假设四项能力完全不变，只改变题目构成。用表里的分项率分别乘以上述两组比例，再求和。等权时是 74.65%，论文显示为 74.7%。默认比例下为 69.96%，相差 4.69 个百分点。

**69.96% 是重加权推算。** 子集选中的初态可能更容易或更困难，真实成绩必须逐局评测。这个实验说明单是题目配比就足以改变总分。

## 实验二　成功率越高，越容易学吗

[Fast-RUA §3.3](https://arxiv.org/pdf/2612.06021v3#page=5) 每组八条轨迹，需要同时出现成功和失败。假定每次独立且成功率相同，从 1 中扣掉全成功和全失败的概率。

| 单次成功概率 | 一组能看到正反例的概率 |
| ---: | ---: |
| 1% | 7.73% |
| 20% | 83.22% |
| 50% | 99.22% |
| 99% | 7.73% |

两端都很难获得组内对比。一个可能的训练策略是优先采样还有分歧的初态。由于同一初态可能导致高度相似的轨迹，真实训练还需测每组的经验分布。

## 自己运行

```bash
python tools/protocol.py
```

默认联网读取两份固定提交的 JSON，不下载权重。已有源码时也可离线运行。

```bash
python tools/protocol.py --configs third_party/turbo/turborua/envs/libero/configs
```

对照 [TurboRUA 的论文与代码](../paper/turbo.md) 或返回[评测指南](../guide/compare.md)。
