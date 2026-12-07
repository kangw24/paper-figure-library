# IPRO · 把人脸奖励接回视频生成过程

<!-- CATEGORY NAV -->
[Teaser](../../teaser/README.md) · [Architecture](../README.md) · [Element](../../element/README.md) · [总目录](../../CATALOG.md)
<!-- END CATEGORY NAV -->

CVPR 2026 · 图 2 · PDF 第 4 页 · [视频 00:14](../../sources/video-figures-2026-12-07/README.md)

![IPRO · 把人脸奖励接回视频生成过程](preview.png)

上排把视频去噪、解码和人脸奖励连成回路，下排展开正则项与人脸评分的计算。

## 怎样读这张图

沿实线读生成过程，沿红色虚线找回传的奖励信号。右下角把一帧生成结果与多张参考人脸比较，说明上方评分的来源。

## 构图借鉴

训练主线与评分细节分两层画，只在回传路径使用醒目的虚线。

## 图件与出处

PDF 含矢量绘图对象和 15 处嵌入位图。 部分文字保留为 PDF 文字对象。 [完整图版](figure.pdf) · [来源与校验记录](metadata.json)

Liao Shen, Wentao Jiang, Yiran Zhu, Jiahe Li, Tiezheng Ge, Zhiguo Cao, Bo Zheng. *Identity-Preserving Image-to-Video Generation via Reward-Guided Optimization*. CVPR 2026. [论文记录](https://openaccess.thecvf.com/content/CVPR2026/html/Shen_Identity-Preserving_Image-to-Video_Generation_via_Reward-Guided_Optimization_CVPR_2026_paper.html) · [会议版第 4 页](https://openaccess.thecvf.com/content/CVPR2026/papers/Shen_Identity-Preserving_Image-to-Video_Generation_via_Reward-Guided_Optimization_CVPR_2026_paper.pdf#page=4)

会议公开提供论文。单图的另行复用许可待核，按构图参考收录。 [许可依据](https://openaccess.thecvf.com/content/CVPR2026/html/Shen_Identity-Preserving_Image-to-Video_Generation_via_Reward-Guided_Optimization_CVPR_2026_paper.html) · [修改记录](RIGHTS.source.txt)

<!-- BEGIN FIGURE LINKS -->
## 关联范例与元素

**可搭配的现有元素：** [相机](../../element/svg/tabler-camera.svg) · [右箭头](../../element/svg/tabler-arrow-right.svg)

这些元素按表达功能关联，并非从本论文原图拆出；来源和许可仍以各元素记录为准。

[范例与元素对照表](../../element/with-examples.md) · [元素分类目录](../../element/README.md)
<!-- END FIGURE LINKS -->
