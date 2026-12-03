# GINO · 不规则三维几何与规则潜网格混合算子架构

<!-- CATEGORY NAV -->
[Teaser](../../teaser/README.md) · [Architecture](../README.md) · [Element](../../element/README.md) · [总目录](../../CATALOG.md)
<!-- END CATEGORY NAV -->

**Architecture · 原论文 Figure 1 · 2309.00583v1**

![作者原图预览](preview.png)

## 内容与构图

上下双轨道对应呈现：上行以简洁方框链给出 Input Samples → GNO → FNO → GNO → Prediction 的抽象算子流，下行用真实三维汽车网格、球邻域点云编码、规则三维潜网格与表面压力场预测逐一具象化。

上下双行对齐架构：顶行抽象模块链与底行三维物理几何可视化一一竖向对应。

解释神经算子内部架构、处理步骤或数据流，按主要表达用途归入 Architecture。

## 可借鉴的表达方式

- 用上下双轨对齐（顶行抽象模块名 + 底行真实 3D 网格/点云/潜网格渲染）同时兼顾形式严谨与物理直观。
- 在局部几何到潜网格的过渡处绘制球邻域聚合示意，直观交代离散无关映射机制。

## 文件与编辑范围

[作者独立 PDF](original.pdf) · [SVG 转换件](source.svg) · [原始插图定义](figure-inclusion.tex) · [来源与校验记录](metadata.json)

作者独立 PDF 保留原有矢量图形与文字轮廓；SVG 转换件含 71 个 path、14 个嵌入位图对象（文字已转为轮廓）。

PDF 的矢量框线、箭头和图形路径可按实际对象参考或修改；转换 SVG 中文字已转为轮廓。桌面 Illustrator 尚未逐项实测。

## 原始出处

- 论文：[Geometry-Informed Neural Operator for Large-Scale 3D PDEs](https://arxiv.org/abs/2309.00583v1)
- 作者：Li, Zongyi；Kovachki, Nikola Borislavov；Choy, Chris；Li, Boyi；Kossaifi, Jean；Otta, Shourya Prakash；Nabian, Mohammad Amin；Stadler, Maximilian；Hundt, Christian；Azizzadenesheli, Kamyar；Anandkumar, Anima
- [作者项目或仓库](https://github.com/neuraloperator/neuraloperator)
- 所收录版本：`2309.00583v1`，原文 PDF 第 2 页，Figure 1。
- [固定版本 TeX 源码归档](https://arxiv.org/src/2309.00583v1)；原件路径 `Figs/main_fig.pdf`。
- 发表信息：NeurIPS 2023；本条源文件版本以固定 arXiv 版本 `2309.00583v1` 为准。

## 权利与转换记录

所收录 arXiv 版本采用非独占分发许可，该许可不等同第三方重用授权。本条用于私有参考，保留署名与来源；图中第三方插图和渲染按原始权利核对。

[原版本许可](https://arxiv.org/licenses/nonexclusive-distrib/1.0/) · [权利记录](RIGHTS.source.txt)

原始文件按原字节保存，转换件另存。

<!-- BEGIN FIGURE LINKS -->
## 关联范例与元素

**可搭配的现有元素：** [三维坐标物体](../../element/svg/tabler-cube-3d-sphere.svg) · [四格网格](../../element/svg/tabler-layout-grid.svg) · [点阵](../../element/svg/tabler-grid-dots.svg) · [编码器块](../../element/svg/rust-encoder.svg) · [解码器块](../../element/svg/rust-decoder.svg) · [立方体](../../element/svg/isoflow-cube.svg)

这些元素按表达功能关联，并非从本论文原图拆出；来源和许可仍以各元素记录为准。

[范例与元素对照表](../../element/with-examples.md) · [元素分类目录](../../element/README.md)
<!-- END FIGURE LINKS -->
