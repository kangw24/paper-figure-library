# AnyMo · 对照惯性信号、模型描述与人工参考

NeurIPS 2026 · arXiv 2605.22715v3 · 图 5，第 9 页

![AnyMo · 对照惯性信号、模型描述与人工参考](preview.png)

两个案例都把多通道惯性信号和同一时间窗的文本放在一起。绿色突出作者判断正确的动作细节，红色指出错误，末行给出人工参考。

图中上排为 Nymeria 留出样例，下排为 EgoExo4D 零样本样例。[查看作者横排原件](original.png)

## 怎样读这张图

Nymeria 的留出样例可以核对“行走、右转、继续前进”的顺序。EgoExo4D 的零样本样例可以核对“用右手关柜门”这一细节。逐句对照各模型输出与 GT。这两个选例之外的总体表现见表 4。

## 构图借鉴

比较生成文本时，让所有方法看到同一段输入，并把人工参考紧贴输出。只标出影响判断的动作词、方向和对象，读者可以定位模型差异。窄屏可按案例上下排，每组保持信号在左、描述在右。

## 原件与编辑范围

作者原件是 8212 × 1288 像素的透明 PNG，文字与曲线均为位图。原图将两个案例左右并排。浏览预览按案例上下排列，便于逐行阅读。

[作者原件](original.png) · [原文插图命令](figure-inclusion.tex) · [来源与文件校验](metadata.json)

## 出处与许可

Baiyu Chen, Zechen Li, Wilson Wongso, Lihuan Li, Xiachong Lin, Hao Xue, Benjamin Tag, Flora Salim. *AnyMo: Geometry-Aware Setup-Agnostic Modeling of Human Motion in the Wild*. NeurIPS 2026. [论文第 9 页](https://arxiv.org/pdf/2605.22715v3#page=9) · [项目页](https://anymo-project.github.io/) · [作者源文件](https://arxiv.org/src/2605.22715v3)

作者在该版本的 arXiv 记录中声明 CC BY 4.0。复用时请保留作者、来源、许可及改动说明。 [许可声明](https://arxiv.org/abs/2605.22715v3) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) · [修改记录](RIGHTS.source.txt)

## 同篇论文的其他图

[图 1 · 从四类方法对照读到三类任务的九项指标](../../teaser/anymo-methods-and-results/README.md) · [图 2 · 从人体表面的传感器位置读到惯性信号](../../architecture/anymo-surface-imu-simulation/README.md) · [图 3 · 用两种传感器布局画出跨视图预训练](../../architecture/anymo-cross-view-pretraining/README.md) · [图 4 · 将指令微调与推理并排画在一张图里](../../architecture/anymo-instruction-tuning-inference/README.md) · [图 6 · 用三幅 UMAP 对照真实与合成信号的表示](../anymo-real-synthetic-umap/README.md)
