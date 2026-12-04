---
title: 听障与视障人群无障碍界面设计前期文献分析报告
date: '2026-11-22'
audience: 无障碍界面设计课题组、设计研究者与指导教师
sources:
- 2009-wang-accessible-information-platform
- undated-liu-context-aware-vui-design
- 2023-sun-context-vui-design
- 2026-feng-inclusive-hearing-ride-hailing
- undated-wan-accessible-taxi-app
- undated-liu-multimodal-job-app
- undated-hu-low-vision-interactive-guidance
- undated-wang-color-recognition-interaction
- undated-zhang-accessible-live-streaming
- undated-chang-sign-language-memory
- 2025-wang-hearing-sensory-compensation
- 2026-wang-accessible-visual-communication
- undated-wang-digital-reading-networks
- undated-yang-materializing-morality-apps
- 2024-li-hearing-media-representation
- undated-li-smart-mobility-review
- 2025-zhang-humanized-interaction-design
- undated-su-accessible-campus-wayfinding
- undated-chen-smart-interactive-packaging
- undated-fang-sensory-compensation-packaging
knowledge_units:
- ku-publication-2009-wang-accessible-information-platform
- ku-publication-undated-liu-context-aware-vui-design
- ku-publication-2023-sun-context-vui-design
- ku-publication-2026-feng-inclusive-hearing-ride-hailing
- ku-publication-undated-wan-accessible-taxi-app
- ku-publication-undated-liu-multimodal-job-app
- ku-publication-undated-hu-low-vision-interactive-guidance
- ku-publication-undated-wang-color-recognition-interaction
- ku-publication-undated-zhang-accessible-live-streaming
- ku-publication-undated-chang-sign-language-memory
- ku-publication-2025-wang-hearing-sensory-compensation
- ku-publication-2026-wang-accessible-visual-communication
- ku-publication-undated-wang-digital-reading-networks
- ku-publication-undated-yang-materializing-morality-apps
- ku-publication-2024-li-hearing-media-representation
- ku-publication-undated-li-smart-mobility-review
- ku-publication-2025-zhang-humanized-interaction-design
- ku-publication-undated-su-accessible-campus-wayfinding
- ku-publication-undated-chen-smart-interactive-packaging
- ku-publication-undated-fang-sensory-compensation-packaging
claims: []
evidence: []
status: draft
---

# 听障与视障人群无障碍界面设计前期文献分析报告

**用途：**为设计选题、用户研究、需求定义和原型评价提供依据。  
**范围说明：**将请求中的“鸡面设计”暂按“界面设计”理解；重点讨论数字界面及与其相连的交互任务。  
**资料范围：**截至2026年11月22日，知识库内20篇相关出版物；不构成穷尽性或系统性文献综述。

## 摘要

本报告建议以**完整任务的独立完成、状态理解、错误恢复与自主控制**作为前期研究主线，再依据用户可用感知通道配置界面。该方向来自对交互导识、情境化语音、听障网约车和数字阅读研究的综合分析，属于本报告的设计研究判断，尚需用户研究验证。[S7, L53] [S3, L157] [S4, L217] [S13, L105]

现有材料提供了三类可用于前期设计的线索：一是视听触之间的信息转换；二是围绕搜索、确认、投递、上车等任务组织流程；三是将完整功能、隐私、称谓和用户参与纳入设计。不同来源分别提供了这些线索，但其研究对象、样本和评价方法不同，不能合并为统一的效果结论。[S8, L56] [S6, L83] [S4, L147] [S14, L97] [S15, L31]

**主要证据限制：**本报告所用20张出版物卡均为 `source_backed_only`，只表示文献内容已有库内来源。若干论文报告了用户研究或原型评价，但存在样本有限、测量口径不清、统计或版式矛盾；这些限制不足以支持普遍有效性或因果判断。具体限制见第三节及各卡片“未解决项”。

## 一、研究目标与分析方法

### 1.1 本报告回答的问题

1. 听障与视障用户的界面需求有哪些可以共同研究，哪些需要分别验证？
2. 文献采用了哪些信息表达、流程组织和反馈机制？
3. 哪些结果可作为设计线索，哪些只能作为待验证假设？
4. 下一步应如何缩小场景、开展用户研究并检验原型？

### 1.2 材料选择与取材边界

以知识库已建卡的出版物为取材单位：语音界面、网约车、求职、导识、色彩编码、直播、手语学习及视觉传达构成直接材料；数字阅读、伦理、媒介形象构成社会与参与背景；包装、校园导视和助行产品用于观察数字界面与实体场景的衔接。各篇出处及知识卡路径列于附录A。

《考工记》不属于本次界面设计问题；客厅家具研究以动作尺度为主、眼动绘画研究面向严重肢体活动受限者，本报告不把它们纳入听障/视障界面效果的核心证据。此为本次综述的选材边界，并不否定这些研究在其他设计问题中的价值。

取材以已写入知识卡的“概述、要点、未解决项”为基线，并定向核对来源行号。正文使用 `[S编号, L行号]` 回查原文；**没有将尚处于 `collected` 状态的证据记录当作已应用的正式断言引用**，元数据中的 `claims` 和 `evidence` 因而留空。mention池、other池及延期候选不作为已成立的事实来源。

