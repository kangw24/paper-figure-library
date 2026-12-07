# CNO · 带限函数空间改进 U-Net 卷积神经算子架构

<!-- CATEGORY NAV -->
[Teaser](../../teaser/README.md) · [Architecture](../README.md) · [Element](../../element/README.md) · [总目录](../../CATALOG.md)
<!-- END CATEGORY NAV -->

**Architecture · 原论文 Figure 1 · 2302.01178v3**

![作者原图预览](preview.png)

## 内容与构图

左中右三区布局：左侧以竖向刻度标识空间分辨率尺度，中间展示带升维 P、投影 Q、多尺度跳跃连接与不变残差块的改进 U-Net 主干，右侧图例统一定义 D/U/I/R/Σ 等带限连续算子原语。

左刻度尺 + 中央多尺度 U-Net 主干 + 右侧算子原语图例栏的三栏结构，用矩形高宽直观编码分辨率与通道数。

解释神经算子内部架构、处理步骤或数据流，按主要表达用途归入 Architecture。

## 可借鉴的表达方式

- 用矩形高度表示空间分辨率、宽度表示通道数，并在左侧配独立 Scales 轴，一眼读懂多尺度层级。
- 把重复出现的卷积/滤波/激活原语抽取到右侧统一图例栏，避免主图被重复文字塞满。

## 文件与编辑范围

[作者原始 PNG](original.png) · [原始插图定义](figure-inclusion.tex) · [来源与校验记录](metadata.json)

作者 TeX 归档仅提供位图 PNG 原件，不提供矢量版式；本条明确标为整图位图构图参考，未转换为 SVG 或重绘。

## 原始出处

- 论文：[Convolutional Neural Operators for robust and accurate learning of PDEs](https://arxiv.org/abs/2302.01178v3)
- 作者：Raonić, Bogdan；Molinaro, Roberto；De Ryck, Tim；Rohner, Tobias；Bartolucci, Francesca；Alaifari, Rima；Mishra, Siddhartha；de Bézenac, Emmanuel
- [作者项目或仓库](https://github.com/camlab-ethz/ConvolutionalNeuralOperator)
- 所收录版本：`2302.01178v3`，原文 PDF 第 3 页，Figure 1。
- [固定版本 TeX 源码归档](https://arxiv.org/src/2302.01178v3)；原件路径 `Figures/CNOP_1_new.png`。
- 发表信息：NeurIPS 2023；本条源文件版本以固定 arXiv 版本 `2302.01178v3` 为准。

## 权利与转换记录

所收录 arXiv 版本采用非独占分发许可，该许可不等同第三方重用授权。本条用于私有参考，保留署名与来源；图中第三方插图和渲染按原始权利核对。

[原版本许可](https://arxiv.org/licenses/nonexclusive-distrib/1.0/) · [权利记录](RIGHTS.source.txt)

原始文件按原字节保存，转换件另存。

<!-- BEGIN FIGURE LINKS -->
## 关联范例与元素

**可搭配的现有元素：** [多尺度特征堆叠](../../element/svg/task5-feature-pyramid.svg) · [拼接节点](../../element/svg/task5-concat.svg) · [上采样节点](../../element/svg/task5-upsample.svg) · [卷积连接](../../element/svg/bioicons-convolutional-network.svg) · [自编码器](../../element/svg/bioicons-autoencoder.svg)

这些元素按表达功能关联，并非从本论文原图拆出；来源和许可仍以各元素记录为准。

[范例与元素对照表](../../element/with-examples.md) · [元素分类目录](../../element/README.md)
<!-- END FIGURE LINKS -->
