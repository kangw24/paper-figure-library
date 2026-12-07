# 训练可复现性 · 三组实验共用两列诊断图

*Nature Machine Intelligence* · 2026-11-05 · 正式版图 5，PDF 第 7 页

![训练可复现性 · 三组实验共用两列诊断图](preview.png)

三行分别对应 GPU 上的参数空间结果、确定性 CPU 训练的参数空间结果，以及 CPU 上的预测分歧。每行左侧展示观测值和拟合，右侧给出对应的对数导数。

## 怎样读这张图

先纵向比较 a 和 c 的不确定比例，再看 e 中两次训练对样本预测不一致的比例（churn），其均值在这个实验中约为 2.9%。横向配对看 b、d、f，检查相应曲线的对数斜率。红、蓝区分 GPU 与 CPU。

## 构图借鉴

适合重复多组对照的结果页。让实验条件决定行，让观测量和导出诊断量决定列，并同时保留误差棒。缩小到引言首图时，图 1 的阅读负担更低。

## 文件与出处

[出版商原始 PNG](publisher.png) · [单图 PDF](figure.pdf) · [SVG](figure.svg) · [来源与裁剪坐标](metadata.json)

PDF 中的误差棒、线条和文字保留为矢量对象。SVG 中的文字已转为轮廓。

Andrew Ly、Pulin Gong，*Fractal basin geometry and the limits to predictability and reproducibility in deep learning*。[期刊图 5 与图注](https://www.nature.com/articles/s42256-026-01336-3/figures/5) · [正式版全文](https://doi.org/10.1038/s42256-026-01336-3) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)

## 同篇论文的其他图

[图 1　逐级放大后用一个指数概括训练结局](../../teaser/riddled-basins-outcome-uncertainty/README.md) · [图 3　从蝴蝶形全图追踪两个局部](../riddled-basins-butterfly-map/README.md) · [图 4　从训练轨迹到局部归宿图](../riddled-basins-vgg-training-destinations/README.md)
