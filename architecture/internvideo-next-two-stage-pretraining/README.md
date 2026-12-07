# InternVideo-Next · 两阶段预训练的监督信号

<!-- CATEGORY NAV -->
[Teaser](../../teaser/README.md) · [Architecture](../README.md) · [Element](../../element/README.md) · [总目录](../../CATALOG.md)
<!-- END CATEGORY NAV -->

CVPR 2026 · 图 2 · PDF 第 2 页 · [视频 00:22](../../sources/video-figures-2026-12-07/README.md)

![InternVideo-Next · 两阶段预训练的监督信号](preview.png)

把以像素重建为目标的模型放在左侧，右侧并列展示新方法两个训练阶段的目标和监督来源。

## 怎样读这张图

沿底部编码器向上看。第一阶段对齐可见信息，第二阶段用第一阶段编码器提供目标。跟随金色虚线可以找到监督信号的去向。

## 构图借鉴

不同阶段复用相同布局，让目标、教师和遮蔽位置的改变直接体现在对应模块上。

## 图件与出处

PDF 含矢量绘图对象和 53 处嵌入位图。 部分文字保留为 PDF 文字对象。 [作者原图](original.pdf) · [原文插图命令](figure-inclusion.tex) · [来源与校验记录](metadata.json)

Chenting Wang, Yuhan Zhu, Yicheng Xu, Jiange Yang, Ziang Yan, Yali Wang, Yi Wang, Limin Wang. *InternVideo-Next: Towards World-Understanding Video Models*. CVPR 2026. [论文记录](https://openaccess.thecvf.com/content/CVPR2026/html/Wang_InternVideo-Next_Towards_World-Understanding_Video_Models_CVPR_2026_paper.html) · [会议版第 2 页](https://openaccess.thecvf.com/content/CVPR2026/papers/Wang_InternVideo-Next_Towards_World-Understanding_Video_Models_CVPR_2026_paper.pdf#page=2) · [作者源包](https://arxiv.org/src/2512.01342v2)

本条使用的作者源图在对应 arXiv 版本中声明 CC BY 4.0。复用时保留署名、出处和改动说明。 [许可依据](https://arxiv.org/abs/2512.01342v2) · [修改记录](RIGHTS.source.txt)

<!-- BEGIN FIGURE LINKS -->
## 关联范例与元素

**可搭配的现有元素：** [四格网格](../../element/svg/tabler-layout-grid.svg) · [堆叠](../../element/svg/tabler-stack.svg)

这些元素按表达功能关联，并非从本论文原图拆出；来源和许可仍以各元素记录为准。

[范例与元素对照表](../../element/with-examples.md) · [元素分类目录](../../element/README.md)
<!-- END FIGURE LINKS -->
