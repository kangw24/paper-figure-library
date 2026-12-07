# AutoGaze · 把图像块选择、停止条件和训练阶段画在一行

<!-- CATEGORY NAV -->
[Teaser](../../teaser/README.md) · [Architecture](../README.md) · [Element](../../element/README.md) · [总目录](../../CATALOG.md)
<!-- END CATEGORY NAV -->

[整体方法与训练流程](../README.md#framework) · CVPR 2026 · arXiv 2603.12254v1 第 4 页，图 3

[视频 00:36 · 全部 25 幅图](../../sources/video-figures-2026-12-07/README.md)

![AutoGaze · 把图像块选择、停止条件和训练阶段画在一行](preview.png)

左侧列出同一帧的四种图像块尺度，中间把连续选择画在逐帧时间线上，右侧注明下一 token 预测预训练与强化学习后训练两个阶段。

## 怎样读这张图

先看左侧各尺度的块编号，再沿中间绿色解码器上方的箭头逐步读。图中以 0.7 为示例重建损失阈值。当预测损失降到 0.6，模型转向下一帧。右栏说明这一选择策略如何通过预训练和带重建奖励的后训练学得。

## 构图借鉴

带提前停止的模型往往只在正文描述决策过程。可以展开连续的几个决策步，在每一步放一个预测值，并在转向下一输入的位置标出停止条件。

## 原件与出处

作者 PDF 保留矢量路径和文字，包含 16 处嵌入位图。 [作者原始 PDF](original.pdf) · [原文插图命令](figure-inclusion.tex) · [来源与校验记录](metadata.json)

Baifeng Shi, Stephanie Fu, Long Lian, Hanrong Ye, David Eigen, Aaron Reite, Boyi Li, Jan Kautz, Song Han, David M. Chan, Pavlo Molchanov, Trevor Darrell, Hongxu Yin. *Attend Before Attention: Efficient and Scalable Video Understanding via Autoregressive Gazing*. CVPR 2026. [论文图 3](https://arxiv.org/pdf/2603.12254v1#page=4) · [项目](https://github.com/NVlabs/AutoGaze) · [作者源包](https://arxiv.org/src/2603.12254v1)

该 arXiv 版本声明非独占传播许可。条目作构图参考，单图的另行复用授权待核。 [许可依据](https://arxiv.org/abs/2603.12254v1) · [条款](https://arxiv.org/licenses/nonexclusive-distrib/1.0/) · [修改记录](RIGHTS.source.txt)

<!-- BEGIN FIGURE LINKS -->
## 关联范例与元素

**可搭配的现有元素：** [四格网格](../../element/svg/tabler-layout-grid.svg) · [右箭头](../../element/svg/tabler-arrow-right.svg)

这些元素按表达功能关联，并非从本论文原图拆出；来源和许可仍以各元素记录为准。

[范例与元素对照表](../../element/with-examples.md) · [元素分类目录](../../element/README.md)
<!-- END FIGURE LINKS -->
