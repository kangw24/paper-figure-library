# MV3DIS · 用三维投影串起多视角掩码

<!-- CATEGORY NAV -->
[Teaser](../../teaser/README.md) · [Architecture](../README.md) · [Element](../../element/README.md) · [总目录](../../CATALOG.md)
<!-- END CATEGORY NAV -->

CVPR 2026 · 图 2 · PDF 第 4 页 · [视频 00:04](../../sources/video-figures-2026-12-07/README.md)

![MV3DIS · 用三维投影串起多视角掩码](preview.png)

输入点云和逐帧图像后，先构造粗三维分段，再用跨视角一致的掩码细化实例。

## 怎样读这张图

从左侧同一场景的点云和图像开始。第一阶段把掩码信息合入三维分段，第二阶段把分段投回各视角，匹配掩码后再细化三维结果。

## 构图借鉴

同一个房间在二维图像和三维点云之间反复出现，读者可以跟着物体追踪每次投影的作用。

## 图件与出处

PDF 含矢量绘图对象和 54 处嵌入位图。 部分文字保留为 PDF 文字对象。 [作者原图](original.pdf) · [原文插图命令](figure-inclusion.tex) · [来源与校验记录](metadata.json)

Yibo Zhao, Yigong Zhang, Jin Xie. *MV3DIS: Multi-View Mask Matching via 3D Guides for Zero-Shot 3D Instance Segmentation*. CVPR 2026. [论文记录](https://openaccess.thecvf.com/content/CVPR2026/html/Zhao_MV3DIS_Multi-View_Mask_Matching_via_3D_Guides_for_Zero-Shot_3D_CVPR_2026_paper.html) · [会议版第 4 页](https://openaccess.thecvf.com/content/CVPR2026/papers/Zhao_MV3DIS_Multi-View_Mask_Matching_via_3D_Guides_for_Zero-Shot_3D_CVPR_2026_paper.pdf#page=4) · [作者源包](https://arxiv.org/src/2604.08916v1)

该 arXiv 版本声明非独占传播许可。单图的另行复用许可待核，按构图参考收录。 [许可依据](https://arxiv.org/abs/2604.08916v1) · [修改记录](RIGHTS.source.txt)

<!-- BEGIN FIGURE LINKS -->
## 关联范例与元素

**可搭配的现有元素：** [点阵](../../element/svg/tabler-grid-dots.svg) · [图像](../../element/svg/tabler-photo.svg)

这些元素按表达功能关联，并非从本论文原图拆出；来源和许可仍以各元素记录为准。

[范例与元素对照表](../../element/with-examples.md) · [元素分类目录](../../element/README.md)
<!-- END FIGURE LINKS -->