本报告使用三种表述层次：

| 层次 | 本报告的使用方式 |
|---|---|
| 文献内容 | 用“作者提出、作者报告、受访者表示”等归因表述，注明来源 |
| 跨文献分析 | 指出问题之间的联系或分歧，不宣称来源已经互相验证 |
| 设计假设 | 明确标为待验证，提出研究方式，不写成产品已有效 |

### 1.3 核心概念的工作定义

**无障碍界面设计**：本报告将其作为支持不同感知与操作条件下的信息获取、理解和任务完成的设计问题。此工作定义依据视觉传达论文的全流程主张及交互导识论文对提示、确认、纠错和协助的界定，不作为对某项标准的替代定义。[S12, L37] [S7, L29]

**多模态反馈**：在本报告中指同一任务状态可以通过视觉、语音、震动等可用方式传达。孙大力等建议结合物理按键、灯光、震动与短音效；胡珊等把语音与震动用于互补确认。它是待检验的界面机制，不意味着通道越多越有效。[S3, L108] [S7, L73]

**用户分层**采用任务能力和交互偏好，而不自行诊断障碍等级。库内求职研究明确区分全盲与低视力样本，视觉传达研究分别讨论不同群体的感知需求；因此，前期调研需记录实际使用的辅助方式，不能仅用“特殊用户”概括研究对象。[S6, L35] [S12, L81]

## 二、文献研究的主要路径

### 2.1 从信息转换进入无障碍交互

王浩、刘红梅将汉字到拼音、再到盲文终端驱动信息组织为转换链；王佳怡讨论颜色之外的形状、纹理、文字以及色触觉编码；王秀娟、耿玟菲以视觉、触觉、多模态产品案例讨论听障信息补偿。这些材料共同提示：前期设计可以先识别“任务中的哪条信息未被用户接收到”，再讨论替代或补充表达方式。后一判断是本报告的综合分析。[S1, L47] [S8, L56] [S8, L84] [S11, L70] [S11, L77]

这一研究路径的不足是，转换关系不等于理解关系。信息被朗读、转成文字或产生震动后，用户是否知道它指向何种状态，仍须检验。王秀娟等的原则讨论同时强调信息获取与理解，胡珊等则将“能确认”与“可恢复”列为任务需求，可据此设计后续研究问题。[S11, L124] [S7, L53]

陈达强等的包装方案将图文转语音、语音输入与商品信息交互联系起来，可作为实体商品与数字界面衔接的构想参照，但文献没有提供用户试验，不能据此确定识别或沟通效果。[S19, L35] [ku-publication-undated-chen-smart-interactive-packaging，未解决项]

### 2.2 从具体任务组织信息架构

视障求职研究以搜索、查看投递、联系组织核心流程；听障网约车研究把消息设为一级入口，并设计上车状态二次确认；视障打车研究把深层结构、开屏广告和定位返回困难视为交互障碍。三者分别说明，界面研究可围绕具体节点分析操作负担，而不是只统计辅助功能数量。[S6, L83] [S4, L147] [S4, L217] [S5, L62] [S5, L74]

这些方案不能直接转化为统一规则。例如，求职论文的三个核心环节是该方案的任务组织，不是所有无障碍界面都必须遵循的“三步标准”；听障网约车中的消息入口也不能未经任务分析照搬到其他产品。[S6, L83] [S4, L147]

### 2.3 从单次操作扩展到情境与持续使用

刘晓芳稿和孙大力、杨柳稿都使用用户、时间、环境、任务四类情境，但本报告按不同作者与来源分别处理，不合并为同一篇论文。前者讨论耳机、音量与公共/私人空间适配，后者强调暂停、取消和恢复控制；这些内容可用于建立场景化访谈提纲，尚未构成两项独立实验对同一效果的验证。[S2, L52] [S2, L92] [S3, L75] [S3, L157]

### 2.4 从功能可达扩展到权利与参与

王亚莘的受访者表达了希望保留与其他用户相同功能的诉求；杨先顺等建议允许自定义简化或隐藏非核心功能，并引入焦点小组、用户测试和视障测试员。这些材料形成一个需要设计决策回应的问题：如何既减少操作负担，又把功能取舍权留给使用者。现有材料尚未给出适用于所有用户的单一答案。[S13, L105] [S14, L169] [S14, L149]

### 2.5 从界面表达扩展到群体形象

李燕论文归纳了优秀青年、就业创业励志、回报社会榜样和被帮扶弱势四类媒介形象，并讨论身份认同。该研究可提醒设计者审查人物故事、引导文案和角色设定中的身份表达，但不能用于证明某种界面文案必然改善认同，更不能替代界面可用性研究。[S15, L31] [S15, L417]

## 三、重点文献与证据质量

下表中的样本和方法均为**各篇作者报告，属于单一来源，未作外部交叉验证**。不同研究阶段可能存在参与者重叠，不能将人数相加作为总样本。

