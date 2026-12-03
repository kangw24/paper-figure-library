# GNOT · 异构多输入归一化注意力与几何门控算子架构

<!-- CATEGORY NAV -->
[Teaser](../../teaser/README.md) · [Architecture](../README.md) · [Element](../../element/README.md) · [总目录](../../CATALOG.md)
<!-- END CATEGORY NAV -->

**Architecture · 原论文 Figure 2 · 2302.14376v3**

![作者原图预览](preview.png)

## 内容与构图

以查询点云为主通道、下方独立编码框汇入向量/几何形状/函数/图边等异构多模态条件（K_i, V_i），在 ×N 注意力块中依次经异构归一化交叉注意力、几何门控多专家 FFN 与归一化自注意力输出目标场特征。

主干加底部异构输入面板：上行展示查询点编码与 ×N 堆叠注意力块，左下角圆角框并排编码多种物理输入条件并向上汇入 Cross-Attention。

解释神经算子内部架构、处理步骤或数据流，按主要表达用途归入 Architecture。

**版本与版面说明：** 作者原始 fig2.pdf 左侧与右侧保留较宽页面留白，且最左侧留有一处原始绘图杂点；本条按原字节保留未裁剪。

## 可借鉴的表达方式

- 将异构输入模态（Vector / Shape / Functions / Edges）收束在左下独立圆角框内，再以统一 K/V 总线接入交叉注意力，结构井然。
- 用顶部贯穿的门控信号线（Gating）连接多专家叠层 FFN，直观呈现软区域分解机制。

## 文件与编辑范围

[作者独立 PDF](original.pdf) · [SVG 转换件](source.svg) · [原始插图定义](figure-inclusion.tex) · [来源与校验记录](metadata.json)

作者独立 PDF 保留原有矢量图形与文字轮廓；SVG 转换件含 520 个 path、508 个嵌入位图对象（文字已转为轮廓）。

PDF 的矢量框线、箭头和图形路径可按实际对象参考或修改；转换 SVG 中文字已转为轮廓。桌面 Illustrator 尚未逐项实测。

## 原始出处

- 论文：[GNOT: A General Neural Operator Transformer for Operator Learning](https://arxiv.org/abs/2302.14376v3)
- 作者：Hao, Zhongkai；Wang, Zhengyi；Su, Hang；Ying, Chengyang；Dong, Yinpeng；Liu, Songming；Cheng, Ze；Song, Jian；Zhu, Jun
- [作者项目或仓库](https://github.com/thu-ml/GNOT)
- 所收录版本：`2302.14376v3`，原文 PDF 第 4 页，Figure 2。
- [固定版本 TeX 源码归档](https://arxiv.org/src/2302.14376v3)；原件路径 `fig2.pdf`。
- [发表依据](https://proceedings.mlr.press/v202/hao23c.html)：ICML 2023；本条源文件版本仍以上述 arXiv 为准。

## 权利与转换记录

所收录 arXiv 版本采用非独占分发许可，该许可不等同第三方重用授权。本条用于私有参考，保留署名与来源；图中第三方插图和渲染按原始权利核对。

[原版本许可](https://arxiv.org/licenses/nonexclusive-distrib/1.0/) · [权利记录](RIGHTS.source.txt)

原始文件按原字节保存，转换件另存。

<!-- BEGIN FIGURE LINKS -->
## 关联范例与元素

**可搭配的现有元素：** [DiT 多头自注意力模块](../../element/svg/dit-self-attention.svg) · [逐位置前馈网络模块](../../element/svg/dit-feed-forward.svg) · [DiT 残差加法节点](../../element/svg/dit-residual-add.svg) · [编码器块](../../element/svg/rust-encoder.svg) · [乘法节点](../../element/svg/task5-multiply.svg) · [点阵](../../element/svg/tabler-grid-dots.svg)

这些元素按表达功能关联，并非从本论文原图拆出；来源和许可仍以各元素记录为准。

[范例与元素对照表](../../element/with-examples.md) · [元素分类目录](../../element/README.md)
<!-- END FIGURE LINKS -->
