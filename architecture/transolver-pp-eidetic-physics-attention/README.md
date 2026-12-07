# Transolver++ · 本征物理态自适应切片与三维流场可视化

<!-- CATEGORY NAV -->
[Teaser](../../teaser/README.md) · [Architecture](../README.md) · [Element](../../element/README.md) · [总目录](../../CATALOG.md)
<!-- END CATEGORY NAV -->

**Architecture · 原论文 Figure 2 · 2502.02414v2**

![作者原图预览](preview.png)

## 内容与构图

三面板联合展示架构改进与物理机理验证：(a) 以红框高亮 Eidetic Slice 内部的 Ada-Temp 与 Rep-Slice 增量改动，(b) 在三维整车上对比 Transolver 与 Transolver++ 切片权重分布，(c) 结合局部曲线插图对比慢变区与快变区的物理量变化率。

左中右三面板：(a) 层级递进展开的架构改进框图，(b) 上下对比的 3D 切片权重网格，(c) 3D 表面热力图叠加双放大曲线插图。

解释神经算子内部架构、处理步骤或数据流，按主要表达用途归入 Architecture。

## 可借鉴的表达方式

- 在已有架构上做增量创新时，统一用高亮红框/红箭头标出改动部件（Ada-Temp、Rep-Slice），一眼突出核心贡献。
- 将“架构改进 (a) + 中间表示对比 (b) + 物理机理诊断曲线 (c)”编排为横向三面板，形成完整叙事闭环。

## 文件与编辑范围

[作者独立 PDF](original.pdf) · [SVG 转换件](source.svg) · [原始插图定义](figure-inclusion.tex) · [来源与校验记录](metadata.json)

作者独立 PDF 保留原有矢量图形与文字轮廓；SVG 转换件含 291 个 path、18 个嵌入位图对象（文字已转为轮廓）。

PDF 的矢量框线、箭头和图形路径可按实际对象参考或修改；转换 SVG 中文字已转为轮廓。桌面 Illustrator 尚未逐项实测。

## 原始出处

- 论文：[Transolver++: An Accurate Neural Solver for PDEs on Million-Scale Geometries](https://arxiv.org/abs/2502.02414v2)
- 作者：Luo, Huakun；Wu, Haixu；Zhou, Hang；Xing, Lanxiang；Di, Yichen；Wang, Jianmin；Long, Mingsheng
- [作者项目或仓库](https://github.com/thuml/Transolver_plus)
- 所收录版本：`2502.02414v2`，原文 PDF 第 4 页，Figure 2。
- [固定版本 TeX 源码归档](https://arxiv.org/src/2502.02414v2)；原件路径 `fig/eidetic_state.pdf`。
- 发表信息：ICML 2025；本条源文件版本以固定 arXiv 版本 `2502.02414v2` 为准。

## 权利与转换记录

所收录 arXiv 版本声明 CC BY 4.0 许可；复用或改编时须保留原作者署名、来源链接并注明修改。

[原版本许可](https://creativecommons.org/licenses/by/4.0/) · [权利记录](RIGHTS.source.txt)

原始文件按原字节保存，转换件另存。

<!-- BEGIN FIGURE LINKS -->
## 关联范例与元素

**可搭配的现有元素：** [LayerNorm 模块](../../element/svg/dit-layer-norm.svg) · [DiT 多头自注意力模块](../../element/svg/dit-self-attention.svg) · [逐位置前馈网络模块](../../element/svg/dit-feed-forward.svg) · [DiT 残差加法节点](../../element/svg/dit-residual-add.svg) · [三维坐标物体](../../element/svg/tabler-cube-3d-sphere.svg) · [块](../../element/svg/isoflow-block.svg)

这些元素按表达功能关联，并非从本论文原图拆出；来源和许可仍以各元素记录为准。

[范例与元素对照表](../../element/with-examples.md) · [元素分类目录](../../element/README.md)
<!-- END FIGURE LINKS -->
