# TAS-LoRA · 从专家混合展开子网路由器

<!-- CATEGORY NAV -->
[Teaser](../../teaser/README.md) · [Architecture](../README.md) · [Element](../../element/README.md) · [总目录](../../CATALOG.md)
<!-- END CATEGORY NAV -->

CVPR 2026 · 图 2 · PDF 第 5 页 · [视频 00:20](../../sources/video-figures-2026-12-07/README.md)

![TAS-LoRA · 从专家混合展开子网路由器](preview.png)

左边画出低秩适配专家与预训练权重的关系，右边把为各个 Transformer 块分配专家权重的路由器展开。

## 怎样读这张图

由左侧 Router 定位右图。每个块的属性先编码，LSTM 汇集块之间的顺序信息，最后生成专家权重分布。

## 构图借鉴

将路由器的输入与输出分别贴在展开图两端，主图只保留它与模型的接口。

## 图件与出处

PDF 含矢量绘图对象和 5 处嵌入位图。 部分文字保留为 PDF 文字对象。 [作者原图](original.pdf) · [原文插图命令](figure-inclusion.tex) · [来源与校验记录](metadata.json)

Jeimin Jeon, Hyunju Lee, Bumsub Ham. *TAS-LoRA: Transformer Architecture Search with Mixture-of-LoRA Experts*. CVPR 2026. [论文记录](https://openaccess.thecvf.com/content/CVPR2026/html/Jeon_TAS-LoRA_Transformer_Architecture_Search_with_Mixture-of-LoRA_Experts_CVPR_2026_paper.html) · [会议版第 5 页](https://openaccess.thecvf.com/content/CVPR2026/papers/Jeon_TAS-LoRA_Transformer_Architecture_Search_with_Mixture-of-LoRA_Experts_CVPR_2026_paper.pdf#page=5) · [作者源包](https://arxiv.org/src/2605.07256v1)

本条使用的作者源图在对应 arXiv 版本中声明 CC BY 4.0。复用时保留署名、出处和改动说明。 [许可依据](https://arxiv.org/abs/2605.07256v1) · [修改记录](RIGHTS.source.txt)

<!-- BEGIN FIGURE LINKS -->
## 关联范例与元素

**可搭配的现有元素：** [分流箭头](../../element/svg/tabler-arrows-split.svg) · [堆叠](../../element/svg/tabler-stack.svg)

这些元素按表达功能关联，并非从本论文原图拆出；来源和许可仍以各元素记录为准。

[范例与元素对照表](../../element/with-examples.md) · [元素分类目录](../../element/README.md)
<!-- END FIGURE LINKS -->
