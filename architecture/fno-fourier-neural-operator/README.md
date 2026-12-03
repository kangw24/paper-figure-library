# FNO · 傅里叶神经算子整体架构与频域层展开

<!-- CATEGORY NAV -->
[Teaser](../../teaser/README.md) · [Architecture](../README.md) · [Element](../../element/README.md) · [总目录](../../CATALOG.md)
<!-- END CATEGORY NAV -->

**Architecture · 原论文 Figure 2 · 2010.08895v3**

![作者原图预览](preview.png)

## 内容与构图

上下两面板展开傅里叶神经算子：上行展示升维 P、多层傅里叶算子堆叠与投影 Q 的主干链路，下行局部放大单层内 FFT→低频线性变换 R→IFFT 与局部线性旁路 W 的并行残差结构。

上下两区主干加局部放大：上方横向流水线呈现整体算子映射，下方大圆角框展开单个 Fourier Layer 的双支路计算图。

解释神经算子内部架构、处理步骤或数据流，按主要表达用途归入 Architecture。

## 可借鉴的表达方式

- 用上下双层“全局流水线 + 单层放大框”同时交代整体深度与核心算子内部机制。
- 用波形曲线与频谱截断示意图直观区分频域支路（FFT-R-IFFT）与空间旁路（W）。

## 文件与编辑范围

[作者原始 PNG](original.png) · [原始插图定义](figure-inclusion.tex) · [来源与校验记录](metadata.json)

作者 TeX 归档仅提供位图 PNG 原件，不提供矢量版式；本条明确标为整图位图构图参考，未转换为 SVG 或重绘。

## 原始出处

- 论文：[Fourier Neural Operator for Parametric Partial Differential Equations](https://arxiv.org/abs/2010.08895v3)
- 作者：Li, Zongyi；Kovachki, Nikola；Azizzadenesheli, Kamyar；Liu, Burigede；Bhattacharya, Kaushik；Stuart, Andrew；Anandkumar, Anima
- [作者项目或仓库](https://github.com/neuraloperator/neuraloperator)
- 所收录版本：`2010.08895v3`，原文 PDF 第 4 页，Figure 2。
- [固定版本 TeX 源码归档](https://arxiv.org/src/2010.08895v3)；原件路径 `figs/fourier_full_arch5.png`。
- [发表依据](https://openreview.net/forum?id=c8P9NQVtmnO)：ICLR 2021；本条源文件版本仍以上述 arXiv 为准。

## 权利与转换记录

所收录 arXiv 版本采用非独占分发许可，该许可不等同第三方重用授权。本条用于私有参考，保留署名与来源；图中第三方插图和渲染按原始权利核对。

[原版本许可](https://arxiv.org/licenses/nonexclusive-distrib/1.0/) · [权利记录](RIGHTS.source.txt)

原始文件按原字节保存，转换件另存。

<!-- BEGIN FIGURE LINKS -->
## 关联范例与元素

**可搭配的现有元素：** [正弦信号](../../element/svg/tabler-wave-sine.svg) · [函数运算](../../element/svg/tabler-math-function.svg) · [加法节点](../../element/svg/task5-add.svg) · [FC + ReLU 模块](../../element/svg/task5-fc-relu.svg) · [模型层堆叠](../../element/svg/bioicons-model-layers.svg)

这些元素按表达功能关联，并非从本论文原图拆出；来源和许可仍以各元素记录为准。

[范例与元素对照表](../../element/with-examples.md) · [元素分类目录](../../element/README.md)
<!-- END FIGURE LINKS -->
