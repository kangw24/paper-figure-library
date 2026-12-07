# AnyMo · 将指令微调与推理并排画在一张图里

<!-- CATEGORY NAV -->
[Teaser](../../teaser/README.md) · [Architecture](../README.md) · [Element](../../element/README.md) · [总目录](../../CATALOG.md)
<!-- END CATEGORY NAV -->

NeurIPS 2026 · arXiv 2605.22715v3 · 图 4，第 6 页

![AnyMo · 将指令微调与推理并排画在一张图里](preview.png)

左半幅画出惯性信号与文本的对比学习、指令微调及其训练目标，右半幅沿用同一个语言模型，展开活动识别、双向检索与动作描述三种用途。

## 怎样读这张图

先从左侧区分配对数据与指令数据，跟随不同颜色的箭头找到两个相似度矩阵和交叉熵目标。再从右侧头部、前臂的实测信号读起，查看池化模块与语言模型输出头各自通向哪些任务。火焰与雪花标出可训练和冻结的模块。

## 构图借鉴

训练与推理共用的模块沿用名称、外形和颜色。把训练目标放在训练侧的出口，把可交付的任务放在推理侧的出口，让读者看清两种阶段如何使用同一模型。

## 原件与编辑范围

作者 PDF 保留矢量路径和文字对象，另含 4 处嵌入位图。

[作者原件](original.pdf) · [原文插图命令](figure-inclusion.tex) · [来源与文件校验](metadata.json)

## 出处与许可

Baiyu Chen, Zechen Li, Wilson Wongso, Lihuan Li, Xiachong Lin, Hao Xue, Benjamin Tag, Flora Salim. *AnyMo: Geometry-Aware Setup-Agnostic Modeling of Human Motion in the Wild*. NeurIPS 2026. [论文第 6 页](https://arxiv.org/pdf/2605.22715v3#page=6) · [项目页](https://anymo-project.github.io/) · [作者源文件](https://arxiv.org/src/2605.22715v3)

作者在该版本的 arXiv 记录中声明 CC BY 4.0。复用时请保留作者、来源、许可及改动说明。 [许可声明](https://arxiv.org/abs/2605.22715v3) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) · [修改记录](RIGHTS.source.txt)

## 同篇论文的实验图

[图 5 · 对照惯性信号、模型描述与人工参考](../../multipanel/anymo-motion-caption-examples/README.md) · [图 6 · 用三幅 UMAP 对照真实与合成信号的表示](../../multipanel/anymo-real-synthetic-umap/README.md)

<!-- BEGIN FIGURE LINKS -->
## 关联范例与元素

同论文的其他图：[AnyMo · 从四类方法对照读到三类任务的九项指标](../../teaser/anymo-methods-and-results/README.md) · [AnyMo · 从人体表面的传感器位置读到惯性信号](../anymo-surface-imu-simulation/README.md) · [AnyMo · 用两种传感器布局画出跨视图预训练](../anymo-cross-view-pretraining/README.md)

**可搭配的现有元素：** [分流箭头](../../element/svg/tabler-arrows-split.svg) · [匹配相似度矩阵](../../element/svg/lightglue-assignment-matrix.svg)

这些元素按表达功能关联，并非从本论文原图拆出；来源和许可仍以各元素记录为准。

[范例与元素对照表](../../element/with-examples.md) · [元素分类目录](../../element/README.md)
<!-- END FIGURE LINKS -->
