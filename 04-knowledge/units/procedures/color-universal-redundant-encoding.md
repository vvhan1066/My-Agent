---
id: ku-procedure-color-universal-redundant-encoding
title: 色彩通用设计的冗余编码方法
type: procedure
sub_type: design_method
summary: 结合可区分色彩、形状纹理和文字标签，减少单独依赖颜色识别的方法。
aliases: []
topic_memberships: []
source_refs:
- 02-sources/undated-wang-color-recognition-interaction/full.md#L1-L120
source_count: 1
semantic_unit_refs:
- su-undated-wang-color-recognition-interaction-05
- su-undated-wang-color-recognition-interaction-07
verification_status: source_backed_only
verification_flags:
- needs_evidence
created: '2026-11-21'
updated: '2026-11-22'
missing_fields: []
field_notes:
  evidence_scope: 文献描述及作者报告；未做外部交叉验证，图片本体只归档不作语义证据。
purpose: 降低色觉差异导致的信息识别障碍。
steps:
- 分析容易混淆的色彩组合。
- 调整亮度、饱和度与对比，使关键信息更可区分。
- 同步加入形状、图标、纹理或字体差异。
- 在必要位置标注颜色名称。
- 使用色彩模拟器复核模拟视觉效果。
inputs:
- 信息与界面元素
- 目标用户色觉差异
- 配色及非颜色编码备选
outputs:
- 多通道或多线索的界面信息编码方案
---

## 概述

结合可区分色彩、形状纹理和文字标签，减少单独依赖颜色识别的方法。 [S1, L50] [S1, L56]

## 要点

- 文中强调避免易沿色觉混淆线混淆的配色。 [S1, L50]
- 文中整理的通用设计原则要求不将颜色作为唯一标识，并加入形状、图示、纹理或字体差异。 [S1, L56]
- 另一个原则是在需要沟通颜色的位置标注颜色名称。 [S1, L56]
- 应用举例包括用叉号和勾号补充错误或正确状态，并用色彩模拟器检查视觉效果。 [S1, L72]

## 关系

### 出版物

- 来源论文：`ku-publication-undated-wang-color-recognition-interaction`。仅作来源导航，不新增正式关系。 [S1, L1]

## 来源

- [S1] `02-sources/undated-wang-color-recognition-interaction/full.md#L1-L120` —— 面向视障者的交互设计色彩识别研究；具体引用见要点行号，排除区见处理包。

## 未解决项

- 不把论文中的亮度公式等同标准化无障碍对比度实现。
- 需要区分低视力、色觉差异和全盲用户的不同设计需求。
- 单来源支持，尚未外部验证；未创建主题层级。

- 2026-11-22图片复核：本来源6项本地资产均已逐张查看；图像仅支持可见内容和题注对应，不证明效果，逐图限制见处理目录image-review-20261122.jsonl。L82为图3色度混淆线与图4地图界面的合并资产，不按单一图号配对。
