---
id: ku-publication-undated-zhang-accessible-live-streaming
title: 人机融合智能视域下视障用户群体的无障碍直播平台的交互设计
type: publication
sub_type: thesis
summary: 提出听觉优先、语音和手势协同的无障碍直播原型，并以四名低视力用户及六名遮眼模拟用户报告探索性评价的硕士学位论文。
aliases: []
topic_memberships:
- topic: structure/topics/accessible-creative-entertainment.md
  role: primary
source_refs:
- 02-sources/undated-zhang-accessible-live-streaming/full.md#L1-L1695
source_count: 1
semantic_unit_refs:
- su-undated-zhang-accessible-live-streaming-02
- su-undated-zhang-accessible-live-streaming-15
- su-undated-zhang-accessible-live-streaming-17
- su-undated-zhang-accessible-live-streaming-20
- su-undated-zhang-accessible-live-streaming-28
- su-undated-zhang-accessible-live-streaming-31
- su-undated-zhang-accessible-live-streaming-35
verification_status: source_backed_only
verification_flags:
- needs_evidence
created: '2026-11-22'
updated: '2026-12-04'
missing_fields:
- published_date
- identifier
field_notes:
  identifier: 旧值来自L1403参考文献12，不属于本论文；本文唯一书目标识未提供。
  published_date: 无独立出版日期；不以DOI片段补齐。
authors:
- 张灿
publication_type: thesis
published_date: null
identifier: null
---

## 概述

提出听觉优先、语音和手势协同的无障碍直播原型，并以四名低视力用户及六名遮眼模拟用户报告探索性评价的硕士学位论文。 [S1, L6] [S1, L57-L59] [S1, L1181-L1207]

## 要点

- 摘要明确评价核心样本为4名视障用户，另有6名眼部遮挡模拟用户，二者结论权重不同。 [S1, L59]
- 前期需求研究报告三名参与者，不能与后期4人核心实验样本混算。 [S1, L605]
- 需求研究把直播行为归为探索发现、消费理解及互动表达三个阶段。 [S1, L674]
- 原型定位同时支持视障用户作为观众和主播，而非只解决观看。 [S1, L808]
- 作者报告摄像头手势识别采用MediaPipe Hands进行手部关键点检测。 [S1, L1061]
- AI画面解说包含帧采样、视觉语言推理、文本处理及语音合成四环节。 [S1, L1157]
- 作者明确4名真实用户结论是小样本探索性趋势，模拟组仅作辅助参考。 [S1, L1285]

## 关系

### 出版物

无新增正式关系；仅登记本文内容，不因主题相似自动连边。

## 来源

- [S1] `02-sources/undated-zhang-accessible-live-streaming/full.md`；具体引用见要点行号。

## 未解决项

- L601招募标准与L611样本表17岁记录不一致；不推断伦理批准或纠正年龄。
- L716的QFD七列同权重与L744等正文排序冲突；公式3-1变量自指，不能按该表验证优先级。
- 需求N编码、握拳等手势命令、静音轻触/滑动及3秒/按需采样前后不一致；不生成可运行实现。
- L1225称组间但每位被试双平台比较；固定顺序可能产生学习效应。四名低视力不能代表全盲或全部视障者。
- 附录8-3表头及重复总数存在排版问题；8-6/8-7部分被试行重复、错位或多个非零分值；2026-12-04已按8-3末列总数复算均值及t，p值和问卷统计仍未独立确认。
- 模型版本、源码、测试日志、视觉描述准确性与幻觉风险均未充分报告，不能验证部署能力或普遍安全性。
- 48处Markdown图片引用之外，表5-2和5-4还有HTML内嵌图片；均未获取，不声称51项为完整图像数量。
- 未核原PDF和外部文献；远程图像未获取或判读。

- 2026-12-04算术复核：4名视障用户组t=-13.72248194、6名模拟组t=-49.23578310，均值与正文相合；核心实验组样本SD=30.3150，常规保留两位为30.32，与正文30.31略异。输入为附录8-3 L1647、L1653的末列总数；表头有错位、末两列重复，不擅自解释多余列。证据`ev-20261204-001`、`ev-20261204-002`。复算不证明实验记录真实性、随机分配或因果效应，等级不提升。
