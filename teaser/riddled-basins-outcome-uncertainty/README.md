# 分形吸引域 · 逐级放大后用一个指数概括训练结局

<!-- CATEGORY NAV -->
[Teaser](../README.md) · [Architecture](../../architecture/README.md) · [Element](../../element/README.md) · [总目录](../../CATALOG.md)
<!-- END CATEGORY NAV -->

*Nature Machine Intelligence* · 2026-11-05 · 正式版图 1，PDF 第 2 页

![分形吸引域 · 逐级放大后用一个指数概括训练结局](preview.png)

从白色十字处逐级放大，蓝橙两种训练结局在细尺度上仍然交错。下方用不确定比例的拟合和 A／B 分岔示意，解释提高初始化精度能改善多少可预测性。

## 怎样读这张图

a 从左侧大图出发，顺着箭头依次看 ×10、×10³、×10⁵，再看黑框引出的点状细节。b 的横轴是扰动尺度 ε，纵轴是训练结局改变的比例 f(ε)。在此取样下，拟合指数为 0.0050 ± 0.0006，曲线随尺度变化很缓慢。

## 构图借鉴

先让读者在放大图中发现现象，再用一个有定义的统计量回答“变化有多大”。右下角把同一个问题译成两个可能的训练结局，适合用作引言的成果总览。

## 文件与出处

[出版商原始 PNG](publisher.png) · [单图 PDF](figure.pdf) · [SVG](figure.svg) · [来源与裁剪坐标](metadata.json)

PDF 保留文字与绘图路径，其中含 5 处嵌入位图。SVG 中的文字已转为轮廓。

Andrew Ly、Pulin Gong，*Fractal basin geometry and the limits to predictability and reproducibility in deep learning*。[期刊图 1 与图注](https://www.nature.com/articles/s42256-026-01336-3/figures/1) · [正式版全文](https://doi.org/10.1038/s42256-026-01336-3) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)

## 报道配图

![神经网络上方连向两个红蓝吸引域的概念插画](article-illustration.png)

这张概念插画用从同一点分开的两条箭头引出不同训练结局。图样由读者随报道链接提供，作者署名和复用许可均待核。论文的 CC BY 4.0 声明仅用于上面的期刊图版。[报道链接](https://mp.weixin.qq.com/s/w9o-NrNiTSvp3_6U04dvZA)

## 同篇论文的其他图

[图 3　从蝴蝶形全图追踪两个局部](../../multipanel/riddled-basins-butterfly-map/README.md) · [图 4　从训练轨迹到局部归宿图](../../multipanel/riddled-basins-vgg-training-destinations/README.md) · [图 5　三组实验共用两列诊断图](../../multipanel/riddled-basins-parameter-function-comparison/README.md)

图 2 以一幅相图和两幅统计图说明最小模型的混沌吸引子。它适合展示动力学机制，读者需要先了解有限时间横向 Lyapunov 指数。[馆内图版与配色说明](../../design/chaotic-attractor-training-time/README.md) · [期刊图 2](https://www.nature.com/articles/s42256-026-01336-3/figures/2)


扩展数据图 9 在同一参数切片上只改变学习率，四幅同尺度归宿图使形态转变很容易比较。若要在一页容纳大量指标，扩展数据图 3 把 32 种度量排成小图矩阵，适合逐项核查，缩成首图后轴标会过密。[扩展数据图 9](https://www.nature.com/articles/s42256-026-01336-3.pdf#page=21) · [扩展数据图 3](https://www.nature.com/articles/s42256-026-01336-3.pdf#page=15)

<!-- BEGIN FIGURE LINKS -->
## 关联范例与元素

**可搭配的现有元素：** [折线图符号](../../element/svg/tabler-chart-line.svg) · [散点图符号](../../element/svg/tabler-chart-scatter.svg)

这些元素按表达功能关联，并非从本论文原图拆出；来源和许可仍以各元素记录为准。

[范例与元素对照表](../../element/with-examples.md) · [元素分类目录](../../element/README.md)
<!-- END FIGURE LINKS -->
