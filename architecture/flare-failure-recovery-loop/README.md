# FLARE · 从操作失败分流到重试与复位

<!-- CATEGORY NAV -->
[Teaser](../../teaser/README.md) · [Architecture](../README.md) · [Element](../../element/README.md) · [总目录](../../CATALOG.md)
<!-- END CATEGORY NAV -->

CVPR 2026 · 图 2 · PDF 第 4 页 · [视频 00:10](../../sources/video-figures-2026-12-07/README.md)

![FLARE · 从操作失败分流到重试与复位](preview.png)

把机器人操作失败的记录、错误分类、数据补充和闭环推理放在同一条流程上。

## 怎样读这张图

从左到右读四个区域。中间的两条支路分别处理可重试的分布内错误，以及需要补充复位技能的分布外错误，最后汇入技能库。

## 构图借鉴

让失败类型直接决定箭头去向，再用同一组机器人动作小图说明每条分支补充了什么数据。

## 图件与出处

PDF 含矢量绘图对象和 45 处嵌入位图。 部分文字保留为 PDF 文字对象。 [作者原图](original.pdf) · [原文插图命令](figure-inclusion.tex) · [来源与校验记录](metadata.json)

Ganlong Zhao, Zijia Tang, Xingping Chen, Zhanghui Kuang, Ye Tian, Guanbin Li. *FLARE: A Failure-Aware Framework for Autonomous Correction and Recovery in Visual-Language Robotic Manipulation*. CVPR 2026. [论文记录](https://openaccess.thecvf.com/content/CVPR2026/html/Zhao_FLARE_A_Failure-Aware_Framework_for_Autonomous_Correction_and_Recovery_in_CVPR_2026_paper.html) · [会议版第 4 页](https://openaccess.thecvf.com/content/CVPR2026/papers/Zhao_FLARE_A_Failure-Aware_Framework_for_Autonomous_Correction_and_Recovery_in_CVPR_2026_paper.pdf#page=4) · [作者源包](https://arxiv.org/src/2608.26645v1)

该 arXiv 版本声明非独占传播许可。单图的另行复用许可待核，按构图参考收录。 [许可依据](https://arxiv.org/abs/2608.26645v1) · [修改记录](RIGHTS.source.txt)

<!-- BEGIN FIGURE LINKS -->
## 关联范例与元素

**可搭配的现有元素：** [分流箭头](../../element/svg/tabler-arrows-split.svg) · [汇合箭头](../../element/svg/tabler-arrows-join.svg)

这些元素按表达功能关联，并非从本论文原图拆出；来源和许可仍以各元素记录为准。

[范例与元素对照表](../../element/with-examples.md) · [元素分类目录](../../element/README.md)
<!-- END FIGURE LINKS -->
