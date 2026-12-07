# MOMENT · 用五条辐轴概括时间序列任务

<!-- CATEGORY NAV -->
[Teaser](../README.md) · [Architecture](../../architecture/README.md) · [Element](../../element/README.md) · [总目录](../../CATALOG.md)
<!-- END CATEGORY NAV -->

[全文成果总览](../README.md#highlights) · ICML 2024 · arXiv 2402.03885v3，第 1 页图 1

![MOMENT · 用五条辐轴概括时间序列任务](preview.png)

用五条辐轴排列长程预测、短程预测、插补、分类和异常检测，叠加 MOMENT、GPT4TS、TimesNet 的结果。

## 怎样读这张图

附录 I 解释了刻度。作者按任务归一化，并对预测和插补的误差调整方向。分类使用准确率，异常检测使用 VUS-ROC。读每条轴上三种模型的相对位置，总面积没有单独定义的评测含义。

## 可以借鉴

当任务数量有限、读者需要先看强弱分布时，用雷达图作入口。把每条轴的原始指标、归一化方法和详细结果放在可追溯的位置。

## 原件与编辑范围

PDF 保留矢量对象和原有文字，检测到 0 处位图。 SVG 将文字转为轮廓。

[完整图版](original.pdf) · [SVG](figure.svg) · [插图命令](figure-inclusion.tex) · [来源与校验记录](metadata.json)

## 出处与许可

Mononito Goswami, Konrad Szafer, Arjun Choudhry, Yifu Cai, Shuo Li, Artur Dubrawski. *MOMENT: A Family of Open Time-series Foundation Models*. ICML, 2024. [发表记录](https://proceedings.mlr.press/v235/goswami24a.html) · [原文第 1 页](https://arxiv.org/pdf/2402.03885v3#page=1) · [作者源文件](https://arxiv.org/src/2402.03885v3)

作者在所收 arXiv 版本声明 CC BY 4.0。使用时保留署名、论文链接、许可与转换说明。 [许可条款](https://creativecommons.org/licenses/by/4.0/) · [依据](https://arxiv.org/abs/2402.03885v3) · [修改记录](RIGHTS.source.txt)

<!-- BEGIN FIGURE LINKS -->
## 关联范例与元素

**可搭配的现有元素：** [信息图符号](../../element/svg/tabler-chart-infographic.svg)

这些元素按表达功能关联，并非从本论文原图拆出；来源和许可仍以各元素记录为准。

[范例与元素对照表](../../element/with-examples.md) · [元素分类目录](../../element/README.md)
<!-- END FIGURE LINKS -->
