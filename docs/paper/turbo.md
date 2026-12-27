# TurboRUA ｜4B 模型如何从失败里学习

[Zhang 等 · 论文 v1](https://arxiv.org/abs/2612.21840v1) · [项目](https://littleor.github.io/TurboRUA/) · [源码](https://github.com/Littleor/TurboRUA) · [权重](https://huggingface.co/collections/336labs/turborua) · [训练数据](https://huggingface.co/datasets/336labs/TurboRUA-Data)

**先把 tool-free 的边界划清。** [图 2，p.4](https://arxiv.org/pdf/2612.21840v1#page=4) 中，Qwen3.5-4B 从 RGB、机器人状态、任务和交互历史生成推理与 JSON 增量动作。它不在推理时调外部定位器或高层技能，仍有底层控制器把指令变成运动。训练时还会读取部署时没有的仿真状态。

## 1　三类示范分别补什么

以“拿碗放到盘上”为例。教师可以解释为什么要先抬起，却可能在难初态上反复失败。人类示范给出了连续运动，又缺少语言推理过程。把两者放在一起还存在第三个问题，学生遭遇的偏差和专家走过的状态并不相同。

[图 3、附录 A](https://arxiv.org/pdf/2612.21840v1#page=5) 把数据构造分成三路。

1. **教师轨迹**来自大模型完成任务的尝试，保留实际走通的推理和动作。
2. **专家轨迹**利用已有示范和机器人策略回放。在夹爪开合等事件处分段、简化轨迹、转换为动作，再回仿真确认仍能成功。语言标注解释的是已经给定的动作。
3. **学生轨迹**由中间版 4B 在困难初态上自己尝试，收集成功路径。这些推理真的参与了动作选择。最终从基础模型用三路合集重新做 SFT。

[表 5](https://arxiv.org/pdf/2612.21840v1#page=15) 最有启发的一列是 LIBERO-Plus。逐步加数据后为 62.9 → 61.1 → 60.4 → 66.4。单看最后一步，加入学生轨迹后回升 6.0 个百分点。但这是累加式消融，不能证明学生单独训练就有同样效果。该表标准 LIBERO 只测 160 局。

## 2　为什么只给终局奖励不够

[§4.2，p.6–7](https://arxiv.org/pdf/2612.21840v1#page=7) 的核心是区分同一次失败里有用的前半段和无效的后半段。

- **进度**。从仿真状态判断任务链走到了哪一步。接近、抓起、运送后滑落，比原地不动提供更多信息。
- **分配**。找到最远进度对应的输出位置，后面没有带来新进度的部分只保留非正优势。另行标出重复、格式退化等 token。
- **效率**。在同等进度水平内偏好更节省动作的轨迹，减少靠提前放弃获得“高效率”的机会。

代码对读时，把[过程奖励](https://github.com/Littleor/TurboRUA/blob/b7115ec9687b4e04f605bbb5826a62b00cd95cb0/turborua/envs/libero/milestones.py#L117)中的 `progress` 和 `_grasped` 与[历史压缩](https://github.com/Littleor/TurboRUA/blob/b7115ec9687b4e04f605bbb5826a62b00cd95cb0/turborua/agent_loop/context_window.py#L218)中的 `classify` 分开。前者能使用仿真内部状态，后者从可见状态和动作推断事件。把前者偷偷搬到测试期，会改变问题本身。

## 3　第 21 轮发生什么

[图 5，p.8–9](https://arxiv.org/pdf/2612.21840v1#page=8) 设 N=20、K=3、P=4。已完成历史超过 20 轮后，保留首轮、最近三轮和至多四个重要事件轮的完整内容。其他旧轮仍留状态与动作，去掉昂贵的图像和推理。活跃抓取与未解决的空抓或滑落会优先占位。

想象第 8 轮抓起，第 19 轮滑落，第 21 轮准备放下。按时间截断可能丢失最初抓的是谁，只保留第一次成功又可能误以为物体仍在手里。保留事件并更新有效性是两件事。可接着读 [When Should Robot-Use Agents Forget?](https://arxiv.org/abs/2612.41181v1)。

## 4　主表、扰动和尾延迟

| [表 1，2,000 局](https://arxiv.org/pdf/2612.21840v1#page=10) | Spatial | Object | Goal | Long | 平均 |
| --- | ---: | ---: | ---: | ---: | ---: |
| SFT | 87.6 | 95.2 | 63.2 | 43.0 | 72.3 |
| RL | 86.0 | 95.4 | 66.0 | 51.2 | 74.7 |
| 变化，百分点 | −1.6 | +0.2 | +2.8 | +8.2 | +2.4 |

最大改善出现在长任务。空间任务反而略降。另看[表 2–3](https://arxiv.org/pdf/2612.21840v1#page=11)，RL 版在 LIBERO-Plus 的 280 局子集为 68.9%，其中机器人变化仅 37.5%。在 LIBERO-Para 的 259 局为 63.3%。三个分母对应不同问题。

[表 4](https://arxiv.org/pdf/2612.21840v1#page=14) 在单卡 RTX 5090 下测得 RL 版每动作推理中位数 3.30 秒、均值 8.62 秒、P95 为 31.05 秒。平均比同表 PEAR 快 3.6 倍，仍有很长的尾部。作者在局限性中把实机验证列为后续工作。

[表 8](https://arxiv.org/pdf/2612.21840v1#page=23) 报告 8 张 A100 80GB 上 SFT 8 小时、RL 35 小时，共 344 A100 GPU·h。这里计的是两个策略训练阶段，不宜拿来直接折算单卡消费级显卡的训练天数。

## 5　复查时最容易踩的坑

[评测脚本第 2–22 行](https://github.com/Littleor/TurboRUA/blob/b7115ec9687b4e04f605bbb5826a62b00cd95cb0/examples/eval/eval_libero.sh#L2-L22) 默认 `subset_400.json`。论文主表对应四套件各 500 局。要对照主表，检查 [libero_all.json](https://github.com/Littleor/TurboRUA/blob/b7115ec9687b4e04f605bbb5826a62b00cd95cb0/turborua/envs/libero/configs/libero_all.json)、模型版本、解码配置和实际落盘的 episode ID。[默认配置](https://github.com/Littleor/TurboRUA/blob/b7115ec9687b4e04f605bbb5826a62b00cd95cb0/turborua/envs/libero/configs/subset_400.json)给 Long 的权重是 40%，全集是 25%。若只检查脚本能否运行，就在结果里写清 400 局子集。

**自测**。能否根据 3.30 秒算出平均每分钟完成多少次抓放？不能。还缺每局动作数量、动作执行时间、重试分布，以及失败局占用的时间。可用[实验页](../results/index.md)先试一个简化模型。
