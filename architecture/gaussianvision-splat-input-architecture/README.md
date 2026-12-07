# GaussianVision · 从二维高斯图像表示到视觉语言模型

<!-- CATEGORY NAV -->
[Teaser](../../teaser/README.md) · [Architecture](../README.md) · [Element](../../element/README.md) · [总目录](../../CATALOG.md)
<!-- END CATEGORY NAV -->

CVPR 2026 · 图 1 · PDF 第 1 页 · [视频 00:12](../../sources/video-figures-2026-12-07/README.md)

![GaussianVision · 从二维高斯图像表示到视觉语言模型](preview.png)

上排交代图像如何表示为二维高斯，以及这种输入如何接入模型；下排放大适配后的 CLIP 结构。

## 怎样读这张图

先读 a 的图像拟合与高斯点，再看 b、c 对比模型入口。最后沿 d 追踪高斯参数如何经过投影、重采样和 Transformer。

## 构图借鉴

总览只保留接口，单独放大真正改变的输入模块，并用连线标出它在总图中的位置。

## 图件与出处

PDF 含矢量绘图对象和 4 处嵌入位图。 部分文字保留为 PDF 文字对象。 [完整图版](figure.pdf) · [来源与校验记录](metadata.json)

Yasmine Omri, Connor Ding, Tsachy Weissman, Thierry Tambe. *GaussianVision: Vision-Language Alignment from Compressed Image Representations using 2D Gaussian Splatting*. CVPR 2026. [论文记录](https://openaccess.thecvf.com/content/CVPR2026/html/Omri_GaussianVision_Vision-Language_Alignment_from_Compressed_Image_Representations_using_2D_Gaussian_CVPR_2026_paper.html) · [会议版第 1 页](https://openaccess.thecvf.com/content/CVPR2026/papers/Omri_GaussianVision_Vision-Language_Alignment_from_Compressed_Image_Representations_using_2D_Gaussian_CVPR_2026_paper.pdf#page=1)

会议公开提供论文。单图的另行复用许可待核，按构图参考收录。 [许可依据](https://openaccess.thecvf.com/content/CVPR2026/html/Omri_GaussianVision_Vision-Language_Alignment_from_Compressed_Image_Representations_using_2D_Gaussian_CVPR_2026_paper.html) · [修改记录](RIGHTS.source.txt)

<!-- BEGIN FIGURE LINKS -->
## 关联范例与元素

**可搭配的现有元素：** [点阵](../../element/svg/tabler-grid-dots.svg) · [堆叠](../../element/svg/tabler-stack.svg)

这些元素按表达功能关联，并非从本论文原图拆出；来源和许可仍以各元素记录为准。

[范例与元素对照表](../../element/with-examples.md) · [元素分类目录](../../element/README.md)
<!-- END FIGURE LINKS -->
