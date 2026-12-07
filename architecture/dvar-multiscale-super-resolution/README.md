# DVAR · 用两条路径说明多尺度图像超分辨率

<!-- CATEGORY NAV -->
[Teaser](../../teaser/README.md) · [Architecture](../README.md) · [Element](../../element/README.md) · [总目录](../../CATALOG.md)
<!-- END CATEGORY NAV -->

CVPR 2026 · 图 2 · PDF 第 4 页 · [视频 00:30](../../sources/video-figures-2026-12-07/README.md)

![DVAR · 用两条路径说明多尺度图像超分辨率](preview.png)

从同一张低分辨率鹦鹉图像出发，编码器生成条件与起始 token，多尺度自回归分支逐步补全后续尺度。

## 怎样读这张图

先在左侧定位编码器，再分别追踪上方的初始结果与下方的自回归输出。红色连线指示只在训练中使用的路径。

## 构图借鉴

让模型的初始结果与最终结果使用同一张图像、同一大小，读者便能看懂两条路径的分工。

## 图件与出处

PDF 含矢量绘图对象和 3 处嵌入位图。 部分文字保留为 PDF 文字对象。 [完整图版](figure.pdf) · [来源与校验记录](metadata.json)

Yu Zheng, Kai Zhang, Wei Zhu, Qingguo Liu, Xiantao Hu, Jun Li, Jian Yang. *DVAR: Dynamic Visual Autoregressive Modeling for Image Super-Resolution*. CVPR 2026. [论文记录](https://openaccess.thecvf.com/content/CVPR2026/html/Zheng_DVAR_Dynamic_Visual_Autoregressive_Modeling_for_Image_Super-Resolution_CVPR_2026_paper.html) · [会议版第 4 页](https://openaccess.thecvf.com/content/CVPR2026/papers/Zheng_DVAR_Dynamic_Visual_Autoregressive_Modeling_for_Image_Super-Resolution_CVPR_2026_paper.pdf#page=4)

会议公开提供论文。单图的另行复用许可待核，按构图参考收录。 [许可依据](https://openaccess.thecvf.com/content/CVPR2026/html/Zheng_DVAR_Dynamic_Visual_Autoregressive_Modeling_for_Image_Super-Resolution_CVPR_2026_paper.html) · [修改记录](RIGHTS.source.txt)

<!-- BEGIN FIGURE LINKS -->
## 关联范例与元素

**可搭配的现有元素：** [堆叠](../../element/svg/tabler-stack.svg) · [图像](../../element/svg/tabler-photo.svg)

这些元素按表达功能关联，并非从本论文原图拆出；来源和许可仍以各元素记录为准。

[范例与元素对照表](../../element/with-examples.md) · [元素分类目录](../../element/README.md)
<!-- END FIGURE LINKS -->