| 文献 | 研究与样本口径 | 可用于本项目的线索 | 主要边界 |
|---|---|---|---|
| 冯淑华、曹田：听障网约车 | 10人跟踪观察、251份Kano有效问卷、20人AHP评分、100人界面比较评价。[S4, L54] [S4, L66] [S4, L90] [S4, L244] | 旅程观察、需求分类、消息组织、上车确认 | 各阶段不能合计为独立人数；满意度“显著提升”缺正文推断检验支持。见对应KU“未解决项” |
| 刘庆立等：视障求职 | 10人访谈，其中全盲6人、低视力4人；另报告10人原型任务评价，二者是否重叠未明确。[S6, L35] [S6, L98] | 求职流程压缩与模块组织 | 独立满意度指标口径不清、样本与自陈依赖限制；不能确认显著效果。见对应KU“未解决项” |
| 胡珊等：低视力交互导识 | 30人访谈，40人同用户前后任务比较。[S7, L39] [S7, L137] | 提示—确认—纠错—恢复支持链 | 人数不相加；成功率分母、顺序控制和长期学习效应待核。见对应KU“未解决项” |
| 张灿：无障碍直播 | 前期3人；核心实验4名低视力用户，另有6名遮眼模拟用户。[S9, L605] [S9, L59] | 观看与开播双角色、探索发现到表达参与的任务阶段 | 模拟组不替代真实目标用户；统计附录与部分功能叙述有矛盾，仅作探索性结果。见对应KU“未解决项” |
| 王亚莘：数字阅读 | 2023年网络民族志与北京田野，作者报告20场次观察访谈。[S13, L35] | 标注、用户测试、开发修补的持续协作 | 场次不是独立人数；结论限田野场域，不能作为当前机构关系核验。[S13, L97] |
| 杨先顺等：伦理困境 | 2023年参与观察与滚雪球抽样，14名个体。[S14, L43] | 广告误触、验证码、参与和自主配置 | 个案经验不能推出所有人的偏好，数字身份方案仍需隐私与自主权评价。见对应KU“未解决项” |
| 李燕：听障媒介形象 | 作者报告417份报道与20名受访者。[S15, L29] [S15, L417] | 称谓、叙事、参与和身份经验 | 篇数、年度数与主题占比存在内部冲突；不能确认媒体改善就业或认同的因果。见对应KU“未解决项” |
| 常宝丹等：心育APP | 角色、剧情、示范模仿反馈与成就模块方案。[S10, L19] [S10, L57] [S10, L83] | 学习任务的分步支持与反馈 | 95%识别精度、60人及92%接受度缺测量过程，不作为学习效果结论。见对应KU“未解决项” |

此外，王秀娟等、王雪等、两份情境语音论文、万金等、李艳乔等及包装和校园材料，主要提供理论、案例或方案线索。本报告分别使用其已建卡的内容，不把作者的推广性判断写为普遍有效。出处分别见附录A对应KU及“未解决项”。

**评价结论：**当前文献足以支持前期问题清单、访谈维度与原型变量的构建，但不足以单独确定最终技术参数、跨群体统一偏好或产品效果承诺。这是对上述材料边界的综合判断。

## 四、听障与视障需求的比较

以下为依据文献形成的**调研维度**，不是医学分类，也不是已经验证的用户画像。

| 维度 | 听障方向需重点询问 | 视障方向需重点询问 | 可共用的研究问题 |
|---|---|---|---|
| 关键信息表达 | 语音消息、提示音能否通过文字、视觉或震动理解？[S11, L43] [S11, L77] | 文字、图标、颜色及画面能否被朗读、区分或替代？[S12, L57] [S8, L56] | 用户实际接收到什么，遗漏了什么？ |
| 沟通与输入 | 文字、手语、语音之间的偏好及场景差异；不默认所有听障用户都使用同一语言方式。[S11, L116] [S15, L417] | 读屏、语音、可用视觉和触觉方式如何组合？[S1, L47] [S3, L108] | 输入失败后，用户是否有可行的替代路径？ |
| 状态与提醒 | 消息是否及时可见，上车等关键状态是否明确？[S4, L147] [S4, L217] | 任务成功、当前步骤与返回位置是否可辨认？[S7, L53] [S5, L74] | 用户能否说清系统刚刚发生了什么？ |
| 情境与干扰 | 多个视觉/震动提示是否容易混淆？此项作为待测问题，由触觉模式建议引出。[S11, L77] | 公开播报、环境噪声与连续语音是否影响操作或隐私？[S2, L92] | 反馈能否配置、暂停或取消？[S3, L157] |
| 自主权与身份 | 称谓、人物叙事、身份展示是否让用户感到被尊重？[S15, L31] | 是否被强制接受删减功能，是否愿意披露障碍身份？[S13, L105] [S14, L159] | 用户对辅助方式和功能取舍是否有选择权？ |

由此，本报告建议采用“**共同任务骨架＋可配置表达路径**”作为原型组织假设：任务目标可以一致，信息呈现和操作支持按实际能力与偏好配置。它是本报告提出的设计假设，并非上述论文已联合验证的体系；见第七节H1—H3。

## 五、需要重点处理的设计矛盾

### 5.1 增加反馈与控制干扰

