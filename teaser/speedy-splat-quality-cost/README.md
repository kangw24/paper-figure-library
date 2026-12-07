# Speedy-Splat · 局部画质、基元数量与帧率同屏

<!-- CATEGORY NAV -->
[Teaser](../README.md) · [Architecture](../../architecture/README.md) · [Element](../../element/README.md) · [总目录](../../CATALOG.md)
<!-- END CATEGORY NAV -->

[全文成果总览](../README.md#highlights) · CVPR 2025 · arXiv 2412.00578v3，第 1 页图 1

![Speedy-Splat · 局部画质、基元数量与帧率同屏](preview.png)

在同一视角并排展示参考图、3DGS 与 Speedy-Splat。相同位置的圆形放大图用于检查细节，底部直接列出高斯基元数、PSNR 和渲染帧率。

## 怎样读这张图

先比两处放大细节，再读每种方法下方的数值。在 Tanks & Temples 的 truck 场景，作者方法将基元数从 2.6M 降至 0.26M，帧率从 184.87 升至 1148.77 FPS，PSNR 从 25.39 变为 25.34 dB。

## 可以借鉴

对生成、重建或压缩方法，把可见误差与速度、体积等代价贴在对应样例旁。场景名与测量单位也随图保留。

## 原件与编辑范围

PDF 保留矢量对象和原有文字，检测到 3 处位图。 SVG 将文字转为轮廓。

[完整图版](original.pdf) · [SVG](figure.svg) · [插图命令](figure-inclusion.tex) · [来源与校验记录](metadata.json)

## 出处与许可

Alex Hanson, Allen Tu, Geng Lin, Vasu Singla, Matthias Zwicker, Tom Goldstein. *Speedy-Splat: Fast 3D Gaussian Splatting with Sparse Pixels and Sparse Primitives*. CVPR, 2025. [发表记录](https://speedysplat.github.io/) · [原文第 1 页](https://arxiv.org/pdf/2412.00578v3#page=1) · [作者源文件](https://arxiv.org/src/2412.00578v3)

作者在所收 arXiv 版本声明 CC BY 4.0。使用时保留署名、论文链接、许可与转换说明。 truck 场景来自 Tanks & Temples，场景图像的权利以其来源声明为准。 [许可条款](https://creativecommons.org/licenses/by/4.0/) · [依据](https://arxiv.org/abs/2412.00578v3) · [修改记录](RIGHTS.source.txt)

<!-- BEGIN FIGURE LINKS -->
## 关联范例与元素

**可搭配的现有元素：** [图像](../../element/svg/tabler-photo.svg) · [相机](../../element/svg/tabler-camera.svg)

这些元素按表达功能关联，并非从本论文原图拆出；来源和许可仍以各元素记录为准。

[范例与元素对照表](../../element/with-examples.md) · [元素分类目录](../../element/README.md)
<!-- END FIGURE LINKS -->
