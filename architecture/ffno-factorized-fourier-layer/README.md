# F-FNO · 可分离轴向傅里叶算子层与变形映射架构

<!-- CATEGORY NAV -->
[Teaser](../../teaser/README.md) · [Architecture](../README.md) · [Element](../../element/README.md) · [总目录](../../CATALOG.md)
<!-- END CATEGORY NAV -->

**Architecture · 原论文 Figure 2 · 2111.13802v4**

![作者原图预览](preview.png)

## 内容与构图

顶行展示不规则网格变形映射 φ_a^-1、升维 P、L 层算子堆叠、投影 Q 与逆变形 φ_a；下方放大第 ℓ 层，将 x/y 轴独立 FFT→模态线性映射 R→IFFT 汇合后接空间域 Feedforward 与残差连接，并附符号图例框。

上下两层结构：顶行全链路端到端数据流并标出张量维度，下方虚线引出单层可分离频域—空间域混合块，右下角配虚线符号表。

解释神经算子内部架构、处理步骤或数据流，按主要表达用途归入 Architecture。

## 可借鉴的表达方式

- 在主链路箭头下方统一标注张量形状（如 ∈ R^{X×Y×H}），让每一阶段的维度变化一目了然。
- 在图底按功能阶段划分文字标注（Fourier factorization / Linear map in frequency domain / Non-linear map in spatial domain）并辅以右下角符号图例框。

## 文件与编辑范围

[作者独立 PDF](original.pdf) · [SVG 转换件](source.svg) · [原始插图定义](figure-inclusion.tex) · [来源与校验记录](metadata.json)

作者独立 PDF 保留原有矢量图形与文字轮廓；SVG 转换件含 499 个 path、1 个嵌入位图对象（文字已转为轮廓）。

PDF 的矢量框线、箭头和图形路径可按实际对象参考或修改；转换 SVG 中文字已转为轮廓。桌面 Illustrator 尚未逐项实测。

## 原始出处

- 论文：[Factorized Fourier Neural Operators](https://arxiv.org/abs/2111.13802v4)
- 作者：Tran, Alasdair；Mathews, Alexander；Xie, Lexing；Ong, Cheng Soon
- [作者项目或仓库](https://github.com/alasdairtran/fourierflow)
- 所收录版本：`2111.13802v4`，原文 PDF 第 4 页，Figure 2。
- [固定版本 TeX 源码归档](https://arxiv.org/src/2111.13802v4)；原件路径 `figures/diagram.pdf`。
- [发表依据](https://openreview.net/forum?id=tmIiMPl4IPa)：ICLR 2023；本条源文件版本仍以上述 arXiv 为准。

## 权利与转换记录

所收录 arXiv 版本声明 CC BY 4.0 许可；复用或改编时须保留原作者署名、来源链接并注明修改。

[原版本许可](https://creativecommons.org/licenses/by/4.0/) · [权利记录](RIGHTS.source.txt)

原始文件按原字节保存，转换件另存。

<!-- BEGIN FIGURE LINKS -->
## 关联范例与元素

**可搭配的现有元素：** [正弦信号](../../element/svg/tabler-wave-sine.svg) · [逐位置前馈网络模块](../../element/svg/dit-feed-forward.svg) · [DiT 残差加法节点](../../element/svg/dit-residual-add.svg) · [加法节点](../../element/svg/task5-add.svg) · [功能模块](../../element/svg/isoflow-function-module.svg)

这些元素按表达功能关联，并非从本论文原图拆出；来源和许可仍以各元素记录为准。

[范例与元素对照表](../../element/with-examples.md) · [元素分类目录](../../element/README.md)
<!-- END FIGURE LINKS -->
