# 维护与来源

整理日期为 2026-12-27。以机器人操作为主，纳入少量基础工作、人形控制和相邻智能体研究。按首次提交时间列年表，固定版本链接用于溯源。本次范围内最新首次提交为 2026-12-24。这是一份人工选读，检索词和选题会遗漏没有使用相关术语的团队。

## 哪些材料核对到了哪一步

- **三篇专题**核对了 arXiv PDF 的方法、实验表和上游指定源码。文中的情境、推算与建议实验是本仓库的解释。结果来自各自作者，没有在此重新训练或跑机器人。
- **扩展条目**依据 arXiv Atom 元数据、摘要和部分项目页整理。项目链接是延伸入口，未逐个验证依赖与可运行性。若同一项目有新版，先按专题固定版本读。
- **选题线索**还包括 [Awesome-RUA](https://github.com/hushuguo/Awesome-RUA)、[研究者综述](https://garylee1210.github.io/en/RUA-Survey/) 和 [RUA Leaderboards](https://littleor.github.io/RUA-Leaderboards/)。实验数字回到各篇原文核对。目录设计参考 [SuperMimic-Auto](https://github.com/QianYuan1437/SuperMimic-Auto)。
- **版本维护**。三篇核心论文更新时，核对正文、附录、表头和 README。保留差异记录，再改专题引用。上游代码版本独立记录在 `data/upstream.json`，修改后同步更换专题内永久链接。

## 本地使用

仓库根目录运行 `npm ci` 后执行 `npm run dev`，进入带本地全文搜索的 VitePress 站点。运行 `npm run build` 导出静态站到 `docs/.vitepress/dist/` 并产生可双击的 `RUA-Atlas.html`。若只阅读单文件，无需 Node、Python 或联网。跳转外部论文、代码和权重仍需网络。

源码阅读时按需运行 `python scripts/checkout.py fast`，可选 `fast`、`lento`、`infer`、`turbo`。脚本从对应 GitHub 仓库取固定提交到 `third_party/`，已存在目录将拒绝覆盖。只拉取代码，不装依赖。Lento 的 RPent 分支为 `dev/rpent-lento`。需要运行仿真时按上游安装文档单独建环境，记录 GPU、驱动、模拟器版本和模型版本。

## 校验与部署

- `python tools/catalog.py --check` 对照数据检查目录、文献条目、文内相对链接与上游固定版本。
- `python -m unittest discover -s tests` 检查检索去重、评测配置的解读和教学计算。
- `npm run build` 构建 VitePress 和离线 HTML。以子路径托管时设置 `VITEPRESS_BASE`，例如 `/RUA-Atlas/`。每次推送到 main 或周报生成成功后都会构建并部署 Pages。可在 Actions 中手动运行 Deploy RUA Atlas。
- 主分支的研究追踪页和离线文件保存发布时的快照。线上部署时优先读取 radar 分支的最新报告。若 arXiv 未返回完整版本数据，追踪工作流会失败并保留上期报告。[查看周报历史](https://github.com/QianYuan1437/RUA-Atlas/commits/radar/)。

论文、模型、软件和数据各有其许可。本库以链接指向上游，不附第三方论文 PDF、权重或数据。
