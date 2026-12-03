# Transolver · 物理感知切片注意力算子层架构

<!-- CATEGORY NAV -->
[Teaser](../../teaser/README.md) · [Architecture](../README.md) · [Element](../../element/README.md) · [总目录](../../CATALOG.md)
<!-- END CATEGORY NAV -->

**Architecture · 原论文 Figure 3 · 2402.02366v2**

![作者原图预览](preview.png)

## 内容与构图

左右两栏呈现 Physics-Attention：左栏以标准 Transformer 块引出多头内部 Slice→Attention for Tokens→Deslice 逻辑结构；右栏用等轴测立体图展开 N×C 网格点经软切片权重聚合为 M 个物理感知 Token、计算线性复杂度注意力后再广播还原的全过程。

左右分栏“二维模块逻辑图 + 三维张量数据流图”：左侧交代 Transformer 块内嵌关系，右侧以等轴测切片可视化物理状态聚类与还原。

解释神经算子内部架构、处理步骤或数据流，按主要表达用途归入 Architecture。

## 可借鉴的表达方式

- 采用“左侧 2D 模块框图 + 右侧 3D 等轴测张量变换图”的双视图设计，同时满足工程复现与机理理解。
- 用跨顶部的弧形权重回传箭头（Slice Weights）连接 Slice 与 Deslice，清晰表达聚合与广播共享同一权重矩阵。

## 文件与编辑范围

[作者独立 PDF](original.pdf) · [SVG 转换件](source.svg) · [原始插图定义](figure-inclusion.tex) · [来源与校验记录](metadata.json)

作者独立 PDF 保留原有矢量图形与文字轮廓；SVG 转换件含 283 个 path、39 个嵌入位图对象（文字已转为轮廓）。

PDF 的矢量框线、箭头和图形路径可按实际对象参考或修改；转换 SVG 中文字已转为轮廓。桌面 Illustrator 尚未逐项实测。

## 原始出处

- 论文：[Transolver: A Fast Transformer Solver for PDEs on General Geometries](https://arxiv.org/abs/2402.02366v2)
- 作者：Wu, Haixu；Luo, Huakun；Wang, Haowen；Wang, Jianmin；Long, Mingsheng
- [作者项目或仓库](https://github.com/thuml/Transolver)
- 所收录版本：`2402.02366v2`，原文 PDF 第 4 页，Figure 3。
- [固定版本 TeX 源码归档](https://arxiv.org/src/2402.02366v2)；原件路径 `pic/slice_attention_new_compress.pdf`。
- [发表依据](https://proceedings.mlr.press/v235/wu24r.html)：ICML 2024；本条源文件版本仍以上述 arXiv 为准。

## 权利与转换记录

所收录 arXiv 版本声明 CC BY 4.0 许可；复用或改编时须保留原作者署名、来源链接并注明修改。

[原版本许可](https://creativecommons.org/licenses/by/4.0/) · [权利记录](RIGHTS.source.txt)

原始文件按原字节保存，转换件另存。

<!-- BEGIN FIGURE LINKS -->
## 关联范例与元素

**可搭配的现有元素：** [LayerNorm 模块](../../element/svg/dit-layer-norm.svg) · [DiT 多头自注意力模块](../../element/svg/dit-self-attention.svg) · [逐位置前馈网络模块](../../element/svg/dit-feed-forward.svg) · [DiT 残差加法节点](../../element/svg/dit-residual-add.svg) · [线性映射与形状重排](../../element/svg/dit-linear-reshape.svg) · [立方体](../../element/svg/isoflow-cube.svg)

这些元素按表达功能关联，并非从本论文原图拆出；来源和许可仍以各元素记录为准。

[范例与元素对照表](../../element/with-examples.md) · [元素分类目录](../../element/README.md)
<!-- END FIGURE LINKS -->
