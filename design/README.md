# 设计与映射 · Design & Mapping

[仓库首页](../README.md) · [总目录](../CATALOG.md)

共 9 幅。点击图可打开完整图版，点击标题可查看出处和许可。

[构图与视觉层次](#composition) · [对象与概念的对应](#correspondence) · [数据的视觉编码](#encoding)

<a id="composition"></a>

## 构图与视觉层次

| 论文原图 | 可以借鉴什么 |
|---|---|
| [<img src="../architecture/anymo-surface-imu-simulation/preview.png" width="440" alt="AnyMo · 从人体表面的传感器位置读到惯性信号">](../architecture/anymo-surface-imu-simulation/original.pdf) | **[AnyMo · 从人体表面的传感器位置读到惯性信号](../architecture/anymo-surface-imu-simulation/README.md)**<br>让最深的人体轮廓承担主体，淡化的重影交代运动方向。从人体表面的取样点沿虚线向外读，可以找到对应的坐标轴和信号。 |
| [<img src="../teaser/speedy-splat-quality-cost/preview.png" width="440" alt="Speedy-Splat · 局部画质、基元数量与帧率同屏">](../teaser/speedy-splat-quality-cost/original.pdf) | **[Speedy-Splat · 局部画质、基元数量与帧率同屏](../teaser/speedy-splat-quality-cost/README.md)**<br>三栏使用同一视角和相同的圆形取景位置。先横向比较两处局部的纹理细节，再向下读各方法的速度和质量指标。 |
| [<img src="../multipanel/riddled-basins-butterfly-map/preview.png" width="440" alt="分形吸引域 · 从蝴蝶形全图追踪两个局部">](../multipanel/riddled-basins-butterfly-map/figure.pdf) | **[分形吸引域 · 从蝴蝶形全图追踪两个局部](../multipanel/riddled-basins-butterfly-map/README.md)**<br>在蝴蝶形全图里直接画出取样框。右栏各给一个局部留足空间，读者能回到全图核对细纹来自哪里。 |

<a id="correspondence"></a>

## 对象与概念的对应

| 论文原图 | 可以借鉴什么 |
|---|---|
| [<img src="../teaser/survey-informed-ml-knowledge-map/preview.png" width="440" alt="Informed ML · 知识来源—表示—融入位置全景">](../teaser/survey-informed-ml-knowledge-map/original.pdf) | **[Informed ML · 知识来源—表示—融入位置全景](../teaser/survey-informed-ml-knowledge-map/README.md)**<br>把知识来源、表示形式、融入位置排成三列。沿带状连线可以追踪多对多关系，带宽还编码所分析文献中的相对数量。 |
| [<img src="../architecture/laver-2d-rope/preview.png" width="440" alt="LaVer · 二维旋转位置编码">](../architecture/laver-2d-rope/original.pdf) | **[LaVer · 二维旋转位置编码](../architecture/laver-2d-rope/README.md)**<br>把序列中间的视觉块展开为四行三列，前后的文本块继续横排。直接在块内写下位置索引，既看得到序列顺序，也能读出二维坐标。 |
| [<img src="../teaser/shape-of-you-geometric-correspondence/preview.png" width="440" alt="Shape-of-You · 用两只猫解释局部匹配的歧义">](../teaser/shape-of-you-geometric-correspondence/original.pdf) | **[Shape-of-You · 用两只猫解释局部匹配的歧义](../teaser/shape-of-you-geometric-correspondence/README.md)**<br>两排重复画同一对猫，使视线留在那条有歧义的连线上。下排补上各自轮廓内的距离，就能解释为什么两个看似相似的点会配错。 |

<a id="encoding"></a>

## 数据的视觉编码

| 论文原图 | 可以借鉴什么 |
|---|---|
| [<img src="../multipanel/anymo-real-synthetic-umap/preview.png" width="440" alt="AnyMo · 用三幅 UMAP 对照真实与合成信号的表示">](../multipanel/anymo-real-synthetic-umap/original.pdf) | **[AnyMo · 用三幅 UMAP 对照真实与合成信号的表示](../multipanel/anymo-real-synthetic-umap/README.md)**<br>颜色标动作类别，圆点与三角形区分真实和合成信号。三幅投影沿用同一图例，便于逐图检查同类聚集和两种来源的重叠。 |
| [<img src="../teaser/graphcast-forecast-scorecard/preview.png" width="440" alt="GraphCast · 从一个代表变量读到 1,380 个预报目标">](../teaser/graphcast-forecast-scorecard/original.pdf) | **[GraphCast · 从一个代表变量读到 1,380 个预报目标](../teaser/graphcast-forecast-scorecard/README.md)**<br>上排曲线交代评分的读法，下排按预报时效与气压层排成色块。所有指标沿用同一套优劣配色，横向浏览就能定位例外。 |
| [<img src="../design/chaotic-attractor-training-time/preview.png" width="440" alt="混沌吸引子 · 用连续色标把训练时间放回参数平面">](../design/chaotic-attractor-training-time/figure.pdf) | **[混沌吸引子 · 用连续色标把训练时间放回参数平面](../design/chaotic-attractor-training-time/README.md)**<br>两个坐标轴留给参数位置，用点的颜色表示训练轮次。读者可以在同一平面上同时追踪训练进程和轨迹形状。 |
