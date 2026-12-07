# YOLOv10 · 同一准确度下比较时延与参数量

<!-- CATEGORY NAV -->
[Teaser](../README.md) · [Architecture](../../architecture/README.md) · [Element](../../element/README.md) · [总目录](../../CATALOG.md)
<!-- END CATEGORY NAV -->

[全文成果总览](../README.md#highlights) · NeurIPS 2024 · arXiv 2405.14458v2，第 1 页图 1

![YOLOv10 · 同一准确度下比较时延与参数量](preview.png)

两张图使用相同的 COCO 平均精度（AP）纵轴与方法配色，横轴分别是端到端时延和参数量。沿同一 AP 水平可以读取两种成本。

## 怎样读这张图

在左图选定一个 AP 水平，比较模型系列达到该精度所需的时延。再在右图沿同一高度比较参数量。每个点对应具体模型规格，红线连接 YOLOv10 的不同规格。

## 可以借鉴

需要同时论证运行速度和模型大小时，把两种成本分面展示，保留共同的任务指标和刻度。

## 原件与编辑范围

PDF 保留矢量对象和原有文字，检测到 0 处位图。 SVG 将文字转为轮廓。 完整图版按发表时左右面板的位置合成。

[完整图版](figure.pdf) · [时延面板原件](latency.pdf) · [参数量面板原件](params.pdf) · [SVG](figure.svg) · [插图命令](figure-inclusion.tex) · [来源与校验记录](metadata.json)

## 出处与许可

Ao Wang, Hui Chen, Lihao Liu, Kai Chen, Zijia Lin, Jungong Han, Guiguang Ding. *YOLOv10: Real-Time End-to-End Object Detection*. NeurIPS, 2024. [发表记录](https://proceedings.neurips.cc/paper_files/paper/2024/hash/c34ddd05eb089991f06f3c5dc36836e0-Abstract-Conference.html) · [原文第 1 页](https://arxiv.org/pdf/2405.14458v2#page=1) · [作者源文件](https://arxiv.org/src/2405.14458v2)

作者在所收 arXiv 版本声明 CC BY 4.0。使用时保留署名、论文链接、许可与转换说明。 [许可条款](https://creativecommons.org/licenses/by/4.0/) · [依据](https://arxiv.org/abs/2405.14458v2) · [修改记录](RIGHTS.source.txt)

<!-- BEGIN FIGURE LINKS -->
## 关联范例与元素

**可搭配的现有元素：** [折线图符号](../../element/svg/tabler-chart-line.svg) · [散点图符号](../../element/svg/tabler-chart-scatter.svg)

这些元素按表达功能关联，并非从本论文原图拆出；来源和许可仍以各元素记录为准。

[范例与元素对照表](../../element/with-examples.md) · [元素分类目录](../../element/README.md)
<!-- END FIGURE LINKS -->
