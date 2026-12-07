# POLAR · 两路输入如何决定深度标定系数

<!-- CATEGORY NAV -->
[Teaser](../../teaser/README.md) · [Architecture](../README.md) · [Element](../../element/README.md) · [总目录](../../CATALOG.md)
<!-- END CATEGORY NAV -->

CVPR 2026 · 图 2 · PDF 第 4 页 · [视频 00:44](../../sources/video-figures-2026-12-07/README.md)

![POLAR · 两路输入如何决定深度标定系数](preview.png)

上路提取图像的相对深度，下路聚合雷达信息。两路特征相遇后产生多项式系数，右侧得到有尺度的深度。

## 怎样读这张图

先沿上路读出相对深度及其各次幂，再沿下路追踪雷达特征和拟合系数，最后在右侧对齐相同的指数。

## 构图借鉴

将基函数和系数分别沿两路画出，用相同的序号说明最后一步如何组合。

## 图件与出处

PDF 含矢量绘图对象和 3 处嵌入位图。 部分文字保留为 PDF 文字对象。 [完整图版](figure.pdf) · [来源与校验记录](metadata.json)

Patrick Rim, Hyoungseob Park, Vadim Ezhov, Jeffrey Moon, Alex Wong. *Radar-Guided Polynomial Fitting for Metric Depth Estimation*. CVPR 2026. [论文记录](https://openaccess.thecvf.com/content/CVPR2026/html/Rim_Radar-Guided_Polynomial_Fitting_for_Metric_Depth_Estimation_CVPR_2026_paper.html) · [会议版第 4 页](https://openaccess.thecvf.com/content/CVPR2026/papers/Rim_Radar-Guided_Polynomial_Fitting_for_Metric_Depth_Estimation_CVPR_2026_paper.pdf#page=4)

会议公开提供论文。单图的另行复用许可待核，按构图参考收录。 [许可依据](https://openaccess.thecvf.com/content/CVPR2026/html/Rim_Radar-Guided_Polynomial_Fitting_for_Metric_Depth_Estimation_CVPR_2026_paper.html) · [修改记录](RIGHTS.source.txt)

<!-- BEGIN FIGURE LINKS -->
## 关联范例与元素

**可搭配的现有元素：** [汇合箭头](../../element/svg/tabler-arrows-join.svg) · [堆叠](../../element/svg/tabler-stack.svg)

这些元素按表达功能关联，并非从本论文原图拆出；来源和许可仍以各元素记录为准。

[范例与元素对照表](../../element/with-examples.md) · [元素分类目录](../../element/README.md)
<!-- END FIGURE LINKS -->