语音、震动与视觉提示在多篇方案中被提出，但这些通道并没有在相同任务、相同用户条件下完成统一比较。张夏楠稿还记录了振动状态难区分的测试反馈。因此，不能将“同时提供所有反馈”直接设为最佳方案；应检验反馈的含义区分、触发时机及用户控制。[S3, L108] [S7, L73] [S17, L111]

### 5.2 简化流程与保留功能

王亚莘记录的受访者希望保留完整功能；杨先顺等则建议提供可自定义简化或隐藏非核心功能。两者不是已经裁决的矛盾结论，也不宜强行归并为“用户都喜欢精简版”。本项目应区分“减少完成同一任务的操作成本”与“替用户移除使用机会”，并把功能显示的选择权纳入测试。[S13, L105] [S14, L169]

### 5.3 自动辅助与可核查、可纠错

张灿论文提出画面采样、视觉语言推理、文本处理与语音合成的解说管线，但模型版本、准确性和错误风险没有充分报告。因此，若项目采用自动识别或解说，应把“错误时如何确认、纠正和转人工”列为研究问题，而不是直接把模型输出作为可靠答案。[S9, L1157] [ku-publication-undated-zhang-accessible-live-streaming，未解决项]

### 5.4 个性化服务与身份披露

数字身份标注在伦理论文中是作者建议，文中同时提示隐私与匿名保护；听障代偿论文也关注隐私安全。由此可形成一个待验证方向：通过用户自主配置所需支持，而不是以强制公开障碍身份作为获得辅助的前提。该方向的可接受性与任务效果仍须调查。[S14, L159] [S11, L43]

### 5.5 情感表达与真实任务支持

心育APP以角色和勋章组织学习，媒介形象论文则讨论多类群体叙事。二者可提供表达方式的参照，但不能证明卡通、励志或温情风格适合所有年龄和场景。设计访谈应把风格偏好与“能否理解和完成任务”分别询问。[S10, L65] [S10, L83] [S15, L31]

## 六、前期需求框架与设计输入

下表为**本报告提出、待用户研究校准的需求清单**。P0表示原型阶段建议优先验证的基本任务支持，P1表示基本路径稳定后再比较的增强方案；不是文献给出的统一标准。

| 建议级别 | 需求与界面设计输入 | 依据线索 | 建议验证内容 |
|---|---|---|---|
| P0 | 关键信息提供至少一种该用户实际可用的表达方式 | 替代文本、非颜色编码及触觉模式建议。[S12, L57] [S8, L56] [S11, L77] | 能否识别事件、对象、动作与结果；错误理解具体发生在哪里 |
| P0 | 导航中保持当前位置、返回及取消的可理解性 | 深层结构问题、恢复控制建议。[S5, L74] [S3, L157] | 迷失、重复操作、错误返回和放弃情况 |
| P0 | 关键操作有明确结果与可恢复路径 | 交互导识四层需求、上车确认方案。[S7, L53] [S4, L217] | 是否理解成功/失败，能否独立纠错 |
| P0 | 内容、焦点和可操作对象对应 | 广告关闭按钮及读屏焦点问题。[S14, L65] | 用户实际聚焦和触发对象是否与预期一致 |
| P0 | 辅助方式和非核心功能由用户选择 | 保留完整功能、自定义简化及隐私建议。[S13, L105] [S14, L159] [S14, L169] | 能否找到设置、理解后果，是否感到被限制或被迫披露 |
| P1 | 反馈强度、形式、详细程度和触发时机可配置 | 互补确认及振动区分困难。[S7, L73] [S17, L111] | 相同任务下的理解、干扰与负担差异 |
| P1 | 自动辅助设用户确认和纠错入口 | 画面解说方案及其未解决项。[S9, L1157] | 自动输出错误时，用户是否发现并能继续完成任务 |
| P1 | 情境化帮助与人工协助作为可达后备路径 | 情境语音及乘客司机视频协助设想。[S2, L100] [S5, L92] | 何时需要协助、如何发起、协助后如何返回原任务 |

包装文献可为“识别—操作—确认”提供实体侧参照，校园导视文献可为维护与反馈机制提供场景参照；两者均不应直接转成数字界面参数。例如，概念药盒的凸点高度和尺寸不能作为屏幕设计规范，且方棋稿表1存在一级高度栏异常。[S20, L45] [S20, L115] [S18, L100-L102] [ku-publication-undated-fang-sensory-compensation-packaging，未解决项]

## 七、建议研究问题与待验证假设

### 7.1 研究问题

- **RQ1：**在同一服务任务中，听障、全盲、低视力用户的主要失败节点分别是什么？
- **RQ2：**用户能否区分提示、操作结果和异常状态，理解之后能否恢复任务？
- **RQ3：**可配置辅助与默认统一辅助，在任务表现、控制感和身份披露意愿上有何差异？
- **RQ4：**流程简化是否保留了用户需要的功能与参与机会？

这些问题用于组织下一阶段调查，不代表已经发现跨群体共性或组间差异。

### 7.2 设计假设

