# LoFA · 从响应图预测到个性化低秩权重

<!-- CATEGORY NAV -->
[Teaser](../../teaser/README.md) · [Architecture](../README.md) · [Element](../../element/README.md) · [总目录](../../CATALOG.md)
<!-- END CATEGORY NAV -->

CVPR 2026 · 图 3 · PDF 第 4 页 · [视频 00:38](../../sources/video-figures-2026-12-07/README.md)

![LoFA · 从响应图预测到个性化低秩权重](preview.png)

两阶段共享基础模型权重和提示条件。先预测响应图，再将响应信息用于预测完整的 LoRA 权重。

## 怎样读这张图

先比较两个阶段左端共有的输入与编码器，再看各阶段右端的监督目标。第二阶段新增的支路说明响应图如何影响最终权重预测。

## 构图借鉴

将共享结构在两栏中对齐，并单独画出第二阶段增加的连线，训练目标的变化会更醒目。

## 图件与出处

PDF 含矢量绘图对象和 58 处嵌入位图。 部分文字保留为 PDF 文字对象。 [完整图版](figure.pdf) · [来源与校验记录](metadata.json)

Yiming Hao, Mutian Xu, Chongjie Ye, Jie Qin, Shunlin Lu, Yipeng Qin, Xiaoguang Han. *LoFA: Learning to Predict Personalized Prior for Fast Adaptation of Visual Generative Models*. CVPR 2026. [论文记录](https://openaccess.thecvf.com/content/CVPR2026/html/Hao_LoFA_Learning_to_Predict_Personalized_Prior_for_Fast_Adaptation_of_CVPR_2026_paper.html) · [会议版第 4 页](https://openaccess.thecvf.com/content/CVPR2026/papers/Hao_LoFA_Learning_to_Predict_Personalized_Prior_for_Fast_Adaptation_of_CVPR_2026_paper.pdf#page=4)

会议公开提供论文。单图的另行复用许可待核，按构图参考收录。 [许可依据](https://openaccess.thecvf.com/content/CVPR2026/html/Hao_LoFA_Learning_to_Predict_Personalized_Prior_for_Fast_Adaptation_of_CVPR_2026_paper.html) · [修改记录](RIGHTS.source.txt)

<!-- BEGIN FIGURE LINKS -->
## 关联范例与元素

**可搭配的现有元素：** [四格网格](../../element/svg/tabler-layout-grid.svg) · [右箭头](../../element/svg/tabler-arrow-right.svg)

这些元素按表达功能关联，并非从本论文原图拆出；来源和许可仍以各元素记录为准。

[范例与元素对照表](../../element/with-examples.md) · [元素分类目录](../../element/README.md)
<!-- END FIGURE LINKS -->
