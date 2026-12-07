# 分形吸引域 · 从蝴蝶形全图追踪两个局部

*Nature Machine Intelligence* · 2026-11-05 · 正式版图 3，PDF 第 4 页

![分形吸引域 · 从蝴蝶形全图追踪两个局部](preview.png)

最小模型的二维初始化切片占据主视觉。两个矩形框引出不同的观察路径，底部拟合用独立的统计量检验图上的尺度结构。

## 怎样读这张图

a 中每个位置是一种初始化，蓝、橙表示最终趋向两个不同的不变子空间，白色表示发散。右框指向 b，b 内的小框继续指向 c；a 的左框单独指向 d，d 把原来的蓝、橙换成白、黑以显出细纹。e 给出不确定比例随 ε 的幂律拟合。

## 构图借鉴

保留主图到每个放大窗的取样位置，并在换色处明确给出对应关系。几何外观与误差棒各自承担一种证据。正式版图 3e 图注给出的参数空间不确定指数为 0.0126 ± 0.0002。

此处按期刊正式版核对。作者预印本 v3 的局部取样范围和拟合数值有差异。[预印本 v3](https://arxiv.org/abs/2510.05606v3)

## 文件与出处

[出版商原始 PNG](publisher.png) · [单图 PDF](figure.pdf) · [SVG](figure.svg) · [来源与裁剪坐标](metadata.json)

PDF 保留文字与绘图路径，其中含 4 处嵌入位图。SVG 中的文字已转为轮廓。

Andrew Ly、Pulin Gong，*Fractal basin geometry and the limits to predictability and reproducibility in deep learning*。[期刊图 3 与图注](https://www.nature.com/articles/s42256-026-01336-3/figures/3) · [正式版全文](https://doi.org/10.1038/s42256-026-01336-3) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)

## 同篇论文的其他图

[图 1　逐级放大后用一个指数概括训练结局](../../teaser/riddled-basins-outcome-uncertainty/README.md) · [图 4　从训练轨迹到局部归宿图](../riddled-basins-vgg-training-destinations/README.md) · [图 5　三组实验共用两列诊断图](../riddled-basins-parameter-function-comparison/README.md)
