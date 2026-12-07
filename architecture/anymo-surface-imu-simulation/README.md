# AnyMo · 从人体表面的传感器位置读到惯性信号

<!-- CATEGORY NAV -->
[Teaser](../../teaser/README.md) · [Architecture](../README.md) · [Element](../../element/README.md) · [总目录](../../CATALOG.md)
<!-- END CATEGORY NAV -->

NeurIPS 2026 · arXiv 2605.22715v3 · 图 2，第 4 页

![AnyMo · 从人体表面的传感器位置读到惯性信号](preview.png)

人体网格的重影表示连续姿态，虚线将同一身体部位连到局部坐标系，以及该处传感器随时间产生的信号。

## 怎样读这张图

先沿时间箭头看人体姿态变化，再看右上角的惯性测量单元（IMU）。体表法向与两个切向方向给出局部参考系。右侧蓝、橙、绿分别对应三个轴，每个轴都画出加速度和角速度。

## 构图借鉴

需要把测点位置和多通道曲线放在一幅图里时，保留一个完整对象作为定位图。用引线指明测点，再让坐标轴与曲线共享颜色，读者就能追溯每条信号的空间来源。

## 原件与编辑范围

作者 PDF 保留矢量路径和文字对象，另含 4 处嵌入位图。

[作者原件](original.pdf) · [原文插图命令](figure-inclusion.tex) · [来源与文件校验](metadata.json)

## 出处与许可

Baiyu Chen, Zechen Li, Wilson Wongso, Lihuan Li, Xiachong Lin, Hao Xue, Benjamin Tag, Flora Salim. *AnyMo: Geometry-Aware Setup-Agnostic Modeling of Human Motion in the Wild*. NeurIPS 2026. [论文第 4 页](https://arxiv.org/pdf/2605.22715v3#page=4) · [项目页](https://anymo-project.github.io/) · [作者源文件](https://arxiv.org/src/2605.22715v3)

作者在该版本的 arXiv 记录中声明 CC BY 4.0。复用时请保留作者、来源、许可及改动说明。 [许可声明](https://arxiv.org/abs/2605.22715v3) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) · [修改记录](RIGHTS.source.txt)

## 同篇论文的实验图

[图 5 · 对照惯性信号、模型描述与人工参考](../../multipanel/anymo-motion-caption-examples/README.md) · [图 6 · 用三幅 UMAP 对照真实与合成信号的表示](../../multipanel/anymo-real-synthetic-umap/README.md)

<!-- BEGIN FIGURE LINKS -->
## 关联范例与元素

同论文的其他图：[AnyMo · 从四类方法对照读到三类任务的九项指标](../../teaser/anymo-methods-and-results/README.md) · [AnyMo · 用两种传感器布局画出跨视图预训练](../anymo-cross-view-pretraining/README.md) · [AnyMo · 将指令微调与推理并排画在一张图里](../anymo-instruction-tuning-inference/README.md)

**可搭配的现有元素：** [正弦信号](../../element/svg/tabler-wave-sine.svg) · [函数图形](../../element/svg/tabler-graph.svg)

这些元素按表达功能关联，并非从本论文原图拆出；来源和许可仍以各元素记录为准。

[范例与元素对照表](../../element/with-examples.md) · [元素分类目录](../../element/README.md)
<!-- END FIGURE LINKS -->
