# AnyMo · 从四类方法对照读到三类任务的九项指标

<!-- CATEGORY NAV -->
[Teaser](../README.md) · [Architecture](../../architecture/README.md) · [Element](../../element/README.md) · [总目录](../../CATALOG.md)
<!-- END CATEGORY NAV -->

NeurIPS 2026 · arXiv 2605.22715v3 · 图 1，第 2 页

![AnyMo · 从四类方法对照读到三类任务的九项指标](preview.png)

左栏并列四类已有方法，中栏画出 AnyMo 从模拟惯性信号到语言模型的流程，右栏用九轴雷达图汇总活动识别、双向检索和动作描述的结果。

## 怎样读这张图

沿雷达图外圈读三段颜色。蓝灰色三轴汇总 14 个数据集的零样本活动识别，橙色两轴比较 EgoExo4D 上两个方向的检索，绿色四轴比较同一数据集上的动作描述。作者对每条轴独立缩放，刻度标注原指标值。比较方法时沿同一条轴读数，精确数值见论文表 2–4 和附录 A.7。

## 构图借鉴

当论文要同时讲方法贡献和多项结果时，可让三个区域分别回答“已有方法受什么限制”“本文怎样处理”“哪些任务有实验支持”。用外圈颜色分任务、折线颜色分方法，把两套图例分开。

## 原件与编辑范围

作者 PDF 保留矢量路径和文字对象，另含 7 处嵌入位图。

[作者原件](original.pdf) · [原文插图命令](figure-inclusion.tex) · [来源与文件校验](metadata.json)

## 出处与许可

Baiyu Chen, Zechen Li, Wilson Wongso, Lihuan Li, Xiachong Lin, Hao Xue, Benjamin Tag, Flora Salim. *AnyMo: Geometry-Aware Setup-Agnostic Modeling of Human Motion in the Wild*. NeurIPS 2026. [论文第 2 页](https://arxiv.org/pdf/2605.22715v3#page=2) · [项目页](https://anymo-project.github.io/) · [作者源文件](https://arxiv.org/src/2605.22715v3)

作者在该版本的 arXiv 记录中声明 CC BY 4.0。复用时请保留作者、来源、许可及改动说明。 [许可声明](https://arxiv.org/abs/2605.22715v3) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) · [修改记录](RIGHTS.source.txt)

## 同篇论文的实验图

[图 5 · 对照惯性信号、模型描述与人工参考](../../multipanel/anymo-motion-caption-examples/README.md) · [图 6 · 用三幅 UMAP 对照真实与合成信号的表示](../../multipanel/anymo-real-synthetic-umap/README.md)

<!-- BEGIN FIGURE LINKS -->
## 关联范例与元素

同论文的其他图：[AnyMo · 从人体表面的传感器位置读到惯性信号](../../architecture/anymo-surface-imu-simulation/README.md) · [AnyMo · 用两种传感器布局画出跨视图预训练](../../architecture/anymo-cross-view-pretraining/README.md) · [AnyMo · 将指令微调与推理并排画在一张图里](../../architecture/anymo-instruction-tuning-inference/README.md)

**可搭配的现有元素：** [信息图符号](../../element/svg/tabler-chart-infographic.svg) · [下箭头](../../element/svg/tabler-arrow-down.svg)

这些元素按表达功能关联，并非从本论文原图拆出；来源和许可仍以各元素记录为准。

[范例与元素对照表](../../element/with-examples.md) · [元素分类目录](../../element/README.md)
<!-- END FIGURE LINKS -->
