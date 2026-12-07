# TiRex · 两段序列展示尖峰预测与不确定性

<!-- CATEGORY NAV -->
[Teaser](../README.md) · [Architecture](../../architecture/README.md) · [Element](../../element/README.md) · [总目录](../../CATALOG.md)
<!-- END CATEGORY NAV -->

[全文成果总览](../README.md#highlights) · NeurIPS 2025 · arXiv 2505.23719v2，第 2 页图 1

![TiRex · 两段序列展示尖峰预测与不确定性](preview.png)

两组预测各用一幅全时段曲线交代上下文，再放大四种模型的预测窗口。左组比较周期性短尖峰，右组比较较长预测区间内的不确定性估计。

## 怎样读这张图

对照蓝色真实值、橙色中位数预测与灰色预测区间。左组观察尖峰的时间和幅度，右组观察预测区间是否随预报步数塌缩。两组都是作者从 GIFT-Eval 选出的具体样例。

## 可以借鉴

两个结论涉及不同的时序行为时，可各选一段代表序列，保留相同的预测窗口、颜色和模型顺序，让读者直接比较。

## 原件与编辑范围

PDF 保留矢量对象和原有文字，检测到 0 处位图。

[完整图版](original.pdf) · [插图命令](figure-inclusion.tex) · [来源与校验记录](metadata.json)

## 出处与许可

Andreas Auer, Patrick Podest, Daniel Klotz, Sebastian Böck, Günter Klambauer, Sepp Hochreiter. *TiRex: Zero-Shot Forecasting Across Long and Short Horizons with Enhanced In-Context Learning*. NeurIPS, 2025. [发表记录](https://papers.nips.cc/paper_files/paper/2025/hash/5356603f9c47399adfd372f77a677057-Abstract-Conference.html) · [原文第 2 页](https://arxiv.org/pdf/2505.23719v2#page=2) · [作者源文件](https://arxiv.org/src/2505.23719v2)

作者在此版本采用 CC BY-NC-ND 4.0。按非商业、署名及禁止分发改编作品的条件使用。保留整幅原件，PNG 仅作等比例格式转换。 [许可条款](https://creativecommons.org/licenses/by-nc-nd/4.0/) · [依据](https://arxiv.org/abs/2505.23719v2) · [修改记录](RIGHTS.source.txt)

<!-- BEGIN FIGURE LINKS -->
## 关联范例与元素

**可搭配的现有元素：** [折线图符号](../../element/svg/tabler-chart-line.svg) · [面积图符号](../../element/svg/tabler-chart-area.svg)

这些元素按表达功能关联，并非从本论文原图拆出；来源和许可仍以各元素记录为准。

[范例与元素对照表](../../element/with-examples.md) · [元素分类目录](../../element/README.md)
<!-- END FIGURE LINKS -->