| 编号 | 待验证假设 | 来自哪些设计线索 | 尚缺的证据 |
|---|---|---|---|
| H1 | 用户可配置的反馈组合，在相同任务中可能比固定组合更容易理解、干扰更少 | 互补确认、情境适配与振动区分问题。[S7, L73] [S3, L108] [S17, L111] | 分组用户测试、同任务比较及干扰记录 |
| H2 | 明确的步骤状态、结果确认和恢复入口，可能提高复杂任务的独立完成情况 | 交互导识、深层导航与任务确认。[S7, L53] [S5, L74] [S4, L217] | 基线、顺序控制、错误与恢复数据 |
| H3 | 保留完整功能并提供可选简化，可能比强制删减更有利于控制感与功能获取 | 完整功能诉求、自定义隐藏建议。[S13, L105] [S14, L169] | 功能需求分层、比较原型、控制感访谈和任务数据 |
| H4 | 自动辅助的确认、纠错与退出入口，可能降低错误输出造成的任务中断 | 直播解说方案及数据不足。[S9, L1157] [ku-publication-undated-zhang-accessible-live-streaming，未解决项] | 含受控错误情境的任务测试、识别与恢复记录 |

H1—H4均为 `deferred` 设计假设，尚未登记为成立的正式claim；对应回流记录随本报告保存。只有获得后续用户研究或实验支持，才可进一步讨论其适用范围。

## 八、下一阶段用户研究与评价方案

以下为本报告建议的研究方案，不是已实施研究，也不引用库外标准阈值。

### 8.1 先固定一个服务场景

若项目尚未确定具体服务，可优先考察“出行服务中的消息沟通与任务确认”：库内已有听障网约车研究与视障打车研究，能够在相近任务情境下比较需求；但两篇并非同一实验，不应直接合并其效果结果。[S4, L147] [S4, L217] [S5, L62] [S5, L92]

建议原型先限定为一条可观察任务链，例如“接收服务消息—确认关键信息—执行动作—理解结果—处理异常”。如选择求职或阅读场景，也应先固定对应的完整任务链，再决定界面功能。求职和阅读材料可分别参考核心求职流程及界面标注、测试、修补机制。[S6, L83] [S13, L97]

### 8.2 按实际能力与使用经验招募

建议分别记录：日常辅助工具、可用视觉/听觉方式、文字或手语交流偏好、年龄与使用经验、目标任务经验。全盲、低视力及不同听障交流方式不预设为等价群体；是否需要进一步分组，由预访谈和实际招募情况决定。库内既有全盲/低视力分组，也有听障访谈方式与经历差异，支持将这些作为招募记录维度。[S6, L35] [S15, L417] [S15, L2990]

如果涉及穿戴或实体终端，还应询问身体形态、穿戴习惯及个人配置要求；李艳乔等将这些作为设计考虑，本文将其转化为访谈维度，不据此断定具体尺寸或配置参数。[S16, L71]

访谈样本与原型评价样本是否重叠应明示，不能以研究环节人数累加包装样本规模；这直接回应听障网约车和低视力导识材料中尚不清楚的阶段重叠问题。样本量及分组数需在目标场景明确后确定，本报告不凭现有论文人数直接指定。[ku-publication-2026-feng-inclusive-hearing-ride-hailing，未解决项] [ku-publication-undated-hu-low-vision-interactive-guidance，未解决项]

### 8.3 结合观察、访谈与原型任务

建议先观察真实操作，定位“没收到信息、没理解信息、找不到操作、无法确认、无法恢复”分别发生在哪里，再开展针对性访谈。随后制作只改变关键变量的原型，比较原有流程与改进流程，避免同时改变信息架构、反馈、内容和硬件后，把结果归因于某一单独功能。张灿论文的复合因素限制与低视力导识论文的顺序控制问题，为这种研究安排提供了反思线索。[S9, L59] [S9, L1285] [ku-publication-undated-zhang-accessible-live-streaming，未解决项] [ku-publication-undated-hu-low-vision-interactive-guidance，未解决项]

真实目标用户应作为主评价对象；模拟使用仅用于补充发现问题，不替代目标群体结论。该建议对应直播研究对真实用户与遮眼模拟用户的明确区分。[S9, L59] [S9, L1285]

### 8.4 分开记录表现与感受

| 评价维度 | 建议记录 | 解释限制 |
|---|---|---|
| 任务完成 | 完成、失败、放弃、依赖他人帮助的具体节点 | 不仅报告一个总体成功率；说明任务次数分母 |
| 状态理解 | 用户对当前步骤、结果和下一步的解释 | 能触发按钮不等于正确理解任务 |
| 错误恢复 | 误触、错误输入、返回、重试及恢复时间 | 区分系统错误和操作错误，不把全部困难归给用户 |
| 操作成本 | 完成时间、步骤、重复操作、帮助次数 | 保留任务难度、辅助方式与熟悉度信息 |
| 主观体验 | 清晰度、负担、控制感、满意度及具体理由 | 与客观表现分开，不凭自陈宣称实际效率或因果 |
| 功能与自主权 | 被隐藏功能是否仍可达，是否愿意采用该配置 | 不将“更简洁”自动视为“更好” |

