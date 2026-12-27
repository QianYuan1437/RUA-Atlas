# 一周读完主线，之后如何跟踪

## 第一周

每天留 25 分钟，读完后用自己的话写一条能被实验推翻的判断。

| 日程 | 阅读 | 当天产出 |
| --- | --- | --- |
| 第 1 天 | [从 SuperMimic 出发](start.md) | 画出抓空后的信息流，标记哪一层可以重试 |
| 第 2 天 | [OpenRUA](https://arxiv.org/abs/2610.02459v1) 与 [K1](https://arxiv.org/abs/2609.29389v2) | 列出模型自己完成与工具代办的三维计算 |
| 第 3 天 | [Fast-RUA](../paper/fast.md) | 算一组八条轨迹含有正反例的概率 |
| 第 4 天 | [Lento](../paper/lento.md) | 把表 3、6、7 的计时起点和终点画在一起 |
| 第 5 天 | [TurboRUA](../paper/turbo.md) | 复算四个套件的变化，核验评测局数 |
| 第 6 天 | [六组对读](routes.md) | 挑一个新项目，写下最有说服力的对照与缺失的对照 |
| 第 7 天 | [评测指南](compare.md) 与 [实验](../results/index.md) | 设计一次能区分感知错误和动作过期的仿真测试 |

## 每周跟进

先看[研究追踪](../reference/radar.md)。每周一北京时间 08:23 计划运行，筛查最近 14 天内首次提交的候选和已收录条目的新版本。两期之间有重叠，方便补读。自动化只更新独立的 [radar 分支](https://github.com/QianYuan1437/RUA-Atlas/tree/radar)，不会替你把候选认定为推荐论文。

想随时刷新，可打开 [Weekly arXiv radar](https://github.com/QianYuan1437/RUA-Atlas/actions/workflows/radar.yml)，选择 Run workflow 和 main。运行成功后自动重新发布站点。也可在本地运行 `python tools/weekly.py`，结果写入 `inbox/weekly/`，不会发布到 GitHub。

想扩大检索范围，可以在仓库根目录执行以下命令。只需要 Python 3.10+ 标准库和网络。

```bash
python tools/radar.py
python tools/radar.py --versions
```

第一条读取 arXiv 的 cs.RO 新提交，默认只看最近返回的 60 条，按 ID 与本库去重。第二条专查已收录 ID 的新版本。两次访问之间建议至少间隔 3 秒。文件写入本地 `inbox/`，日期为 UTC，原始条目只作候选。查询保留在文件顶部，结果不会自动发布或改写正文。若上周未读完，同一候选下周仍可能出现。

默认词组覆盖 robot-use、agentic manipulation 等。只看标题容易漏掉系统和评测工作，可换一个检索式。

```bash
python tools/radar.py --query 'cat:cs.RO AND (abs:"embodied agents" OR abs:"robotic manipulation")' --limit 100
```

建议每周只选三篇，各花十分钟。第一篇改变模型的输入输出，第二篇讨论失败或评测，第三篇挑战你上周的判断。先看实验设置、基线和消融，再决定是否读算法。网页上的演示可用来找现象，缺少分母时不用于估计成功率。

## 一条可以长期积累的笔记

```text
日期、arXiv ID 与版本、作者项目、源码 SHA
先前判断
它改变的唯一关键条件是什么
与它最接近的旧工作
最能支持结论的一张表、页码和对照
另一个也能解释结果的原因
我会增加的一项控制实验
读完后我修改了哪条判断
```

维护索引时在 `data/papers.json` 添加同结构记录，主题沿用已有分类或新建，项目链接不确定就留空。运行 `python tools/catalog.py` 更新 Markdown 和 BibTeX，再运行 `npm run build` 更新网站与单文件版。具体检查见[维护与来源](../reference/method.md)。
