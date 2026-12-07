# AnyMo · 用三幅 UMAP 对照真实与合成信号的表示

NeurIPS 2026 · arXiv 2605.22715v3 · 图 6，第 10 页

![AnyMo · 用三幅 UMAP 对照真实与合成信号的表示](preview.png)

三幅投影共用图例。十种颜色区分动作类别，圆点和三角区分真实与合成信号，读者可分别观察类别聚集和两种来源的混合程度。

## 怎样读这张图

从左至右是完整 AnyMo、替换几何感知模拟、替换遮蔽跨视图预训练目标。每类活动抽取 100 个真实窗口与 100 个合成窗口。中图的圆点与三角分居两侧，右图的多种类别颜色混在一起。各图是二维 UMAP 投影，识别性能的变化见同页表 5。

## 构图借鉴

比较消融实验时，固定点形、配色和图例的含义，只在面板标题写清变化条件。读者可在每个面板内分别检查同色点的聚集，以及圆点和三角的重合。

## 原件与编辑范围

作者 PDF 中的散点、引线和文字均为矢量对象。SVG 保留路径，文字已转为轮廓。

[作者原件](original.pdf) · [SVG](figure.svg) · [原文插图命令](figure-inclusion.tex) · [来源与文件校验](metadata.json)

## 出处与许可

Baiyu Chen, Zechen Li, Wilson Wongso, Lihuan Li, Xiachong Lin, Hao Xue, Benjamin Tag, Flora Salim. *AnyMo: Geometry-Aware Setup-Agnostic Modeling of Human Motion in the Wild*. NeurIPS 2026. [论文第 10 页](https://arxiv.org/pdf/2605.22715v3#page=10) · [项目页](https://anymo-project.github.io/) · [作者源文件](https://arxiv.org/src/2605.22715v3)

作者在该版本的 arXiv 记录中声明 CC BY 4.0。复用时请保留作者、来源、许可及改动说明。 [许可声明](https://arxiv.org/abs/2605.22715v3) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) · [修改记录](RIGHTS.source.txt)

## 同篇论文的其他图

[图 1 · 从四类方法对照读到三类任务的九项指标](../../teaser/anymo-methods-and-results/README.md) · [图 2 · 从人体表面的传感器位置读到惯性信号](../../architecture/anymo-surface-imu-simulation/README.md) · [图 3 · 用两种传感器布局画出跨视图预训练](../../architecture/anymo-cross-view-pretraining/README.md) · [图 4 · 将指令微调与推理并排画在一张图里](../../architecture/anymo-instruction-tuning-inference/README.md) · [图 5 · 对照惯性信号、模型描述与人工参考](../anymo-motion-caption-examples/README.md)