这些指标是本项目的建议记录框架，尚需明确操作定义。尤其应提前规定成功判定、计时起止、帮助行为及中断处理方式；满意度各题和总分的关系也应明确，避免重现求职论文中独立指标口径不清的问题。[ku-publication-undated-liu-multimodal-job-app，未解决项]

## 九、研究缺口与选题落点

在本次20篇材料范围内，可辨认出四个值得进一步调查的缺口。这里的“缺口”仅指本库材料尚未充分回答的问题，不宣称整个学界没有相关研究。

1. **同一任务下的群体比较不足。**听障网约车、视障打车、求职与直播分别研究不同场景或原型，不能回答相同信息结构对不同感知条件的作用差异。[S4, L244] [S5, L5] [S6, L98] [S9, L59]
2. **反馈可配置性的边界不清。**已有互补反馈建议及振动难区分反馈，但哪些组合、何时触发、由谁配置仍缺统一任务下的比较。[S7, L73] [S17, L111]
3. **功能完整性与自主简化缺少直接比较。**目前主要是访谈诉求和规范性建议，而不是能够裁决取舍的共同实验。[S13, L105] [S14, L169]
4. **持续使用与异常恢复证据有限。**导识论文承认长期学习效应待检验，直播研究承认核心样本小；可以进一步关注新手到熟练阶段、异常情境与真实服务协助。[S7, L163] [S9, L1285]

据此，可将前期选题暂定为：**“面向听障与视障用户的服务界面任务确认与自主配置研究”**。该题目保留跨群体比较空间，同时把研究对象收束到可观察的任务和界面变量。若资源有限，应优先完成一个真实场景、一个明确群体的研究，再讨论跨群体扩展；该选择属于项目实施建议。

下一阶段应形成四项可审阅材料：有来源的用户需求表、关键任务与失败节点图、带假设编号的原型差异表、明确分母和计时规则的评价方案。它们共同构成本报告向设计实践转化的工作入口。

## 附录A：文献与知识卡索引

下列为库内已登记书目信息与回查路径，不补齐缺失出版项。各篇均为单一来源，未外部交叉验证；同一论文的不同Markdown版本不重复计数。引用只说明材料出处，不表示本报告确认其统计、技术或效果正确。

### S1　视力残障人士信息交互平台

王浩、刘红梅；2009。标识：`1009-3044(2009)30-8440-02`。

- 知识卡：[ku-publication-2009-wang-accessible-information-platform](D:/agent/cangku/MyAgent-vvhan/04-knowledge/units/publications/2009-wang-accessible-information-platform.md)
- 原文：[2009-wang-accessible-information-platform/full.md](D:/agent/cangku/MyAgent-vvhan/02-sources/2009-wang-accessible-information-platform/full.md)
- 状态：source_backed_only；单一来源，未外部交叉验证。

### S2　基于情境分析的视障人群语音用户界面设计方法研究

刘晓芳、付强；出版年份未核。标识：`10.3969/j.issn.2096-3793.2025-13-057`。

- 知识卡：[ku-publication-undated-liu-context-aware-vui-design](D:/agent/cangku/MyAgent-vvhan/04-knowledge/units/publications/undated-liu-context-aware-vui-design.md)
- 原文：[undated-liu-context-aware-vui-design/full.md](D:/agent/cangku/MyAgent-vvhan/02-sources/undated-liu-context-aware-vui-design/full.md)
- 状态：source_backed_only；单一来源，未外部交叉验证。

### S3　基于情境分析的视障者语音用户界面设计方法研究

孙大力、杨柳；2023。标识：`1003-0069(2023)09-0122-04`。

- 知识卡：[ku-publication-2023-sun-context-vui-design](D:/agent/cangku/MyAgent-vvhan/04-knowledge/units/publications/2023-sun-context-vui-design.md)
- 原文：[2023-sun-context-vui-design/full.md](D:/agent/cangku/MyAgent-vvhan/02-sources/2023-sun-context-vui-design/full.md)
- 状态：source_backed_only；单一来源，未外部交叉验证。

### S4　包容性设计视角下听障用户网约车APP界面设计研究

冯淑华、曹田；2026。标识：`1003-0069(2026)13-0138-06`。

- 知识卡：[ku-publication-2026-feng-inclusive-hearing-ride-hailing](D:/agent/cangku/MyAgent-vvhan/04-knowledge/units/publications/2026-feng-inclusive-hearing-ride-hailing.md)
- 原文：[2026-feng-inclusive-hearing-ride-hailing/full.md](D:/agent/cangku/MyAgent-vvhan/02-sources/2026-feng-inclusive-hearing-ride-hailing/full.md)
- 状态：source_backed_only；单一来源，未外部交叉验证。

### S5　针对视障人群的打车出行APP设计研究

万金、祁娜；出版年份未核。标识：`10.3969/j.issn.2096-3793.2023-06-053`。

- 知识卡：[ku-publication-undated-wan-accessible-taxi-app](D:/agent/cangku/MyAgent-vvhan/04-knowledge/units/publications/undated-wan-accessible-taxi-app.md)
- 原文：[undated-wan-accessible-taxi-app/full.md](D:/agent/cangku/MyAgent-vvhan/02-sources/undated-wan-accessible-taxi-app/full.md)
- 状态：source_backed_only；单一来源，未外部交叉验证。

