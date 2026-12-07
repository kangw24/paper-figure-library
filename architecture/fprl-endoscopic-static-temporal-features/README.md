# FPRL · 从内镜单帧的关注区域到跨帧预测

<!-- CATEGORY NAV -->
[Teaser](../../teaser/README.md) · [Architecture](../README.md) · [Element](../../element/README.md) · [总目录](../../CATALOG.md)
<!-- END CATEGORY NAV -->

CVPR 2026 · 图 2 · PDF 第 4 页 · [视频 00:24](../../sources/video-figures-2026-12-07/README.md)

![FPRL · 从内镜单帧的关注区域到跨帧预测](preview.png)

主图把当前帧与前后帧分成两路，外围三个色块解释自适应遮蔽、时间预测和跨视图特征补全。

## 怎样读这张图

先在 a 找到当前帧、过去帧和未来帧，再按缩写对应到 b、c、d。相邻帧之间的时间关系与单帧内的空间关注区域使用不同的示意图。

## 构图借鉴

让总图负责交代数据关系，把每个损失项依赖的操作拆到同色子图里。

## 图件与出处

整图是 6198 × 3194 像素的位图，文字与图形合在同一张图片中。 [作者原图](original.png) · [原文插图命令](figure-inclusion.tex) · [来源与校验记录](metadata.json)

Yuan Zhang, Sihao Dou, Kai Hu, Shuhua Deng, Chunhong Cao, Fen Xiao, Xieping Gao. *Focus-to-Perceive Representation Learning: A Cognition-Inspired Hierarchical Framework for Endoscopic Video Analysis*. CVPR 2026. [论文记录](https://openaccess.thecvf.com/content/CVPR2026/html/Zhang_Focus-to-Perceive_Representation_Learning_A_Cognition-Inspired_Hierarchical_Framework_for_Endoscopic_Video_CVPR_2026_paper.html) · [会议版第 4 页](https://openaccess.thecvf.com/content/CVPR2026/papers/Zhang_Focus-to-Perceive_Representation_Learning_A_Cognition-Inspired_Hierarchical_Framework_for_Endoscopic_Video_CVPR_2026_paper.pdf#page=4) · [作者源包](https://arxiv.org/src/2603.25778v1)

该 arXiv 版本声明非独占传播许可。单图的另行复用许可待核，按构图参考收录。 [许可依据](https://arxiv.org/abs/2603.25778v1) · [修改记录](RIGHTS.source.txt)

<!-- BEGIN FIGURE LINKS -->
## 关联范例与元素

**可搭配的现有元素：** [聚焦](../../element/svg/tabler-focus.svg) · [图像](../../element/svg/tabler-photo.svg)

这些元素按表达功能关联，并非从本论文原图拆出；来源和许可仍以各元素记录为准。

[范例与元素对照表](../../element/with-examples.md) · [元素分类目录](../../element/README.md)
<!-- END FIGURE LINKS -->
