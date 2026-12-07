# 混沌吸引子 · 用连续色标把训练时间放回参数平面

[设计与映射](../README.md) · [总目录](../../CATALOG.md)

![训练轮次着色的参数轨迹，右侧是指数分布与涨落统计](preview.png)

左侧相图用位置表示参数在两个基向量上的投影，用颜色表示训练轮次。右侧两幅统计图展示不同时间窗的横向稳定性。

每个点对应一次参数迭代。读 a 时先对照色标，观察早晚的点落在吸引子的哪些区域。读 b 时，绿、橙、紫分别表示三种时间窗；在 c 中，数据点与拟合线用黑色，留给读者比较走势。

用颜色编码第三个变量，可以在二维相图上辨认早晚轮次。把离散的时间窗放进右侧独立图例，连续量和分组变量各有自己的读法。

[完整图版 PDF](figure.pdf) · [来源与裁剪记录](metadata.json) · [同论文图 3 的局部放大设计](../../multipanel/riddled-basins-butterfly-map/README.md)

Andrew Ly、Pulin Gong，*Fractal basin geometry and the limits to predictability and reproducibility in deep learning*，Nature Machine Intelligence，2026，图 2a–c。图版从正式版第 3 页裁出。[期刊图注](https://www.nature.com/articles/s42256-026-01336-3/figures/2) · [原论文](https://doi.org/10.1038/s42256-026-01336-3) · [署名与许可](RIGHTS.source.txt)