### S6　无障碍设计理念下视障用户求职APP多模态界面构建与实证研究

刘庆立、刘晓潞；出版年份未核。标识：`10.3969/j.issn.2096-3793.2026-20-025`。

- 知识卡：[ku-publication-undated-liu-multimodal-job-app](D:/agent/cangku/MyAgent-vvhan/04-knowledge/units/publications/undated-liu-multimodal-job-app.md)
- 原文：[undated-liu-multimodal-job-app/full.md](D:/agent/cangku/MyAgent-vvhan/02-sources/undated-liu-multimodal-job-app/full.md)
- 状态：source_backed_only；单一来源，未外部交叉验证。

### S7　低视力人群交互导识设计需求与策略研究

胡珊、罗亦鸣；出版年份未核。标识：`10.3963/j.issn.2095-0705.2026.03.004`。

- 知识卡：[ku-publication-undated-hu-low-vision-interactive-guidance](D:/agent/cangku/MyAgent-vvhan/04-knowledge/units/publications/undated-hu-low-vision-interactive-guidance.md)
- 原文：[undated-hu-low-vision-interactive-guidance/full.md](D:/agent/cangku/MyAgent-vvhan/02-sources/undated-hu-low-vision-interactive-guidance/full.md)
- 状态：source_backed_only；单一来源，未外部交叉验证。

### S8　面向视障者的交互设计色彩识别研究

王佳怡；出版年份未核。唯一书目标识未提供。

- 知识卡：[ku-publication-undated-wang-color-recognition-interaction](D:/agent/cangku/MyAgent-vvhan/04-knowledge/units/publications/undated-wang-color-recognition-interaction.md)
- 原文：[undated-wang-color-recognition-interaction/full.md](D:/agent/cangku/MyAgent-vvhan/02-sources/undated-wang-color-recognition-interaction/full.md)
- 状态：source_backed_only；单一来源，未外部交叉验证。

### S9　人机融合智能视域下视障用户群体的无障碍直播平台的交互设计

张灿；出版年份未核。唯一书目标识未提供。

- 知识卡：[ku-publication-undated-zhang-accessible-live-streaming](D:/agent/cangku/MyAgent-vvhan/04-knowledge/units/publications/undated-zhang-accessible-live-streaming.md)
- 原文：[undated-zhang-accessible-live-streaming/full.md](D:/agent/cangku/MyAgent-vvhan/02-sources/undated-zhang-accessible-live-streaming/full.md)
- 状态：source_backed_only；单一来源，未外部交叉验证。

### S10　基于卡通动物形象的聋哑儿童手语记忆创新设计研究—以《心育》APP为实践案例

常宝丹、赵雪玉；出版年份未核。标识：`10.3969/j.issn.2096-3793.2026-09-006`。

- 知识卡：[ku-publication-undated-chang-sign-language-memory](D:/agent/cangku/MyAgent-vvhan/04-knowledge/units/publications/undated-chang-sign-language-memory.md)
- 原文：[undated-chang-sign-language-memory/full.md](D:/agent/cangku/MyAgent-vvhan/02-sources/undated-chang-sign-language-memory/full.md)
- 状态：source_backed_only；单一来源，未外部交叉验证。

### S11　面向听障用户的感官代偿交互设计研究

王秀娟、耿玟菲；2025。标识：`10.20084/j.cnki.1002-4867.2025.12.016`。

- 知识卡：[ku-publication-2025-wang-hearing-sensory-compensation](D:/agent/cangku/MyAgent-vvhan/04-knowledge/units/publications/2025-wang-hearing-sensory-compensation.md)
- 原文：[2025-wang-hearing-sensory-compensation/full.md](D:/agent/cangku/MyAgent-vvhan/02-sources/2025-wang-hearing-sensory-compensation/full.md)
- 状态：source_backed_only；单一来源，未外部交叉验证。

### S12　无障碍视觉传达设计的原则与实践面向特殊群体的信息传播优化策略

王雪、沈公奇；2026。标识：`10.3969/j.issn.1672-9137.2026.2.042`。

- 知识卡：[ku-publication-2026-wang-accessible-visual-communication](D:/agent/cangku/MyAgent-vvhan/04-knowledge/units/publications/2026-wang-accessible-visual-communication.md)
- 原文：[2026-wang-accessible-visual-communication/full.md](D:/agent/cangku/MyAgent-vvhan/02-sources/2026-wang-accessible-visual-communication/full.md)
- 状态：source_backed_only；单一来源，未外部交叉验证。

### S13　未见之见：视障者数字阅读界面的网络联结及秩序协商

王亚莘、张诗奕、刘彦成、李娜；出版年份未核。标识：`10.19393/j.cnki.cn11-1537/g2.2025.01.022`。

- 知识卡：[ku-publication-undated-wang-digital-reading-networks](D:/agent/cangku/MyAgent-vvhan/04-knowledge/units/publications/undated-wang-digital-reading-networks.md)
- 原文：[undated-wang-digital-reading-networks/full.md](D:/agent/cangku/MyAgent-vvhan/02-sources/undated-wang-digital-reading-networks/full.md)
- 状态：source_backed_only；单一来源，未外部交叉验证。

