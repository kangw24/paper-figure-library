# DeepONet · 算子学习问题设定与 Branch-Trunk 双分支架构

<!-- CATEGORY NAV -->
[Teaser](../../teaser/README.md) · [Architecture](../README.md) · [Element](../../element/README.md) · [总目录](../../CATALOG.md)
<!-- END CATEGORY NAV -->

**Architecture · 原论文 Figure 1 · 1910.03193v3**

![作者原图预览](preview.png)

## 内容与构图

A–D 四面板纯矢量图：上方以输入/输出函数与采样传感器说明算子学习设定，下方左右并置对比 Stacked 与 Unstacked DeepONet 的 Branch Net / Trunk Net 内积融合结构。

2×2 四面板网格：A、B 交代函数采样与训练数据设定，C、D 并排对照两种 Branch-Trunk 网络拓扑。

解释神经算子内部架构、处理步骤或数据流，按主要表达用途归入 Architecture。

## 可借鉴的表达方式

- 先用 A/B 两个概念面板固定输入函数传感器与查询坐标记号，再在 C/D 展开网络，显著降低读图门槛。
- 用并排对照（Stacked vs. Unstacked）突出结构简化与参数共享差异。

## 文件与编辑范围

[作者独立 PDF](original.pdf) · [SVG 转换件](source.svg) · [原始插图定义](figure-inclusion.tex) · [来源与校验记录](metadata.json)

作者独立纯矢量 PDF 保留原有矢量图形与文字轮廓；SVG 转换件含 190 个 path、0 个嵌入位图对象（文字已转为轮廓）。

PDF 的矢量框线、箭头和图形路径可按实际对象参考或修改；转换 SVG 中文字已转为轮廓。桌面 Illustrator 尚未逐项实测。

## 原始出处

- 论文：[Learning nonlinear operators via DeepONet based on the universal approximation theorem of operators](https://arxiv.org/abs/1910.03193v3)
- 作者：Lu, Lu；Jin, Pengzhan；Karniadakis, George Em
- [作者项目或仓库](https://github.com/lululxvi/deeponet)
- 所收录版本：`1910.03193v3`，原文 PDF 第 2 页，Figure 1。
- [固定版本 TeX 源码归档](https://arxiv.org/src/1910.03193v3)；原件路径 `figs/deeponet.pdf`。
- [发表依据](https://doi.org/10.1038/s42256-021-00302-5)：Nature Machine Intelligence 2021；本条源文件版本仍以上述 arXiv 为准。

## 权利与转换记录

所收录 arXiv 版本声明 CC BY-NC-SA 4.0 许可；仅限非商业用途复用，须保留原作者署名并以相同许可共享衍生作品。

[原版本许可](https://creativecommons.org/licenses/by-nc-sa/4.0/) · [权利记录](RIGHTS.source.txt)

原始文件按原字节保存，转换件另存。

<!-- BEGIN FIGURE LINKS -->
## 关联范例与元素

**可搭配的现有元素：** [函数](../../element/svg/tabler-function.svg) · [函数运算](../../element/svg/tabler-math-function.svg) · [乘法节点](../../element/svg/task5-multiply.svg) · [FC + ReLU 模块](../../element/svg/task5-fc-relu.svg) · [模型层堆叠](../../element/svg/bioicons-model-layers.svg)

这些元素按表达功能关联，并非从本论文原图拆出；来源和许可仍以各元素记录为准。

[范例与元素对照表](../../element/with-examples.md) · [元素分类目录](../../element/README.md)
<!-- END FIGURE LINKS -->
