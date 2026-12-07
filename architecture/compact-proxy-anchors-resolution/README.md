# 代理锚点 · 用两种输出分辨率解释高斯渲染

<!-- CATEGORY NAV -->
[Teaser](../../teaser/README.md) · [Architecture](../README.md) · [Element](../../element/README.md) · [总目录](../../CATALOG.md)
<!-- END CATEGORY NAV -->

CVPR 2026 · 图 2 · PDF 第 3 页 · [视频 00:16](../../sources/video-figures-2026-12-07/README.md)

![代理锚点 · 用两种输出分辨率解释高斯渲染](preview.png)

左侧从代理锚点预测特征，右侧用同一台挖掘机对照低分辨率和高分辨率的渲染过程。

## 怎样读这张图

先看共用的高斯属性预测模块，再对比右边两行的像素网格和通过门控的高斯。左下的残差预测器说明第二阶段怎样补出叶锚点特征。

## 构图借鉴

固定场景与观察方向，只改变网格和分辨率，让读者看见分辨率条件究竟作用在哪一步。

## 图件与出处

整图是 2720 × 830 像素的位图，文字与图形合在同一张图片中。 [完整图版](embedded.png) · [单图 PDF](figure.pdf) · [来源与校验记录](metadata.json)

Mingyun Jeong, Seongro Yoon, Francois Bremond, Donghyeon Cho. *3D Gaussian Splatting at Arbitrary Resolutions with Compact Proxy Anchors*. CVPR 2026. [论文记录](https://openaccess.thecvf.com/content/CVPR2026/html/Jeong_3D_Gaussian_Splatting_at_Arbitrary_Resolutions_with_Compact_Proxy_Anchors_CVPR_2026_paper.html) · [会议版第 3 页](https://openaccess.thecvf.com/content/CVPR2026/papers/Jeong_3D_Gaussian_Splatting_at_Arbitrary_Resolutions_with_Compact_Proxy_Anchors_CVPR_2026_paper.pdf#page=3)

会议公开提供论文。单图的另行复用许可待核，按构图参考收录。 [许可依据](https://openaccess.thecvf.com/content/CVPR2026/html/Jeong_3D_Gaussian_Splatting_at_Arbitrary_Resolutions_with_Compact_Proxy_Anchors_CVPR_2026_paper.html) · [修改记录](RIGHTS.source.txt)

<!-- BEGIN FIGURE LINKS -->
## 关联范例与元素

**可搭配的现有元素：** [四格网格](../../element/svg/tabler-layout-grid.svg) · [点阵](../../element/svg/tabler-grid-dots.svg)

这些元素按表达功能关联，并非从本论文原图拆出；来源和许可仍以各元素记录为准。

[范例与元素对照表](../../element/with-examples.md) · [元素分类目录](../../element/README.md)
<!-- END FIGURE LINKS -->