### S14　道德物化视阈下视障者智能手机应用程序的伦理困境审思

杨先顺、薛凯丽；出版年份未核。标识：`10.15897/j.cnki.cn51-1046/g2.20240426.001`。

- 知识卡：[ku-publication-undated-yang-materializing-morality-apps](D:/agent/cangku/MyAgent-vvhan/04-knowledge/units/publications/undated-yang-materializing-morality-apps.md)
- 原文：[undated-yang-materializing-morality-apps/full.md](D:/agent/cangku/MyAgent-vvhan/02-sources/undated-yang-materializing-morality-apps/full.md)
- 状态：source_backed_only；单一来源，未外部交叉验证。

### S15　《中国青年报》媒体矩阵中的听障群体形象研究

李燕；出版年份未核。唯一书目标识未提供。

- 知识卡：[ku-publication-2024-li-hearing-media-representation](D:/agent/cangku/MyAgent-vvhan/04-knowledge/units/publications/2024-li-hearing-media-representation.md)
- 原文：[2024-li-hearing-media-representation/full.md](D:/agent/cangku/MyAgent-vvhan/02-sources/2024-li-hearing-media-representation/full.md)
- 状态：source_backed_only；单一来源，未外部交叉验证。

### S16　视障人群智能出行产品设计现状及发展趋势

李艳乔；出版年份未核。标识：`10.3969/j.issn.2096-3793.2024-02-051`。

- 知识卡：[ku-publication-undated-li-smart-mobility-review](D:/agent/cangku/MyAgent-vvhan/04-knowledge/units/publications/undated-li-smart-mobility-review.md)
- 原文：[undated-li-smart-mobility-review/full.md](D:/agent/cangku/MyAgent-vvhan/02-sources/undated-li-smart-mobility-review/full.md)
- 状态：source_backed_only；单一来源，未外部交叉验证。

### S17　基于人性化设计理念的交互创新设计研究

张夏楠、王海帆；2025。标识：`10.20055/j.cnki.1003-0069.002807`。

- 知识卡：[ku-publication-2025-zhang-humanized-interaction-design](D:/agent/cangku/MyAgent-vvhan/04-knowledge/units/publications/2025-zhang-humanized-interaction-design.md)
- 原文：[2025-zhang-humanized-interaction-design/full.md](D:/agent/cangku/MyAgent-vvhan/02-sources/2025-zhang-humanized-interaction-design/full.md)
- 状态：source_backed_only；单一来源，未外部交叉验证。

### S18　江苏高校智慧校园导视系统中的信息无障碍设计研究

苏力健；出版年份未核。唯一书目标识未提供。

- 知识卡：[ku-publication-undated-su-accessible-campus-wayfinding](D:/agent/cangku/MyAgent-vvhan/04-knowledge/units/publications/undated-su-accessible-campus-wayfinding.md)
- 原文：[undated-su-accessible-campus-wayfinding/full.md](D:/agent/cangku/MyAgent-vvhan/02-sources/undated-su-accessible-campus-wayfinding/full.md)
- 状态：source_backed_only；单一来源，未外部交叉验证。

### S19　针对残障人士的智能交互包装设计探索

陈达强、黄丹、刘毅（仅可辨认署名，非完整作者表）；出版年份未核。唯一书目标识未提供。

- 知识卡：[ku-publication-undated-chen-smart-interactive-packaging](D:/agent/cangku/MyAgent-vvhan/04-knowledge/units/publications/undated-chen-smart-interactive-packaging.md)
- 原文：[undated-chen-smart-interactive-packaging/full.md](D:/agent/cangku/MyAgent-vvhan/02-sources/undated-chen-smart-interactive-packaging/full.md)
- 状态：source_backed_only；单一来源，未外部交叉验证。

### S20　感官代偿视域下视障群体包装多模态交互设计研究

方棋、夏忠军；出版年份未核。唯一书目标识未提供。

- 知识卡：[ku-publication-undated-fang-sensory-compensation-packaging](D:/agent/cangku/MyAgent-vvhan/04-knowledge/units/publications/undated-fang-sensory-compensation-packaging.md)
- 原文：[undated-fang-sensory-compensation-packaging/full.md](D:/agent/cangku/MyAgent-vvhan/02-sources/undated-fang-sensory-compensation-packaging/full.md)
- 状态：source_backed_only；单一来源，未外部交叉验证。


## 附录B：本报告的限制与回流记录

- 本报告按现有知识库选材，未开展数据库检索、质量评分量表或完整系统综述流程，不宜声称覆盖全部研究。
- 没有补查最新标准、产品能力、医学分级、政策或人口数字；因此不提供现行合规判定、医学建议或技术指标承诺。
- 未提供的图片和原PDF版面不能由文献描述补造。已做图文对应检查的图片也不构成功能或实验效果验证。
- H1—H4作为本次compose产生的待验证设计假设，保存在同一输出包的候选账本；未写入正式claim、relation或知识卡。
- 本稿状态为 `draft`：来源与定位经过核对，具体项目范围、参与者及评价方案仍需研究负责人审阅。
