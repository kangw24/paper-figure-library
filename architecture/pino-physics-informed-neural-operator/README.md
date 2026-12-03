# PINO · 数据损失与偏微分方程残差联合训练架构

<!-- CATEGORY NAV -->
[Teaser](../../teaser/README.md) · [Architecture](../README.md) · [Element](../../element/README.md) · [总目录](../../CATALOG.md)
<!-- END CATEGORY NAV -->

**Architecture · 原论文 Figure 2 · 2111.03794v4**

![作者原图预览](preview.png)

## 内容与构图

以横向主干串联升维算子 P、多层线性积分算子、查询点注入与投影算子 Q，并在右侧以双路损失同时引出数据拟合损失与基于链式法则导数（Dv_L→DQ→Du）的 PDE 方程损失。

单区横向流程加右侧双路监督闭环：左侧前向算子主干输出函数 u，右侧并行展开数据损失与显式微分链式求导的方程损失。

解释神经算子内部架构、处理步骤或数据流，按主要表达用途归入 Architecture。

## 可借鉴的表达方式

- 在输出端上下分叉引出 Data Loss 与 Equation Loss，明确区分监督信号来源。
- 将算子导数链式法则（Dv_L → DQ → Du）作为独立支路标出，避免物理约束沦为黑盒文字标签。

## 文件与编辑范围

[作者原始 PNG](original.png) · [原始插图定义](figure-inclusion.tex) · [来源与校验记录](metadata.json)

作者 TeX 归档仅提供位图 PNG 原件，不提供矢量版式；本条明确标为整图位图构图参考，未转换为 SVG 或重绘。

## 原始出处

- 论文：[Physics-Informed Neural Operator for Learning Partial Differential Equations](https://arxiv.org/abs/2111.03794v4)
- 作者：Li, Zongyi；Zheng, Hongkai；Kovachki, Nikola；Jin, David；Chen, Haoxuan；Liu, Burigede；Azizzadenesheli, Kamyar；Anandkumar, Anima
- [作者项目或仓库](https://github.com/neuraloperator/physics_informed)
- 所收录版本：`2111.03794v4`，原文 PDF 第 3 页，Figure 2。
- [固定版本 TeX 源码归档](https://arxiv.org/src/2111.03794v4)；原件路径 `fig/pino-arch7.png`。
- [发表依据](https://doi.org/10.1145/3648506)：ACM/IMS Journal of Data Science 2024；本条源文件版本仍以上述 arXiv 为准。

## 权利与转换记录

所收录 arXiv 版本采用非独占分发许可，该许可不等同第三方重用授权。本条用于私有参考，保留署名与来源；图中第三方插图和渲染按原始权利核对。

[原版本许可](https://arxiv.org/licenses/nonexclusive-distrib/1.0/) · [权利记录](RIGHTS.source.txt)

原始文件按原字节保存，转换件另存。

<!-- BEGIN FIGURE LINKS -->
## 关联范例与元素

**可搭配的现有元素：** [函数运算](../../element/svg/tabler-math-function.svg) · [函数](../../element/svg/tabler-function.svg) · [损失计算模块](../../element/svg/security-loss-calculation.svg) · [加法节点](../../element/svg/task5-add.svg) · [模型层堆叠](../../element/svg/bioicons-model-layers.svg)

这些元素按表达功能关联，并非从本论文原图拆出；来源和许可仍以各元素记录为准。

[范例与元素对照表](../../element/with-examples.md) · [元素分类目录](../../element/README.md)
<!-- END FIGURE LINKS -->
