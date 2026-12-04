---
id: ku-procedure-gaze-dwell-painting-workflow
title: 驻留判别与自适应平滑的眼动绘画流程
type: procedure
sub_type: interaction_workflow
summary: 以时空聚类识别注视、以驻留切换任务并平滑轨迹的眼动绘画交互流程。
aliases: []
topic_memberships: []
source_refs:
- 02-sources/2011-li-eye-controlled-painting/full.md#L1-L225
source_count: 1
semantic_unit_refs:
- su-2011-li-eye-controlled-painting-05
- su-2011-li-eye-controlled-painting-06
- su-2011-li-eye-controlled-painting-07
- su-2011-li-eye-controlled-painting-08
- su-2011-li-eye-controlled-painting-10
verification_status: source_backed_only
verification_flags:
- needs_evidence
created: '2026-11-21'
updated: '2026-11-21'
missing_fields: []
field_notes:
  evidence_scope: 文献描述及作者报告；未做外部交叉验证，图片本体只归档不作语义证据。
purpose: 面向严重肢体活动受限用户，减少眼动误触和轨迹抖动。
steps:
- 获取带时间戳的二维视点序列。
- 联合时间和空间邻近性提取注视聚类。
- 依据兴趣区和驻留时间阈值判断驻留或移动。
- 按眼动状态和速度调整平滑窗口。
- 以驻留开始或结束绘画，以平滑轨迹执行自由曲线绘制。
inputs:
- 眼动仪的视点与时间序列
- 兴趣区和驻留阈值
- 当前绘画任务
outputs:
- 注视与眼动行为判别
- 任务切换事件
- 平滑后的绘画轨迹
---

## 概述

以时空聚类识别注视、以驻留切换任务并平滑轨迹的眼动绘画交互流程。 [S1, L58]

## 要点

- 注视点聚类同时考虑时间和空间相似性，以降低短暂抖动的影响。 [S1, L58]
- 视点在同一区域内达到驻留时间阈值时，判为驻留行为以触发操作。 [S1, L97]
- 平滑窗口在注视时较大，在跳动时随速度增大而减小。 [S1, L118]
- 自由曲线模式凝视起点开始，在平滑后绘制中间轨迹，再凝视终点结束。 [S1, L153]
- 该文可用性试验为普通用户模拟肢障使用，不代表目标残障群体已充分验证。 [S1, L170]

## 关系

### 出版物

- 来源论文：`ku-publication-2011-li-eye-controlled-painting`。仅作来源导航，不新增正式关系。 [S1, L1]

## 来源

- [S1] `02-sources/2011-li-eye-controlled-painting/full.md#L1-L225` —— 面向残障人士的基于眼动交互的绘画系统；具体引用见要点行号，排除区见处理包。

## 未解决项

- OCR公式、聚类中心伪代码及设备参数须核原PDF后才可复现。
- 用户需能利用视觉及控制眼动；该流程不面向无法看见界面的全盲用户。
- 单来源支持，尚未外部验证；未创建主题层级。

- 2026-11-22图片复核：已逐图查看12项本地资产。3项未直接引用资产为两张公式截图及一张问卷表；问卷有A/B/C三列、总体4/5/4及平均4.3，但不能据此证明真实肢障用户效果。人物头像仅为作者简介配图。
