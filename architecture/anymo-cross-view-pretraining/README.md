# AnyMo · 用两种传感器布局画出跨视图预训练

<!-- CATEGORY NAV -->
[Teaser](../../teaser/README.md) · [Architecture](../README.md) · [Element](../../element/README.md) · [总目录](../../CATALOG.md)
<!-- END CATEGORY NAV -->

NeurIPS 2026 · arXiv 2605.22715v3 · 图 3，第 5 页

![AnyMo · 用两种传感器布局画出跨视图预训练](preview.png)

同一段人体运动产生两种传感器布局。绿、蓝两路并排画出完整观测和遮蔽观测，再通过交叉箭头说明如何从一个视图预测另一视图的表示。

## 怎样读这张图

从左侧身体分区开始，每个身体部位各采一个传感器位置，得到两套图视图。看中段交叉箭头和停止梯度标记，区分要预测的完整表示与提供输入的遮蔽视图。右段使用冻结的图编码器，将全身运动表示量化为 token，用于语言模型预训练。

## 构图借鉴

双分支模型可让一种颜色始终对应一个视图，用同一列表示相同处理阶段。把两条分支真正发生交互的位置留给交叉箭头，后续训练阶段用竖向虚线分开。

## 原件与编辑范围

作者 PDF 保留矢量路径和文字对象，另含 6 处嵌入位图。

[作者原件](original.pdf) · [原文插图命令](figure-inclusion.tex) · [来源与文件校验](metadata.json)

## 出处与许可

Baiyu Chen, Zechen Li, Wilson Wongso, Lihuan Li, Xiachong Lin, Hao Xue, Benjamin Tag, Flora Salim. *AnyMo: Geometry-Aware Setup-Agnostic Modeling of Human Motion in the Wild*. NeurIPS 2026. [论文第 5 页](https://arxiv.org/pdf/2605.22715v3#page=5) · [项目页](https://anymo-project.github.io/) · [作者源文件](https://arxiv.org/src/2605.22715v3)

作者在该版本的 arXiv 记录中声明 CC BY 4.0。复用时请保留作者、来源、许可及改动说明。 [许可声明](https://arxiv.org/abs/2605.22715v3) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) · [修改记录](RIGHTS.source.txt)

## 同篇论文的实验图

[图 5 · 对照惯性信号、模型描述与人工参考](../../multipanel/anymo-motion-caption-examples/README.md) · [图 6 · 用三幅 UMAP 对照真实与合成信号的表示](../../multipanel/anymo-real-synthetic-umap/README.md)

<!-- BEGIN FIGURE LINKS -->
## 关联范例与元素

同论文的其他图：[AnyMo · 从四类方法对照读到三类任务的九项指标](../../teaser/anymo-methods-and-results/README.md) · [AnyMo · 从人体表面的传感器位置读到惯性信号](../anymo-surface-imu-simulation/README.md) · [AnyMo · 将指令微调与推理并排画在一张图里](../anymo-instruction-tuning-inference/README.md)

**可搭配的现有元素：** [函数图形](../../element/svg/tabler-graph.svg) · [匹配相似度矩阵](../../element/svg/lightglue-assignment-matrix.svg)

这些元素按表达功能关联，并非从本论文原图拆出；来源和许可仍以各元素记录为准。

[范例与元素对照表](../../element/with-examples.md) · [元素分类目录](../../element/README.md)
<!-- END FIGURE LINKS -->
