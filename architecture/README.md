# Architecture 范例

[Teaser](../teaser/README.md) · [Architecture](README.md) · [Element](../element/README.md) · [总目录](../CATALOG.md)

按图的表达用途浏览。会议、期刊、年份及综述类型保留在条目标签中。

| 表达用途 | 数量 | 入口 |
|---|---:|---|
| 整体方法与训练流程 | 58 | [浏览](#framework) |
| 网络主干与模块展开 | 30 | [浏览](#network) |
| 基础结构与教材范例 | 16 | [浏览](#tutorial) |

<a id="framework"></a>

## 整体方法与训练流程

### [AnyMo · 从人体表面的传感器位置读到惯性信号](anymo-surface-imu-simulation/README.md)

人体网格的重影表示连续姿态，虚线将同一身体部位连到局部坐标系，以及该处传感器随时间产生的信号。

NeurIPS 2026 · 会议论文；未核实 Oral

[![预览](anymo-surface-imu-simulation/preview.png)](anymo-surface-imu-simulation/README.md)

[说明与源文件](anymo-surface-imu-simulation/README.md) · [同论文：AnyMo · 从四类方法对照读到三类任务的九项指标](../teaser/anymo-methods-and-results/README.md) · [同论文：AnyMo · 用两种传感器布局画出跨视图预训练](anymo-cross-view-pretraining/README.md) · [同论文：AnyMo · 将指令微调与推理并排画在一张图里](anymo-instruction-tuning-inference/README.md) · [关联元素](anymo-surface-imu-simulation/README.md#关联范例与元素)

### [AnyMo · 用两种传感器布局画出跨视图预训练](anymo-cross-view-pretraining/README.md)

同一段人体运动产生两种传感器布局。绿、蓝两路并排画出完整观测和遮蔽观测，再通过交叉箭头说明如何从一个视图预测另一视图的表示。

NeurIPS 2026 · 会议论文；未核实 Oral

[![预览](anymo-cross-view-pretraining/preview.png)](anymo-cross-view-pretraining/README.md)

[说明与源文件](anymo-cross-view-pretraining/README.md) · [同论文：AnyMo · 从四类方法对照读到三类任务的九项指标](../teaser/anymo-methods-and-results/README.md) · [同论文：AnyMo · 从人体表面的传感器位置读到惯性信号](anymo-surface-imu-simulation/README.md) · [同论文：AnyMo · 将指令微调与推理并排画在一张图里](anymo-instruction-tuning-inference/README.md) · [关联元素](anymo-cross-view-pretraining/README.md#关联范例与元素)

### [AnyMo · 将指令微调与推理并排画在一张图里](anymo-instruction-tuning-inference/README.md)

左半幅画出惯性信号与文本的对比学习、指令微调及其训练目标，右半幅沿用同一个语言模型，展开活动识别、双向检索与动作描述三种用途。

NeurIPS 2026 · 会议论文；未核实 Oral

[![预览](anymo-instruction-tuning-inference/preview.png)](anymo-instruction-tuning-inference/README.md)

[说明与源文件](anymo-instruction-tuning-inference/README.md) · [同论文：AnyMo · 从四类方法对照读到三类任务的九项指标](../teaser/anymo-methods-and-results/README.md) · [同论文：AnyMo · 从人体表面的传感器位置读到惯性信号](anymo-surface-imu-simulation/README.md) · [同论文：AnyMo · 用两种传感器布局画出跨视图预训练](anymo-cross-view-pretraining/README.md) · [关联元素](anymo-instruction-tuning-inference/README.md#关联范例与元素)

### [FlashTrace · 片段归因与多跳递归追踪](flashtrace-span-recursive-attribution/README.md)

三栏并置归因计算、逐跳回溯的购物示例和逐行解说。每一跳复用同一段文本，用颜色区分目标与高分词元，末尾汇总输入词元的归因分数。

ICML 2026 · Oral

**子图组织：** 左栏展开片段归因计算，中栏叠放三跳文本示例并汇总分数，右栏逐行解释归因过程。 原论文 Figure 2。

[![预览](flashtrace-span-recursive-attribution/preview.png)](flashtrace-span-recursive-attribution/README.md)

[说明与源文件](flashtrace-span-recursive-attribution/README.md) · [关联元素](flashtrace-span-recursive-attribution/README.md#关联范例与元素)

### [Tokengeist · 五轮退款对话的递归溯源](tokengeist-refund-provenance-trace/README.md)

一段五轮退款对话贯穿全图。逐层展示词元分数如何汇总到对话轮次、如何选取父节点，以及如何将有向无环图裁剪成最终溯源链。

arXiv 2026 · 预印本

**子图组织：** 左栏对话与归因目标，中栏三层递归并配有四步操作说明，右栏并列裁剪前后的溯源图。 原论文 Figure 13。

[![预览](tokengeist-refund-provenance-trace/preview.png)](tokengeist-refund-provenance-trace/README.md)

[说明与源文件](tokengeist-refund-provenance-trace/README.md) · [关联元素](tokengeist-refund-provenance-trace/README.md#关联范例与元素)

### [VTrace · 从回答到视觉证据的多跳归因](vtrace-multihop-visual-attribution/README.md)

用小狗跳过倒木的视觉问答展示直接归因、两跳和更长路径。左侧展开图像块与成对归因矩阵，底部对照校准前后的词元和图像块排序。

arXiv 2026 · 预印本

**子图组织：** 左侧输入图像块与成对归因矩阵，右侧三层路径，底部校准与最终归因。 原论文 Figure 4。

[![预览](vtrace-multihop-visual-attribution/preview.png)](vtrace-multihop-visual-attribution/README.md)

[说明与源文件](vtrace-multihop-visual-attribution/README.md) · [关联元素](vtrace-multihop-visual-attribution/README.md#关联范例与元素)

### [GrAInS · 归因、PCA 与推理时引导](grains-attribution-steering-pipeline/README.md)

以交通灯计数为例，依次展开对比积分梯度、正负掩码、PCA 构造引导向量及其在 Transformer 层的注入位置。

ACL 2026 · 会议论文；未核实 Oral

**子图组织：** A 计算词元归因，B 由掩码样本构造引导向量，C 把向量加到 Transformer 层。 原论文 Figure 2。

[![预览](grains-attribution-steering-pipeline/preview.png)](grains-attribution-steering-pipeline/README.md)

[说明与源文件](grains-attribution-steering-pipeline/README.md) · [关联元素](grains-attribution-steering-pipeline/README.md#关联范例与元素)

### [EAGLE · 图像子区搜索与模态归因](eagle-visual-language-attribution/README.md)

用一张海滩照片串起超像素分区、贪心搜索和逐步揭示图像子区。输出同时展示词元对视觉或语言的依赖，以及图像上的归因热图。

CVPR 2026 · 会议论文；未核实 Oral

**子图组织：** 四栏依次展示输入与图像分区、生成归因、视觉与语言影响、最终解释。 原论文 Figure 2。

[![预览](eagle-visual-language-attribution/preview.png)](eagle-visual-language-attribution/README.md)

[说明与源文件](eagle-visual-language-attribution/README.md) · [关联元素](eagle-visual-language-attribution/README.md#关联范例与元素)

### [MExGen · 问答扰动与逐级文本归因](mexgen-perturbation-attribution-workflow/README.md)

围绕一条出生地问答展开文本切分和三条并行扰动。每个回答旁保留具体的标量分数，最后回到着色的原文本并用虚线表示进一步细分。

ACL 2025 · Oral

**子图组织：** 横向六步为输入、单元切分、生成扰动、问答、标量化和分数汇总，底部虚线回到单元切分。 原论文 Figure 2。

[![预览](mexgen-perturbation-attribution-workflow/preview.png)](mexgen-perturbation-attribution-workflow/README.md)

[说明与源文件](mexgen-perturbation-attribution-workflow/README.md) · [关联元素](mexgen-perturbation-attribution-workflow/README.md#关联范例与元素)

### [Chain-of-Table · 自行车名次表的迭代推理](chain-of-table-cyclist-table-reasoning/README.md)

同一张自行车名次表贯穿三种解法。方法部分把选操作、填参数、变换表格画成循环，右侧列出四轮操作及最终汇总表。

ICLR 2024 · 会议论文；未核实 Oral

**子图组织：** 共用左侧原表与问题。上方两行分别显示直接推理和程序辅助推理，下方展开三步循环与完整操作历史。 原论文 Figure 1。

[![预览](chain-of-table-cyclist-table-reasoning/preview.png)](chain-of-table-cyclist-table-reasoning/README.md)

[说明与源文件](chain-of-table-cyclist-table-reasoning/README.md) · [关联元素](chain-of-table-cyclist-table-reasoning/README.md#关联范例与元素)

### [Graph of Thoughts · 64 个数字的分支排序](graph-of-thoughts-sorting-walkthrough/README.md)

用同一组 64 个数字说明如何拆成四个子数组、比较候选排序、保留高分结果并逐层合并。上方有全局操作图，下方附中间结果、分数与参数批注。

AAAI 2024 · 会议论文；未核实 Oral

**子图组织：** 上半部是排序操作图与图例，下半部放大其中的分块、生成候选、评分、保留和合并操作。 原论文 Figure 4。

[![预览](graph-of-thoughts-sorting-walkthrough/preview.png)](graph-of-thoughts-sorting-walkthrough/README.md)

[说明与源文件](graph-of-thoughts-sorting-walkthrough/README.md) · [关联元素](graph-of-thoughts-sorting-walkthrough/README.md#关联范例与元素)

### [IRCoT · 歌曲作者问答的多轮检索与推理](ircot-songwriting-multihop-retrieval/README.md)

以追查 Murray Head 代表歌曲的作者为主线。每轮生成的推理句成为下一轮检索查询，文档不断累加，右侧展示模块输入和提示词组成。

ACL 2023 · 会议论文；未核实 Oral

**子图组织：** 左侧为歌曲作者问答的交替流程，右侧拆出检索和推理两个模块，底部汇总检索文档。 原论文 Figure 2。

[![预览](ircot-songwriting-multihop-retrieval/preview.png)](ircot-songwriting-multihop-retrieval/README.md)

[说明与源文件](ircot-songwriting-multihop-retrieval/README.md) · [关联元素](ircot-songwriting-multihop-retrieval/README.md#关联范例与元素)

### [VoxPoser · 开抽屉并绕开花瓶的轨迹规划](voxposer-drawer-value-map-planning/README.md)

用“打开上层抽屉并避开花瓶”串起双相机观测、视觉语言模型、代码、可供性图与约束图，最后叠加机器人末端轨迹。

CoRL 2023 · 会议论文；未核实 Oral

**子图组织：** 左部组合三维值图，从双相机观测和指令到代码及两类地图。右部在同一场景里画出轨迹。 原论文 Figure 2。

[![预览](voxposer-drawer-value-map-planning/preview.png)](voxposer-drawer-value-map-planning/README.md)

[说明与源文件](voxposer-drawer-value-map-planning/README.md) · [关联元素](voxposer-drawer-value-map-planning/README.md#关联范例与元素)

### [双稳态折纸机器人 · 结构、磁驱动与运动模式](magnetic-bistable-origami-robot-design-actuation/README.md)

A–J 十个面板将折痕与铰链几何、原型和力学曲线、四线圈驱动装置与控制流程排在同一版。下方用一条示例路线和编号把八种形变与运动模式对应起来。

Nature Communications 2026 · 期刊论文

**子图组织：** A–F 展开结构、样机与力学表征，G–H 展示驱动装置和驱动信号求解，I 用表格与场景串起八种模式，J 作雷达图对比。 原论文 Figure 1。

**整图位图，仅构图参考。**

[![预览](magnetic-bistable-origami-robot-design-actuation/preview.png)](magnetic-bistable-origami-robot-design-actuation/README.md)

[说明与源文件](magnetic-bistable-origami-robot-design-actuation/README.md) · [关联元素](magnetic-bistable-origami-robot-design-actuation/README.md#关联范例与元素)

### [G-Retriever · 图问答的索引、子图与生成](g-retriever-graph-question-walkthrough/README.md)

围绕 Justin Bieber 的兄弟是谁，展示实体及边的索引、候选检索、连通子图的选择，以及子图和问题如何接入模型。

NeurIPS 2024 · 会议论文；未核实 Oral

**子图组织：** 四个编号面板分别展示索引、检索、构建连通子图和生成。关键实体颜色跨面板保持一致。 原论文 Figure 3。

[![预览](g-retriever-graph-question-walkthrough/preview.png)](g-retriever-graph-question-walkthrough/README.md)

[说明与源文件](g-retriever-graph-question-walkthrough/README.md) · [关联元素](g-retriever-graph-question-walkthrough/README.md#关联范例与元素)

### [Tree of Thoughts · 24 点的分支生成与评估](tree-of-thoughts-game24-search/README.md)

用 4、9、10、13 玩 24 点。左侧保留每次运算后剩余的数，右侧拿树上的输入和候选状态展开生成与评估模块。

NeurIPS 2023 · 会议论文；未核实 Oral

**子图组织：** 左侧为搜索树。右上展开候选生成提示与输出，右下展开候选评估提示与输出。 原论文 Figure 2。

[![预览](tree-of-thoughts-game24-search/preview.png)](tree-of-thoughts-game24-search/README.md)

[说明与源文件](tree-of-thoughts-game24-search/README.md) · [关联元素](tree-of-thoughts-game24-search/README.md#关联范例与元素)

### [GenAI 语义通信 · 语义记忆与物理信道双路框架](survey-genai-semantic-memory-framework/README.md)

发送端先提取共同知识和变化数据，上路通过两端语义记忆共享知识，下路通过 DJSCC 编解码与无线信道重建数据，最后输出预测。

arXiv 2024 · 预印本 · 综述

**子图组织：** 发送端、上下双路信道、接收端三大区域；生成模型的作用用浅蓝模块统一标示。 原论文 Figure 7。

[![预览](survey-genai-semantic-memory-framework/preview.png)](survey-genai-semantic-memory-framework/README.md)

[说明与源文件](survey-genai-semantic-memory-framework/README.md) · [同论文：GenAI × IoT · 分层技术栈与多场景应用](../teaser/survey-genai-iot-layers-scenes/README.md) · [同论文：GenAI 综述 · 演进、生成模型与代表方法拼图](../teaser/survey-genai-history-model-mosaic/README.md) · [同论文：GenAI 网络管理 · 控制面、数据面与切片场景](../teaser/survey-genai-network-management-scenes/README.md) · [同论文：GenAI 无线安全 · 四场景与局部机制并列](../teaser/survey-genai-wireless-security-four-panels/README.md) · [关联元素](survey-genai-semantic-memory-framework/README.md#关联范例与元素)

### [HippoRAG · 三脑区类比与索引检索框架](hipporag-brain-region-framework/README.md)

上方三个脑区与下方 LLM、检索编码器、知识图谱及 PageRank 一一对应，再按离线索引和在线检索两行展开。

NeurIPS 2024 · 会议论文；未核实 Oral

**子图组织：** 三列脑区及计算模块对应，下面两行展开离线与在线操作。 原论文 Figure 2。

[![预览](hipporag-brain-region-framework/preview.png)](hipporag-brain-region-framework/README.md)

[说明与源文件](hipporag-brain-region-framework/README.md) · [同论文：HippoRAG · 普通 RAG、人类记忆与海马索引对照](../teaser/hipporag-human-memory-comparison/README.md) · [关联元素](hipporag-brain-region-framework/README.md#关联范例与元素)

### [HippoRAG 2 · 图谱索引、筛选与检索双阶段](hipporag2-indexing-retrieval-framework/README.md)

两行分别展示离线知识图谱构建与在线问答。节点、边与颜色图例明确，局部图谱逐步变化，解释三元组筛选、种子权重与 PageRank。

ICML 2025 · 会议论文；未核实 Oral

**子图组织：** 上行三个索引步骤，下行五个检索问答步骤；右上统一图例。 原论文 Figure 2。

[![预览](hipporag2-indexing-retrieval-framework/preview.png)](hipporag2-indexing-retrieval-framework/README.md)

[说明与源文件](hipporag2-indexing-retrieval-framework/README.md) · [关联元素](hipporag2-indexing-retrieval-framework/README.md#关联范例与元素)

### [A-MEM · 笔记构建、关联、演化与检索四分区](amem-notes-links-evolution-framework/README.md)

四个相邻分区把对话写成笔记、为记忆建立关联、更新原有记忆和查询检索串联起来；笔记、分组和模型符号跨区复用。

NeurIPS 2025 · 会议论文；未核实 Oral

**子图组织：** 四栏：Note Construction、Link Generation、Memory Evolution、Memory Retrieval。 原论文 Figure 2。

[![预览](amem-notes-links-evolution-framework/preview.png)](amem-notes-links-evolution-framework/README.md)

[说明与源文件](amem-notes-links-evolution-framework/README.md) · [关联元素](amem-notes-links-evolution-framework/README.md#关联范例与元素)

### [Self-RAG · 检索、并行生成与自评选择](selfrag-retrieve-generate-critique/README.md)

左侧是固定检索 RAG，右侧完整展开按需检索、并行生成和自评选择，下方再用不需要检索的请求形成补充对照。

ICLR 2024 · Oral

**子图组织：** 左右方法对照；右侧包含三阶段和三条文档分支；底部额外对照非检索任务。 原论文 Figure 1。

[![预览](selfrag-retrieve-generate-critique/preview.png)](selfrag-retrieve-generate-critique/README.md)

[说明与源文件](selfrag-retrieve-generate-critique/README.md) · [关联元素](selfrag-retrieve-generate-critique/README.md#关联范例与元素)

### [CRAG · 评估分流、知识纠正与三路生成](crag-evaluate-correct-generate/README.md)

检索质量分成正确、模糊和错误三路，分别触发知识精炼、网页搜索或两者结合；底部对照三类证据组合如何进入生成器。

arXiv 2024 · 预印本

**子图组织：** 纵向三阶段：检索、知识纠正、生成；中间两种纠正机制，底部三路输入组合。 原论文 Figure 2。

[![预览](crag-evaluate-correct-generate/preview.png)](crag-evaluate-correct-generate/README.md)

[说明与源文件](crag-evaluate-correct-generate/README.md) · [关联元素](crag-evaluate-correct-generate/README.md#关联范例与元素)

### [MemoryOS · 三层记忆、动态更新与回答生成](memoryos-three-tier-memory-framework/README.md)

短期、中期和长期个人记忆并排展开，包含队列、页面、热度、用户画像与检索回路；上下主线把存储、更新和生成串起来。

EMNLP 2025 · Oral

**子图组织：** STM、MTM、LPM 三个记忆区及右侧回答区；上下检索和写回回路贯穿。 原论文 Figure 1。

[![预览](memoryos-three-tier-memory-framework/preview.png)](memoryos-three-tier-memory-framework/README.md)

[说明与源文件](memoryos-three-tier-memory-framework/README.md) · [关联元素](memoryos-three-tier-memory-framework/README.md#关联范例与元素)

### [LightMem · 感觉过滤、主题记忆与睡眠更新三面板](lightmem-sensory-topic-sleep-framework/README.md)

三面板以实际对话和记忆项解释 token 过滤、主题切分、结构化摘要与离线合并；包含注意力矩阵、局部峰值及更新队列。

ICLR 2026 · 会议论文；未核实 Oral

**子图组织：** (a) 上方长条感觉记忆过滤与切分；(b) 左下主题记忆构建；(c) 右下睡眠时间合并与更新。 原论文 Figure 2。

**整图位图，仅构图参考。**

[![预览](lightmem-sensory-topic-sleep-framework/preview.png)](lightmem-sensory-topic-sleep-framework/README.md)

[说明与源文件](lightmem-sensory-topic-sleep-framework/README.md) · [同论文：LightMem · 原始记忆流水线与主题过滤、睡眠更新对照](../teaser/lightmem-memory-construction-comparison/README.md) · [关联元素](lightmem-sensory-topic-sleep-framework/README.md#关联范例与元素)

### [AI 记忆综述 · 感觉、短期、长期记忆与行动闭环](survey-ai-memory-agent-feedback-framework/README.md)

层叠的感觉、短期和长期记忆与右侧策略推理相连，外圈串联环境、观测、行动与人类反馈；图内保留具体记忆内容和多模态输入。

arXiv 2026 · 预印本 · 综述

**子图组织：** 三层记忆、右侧三类策略、顶部人类交互、底部环境构成闭环。 原论文 Figure 9。

[![预览](survey-ai-memory-agent-feedback-framework/preview.png)](survey-ai-memory-agent-feedback-framework/README.md)

[说明与源文件](survey-ai-memory-agent-feedback-framework/README.md) · [同论文：AI 记忆综述 · 视频对象、动作、问答与生成四面板](../teaser/survey-ai-memory-video-task-panels/README.md) · [关联元素](survey-ai-memory-agent-feedback-framework/README.md#关联范例与元素)

### [Speculative RAG · 并行起草与通用模型验证](speculative-rag-draft-verify/README.md)

小型专用 RAG 模型对不同文档子集并行生成答案草稿和依据，再由大型通用模型验证并选择。图内明确展示查询、文档、答案、依据与两类模型之间的数据流。

ICLR 2025 · 会议论文；未核实 Oral

**子图组织：** 官方博客图分为查询通用模型、专用模型起草、通用模型验证三个阶段。论文完整 Figure 1 另保留 (a)–(c) 三类既有方法及 (d) 本方法。 原论文 Figure 1。

[![预览](speculative-rag-draft-verify/preview.png)](speculative-rag-draft-verify/README.md)

[说明与源文件](speculative-rag-draft-verify/README.md) · [关联元素](speculative-rag-draft-verify/README.md#关联范例与元素)

### [CUT3R · 持久状态的更新、读取与未见视角推断](cut3r-architecture/README.md)

左侧按时间展开状态更新，右侧用独立色块解释状态读取；重建结果紧邻对应计算步骤。

CVPR 2025 · Oral

[![预览](cut3r-architecture/preview.png)](cut3r-architecture/README.md)

[说明与源文件](cut3r-architecture/README.md) · [同论文：CUT3R · 静态、动态与稀疏照片三类场景](../teaser/cut3r-capabilities/README.md) · [关联元素](cut3r-architecture/README.md#关联范例与元素)

### [DreamGaussian · 高斯生成、网格提取与纹理细化](dreamgaussian-architecture/README.md)

三个带编号的区域分别解释表示初始化、表示转换和后续细化，同时把不同损失放在对应优化回路内。

ICLR 2024 · Oral

[![预览](dreamgaussian-architecture/preview.png)](dreamgaussian-architecture/README.md)

[说明与源文件](dreamgaussian-architecture/README.md) · [同论文：DreamGaussian · 生成能力与优化进程同图展示](../teaser/dreamgaussian-progress/README.md) · [关联元素](dreamgaussian-architecture/README.md#关联范例与元素)

### [Genie · 视频 tokenizer、潜在动作与动力学模型](genie-architecture/README.md)

只保留三个核心模块，视频 tokens 与潜在动作分别编码后汇入动力学模型；简单分支就讲清训练信息来源。

ICML 2024 · Oral

**整图位图，仅构图参考。**

[![预览](genie-architecture/preview.png)](genie-architecture/README.md)

[说明与源文件](genie-architecture/README.md) · [同论文：Genie · 不同提示生成可交互世界](../teaser/genie-interaction/README.md) · [关联元素](genie-architecture/README.md#关联范例与元素)

### [VAR · 多尺度 VQVAE 与 VAR 两阶段训练](var-architecture/README.md)

两块并列区域分别解释表示学习和自回归训练，尺度、token 序列和因果 mask 的对应关系可在图中追踪。

NeurIPS 2024 · Oral

[![预览](var-architecture/preview.png)](var-architecture/README.md)

[说明与源文件](var-architecture/README.md) · [同论文：VAR · 从逐 token 到逐尺度生成的范式对照](../teaser/var-paradigm/README.md) · [关联元素](var-architecture/README.md#关联范例与元素)

### [LGM · 从文本或图像到三维高斯和网格的流程](lgm-pipeline/README.md)

用少量大模块完成端到端说明，同时把各阶段耗时直接放在阶段下方，适合紧凑的方法总览。

ECCV 2024 · Oral

[![预览](lgm-pipeline/preview.png)](lgm-pipeline/README.md)

[说明与源文件](lgm-pipeline/README.md) · [同论文：LGM · 非对称 U-Net 与跨视角注意力](lgm-architecture/README.md) · [关联元素](lgm-pipeline/README.md#关联范例与元素)

### [3D Gaussian Splatting · 优化与光栅化双向流程](gaussian-splatting-architecture/README.md)

黑色实线和蓝色箭头分别表达正向操作与梯度回传，让自适应密度控制与可微渲染的关系无需依赖长图注。

SIGGRAPH 2023 · 会议论文；未核实 Oral

[![预览](gaussian-splatting-architecture/preview.png)](gaussian-splatting-architecture/README.md)

[说明与源文件](gaussian-splatting-architecture/README.md) · [关联元素](gaussian-splatting-architecture/README.md#关联范例与元素)

### [CLIP Figure 1：训练到零样本预测](clip/README.md)

CLIP 的训练与零样本使用流程，按方法流程归入 architecture。

[![预览](clip/preview.png)](clip/README.md)

[说明与源文件](clip/README.md) · [关联元素](clip/README.md#关联范例与元素)

### [RayDer：统一 Transformer 的两个使用阶段](rayder/README.md)

左右并列相机估计与新视角合成，清楚标明共用模型与不同输入输出。

[![预览](rayder/preview.png)](rayder/README.md)

[说明与源文件](rayder/README.md) · [同论文：RayDer：数据瓶颈与新训练范式](../teaser/rayder-concept/README.md) · [关联元素](rayder/README.md#关联范例与元素)

### [RUST：编码器、场景表示与位姿分支](rust/README.md)

无位姿输入图像经 Encoder、场景表示、Decoder 输出新视角，训练时有 Pose Estimator 分支。按内容归入 architecture。

[![预览](rust/preview.png)](rust/README.md)

[说明与源文件](rust/README.md) · [关联元素](rust/README.md#关联范例与元素)

### [LAV：感知、预测与驾驶控制流程](lav/README.md)

多摄像头输入、语义分割、传感器融合、三维主干、运动预测与控制的整体数据流。原文件虽叫 teaser.svg，按内容归入 architecture。

[![预览](lav/preview.png)](lav/README.md)

[说明与源文件](lav/README.md) · [关联元素](lav/README.md#关联范例与元素)

### [SAM / LoRA 总体流程与 Transformer 模块](sam-lora/README.md)

作者 Illustrator 科研绘图教程中的 SAM / LoRA 案例，含总体方法流程与 Transformer／LoRA 模块结构，共 2 个画板；公开的 PNG、PDF 与 PPTX 配套素材一并保留。

[![预览](sam-lora/preview.png)](sam-lora/README.md)

[说明与源文件](sam-lora/README.md) · [关联元素](sam-lora/README.md#关联范例与元素)

### [pixelSplat · 概率深度采样与像素对齐高斯](pixelsplat-probabilistic-architecture/README.md)

用相机、射线、离散概率柱状图和连续高斯对应表达同一预测过程，抽象参数与几何对象能在图中逐一对上。

CVPR 2024 · 会议论文；未核实 Oral

[![预览](pixelsplat-probabilistic-architecture/preview.png)](pixelsplat-probabilistic-architecture/README.md)

[说明与源文件](pixelsplat-probabilistic-architecture/README.md) · [关联元素](pixelsplat-probabilistic-architecture/README.md#关联范例与元素)

### [BLIP-2 · 冻结图像与语言模型的两阶段桥接](blip2-bridge-framework/README.md)

左右两块分别说明表示学习和生成学习，只让中间的 Q-Former 成为主要可训练连接，冻结标记紧邻对应基础模型。

ICML 2023 · Poster

[![预览](blip2-bridge-framework/preview.png)](blip2-bridge-framework/README.md)

[说明与源文件](blip2-bridge-framework/README.md) · [同论文：BLIP-2 · Q-Former 与三种注意力掩码](blip2-qformer-architecture/README.md) · [关联元素](blip2-bridge-framework/README.md#关联范例与元素)

### [Agent 概念框架 · 感知、大脑与行动](survey-agent-perception-brain-action/README.md)

用环境交互闭环串起感知、大脑与行动，同时在右侧展开存储和决策能力；适合作为综述统一框架图的构图参考。

arXiv 2023 · 预印本 · 综述

[![预览](survey-agent-perception-brain-action/preview.png)](survey-agent-perception-brain-action/README.md)

[说明与源文件](survey-agent-perception-brain-action/README.md) · [同论文：Agent 社会场景 · 综述概念 teaser](../teaser/survey-agent-society-teaser/README.md) · [关联元素](survey-agent-perception-brain-action/README.md#关联范例与元素)

### [自主 Agent 统一框架 · 四列模块分解](survey-autonomous-agent-modules/README.md)

将 Profile、Memory、Planning、Action 并列成四列，列内再分子能力，顶部说明共享的 LLM 基础，适合综述比较多个系统的共同组成。

Frontiers of Computer Science 2024 · 期刊论文 · 综述

[![预览](survey-autonomous-agent-modules/preview.png)](survey-autonomous-agent-modules/README.md)

[说明与源文件](survey-autonomous-agent-modules/README.md) · [同论文：自主 Agent 发展 · 趋势曲线与代表场景](../teaser/survey-agent-growth-landscape/README.md) · [关联元素](survey-autonomous-agent-modules/README.md#关联范例与元素)

### [MLLM 统一架构 · 模态接口与连接器对照](survey-mllm-connector-framework/README.md)

上半部统一多模态输入、编码器、连接器、LLM 与生成器，下半部并列展开 MLP、Q-Former 和注意力连接方式，兼顾全局和接口差异。

National Science Review 2024 · 期刊论文 · 综述

[![预览](survey-mllm-connector-framework/preview.png)](survey-mllm-connector-framework/README.md)

[说明与源文件](survey-mllm-connector-framework/README.md) · [同论文：多模态大模型发展 · 分段曲线时间线](../teaser/survey-mllm-timeline/README.md) · [关联元素](survey-mllm-connector-framework/README.md#关联范例与元素)

### [PINO · 数据损失与偏微分方程残差联合训练架构](pino-physics-informed-neural-operator/README.md)

以横向主干串联升维算子 P、多层线性积分算子、查询点注入与投影算子 Q，并在右侧以双路损失同时引出数据拟合损失与基于链式法则导数（Dv_L→DQ→Du）的 PDE 方程损失。

ACM/IMS Journal of Data Science 2024 · 期刊论文

**子图组织：** 单区横向流程加右侧双路监督闭环：左侧前向算子主干输出函数 u，右侧并行展开数据损失与显式微分链式求导的方程损失。 原论文 Figure 2。

**整图位图，仅构图参考。**

[![预览](pino-physics-informed-neural-operator/preview.png)](pino-physics-informed-neural-operator/README.md)

[说明与源文件](pino-physics-informed-neural-operator/README.md) · [关联元素](pino-physics-informed-neural-operator/README.md#关联范例与元素)

### [AutoGaze · 把图像块选择、停止条件和训练阶段画在一行](autogaze-patch-selection-training/README.md)

左侧列出同一帧的四种图像块尺度，中间把连续选择画在逐帧时间线上，右侧注明下一 token 预测预训练与强化学习后训练两个阶段。

CVPR 2026 · 会议论文；未核实 Oral

[![预览](autogaze-patch-selection-training/preview.png)](autogaze-patch-selection-training/README.md)

[说明与源文件](autogaze-patch-selection-training/README.md) · [关联元素](autogaze-patch-selection-training/README.md#关联范例与元素)

### [SpectralMoE · 在两条主干之间展开双门控融合](spectralmoe-dual-gated-fusion/README.md)

上方是视觉模型，下方是深度模型，插在两者之间的模块接收两路特征。

CVPR 2026 · 会议论文；未核实 Oral

[![预览](spectralmoe-dual-gated-fusion/preview.png)](spectralmoe-dual-gated-fusion/README.md)

[说明与源文件](spectralmoe-dual-gated-fusion/README.md) · [关联元素](spectralmoe-dual-gated-fusion/README.md#关联范例与元素)

### [MV3DIS · 用三维投影串起多视角掩码](mv3dis-multiview-mask-matching/README.md)

输入点云和逐帧图像后，先构造粗三维分段，再用跨视角一致的掩码细化实例。

CVPR 2026 · 会议论文；未核实 Oral

[![预览](mv3dis-multiview-mask-matching/preview.png)](mv3dis-multiview-mask-matching/README.md)

[说明与源文件](mv3dis-multiview-mask-matching/README.md) · [关联元素](mv3dis-multiview-mask-matching/README.md#关联范例与元素)

### [CPS-Prompt · 对照提示参数与分类器的训练输入](cps-prompt-sampling-decoupled-training/README.md)

左栏解释关键图像块的评分与抽样，右栏并列提示训练和分类器训练两个阶段。

CVPR 2026 · 会议论文；未核实 Oral

[![预览](cps-prompt-sampling-decoupled-training/preview.png)](cps-prompt-sampling-decoupled-training/README.md)

[说明与源文件](cps-prompt-sampling-decoupled-training/README.md) · [关联元素](cps-prompt-sampling-decoupled-training/README.md#关联范例与元素)

### [FLARE · 从操作失败分流到重试与复位](flare-failure-recovery-loop/README.md)

把机器人操作失败的记录、错误分类、数据补充和闭环推理放在同一条流程上。

CVPR 2026 · 会议论文；未核实 Oral

[![预览](flare-failure-recovery-loop/preview.png)](flare-failure-recovery-loop/README.md)

[说明与源文件](flare-failure-recovery-loop/README.md) · [关联元素](flare-failure-recovery-loop/README.md#关联范例与元素)

### [IPRO · 把人脸奖励接回视频生成过程](ipro-identity-reward-video/README.md)

上排把视频去噪、解码和人脸奖励连成回路，下排展开正则项与人脸评分的计算。

CVPR 2026 · 会议论文；未核实 Oral

[![预览](ipro-identity-reward-video/preview.png)](ipro-identity-reward-video/README.md)

[说明与源文件](ipro-identity-reward-video/README.md) · [关联元素](ipro-identity-reward-video/README.md#关联范例与元素)

### [代理锚点 · 用两种输出分辨率解释高斯渲染](compact-proxy-anchors-resolution/README.md)

左侧从代理锚点预测特征，右侧用同一台挖掘机对照低分辨率和高分辨率的渲染过程。

CVPR 2026 · 会议论文；未核实 Oral

**整图位图，仅构图参考。**

[![预览](compact-proxy-anchors-resolution/preview.png)](compact-proxy-anchors-resolution/README.md)

[说明与源文件](compact-proxy-anchors-resolution/README.md) · [关联元素](compact-proxy-anchors-resolution/README.md#关联范例与元素)

### [InternVideo-Next · 两阶段预训练的监督信号](internvideo-next-two-stage-pretraining/README.md)

把以像素重建为目标的模型放在左侧，右侧并列展示新方法两个训练阶段的目标和监督来源。

CVPR 2026 · 会议论文；未核实 Oral

[![预览](internvideo-next-two-stage-pretraining/preview.png)](internvideo-next-two-stage-pretraining/README.md)

[说明与源文件](internvideo-next-two-stage-pretraining/README.md) · [关联元素](internvideo-next-two-stage-pretraining/README.md#关联范例与元素)

### [FPRL · 从内镜单帧的关注区域到跨帧预测](fprl-endoscopic-static-temporal-features/README.md)

主图把当前帧与前后帧分成两路，外围三个色块解释自适应遮蔽、时间预测和跨视图特征补全。

CVPR 2026 · 会议论文；未核实 Oral

**整图位图，仅构图参考。**

[![预览](fprl-endoscopic-static-temporal-features/preview.png)](fprl-endoscopic-static-temporal-features/README.md)

[说明与源文件](fprl-endoscopic-static-temporal-features/README.md) · [关联元素](fprl-endoscopic-static-temporal-features/README.md#关联范例与元素)

### [HypDFS · 对照缺陷特征合成的训练与评估](hypdfs-defect-feature-synthesis/README.md)

上排从支持集提取缺陷特征，在双曲空间中建模并采样；下排列出处理查询图像时使用的模块。

CVPR 2026 · 会议论文；未核实 Oral

[![预览](hypdfs-defect-feature-synthesis/preview.png)](hypdfs-defect-feature-synthesis/README.md)

[说明与源文件](hypdfs-defect-feature-synthesis/README.md) · [关联元素](hypdfs-defect-feature-synthesis/README.md#关联范例与元素)

### [DVAR · 用两条路径说明多尺度图像超分辨率](dvar-multiscale-super-resolution/README.md)

从同一张低分辨率鹦鹉图像出发，编码器生成条件与起始 token，多尺度自回归分支逐步补全后续尺度。

CVPR 2026 · 会议论文；未核实 Oral

[![预览](dvar-multiscale-super-resolution/preview.png)](dvar-multiscale-super-resolution/README.md)

[说明与源文件](dvar-multiscale-super-resolution/README.md) · [关联元素](dvar-multiscale-super-resolution/README.md#关联范例与元素)

### [GraviAlign · 用两组分布解释视频文本匹配评分](gravialign-video-text-distributions/README.md)

平行的视、文编码器输出高斯分布。右侧放大分布的中心位置与覆盖范围，说明它们如何参与计算匹配分数。

CVPR 2026 · 会议论文；未核实 Oral

[![预览](gravialign-video-text-distributions/preview.png)](gravialign-video-text-distributions/README.md)

[说明与源文件](gravialign-video-text-distributions/README.md) · [关联元素](gravialign-video-text-distributions/README.md#关联范例与元素)

### [LoFA · 从响应图预测到个性化低秩权重](lofa-response-map-to-weights/README.md)

两阶段共享基础模型权重和提示条件。先预测响应图，再将响应信息用于预测完整的 LoRA 权重。

CVPR 2026 · 会议论文；未核实 Oral

[![预览](lofa-response-map-to-weights/preview.png)](lofa-response-map-to-weights/README.md)

[说明与源文件](lofa-response-map-to-weights/README.md) · [关联元素](lofa-response-map-to-weights/README.md#关联范例与元素)

### [POLAR · 两路输入如何决定深度标定系数](polar-radar-metric-depth/README.md)

上路提取图像的相对深度，下路聚合雷达信息。两路特征相遇后产生多项式系数，右侧得到有尺度的深度。

CVPR 2026 · 会议论文；未核实 Oral

[![预览](polar-radar-metric-depth/preview.png)](polar-radar-metric-depth/README.md)

[说明与源文件](polar-radar-metric-depth/README.md) · [关联元素](polar-radar-metric-depth/README.md#关联范例与元素)

### [DynaVid · 先生成运动，再用运动引导视频生成](dynavid-motion-guided-generation/README.md)

左栏把运动生成器和视频生成器串联，右栏放大控制信号如何进入扩散模型。

CVPR 2026 · 会议论文；未核实 Oral

[![预览](dynavid-motion-guided-generation/preview.png)](dynavid-motion-guided-generation/README.md)

[说明与源文件](dynavid-motion-guided-generation/README.md) · [关联元素](dynavid-motion-guided-generation/README.md#关联范例与元素)


<a id="network"></a>

## 网络主干与模块展开

### [MemoryVLA · 感知认知记忆库与扩散动作网络](memoryvla-perceptual-cognitive-architecture/README.md)

左侧视觉与语言编码，中间感知认知记忆库、检索、门控融合和巩固回路，右侧展开动作专家的双路注意力与去噪结构。

ICLR 2026 · 会议论文；未核实 Oral

**子图组织：** 输入编码、记忆管理、动作专家三个区域；最后一个区域展示内部网络层。 原论文 Figure 2。

[![预览](memoryvla-perceptual-cognitive-architecture/preview.png)](memoryvla-perceptual-cognitive-architecture/README.md)

[说明与源文件](memoryvla-perceptual-cognitive-architecture/README.md) · [同论文：MemoryVLA · 人类记忆类比、方法与性能首图](../teaser/memoryvla-cognition-memory-action/README.md) · [关联元素](memoryvla-perceptual-cognitive-architecture/README.md#关联范例与元素)

### [DiT · 整体主干与三种条件注入模块](dit-architecture/README.md)

左侧给完整主干，右侧展开 block 变体；推荐模块使用更高视觉对比，完整展示论文的结构选择。

ICCV 2023 · Oral

[![预览](dit-architecture/preview.png)](dit-architecture/README.md)

[说明与源文件](dit-architecture/README.md) · [关联元素](dit-architecture/README.md#关联范例与元素)

### [SD3 · 双模态主干与 MM-DiT block 展开](sd3-mmdit-architecture/README.md)

左侧说明文本与图像条件如何进入主干，右侧以对称双路结构展开联合注意力，颜色和符号在两部分保持一致。

ICML 2024 · Oral

[![预览](sd3-mmdit-architecture/preview.png)](sd3-mmdit-architecture/README.md)

[说明与源文件](sd3-mmdit-architecture/README.md) · [关联元素](sd3-mmdit-architecture/README.md#关联范例与元素)

### [VGGT · 交替注意力主干与多任务输出头](vggt-architecture/README.md)

整图始终沿左到右阅读；颜色区分 token，虚线框标出重复主干，右侧分组展开输出任务。

CVPR 2025 · Oral

[![预览](vggt-architecture/preview.png)](vggt-architecture/README.md)

[说明与源文件](vggt-architecture/README.md) · [同论文：VGGT · 多视图输入与统一三维感知能力](../teaser/vggt-capabilities/README.md) · [关联元素](vggt-architecture/README.md#关联范例与元素)

### [ViT 原论文 · 图像分块、token 序列与编码器展开](vit-original-architecture/README.md)

输入图像、patch 序列、位置编码和分类 token 都有直观的对应关系；右侧独立展开重复的 Transformer 编码器。

ICLR 2021 · Oral

[![预览](vit-original-architecture/preview.png)](vit-original-architecture/README.md)

[说明与源文件](vit-original-architecture/README.md) · [关联元素](vit-original-architecture/README.md#关联范例与元素)

### [LGM · 非对称 U-Net 与跨视角注意力](lgm-architecture/README.md)

把多视图输入、相机射线编码、U-Net、三维融合和监督闭环放在一张图里；顶部局部放大说明跨视角交互。

ECCV 2024 · Oral

[![预览](lgm-architecture/preview.png)](lgm-architecture/README.md)

[说明与源文件](lgm-architecture/README.md) · [同论文：LGM · 从文本或图像到三维高斯和网格的流程](lgm-pipeline/README.md) · [关联元素](lgm-architecture/README.md#关联范例与元素)

### [Instant NGP · 多分辨率哈希编码到 MLP](instant-ngp-hash-architecture/README.md)

通过五个编号步骤，将空间采样、哈希查表、插值、拼接与网络连接起来；不同尺度的颜色可贯穿整张图。

SIGGRAPH 2022 · 会议论文；未核实 Oral

[![预览](instant-ngp-hash-architecture/preview.png)](instant-ngp-hash-architecture/README.md)

[说明与源文件](instant-ngp-hash-architecture/README.md) · [关联元素](instant-ngp-hash-architecture/README.md#关联范例与元素)

### [LightGlue：注意力、动态剪枝与匹配](lightglue/README.md)

双分支局部特征经过 self/cross attention、置信度预测、剪枝和匹配分配。

[![预览](lightglue/preview.png)](lightglue/README.md)

[说明与源文件](lightglue/README.md) · [同论文：LightGlue：速度与精度权衡](../teaser/lightglue-tradeoff/README.md) · [关联元素](lightglue/README.md#关联范例与元素)

### [多尺度网络总览与模块展开](multiscale-network/README.md)

作者 Illustrator 科研绘图教程中的多尺度网络案例：Backbone、高低层特征、SPPA／LFSA／GMFF 模块、预测结果，以及模块细节。原文件含 7 个画板。

[![预览](multiscale-network/preview.png)](multiscale-network/README.md)

[说明与源文件](multiscale-network/README.md) · [关联元素](multiscale-network/README.md#关联范例与元素)

### [MVSplat · 多视图匹配、代价体与三维高斯预测](mvsplat-architecture/README.md)

输入视图、匹配特征、代价体、深度及三维表示沿一条阅读方向展开，两个视图始终保持上下对应关系。

ECCV 2024 · Oral

[![预览](mvsplat-architecture/preview.png)](mvsplat-architecture/README.md)

[说明与源文件](mvsplat-architecture/README.md) · [同论文：MVSplat · 重建质量、速度与参数量的并列对照](../teaser/mvsplat-comparison/README.md) · [关联元素](mvsplat-architecture/README.md#关联范例与元素)

### [SAM 2 · 流式编码、记忆注意力与记忆库](sam2-memory-architecture/README.md)

沿时间方向叠放帧和特征，主线保留当前帧的编码与解码，顶部多条回线单独表达历史记忆参与计算。

ICLR 2025 · Oral

[![预览](sam2-memory-architecture/preview.png)](sam2-memory-architecture/README.md)

[说明与源文件](sam2-memory-architecture/README.md) · [同论文：SAM 2 · 任务、模型与数据引擎三联概念图](../teaser/sam2-task-model-data/README.md) · [关联元素](sam2-memory-architecture/README.md#关联范例与元素)

### [LLaVA · 视觉投影与语言 token 的统一输入](llava-original-architecture/README.md)

用颜色和形状区分视觉 token、指令 token 与生成 token，投影层把图像特征接入语言模型的关系简洁清楚。

NeurIPS 2023 · Oral

[![预览](llava-original-architecture/preview.png)](llava-original-architecture/README.md)

[说明与源文件](llava-original-architecture/README.md) · [关联元素](llava-original-architecture/README.md#关联范例与元素)

### [BLIP-2 · Q-Former 与三种注意力掩码](blip2-qformer-architecture/README.md)

左侧画共享查询模块和训练目标，右侧用同一种矩阵视觉语法比较三种注意力约束，结构与约束之间的关系很清楚。

ICML 2023 · Poster

[![预览](blip2-qformer-architecture/preview.png)](blip2-qformer-architecture/README.md)

[说明与源文件](blip2-qformer-architecture/README.md) · [同论文：BLIP-2 · 冻结图像与语言模型的两阶段桥接](blip2-bridge-framework/README.md) · [关联元素](blip2-qformer-architecture/README.md#关联范例与元素)

### [3DETR · 点云编码器、查询嵌入与集合预测](3detr-architecture/README.md)

左侧将点集到检测集合的主干压缩成一条水平线，右侧放大查询点、位置编码和查询嵌入的来源。

ICCV 2021 · Oral

[![预览](3detr-architecture/preview.png)](3detr-architecture/README.md)

[说明与源文件](3detr-architecture/README.md) · [同论文：3DETR · 输入点云、注意力与检测结果的对应](../teaser/3detr-attention-teaser/README.md) · [关联元素](3detr-architecture/README.md#关联范例与元素)

### [MetaAI · 从电流扩散 Transformer 展开两种注意力](metaai-spatial-frequency-transformer/README.md)

左侧从多频电流图读到噪声预测，灰色放大带把重复的 Transformer 块连到右侧内部结构。青色和绿色引线再分别指向空间注意力和频率注意力的计算细节。

Nature Machine Intelligence 2026 · 期刊论文

**子图组织：** a 画网络主干，b 先展开一个重复块，再在右下展开其中两种注意力。 原论文 Figure 2。

**整图位图，仅构图参考。**

[![预览](metaai-spatial-frequency-transformer/preview.png)](metaai-spatial-frequency-transformer/README.md)

[说明与源文件](metaai-spatial-frequency-transformer/README.md) · [同论文：MetaAI · 从目标电磁响应到可实现的超表面](../teaser/metaai-current-diffusion-design-overview/README.md) · [关联元素](metaai-spatial-frequency-transformer/README.md#关联范例与元素)

### [LaVer · 视觉全注意力与文本因果注意力](laver-mixed-attention/README.md)

用块矩阵区分视觉 token 的全注意力与文本 token 的因果注意力，颜色编码两种模态。

[![预览](laver-mixed-attention/preview.png)](laver-mixed-attention/README.md)

[说明与源文件](laver-mixed-attention/README.md) · [同论文：LaVer · 二维旋转位置编码](laver-2d-rope/README.md) · [关联元素](laver-mixed-attention/README.md#关联范例与元素)

### [LaVer · 二维旋转位置编码](laver-2d-rope/README.md)

在同一 token 序列中展开二维视觉网格，展示视觉 patch 与两侧文本位置的索引关系。

[![预览](laver-2d-rope/preview.png)](laver-2d-rope/README.md)

[说明与源文件](laver-2d-rope/README.md) · [同论文：LaVer · 视觉全注意力与文本因果注意力](laver-mixed-attention/README.md) · [关联元素](laver-2d-rope/README.md#关联范例与元素)

### [FNO · 傅里叶神经算子整体架构与频域层展开](fno-fourier-neural-operator/README.md)

上下两面板展开傅里叶神经算子：上行展示升维 P、多层傅里叶算子堆叠与投影 Q 的主干链路，下行局部放大单层内 FFT→低频线性变换 R→IFFT 与局部线性旁路 W 的并行残差结构。

ICLR 2021 · Poster

**子图组织：** 上下两区主干加局部放大：上方横向流水线呈现整体算子映射，下方大圆角框展开单个 Fourier Layer 的双支路计算图。 原论文 Figure 2。

**整图位图，仅构图参考。**

[![预览](fno-fourier-neural-operator/preview.png)](fno-fourier-neural-operator/README.md)

[说明与源文件](fno-fourier-neural-operator/README.md) · [关联元素](fno-fourier-neural-operator/README.md#关联范例与元素)

### [DeepONet · 算子学习问题设定与 Branch-Trunk 双分支架构](deeponet-branch-trunk-architecture/README.md)

A–D 四面板纯矢量图：上方以输入/输出函数与采样传感器说明算子学习设定，下方左右并置对比 Stacked 与 Unstacked DeepONet 的 Branch Net / Trunk Net 内积融合结构。

Nature Machine Intelligence 2021 · 期刊论文

**子图组织：** 2×2 四面板网格：A、B 交代函数采样与训练数据设定，C、D 并排对照两种 Branch-Trunk 网络拓扑。 原论文 Figure 1。

[![预览](deeponet-branch-trunk-architecture/preview.png)](deeponet-branch-trunk-architecture/README.md)

[说明与源文件](deeponet-branch-trunk-architecture/README.md) · [关联元素](deeponet-branch-trunk-architecture/README.md#关联范例与元素)

### [F-FNO · 可分离轴向傅里叶算子层与变形映射架构](ffno-factorized-fourier-layer/README.md)

顶行展示不规则网格变形映射 φ_a^-1、升维 P、L 层算子堆叠、投影 Q 与逆变形 φ_a；下方放大第 ℓ 层，将 x/y 轴独立 FFT→模态线性映射 R→IFFT 汇合后接空间域 Feedforward 与残差连接，并附符号图例框。

ICLR 2023 · Poster

**子图组织：** 上下两层结构：顶行全链路端到端数据流并标出张量维度，下方虚线引出单层可分离频域—空间域混合块，右下角配虚线符号表。 原论文 Figure 2。

[![预览](ffno-factorized-fourier-layer/preview.png)](ffno-factorized-fourier-layer/README.md)

[说明与源文件](ffno-factorized-fourier-layer/README.md) · [关联元素](ffno-factorized-fourier-layer/README.md#关联范例与元素)

### [GNOT · 异构多输入归一化注意力与几何门控算子架构](gnot-general-neural-operator-transformer/README.md)

以查询点云为主通道、下方独立编码框汇入向量/几何形状/函数/图边等异构多模态条件（K_i, V_i），在 ×N 注意力块中依次经异构归一化交叉注意力、几何门控多专家 FFN 与归一化自注意力输出目标场特征。

ICML 2023 · 会议论文；未核实 Oral

**子图组织：** 主干加底部异构输入面板：上行展示查询点编码与 ×N 堆叠注意力块，左下角圆角框并排编码多种物理输入条件并向上汇入 Cross-Attention。 原论文 Figure 2。

[![预览](gnot-general-neural-operator-transformer/preview.png)](gnot-general-neural-operator-transformer/README.md)

[说明与源文件](gnot-general-neural-operator-transformer/README.md) · [关联元素](gnot-general-neural-operator-transformer/README.md#关联范例与元素)

### [CNO · 带限函数空间改进 U-Net 卷积神经算子架构](cno-convolutional-neural-operator/README.md)

左中右三区布局：左侧以竖向刻度标识空间分辨率尺度，中间展示带升维 P、投影 Q、多尺度跳跃连接与不变残差块的改进 U-Net 主干，右侧图例统一定义 D/U/I/R/Σ 等带限连续算子原语。

NeurIPS 2023 · 会议论文；未核实 Oral

**子图组织：** 左刻度尺 + 中央多尺度 U-Net 主干 + 右侧算子原语图例栏的三栏结构，用矩形高宽直观编码分辨率与通道数。 原论文 Figure 1。

**整图位图，仅构图参考。**

[![预览](cno-convolutional-neural-operator/preview.png)](cno-convolutional-neural-operator/README.md)

[说明与源文件](cno-convolutional-neural-operator/README.md) · [关联元素](cno-convolutional-neural-operator/README.md#关联范例与元素)

### [GINO · 不规则三维几何与规则潜网格混合算子架构](gino-geometry-informed-neural-operator/README.md)

上下双轨道对应呈现：上行以简洁方框链给出 Input Samples → GNO → FNO → GNO → Prediction 的抽象算子流，下行用真实三维汽车网格、球邻域点云编码、规则三维潜网格与表面压力场预测逐一具象化。

NeurIPS 2023 · 会议论文；未核实 Oral

**子图组织：** 上下双行对齐架构：顶行抽象模块链与底行三维物理几何可视化一一竖向对应。 原论文 Figure 1。

[![预览](gino-geometry-informed-neural-operator/preview.png)](gino-geometry-informed-neural-operator/README.md)

[说明与源文件](gino-geometry-informed-neural-operator/README.md) · [关联元素](gino-geometry-informed-neural-operator/README.md#关联范例与元素)

### [Transolver · 物理感知切片注意力算子层架构](transolver-physics-attention-layer/README.md)

左右两栏呈现 Physics-Attention：左栏以标准 Transformer 块引出多头内部 Slice→Attention for Tokens→Deslice 逻辑结构；右栏用等轴测立体图展开 N×C 网格点经软切片权重聚合为 M 个物理感知 Token、计算线性复杂度注意力后再广播还原的全过程。

ICML 2024 · 会议论文；未核实 Oral

**子图组织：** 左右分栏“二维模块逻辑图 + 三维张量数据流图”：左侧交代 Transformer 块内嵌关系，右侧以等轴测切片可视化物理状态聚类与还原。 原论文 Figure 3。

[![预览](transolver-physics-attention-layer/preview.png)](transolver-physics-attention-layer/README.md)

[说明与源文件](transolver-physics-attention-layer/README.md) · [关联元素](transolver-physics-attention-layer/README.md#关联范例与元素)

### [Transolver++ · 本征物理态自适应切片与三维流场可视化](transolver-pp-eidetic-physics-attention/README.md)

三面板联合展示架构改进与物理机理验证：(a) 以红框高亮 Eidetic Slice 内部的 Ada-Temp 与 Rep-Slice 增量改动，(b) 在三维整车上对比 Transolver 与 Transolver++ 切片权重分布，(c) 结合局部曲线插图对比慢变区与快变区的物理量变化率。

ICML 2025 · Poster

**子图组织：** 左中右三面板：(a) 层级递进展开的架构改进框图，(b) 上下对比的 3D 切片权重网格，(c) 3D 表面热力图叠加双放大曲线插图。 原论文 Figure 2。

[![预览](transolver-pp-eidetic-physics-attention/preview.png)](transolver-pp-eidetic-physics-attention/README.md)

[说明与源文件](transolver-pp-eidetic-physics-attention/README.md) · [关联元素](transolver-pp-eidetic-physics-attention/README.md#关联范例与元素)

### [GaussianVision · 从二维高斯图像表示到视觉语言模型](gaussianvision-splat-input-architecture/README.md)

上排交代图像如何表示为二维高斯，以及这种输入如何接入模型；下排放大适配后的 CLIP 结构。

CVPR 2026 · 会议论文；未核实 Oral

[![预览](gaussianvision-splat-input-architecture/preview.png)](gaussianvision-splat-input-architecture/README.md)

[说明与源文件](gaussianvision-splat-input-architecture/README.md) · [关联元素](gaussianvision-splat-input-architecture/README.md#关联范例与元素)

### [TAS-LoRA · 从专家混合展开子网路由器](tas-lora-expert-router/README.md)

左边画出低秩适配专家与预训练权重的关系，右边把为各个 Transformer 块分配专家权重的路由器展开。

CVPR 2026 · 会议论文；未核实 Oral

[![预览](tas-lora-expert-router/preview.png)](tas-lora-expert-router/README.md)

[说明与源文件](tas-lora-expert-router/README.md) · [关联元素](tas-lora-expert-router/README.md#关联范例与元素)

### [DepthSAM · 定位稀疏专家适配与几何语义融合](depthsam-geometric-semantic-fusion/README.md)

从冻结的深度模型开始，左部展开放入编码器的稀疏专家适配器，中部画出多尺度融合，右部画出空间与频率细化模块。

CVPR 2026 · 会议论文；未核实 Oral

[![预览](depthsam-geometric-semantic-fusion/preview.png)](depthsam-geometric-semantic-fusion/README.md)

[说明与源文件](depthsam-geometric-semantic-fusion/README.md) · [关联元素](depthsam-geometric-semantic-fusion/README.md#关联范例与元素)

### [ScaleEdit · 将高分辨率细节注入编辑轨迹](scaleedit-detail-transfer/README.md)

左侧并列源图和编辑轨迹，标出传递函数的优化与使用位置。右侧展开它如何作用于模型的中间特征。

CVPR 2026 · 会议论文；未核实 Oral

[![预览](scaleedit-detail-transfer/preview.png)](scaleedit-detail-transfer/README.md)

[说明与源文件](scaleedit-detail-transfer/README.md) · [关联元素](scaleedit-detail-transfer/README.md#关联范例与元素)

### [HyperGaussians · 在人脸渲染流程中定位表示变化](hypergaussians-avatar-offsets/README.md)

从人脸的规范空间位置与表情编码出发，沿用原有流程，在渲染前并列画出高维高斯和直接预测偏移的两种路径。

CVPR 2026 · 会议论文；未核实 Oral

[![预览](hypergaussians-avatar-offsets/preview.png)](hypergaussians-avatar-offsets/README.md)

[说明与源文件](hypergaussians-avatar-offsets/README.md) · [关联元素](hypergaussians-avatar-offsets/README.md#关联范例与元素)


<a id="tutorial"></a>

## 基础结构与教材范例

### [D2L · Transformer 编码器与解码器](d2l-transformer/README.md)

D2L 教材作者提供的原始矢量图，适合借鉴结构与模块表达；明确作为教材范例收录。

[![预览](d2l-transformer/preview.png)](d2l-transformer/README.md)

[说明与源文件](d2l-transformer/README.md) · [关联元素](d2l-transformer/README.md#关联范例与元素)

### [D2L · Vision Transformer](d2l-vit/README.md)

D2L 教材作者提供的原始矢量图，适合借鉴结构与模块表达；明确作为教材范例收录。

[![预览](d2l-vit/preview.png)](d2l-vit/README.md)

[说明与源文件](d2l-vit/README.md) · [关联元素](d2l-vit/README.md#关联范例与元素)

### [D2L · 编码器—解码器](d2l-encoder-decoder/README.md)

D2L 教材作者提供的原始矢量图，适合借鉴结构与模块表达；明确作为教材范例收录。

[![预览](d2l-encoder-decoder/preview.png)](d2l-encoder-decoder/README.md)

[说明与源文件](d2l-encoder-decoder/README.md) · [关联元素](d2l-encoder-decoder/README.md#关联范例与元素)

### [D2L · 带注意力的 Seq2Seq](d2l-seq2seq-attention/README.md)

D2L 教材作者提供的原始矢量图，适合借鉴结构与模块表达；明确作为教材范例收录。

[![预览](d2l-seq2seq-attention/preview.png)](d2l-seq2seq-attention/README.md)

[说明与源文件](d2l-seq2seq-attention/README.md) · [关联元素](d2l-seq2seq-attention/README.md#关联范例与元素)

### [D2L · ResNet 残差块](d2l-resnet-block/README.md)

D2L 教材作者提供的原始矢量图，适合借鉴结构与模块表达；明确作为教材范例收录。

[![预览](d2l-resnet-block/preview.png)](d2l-resnet-block/README.md)

[说明与源文件](d2l-resnet-block/README.md) · [关联元素](d2l-resnet-block/README.md#关联范例与元素)

### [D2L · ResNeXt 分组残差块](d2l-resnext-block/README.md)

D2L 教材作者提供的原始矢量图，适合借鉴结构与模块表达；明确作为教材范例收录。

[![预览](d2l-resnext-block/preview.png)](d2l-resnext-block/README.md)

[说明与源文件](d2l-resnext-block/README.md) · [关联元素](d2l-resnext-block/README.md#关联范例与元素)

### [D2L · DenseNet 密集连接块](d2l-densenet-block/README.md)

D2L 教材作者提供的原始矢量图，适合借鉴结构与模块表达；明确作为教材范例收录。

[![预览](d2l-densenet-block/preview.png)](d2l-densenet-block/README.md)

[说明与源文件](d2l-densenet-block/README.md) · [关联元素](d2l-densenet-block/README.md#关联范例与元素)

### [D2L · Inception 并行分支](d2l-inception/README.md)

D2L 教材作者提供的原始矢量图，适合借鉴结构与模块表达；明确作为教材范例收录。

[![预览](d2l-inception/preview.png)](d2l-inception/README.md)

[说明与源文件](d2l-inception/README.md) · [关联元素](d2l-inception/README.md#关联范例与元素)

### [D2L · LeNet](d2l-lenet/README.md)

D2L 教材作者提供的原始矢量图，适合借鉴结构与模块表达；明确作为教材范例收录。

[![预览](d2l-lenet/preview.png)](d2l-lenet/README.md)

[说明与源文件](d2l-lenet/README.md) · [关联元素](d2l-lenet/README.md#关联范例与元素)

### [D2L · AlexNet](d2l-alexnet/README.md)

D2L 教材作者提供的原始矢量图，适合借鉴结构与模块表达；明确作为教材范例收录。

[![预览](d2l-alexnet/preview.png)](d2l-alexnet/README.md)

[说明与源文件](d2l-alexnet/README.md) · [关联元素](d2l-alexnet/README.md#关联范例与元素)

### [D2L · VGG](d2l-vgg/README.md)

D2L 教材作者提供的原始矢量图，适合借鉴结构与模块表达；明确作为教材范例收录。

[![预览](d2l-vgg/preview.png)](d2l-vgg/README.md)

[说明与源文件](d2l-vgg/README.md) · [关联元素](d2l-vgg/README.md#关联范例与元素)

### [D2L · 全卷积网络](d2l-fcn/README.md)

D2L 教材作者提供的原始矢量图，适合借鉴结构与模块表达；明确作为教材范例收录。

[![预览](d2l-fcn/preview.png)](d2l-fcn/README.md)

[说明与源文件](d2l-fcn/README.md) · [关联元素](d2l-fcn/README.md#关联范例与元素)

### [D2L · 多层感知机](d2l-mlp/README.md)

D2L 教材作者提供的原始矢量图，适合借鉴结构与模块表达；明确作为教材范例收录。

[![预览](d2l-mlp/preview.png)](d2l-mlp/README.md)

[说明与源文件](d2l-mlp/README.md) · [关联元素](d2l-mlp/README.md#关联范例与元素)

### [D2L · LSTM 内部门控](d2l-lstm-3/README.md)

D2L 教材作者提供的原始矢量图，适合借鉴结构与模块表达；明确作为教材范例收录。

[![预览](d2l-lstm-3/preview.png)](d2l-lstm-3/README.md)

[说明与源文件](d2l-lstm-3/README.md) · [关联元素](d2l-lstm-3/README.md#关联范例与元素)

### [D2L · GRU 内部门控](d2l-gru-3/README.md)

D2L 教材作者提供的原始矢量图，适合借鉴结构与模块表达；明确作为教材范例收录。

[![预览](d2l-gru-3/preview.png)](d2l-gru-3/README.md)

[说明与源文件](d2l-gru-3/README.md) · [关联元素](d2l-gru-3/README.md#关联范例与元素)

### [D2L · 生成对抗网络](d2l-gan/README.md)

D2L 教材作者提供的原始矢量图，适合借鉴结构与模块表达；明确作为教材范例收录。

[![预览](d2l-gan/preview.png)](d2l-gan/README.md)

[说明与源文件](d2l-gan/README.md) · [关联元素](d2l-gan/README.md#关联范例与元素)

## 版式辅助

[原生 AI / AIT 版式母版](../templates/layouts/README.md)，作为辅助素材单独计数。
