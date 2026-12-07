# SpectralMoE · 在两条主干之间展开双门控融合

<!-- CATEGORY NAV -->
[Teaser](../../teaser/README.md) · [Architecture](../README.md) · [Element](../../element/README.md) · [总目录](../../CATALOG.md)
<!-- END CATEGORY NAV -->

CVPR 2026 · 图 3 · PDF 第 4 页 · [视频 00:02](../../sources/video-figures-2026-12-07/README.md)

![SpectralMoE · 在两条主干之间展开双门控融合](preview.png)

上方是视觉模型，下方是深度模型，插在两者之间的模块接收两路特征。

## 怎样读这张图

沿红、绿两路分别看特征如何被分配给专家，再看右侧交叉注意力如何把深度信息送回视觉分支。

## 构图借鉴

把重复插入的模块放大一次，用相同颜色连接总图上的插入位置和放大图里的数据流。

## 图件与出处

PDF 含矢量绘图对象和 30 处嵌入位图。 部分文字保留为 PDF 文字对象。 [作者原图](original.pdf) · [原文插图命令](figure-inclusion.tex) · [来源与校验记录](metadata.json)

Xi Chen, Maojun Zhang, Yu Liu, Shen Yan. *Local Precise Refinement: A Dual-Gated Mixture-of-Experts for Enhancing Foundation Model Generalization against Spectral Shifts*. CVPR 2026. [论文记录](https://openaccess.thecvf.com/content/CVPR2026/html/Chen_Local_Precise_Refinement_A_Dual-Gated_Mixture-of-Experts_for_Enhancing_Foundation_Model_CVPR_2026_paper.html) · [会议版第 4 页](https://openaccess.thecvf.com/content/CVPR2026/papers/Chen_Local_Precise_Refinement_A_Dual-Gated_Mixture-of-Experts_for_Enhancing_Foundation_Model_CVPR_2026_paper.pdf#page=4) · [作者源包](https://arxiv.org/src/2603.13352v3)

本条使用的作者源图在对应 arXiv 版本中声明 CC BY 4.0。复用时保留署名、出处和改动说明。 [许可依据](https://arxiv.org/abs/2603.13352v3) · [修改记录](RIGHTS.source.txt)

<!-- BEGIN FIGURE LINKS -->
## 关联范例与元素

**可搭配的现有元素：** [分流箭头](../../element/svg/tabler-arrows-split.svg) · [汇合箭头](../../element/svg/tabler-arrows-join.svg)

这些元素按表达功能关联，并非从本论文原图拆出；来源和许可仍以各元素记录为准。

[范例与元素对照表](../../element/with-examples.md) · [元素分类目录](../../element/README.md)
<!-- END FIGURE LINKS -->
