# Shape-of-You · 用两只猫解释局部匹配的歧义

<!-- CATEGORY NAV -->
[Teaser](../README.md) · [Architecture](../../architecture/README.md) · [Element](../../element/README.md) · [总目录](../../CATALOG.md)
<!-- END CATEGORY NAV -->

[方法与范式对照](../README.md#comparison) · CVPR 2026 · arXiv 2603.11618v2 第 1 页，图 1

[视频 00:00 · 全部 25 幅图](../../sources/video-figures-2026-12-07/README.md)

![Shape-of-You · 用两只猫解释局部匹配的歧义](preview.png)

上下两排重复同一对猫及其候选匹配点。上排显示局部特征相似时会选错位置，下排用物体内部的几何距离解释为何该匹配应受到惩罚。

## 怎样读这张图

先在上排找到红线标出的错误候选点。换到下排，比较两只猫各自内部的点对距离。正确对应较好地保持了这组距离，错误对应会引入较大差异。这一幅图说明融合 Gromov–Wasserstein 匹配的动机。

## 构图借鉴

讲解抽象约束时，可以只选一个有歧义的对应点。上下保持相同对象、朝向和点名，仅替换判定依据，读者就能看到新约束纠正的是哪一步。

## 原件与出处

作者 PDF 保留矢量路径和文字，包含 38 处嵌入位图。 [作者原始 PDF](original.pdf) · [原文插图命令](figure-inclusion.tex) · [来源与校验记录](metadata.json)

Jiin Im, Sisung Liu, Je Hyeong Hong. *Shape-of-You: Fused Gromov-Wasserstein Optimal Transport for Semantic Correspondence in-the-Wild*. CVPR 2026. [论文图 1](https://arxiv.org/pdf/2603.11618v2#page=1) · [项目](https://github.com/SpatialAILab/shapeofyou) · [作者源包](https://arxiv.org/src/2603.11618v2)

该 arXiv 版本声明非独占传播许可。条目作构图参考，单图的另行复用授权待核。 [许可依据](https://arxiv.org/abs/2603.11618v2) · [条款](https://arxiv.org/licenses/nonexclusive-distrib/1.0/) · [修改记录](RIGHTS.source.txt)

<!-- BEGIN FIGURE LINKS -->
## 关联范例与元素

**可搭配的现有元素：** [点阵](../../element/svg/tabler-grid-dots.svg) · [水平双向箭头](../../element/svg/tabler-arrows-right-left.svg)

这些元素按表达功能关联，并非从本论文原图拆出；来源和许可仍以各元素记录为准。

[范例与元素对照表](../../element/with-examples.md) · [元素分类目录](../../element/README.md)
<!-- END FIGURE LINKS -->
