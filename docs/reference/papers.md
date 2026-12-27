# 论文与项目索引

收录 50 篇，按问题分组，组内新到旧。日期为 arXiv 首次提交日，链接锁定查阅版本。项目入口包括代码仓库和作者主页。每条末尾的问题是阅读建议。

先读 [三篇专题的比较](../guide/compare.md)，或看[筛选与核对范围](method.md)。

## 起点 · 6

### OpenVLA

2024-06-13 · [2406.09246v3](https://arxiv.org/abs/2406.09246v3) · [项目](https://github.com/openvla/openvla) · Moo Jin Kim 等

**OpenVLA: An Open-Source Vision-Language-Action Model**

开源通用视觉语言动作模型，给理解从图像和指令到动作的映射提供一个基线。 面对新机器人，归一化参数、动作坐标系和采样频率要改哪些？

### RT-2

2023-07-28 · [2307.15818v1](https://arxiv.org/abs/2307.15818v1) · Anthony Brohan 等

**RT-2: Vision-Language-Action Models Transfer Web Knowledge to Robotic Control**

把机器人动作表示为可生成的符号，让网页视觉语言知识参与动作预测。 与直接生成末端指令的 RUA 对读，区分动作编码、交互历史和训练数据。

### VoxPoser

2023-07-12 · [2307.05973v2](https://arxiv.org/abs/2307.05973v2) · [项目](https://voxposer.github.io/) · Wenlong Huang 等

**VoxPoser: Composable 3D Value Maps for Robotic Manipulation with Language Models**

将语言约束投到三维价值图中，让规划器求运动轨迹。 语言模型与几何规划器之间传递的是什么？遮挡会破坏哪一步？

### Reflexion

2023-03-20 · [2303.11366v4](https://arxiv.org/abs/2303.11366v4) · Noah Shinn 等

**Reflexion: Language Agents with Verbal Reinforcement Learning**

相邻的通用智能体工作。把失败反馈写成语言记忆，供后续尝试使用。 跨回合保留的经验，怎样和仅在上一局有效的物体位置分开？

### Code as Policies

2022-09-16 · [2209.07753v4](https://arxiv.org/abs/2209.07753v4) · [项目](https://code-as-policies.github.io/) · Jacky Liang 等

**Code as Policies: Language Model Programs for Embodied Control**

语言模型生成可执行程序，把感知函数、坐标计算与控制逻辑组合起来。 写出正确循环和看准物体这两项能力，哪一项由程序库提供？

### SayCan

2022-04-04 · [2204.01691v2](https://arxiv.org/abs/2204.01691v2) · [项目](https://say-can.github.io/) · Michael Ahn 等

**Do As I Can, Not As I Say: Grounding Language in Robotic Affordances**

把“语言上该做什么”和“当前能做成什么”分别打分，再从技能库里选择。 如果库里根本没有开抽屉的技能，换更强的规划器能解决吗？

## 接口与代码 · 9

### GroundedRUA

2026-12-24 · [2612.41331v1](https://arxiv.org/abs/2612.41331v1) · Yuanshuai Li 等

**GroundedRUA: Local Physical Grounding for Long-Horizon Robot-Use Agents**

利用本地观测与机器人状态，在执行前后检查可行性与实际偏差。 哪些错误可以在动作发出前被几何约束筛掉？

### The Harness

2026-12-23 · [2612.39739v1](https://arxiv.org/abs/2612.39739v1) · Sihan Xu 等

**The Harness: One Agent Harness for Anything that Acts**

对常规程序、学习策略和语言模型分配不同责任，用程序守卫检查每一步。 相同技能怎样在不同硬件上定义一致的失败语义？

### Robo-Pi

2026-12-23 · [2612.38661v1](https://arxiv.org/abs/2612.38661v1) · Hengyi Liu 等

**What Makes a Good Harness for Robot-Use Agents?**

允许后台控制程序在模型思考时读取传感器并纠偏，还能在运动前检查规划路径。 将低延迟纠偏放入程序后，模型需要再规划的次数会怎样变化？

### Native-RUA

2026-12-17 · [2612.28879v1](https://arxiv.org/abs/2612.28879v1) · Zidong Wang 等

**Native-RUA: Learning to Use Robots Beyond Action Policies**

模型写 Python 子目标并给出二维定位，校准几何提供三维锚点，执行器返回新观测与回执。 名称里有 Native，哪些定位计算仍在模型外完成？

### PyRUA-Coder 1.0

2026-12-10 · [2612.17172v1](https://arxiv.org/abs/2612.17172v1) · [项目](https://dagroup-pku.github.io/PyRUA-Lean/coder/) · Ruiyang Si 等

**PyRUA-Coder 1.0: Towards a Real-Time Open-World Robot-Use Agent**

在可执行 Python 旁保留语义信息，使动作、函数调用与任务记忆共用一种表示。 只保留可执行部分，下一轮会丢掉哪些任务约束？

### AMP1

2026-11-06 · [2611.09892v4](https://arxiv.org/abs/2611.09892v4) · [项目](https://apple-aiml-research.github.io/ml-amp/) · Omid Bagherieh 等

**On Agentic Manipulation Policies**

让智能体生成操作程序，研究无需任务示范的零样本仿真与实机控制。 比较 RoboLab 成绩前，先核对模型、工具权限和每局预算。

### OpenRUA

2026-10-01 · [2610.02459v1](https://arxiv.org/abs/2610.02459v1) · [项目](https://github.com/terminalworld/OpenRUA) · Zhaoyang Chu 等

**OpenRUA: Robot-Use Agents Are Zero-Shot Visuomotor Policies**

以工作目录、终端和 ROS 2 文档作为接口，让编程智能体自己组织感知与控制程序。 用最少的专用封装，代价会转移到调试轮数和等待时间吗？

### Robo-Harness K1

2026-09-24 · [2609.29389v2](https://arxiv.org/abs/2609.29389v2) · [项目](https://github.com/Robo-Harness/k1) · Zexi Li 等

**Robo-Harness K1: Harnessing Robot-Use Agents via Perception Augmentation**

给模型可反复查询的空间测量能力，比较引入感知工具前后的表现。 空间类任务的变化和非空间任务是否一致？

### Show-Harness

2026-09-09 · [2609.10522v1](https://arxiv.org/abs/2609.10522v1) · Yanzhe Chen 等

**Show-Harness: Just a VLM Agent Can Play Robots**

让视觉语言模型通过统一接口作出细粒度操作决策，同时研究闭源零样本与小模型适配。 把一个动作拆成更多轮次后，定位精度能否抵消推理开销？

## 技能与控制 · 9

### ProDigi

2026-12-24 · [2612.41434v1](https://arxiv.org/abs/2612.41434v1) · Sooyoung Kim 等

**ProDigi: Towards Generalized Dexterous Manipulation with Agentic Policies**

让智能体结合机器人模型、相机标定和运动检查，为多关节灵巧操作编写程序。 从平行夹爪换到灵巧手后，最先失效的是哪一项动作假设？

### Open-Ended Capability Expansion

2026-12-24 · [2612.40243v1](https://arxiv.org/abs/2612.40243v1) · Xingrong Diao 等

**Open-Ended Capability Expansion for Robots with General-Purpose Agents**

研究通用智能体如何寻找、改造或训练新能力来完成机器人任务。 把工具开发工时计入预算后，还能否与预装工具的系统公平比较？

### HomeBody

2026-12-22 · [2612.36163v1](https://arxiv.org/abs/2612.36163v1) · Gio Huh 等

**HomeBody: A Humanoid That Explores, Remembers, and Acts on Its Own**

让 G1 在探索中积累环境信息，再为跨房间目标组合已有技能。 哪些知识可以跨任务保存，哪些物体位置必须重新确认？

### CodeScaff

2026-12-10 · [2612.16912v2](https://arxiv.org/abs/2612.16912v2) · Jinhe Tang 等

**CodeScaff: From Agent-Written Programs to Zero-Shot Mobile Bimanual Visuomotor Policies**

程序提供动作建议，评价器选择更好的动作，再用示范和学生访问状态上的纠偏来训练视觉运动策略。 训练时依赖程序，部署时还保留哪些依赖？

### InSync

2026-12-01 · [2612.04415v1](https://arxiv.org/abs/2612.04415v1) · Junwei Yu 等

**InSync: Aligning System 1 and System 2 in Agentic Robotics via Reinforcement Learning**

训练时用世界状态验证器同时检查动作前的预期与执行后的计划修正。 夹爪空抓后，下一条指令会不会仍假定物体在手中？

### Harness²

2026-11-30 · [2611.41846v2](https://arxiv.org/abs/2611.41846v2) · Zekai Li 等

**Harness$^2$: Building Robotic Harnesses with a VLM Harness for Fine-Grained Manipulation**

让编程智能体搭建训练流程，为接触密集操作准备专门的感知或控制能力。 评估时节约的决策时间，前期用了多少仿真和调试来换取？

### X-Harness

2026-11-25 · [2611.34778v2](https://arxiv.org/abs/2611.34778v2) · Yuxiang Lai 等

**Toward Agentic Robotics: A Large-Scale Study of Harness Design for Robot-Use Agents**

系统改变程序结构、策略接管和工具分工，考察同一模型在不同封装下的变化。 强规划器配弱动作策略时，在哪一步干预最有效？

### SuperMimic

2026-10-20 · [2610.28480v3](https://arxiv.org/abs/2610.28480v3) · [项目](https://github.com/HybridRobotics/supermimic) · Qiayuan Liao 等

**SuperMimic: Scaling Humanoid Whole-Body Control with One Differentiable World Model**

用可微世界模型训练人形动作跟踪。作为底层能力参照，帮助区分轨迹跟踪和任务规划。 跟踪误差很小，为什么仍不能推出端杯成功？

### Harness VLA

2026-07-09 · [2607.08448v5](https://arxiv.org/abs/2607.08448v5) · [项目](https://github.com/RLinf/RPent) · Yixian Zhang 等

**Harness VLA: Steering Frozen VLAs into Reliable Manipulation Primitives via Memory-Guided Agents**

把冻结的 VLA 作为可重试的接触技能，与定位、运输等解析原语组合。 如何判断应重调技能，还是先把机械臂移回适合调用的起点？

## 训练 · 8

### RUA-R1

2026-12-24 · [2612.41437v1](https://arxiv.org/abs/2612.41437v1) · Zhexuan Xu 等

**RUA-R1: Scaling Reinforcement Learning across Heterogeneous Simulators for Robot-Use Agents**

把在线强化学习扩展到七个模拟器，联合改变外观、动力学和机器人形态。 相同采样预算下，增加任务数量与增加物理引擎多样性各带来多少增益？

### ETA0

2026-12-24 · [2612.40976v1](https://arxiv.org/abs/2612.40976v1) · Yifei Zhang 等

**$η_0$: On the Emergence of Robot Use Capabilities in Agentic Models**

通过 OpenETA 统一仿真与实机接口，检查小范围模拟示范能否迁移到新环境。 仅五次移块恢复成功可以支持多强的结论？

### Datum

2026-12-21 · [2612.35146v1](https://arxiv.org/abs/2612.35146v1) · Chubin Zhang 等

**Datum: A Simple yet Surprisingly Strong Baseline for Native Robot-Use Agents**

从仿真器状态脚本化生成推理与动作示范，用来解决小模型早期成功太少的问题。 完全拿掉某个技能的示范，后续 RL 能重新发现它吗？

### PEAR-Go

2026-12-17 · [2612.29072v1](https://arxiv.org/abs/2612.29072v1) · [项目](https://github.com/czg1225/PEAR-Go) · Zigeng Chen 等

**PEAR-Go: Learning to Use Robots Efficiently**

用短小、可验证的子任务增加反馈密度，对过长推理施加成本，并删除已完成阶段的部分历史。 切分后是否还测了跨阶段依赖和长任务？

### TurboRUA

2026-12-14 · [2612.21840v1](https://arxiv.org/abs/2612.21840v1) · [项目](https://github.com/Littleor/TurboRUA) · Dengming Zhang 等

**Think Faster, Act Better: Scaling Down Tool-Free Robot-Use Agents**

先为 4B 模型补齐示范覆盖，再用进度信号训练，推理期按抓取事件保留上下文。 表 4 中均值与尾部差多大？训练时知道的进度在部署时还可见吗？

### Fast-RUA

2026-12-03 · [2612.06021v3](https://arxiv.org/abs/2612.06021v3) · [项目](https://github.com/roboterax/Fast-RUA) · Yanjiang Guo 等

**Fast-RUA: Post-Training a Real-Time Robot-Use Agent**

用三维工具、简短示范和在线强化学习降低几何推理与探索成本。 图 5 的训练成功率与图 4 的迁移结果各能支持什么结论？

### PEAR

2026-11-13 · [2611.18562v2](https://arxiv.org/abs/2611.18562v2) · [项目](https://github.com/mit-han-lab/pear) · Jiaming Tang 等

**Training Reasoning Models in Simulation to Natively Use Real Robots**

用仿真强化学习让推理模型学会直接操作机器人，观察任务变化后的迁移。 当小模型在第一批轨迹里几乎从未成功时，训练还能获得什么信号？

### CaPtain

2026-10-29 · [2610.40799v3](https://arxiv.org/abs/2610.40799v3) · [项目](https://github.com/waltstephen/CaPtain) · Yijia Fan 等

**CaPtain: Post-Training Open Robot-Use Agents with a Physics Critic**

用物理评价信号给程序式操作提供更细的训练反馈。 如果只知道整局成功与否，还能定位哪次调用造成失败吗？

## 实时系统 · 5

### JevBot

2026-12-23 · [2612.38446v1](https://arxiv.org/abs/2612.38446v1) · Tianshan Zhang 等

**JevBot: Embodied Decision Models as Efficient Robot-Use Agents**

一次前向同时回答八个关键帧选择题，由规划器接手运动，避免逐字生成。 离散候选未覆盖目标姿态时，后端规划还能补偿多少？

### BBM

2026-12-22 · [2612.36600v1](https://arxiv.org/abs/2612.36600v1) · Haoran Lv 等

**BBM: Brain-Body Models for Real-Time Embodied Intelligence**

将不同时间尺度的语义决策和本地控制通过带时间戳的通信连接。 动作正在进行时，哪一层判断新指令应在何时生效？

### SPAR

2026-12-14 · [2612.22941v2](https://arxiv.org/abs/2612.22941v2) · [项目](https://github.com/manyuan97/spar) · Manyuan Zhang 等

**Scaling Native Robot Use in Foundation Models from Pre-Training to Real-Time Deployment**

把多平台轨迹转成动作对话，同时优化原生控制模型与推理引擎。 模型每步推理、传感器到动作、执行到稳定分别要多久？

### Lento 1.0

2026-12-11 · [2612.18627v2](https://arxiv.org/abs/2612.18627v2) · [项目](https://github.com/RLinf/RPent/tree/dev/rpent-lento) · Yixian Zhang 等

**Lento 1.0: Unlocking Real-time Generalist Robot-Use Agents via Minimal-Complete Interfaces**

用一小组动作原语、结构化回执和独立观察机制，把决策与动作监控分开。 为什么表 3 的 0.89 秒不能用来推算整局时长？

### FlashRUA

2026-12-08 · [2612.13580v4](https://arxiv.org/abs/2612.13580v4) · Lin Yao

**FlashRUA: Slow-Early, Fast-Late Robot-Use Agents via Amortized Action Queues, Quick Preemption, and Queue-Level RL**

提前排队多段微动作，轻量视觉监控可以中断队列，减少等待大模型的次数。 暂停仿真的多次尝试与连续物理时间的一次尝试有何差别？

## 记忆与适应 · 6

### RUA-Forget

2026-12-24 · [2612.41181v1](https://arxiv.org/abs/2612.41181v1) · [项目](https://github.com/yikise/RUA-Forget) · Yi Zhang 等

**When Should Robot-Use Agents Forget?**

从相同抓后状态分支，检查滑落与保持抓稳时清除历史的相反后果。 先判断抓取是否仍然有效，还是统一按长度丢弃历史？

### LoopRUA

2026-12-24 · [2612.40549v1](https://arxiv.org/abs/2612.40549v1) · Jiaming Wang

**LoopRUA: A Self-Improving Robot-Use Agent: the Winning Solution to PhyRC 2027 Phase 1**

两台移动操作机器人协同给假人穿衣，固定模型权重，在有人监督的仿真循环里改进程序。 人工反馈和可见布局分别贡献了什么？如何测新衣料上的迁移？

### WorldRUA

2026-12-23 · [2612.38306v1](https://arxiv.org/abs/2612.38306v1) · Guangyang Wu 等

**WorldRUA: Zero-Shot Robot-Use Agents with a Built-in World Model**

把内部场景表示的精度集中在下一次接触附近，在证据不足时再观察。 何时可以沿用预测，何时必须付出重新感知的时间？

### COHERE

2026-12-16 · [2612.27471v2](https://arxiv.org/abs/2612.27471v2) · [项目](https://hydrofoooil.github.io/COHERE/) · Ting Mao 等

**Scaling Unattended Evolution of Robot-Use Agents in the Real World**

将场景复位纳入真实机器人的自主练习，让执行和反思异步推进。 复位本身失败会怎样改变下一轮数据的难度？

### Bayesian-RUA

2026-12-14 · [2612.22791v1](https://arxiv.org/abs/2612.22791v1) · [项目](https://github.com/DataArcTech/Bayesian-RUA) · Xiaojun Wu 等

**Bayesian-RUA: Posterior-Guided Epistemic Control Across Robot-Use Agents**

对深度与失败类型维护不确定性，依据失败证据决定何时需要腕部复核。 固定每次都复核的基线用了多少额外动作？

### Robota-RSI

2026-12-08 · [2612.13193v1](https://arxiv.org/abs/2612.13193v1) · Yunze Liu 等

**Robota-RSI: Toward Unified Harness Pre-Training, Consolidation, and Post-Training for Robot-Use Agents**

在任务间积累可复用技能，再给目标任务一份可继续改动的副本。 换底座后保留多少增益？测试期间能否继续写入？

## 评测 · 7

### RUA-Arena

2026-12-22 · [2612.37516v2](https://arxiv.org/abs/2612.37516v2) · [项目](https://github.com/xwzhang221/RUA-Arena) · Xingwu Zhang 等

**RUA-Arena: Benchmarking Recursive Self-Improvement for Robot-Use Agents**

把练习、冻结、迁移分开，比较不同基础模型和可积累经验的智能体。 冻结时具体保存了程序、文本、权重还是环境状态？

### RUABench

2026-12-15 · [2612.25287v2](https://arxiv.org/abs/2612.25287v2) · [项目](https://ruabench.github.io/) ·  RUABench Team 等

**RUABench: A Real-Time Dynamic Manipulation Benchmark for Robot-Use Agents**

用持续变化的场景和多档计时条件检查推理期间物理世界继续运动的影响。 相同模型在放宽和收紧期限时，增加推理的边际收益如何变化？

### Embodied First Exam

2026-11-09 · [2611.12177v1](https://arxiv.org/abs/2611.12177v1) · [项目](https://github.com/mll-lab-nu/embodied-first-exam) · Kangrui Wang 等

**Embodied First Exam**

专门面向编程智能体的跨机器人任务，标注失败发生在哪个阶段。 失败来自环境接入、程序错误，还是接触后的控制？

### RoboLab

2026-04-10 · [2604.09860v4](https://arxiv.org/abs/2604.09860v4) · [项目](https://github.com/NVlabs/RoboLab) · Jenai Xuning Yang 等

**RoboLab: A High-Fidelity Simulation Benchmark for Analysis of Task Generalist Policies**

用高保真仿真增加跨域测试难度，适合追查训练任务上的优势能否带到新环境。 评测配置里的相机、任务子集和初态是否一致？

### LIBERO-Para

2026-03-30 · [2603.28301v3](https://arxiv.org/abs/2603.28301v3) · [项目](https://github.com/cau-hai-lab/LIBERO-Para) · Chanyoung Kim 等

**LIBERO-Para: A Diagnostic Benchmark and Metrics for Paraphrase Robustness in VLA Models**

固定任务语义，改变措辞，检查机器人是否仍操作正确对象。 把目标绑定错误和抓取失败分开计数，结论会变吗？

### LIBERO-PRO

2025-10-04 · [2510.03827v2](https://arxiv.org/abs/2510.03827v2) · [项目](https://github.com/Zxy-MLlab/LIBERO-PRO) · Xueyang Zhou 等

**LIBERO-PRO: Towards Robust and Fair Evaluation of Vision-Language-Action Models Beyond Memorization**

通过受控扰动检查原始任务高分是否依赖熟悉的布局或目标组合。 只换目标和同时换场景，哪一个对照更能诊断指令理解？

### LIBERO

2023-06-05 · [2306.03310v2](https://arxiv.org/abs/2306.03310v2) · [项目](https://libero-project.github.io/) · Bo Liu 等

**LIBERO: Benchmarking Knowledge Transfer for Lifelong Robot Learning**

以终身学习为出发点，分别考察空间关系、物体、目标等知识的迁移。 看到 LIBERO 一词，先找任务编号、套件和每任务初态数。
