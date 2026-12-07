# MAC · 在方法示意图下对齐鲁棒性、耗时和显存

<!-- CATEGORY NAV -->
[Teaser](../README.md) · [Architecture](../../architecture/README.md) · [Element](../../element/README.md) · [总目录](../../CATALOG.md)
<!-- END CATEGORY NAV -->

[全文成果总览 · Highlights](../README.md#highlights) · CVPR 2026 · arXiv 2606.06938v1 第 1 页，图 1

[视频 00:40 · 全部 25 幅图](../../sources/video-figures-2026-12-07/README.md)

![MAC · 在方法示意图下对齐鲁棒性、耗时和显存](preview.png)

三个方法各占一列。上半幅并排展示 CLIP 的测试时处理流程，下半幅用相同的三行直接比较鲁棒准确率、单图耗时与显存。

## 怎样读这张图

先横向看三行数值，再沿一列向上看相应流程。论文图 1 中，R-TPT、TTC、MAC 的鲁棒准确率依次为 37.5%、6.8%、45.2%，结果取十个细粒度识别数据集的平均值。TTC 的耗时和显存最低（0.08 秒、0.25 GB），MAC 为 0.14 秒、0.27 GB。作者同时保留了方法优势和代价。

## 构图借鉴

当论文主张效果与效率兼顾时，让每列始终对应一个方法，每行只放一种单位。符号帮助扫读，旁边的数值能说明两种“快”究竟相差多少。

## 原件与出处

作者 PDF 保留矢量路径和文字，包含 39 处嵌入位图。 [作者原始 PDF](original.pdf) · [原文插图命令](figure-inclusion.tex) · [来源与校验记录](metadata.json)

Sunoh Kim, Daeho Um. *When CLIP Sees More, It Fights Back Harder: Multi-View Guided Adaptive Counterattacks for Test-Time Adversarial Robustness*. CVPR 2026. [论文图 1](https://arxiv.org/pdf/2606.06938v1#page=1) · [项目](https://github.com/sunoh-kim/MAC) · [作者源包](https://arxiv.org/src/2606.06938v1)

作者在该 arXiv 版本声明 CC BY 4.0。复用时保留署名、论文来源、许可和修改说明。 [许可依据](https://arxiv.org/abs/2606.06938v1) · [条款](https://creativecommons.org/licenses/by/4.0/) · [修改记录](RIGHTS.source.txt)

<!-- BEGIN FIGURE LINKS -->
## 关联范例与元素

**可搭配的现有元素：** [时钟](../../element/svg/tabler-clock.svg) · [四格网格](../../element/svg/tabler-layout-grid.svg)

这些元素按表达功能关联，并非从本论文原图拆出；来源和许可仍以各元素记录为准。

[范例与元素对照表](../../element/with-examples.md) · [元素分类目录](../../element/README.md)
<!-- END FIGURE LINKS -->
