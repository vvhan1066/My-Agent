# figures — prehistory-ch01

来源：`02-sources/prehistory-ch01/full.md`（145 行）
登记日期：2026-11-17

**本表是处理记录，不是 KU 卡。** 字段按 `01-domain/knowledge-unit-field-contract.md` §7.3 `work` 的候选字段记录；最终类型裁决留到 semantic-units 与建卡阶段。
`null` 表示来源未提供，对应字段名记入该图版的 `missing_fields`。
年代按契约 §6.6「考古学年代」填写：区间写 `公元前 X–Y 年间`，约值写 `约公元前 X 年`。

## 一、总览

| 图号 | 图题（原文） | 年代 | medium | collection | credit | 文件 | 缺字段数 |
|---|---|---|---|---|---|---|---|
| 无（L1） | null | null | null | null | null | `images/fig-00-uncaptioned.jpg` | 7 |
| 图1.01 | 玛卡龚杜雷（Melka Kunrure）出土的奥杜韦文化砍斫器，埃塞俄比亚。 | null | null | null | Didier Descouens/Wikimedia Commons | `images/fig-1-01.jpg` | 5 |
| 图1.02 | 阿舍利手斧 | 公元前 500000–公元前 300000 年间 | null | null | null | `images/fig-1-02.jpg` | 4 |
| 图1.03 | 奥瑞纳Mode4工具 | 公元前 37000–公元前 28000 年间 | null | null | Didier Descouens/Wikimedia Commons | `images/fig-1-03.jpg` | 3 |
| 图 1.04 | 绿岩斧，兰代尔派克（Langdale Pike）斧头工场产品。 | 公元前 3500–公元前 2100 年间 | 绿岩 | null | Portable Antiquities Scheme, Foreman | `images/fig-1-04.jpg` | 2 |
| 图1.05 | 陶制炊具，早期绳文文化时期 | 约公元前 5000 年 | 陶 | null | The Trustees of the British Museum | `images/fig-1-05.jpg` | 3 |

所有图版的 `creator` 均为 null：来源未署名制作人（石器与陶器作者不详；图1.04 仅说明为斧头工场产品，工场未具名）。
所有图版的 `collection` 均为 null：版权行只署名权利机构，按缺陷 D3 不作为收藏根据。

## 二、逐图版

### fig-00-uncaptioned（L1，无图号）

| 字段 | 值 | 依据 |
|---|---|---|
| plate_no | null | 无图号 |
| title | null | 无图题 |
| creator | null | 无版权行、无图题 |
| date | null | 无 |
| medium | null | 无 |
| collection | null | 无 |
| format | null | 无 |
| credit | null | 无 |
| image_assets | `images/fig-00-uncaptioned.jpg` | processing manifest |

- 位置：正文首段之前，可能是章首插图或封面图。
- `missing_fields`：`plate_no`、`title`、`creator`、`date`、`medium`、`collection`、`format`
- 说明：所有可描述字段均缺失，**不得据图像内容反推年代或题材**（违反契约 §6.5 禁止 1）。

### 图1.01（L52，图题 L56，版权 L57）

| 字段 | 值 | 依据 |
|---|---|---|
| title | 玛卡龚杜雷（Melka Kunrure）出土的奥杜韦文化砍斫器，埃塞俄比亚。 | L56 |
| date | null | 图题未给年代 |
| medium | null | 图题未标介质；正文 L40 泛称奥杜韦工具用溪流岩心，未专指本件 |
| collection | null | 未标 |
| format | 砍斫器 | L56 |
| credit | Didier Descouens/Wikimedia Commons | L57 |
| image_assets | `images/fig-1-01.jpg` | processing manifest |

- `missing_fields`：`date`、`medium`、`collection`
- 说明：`medium` 不按 L40 的泛称补齐（该句讲整个奥杜韦文化，不是本件）。
- 已建卡：`04-knowledge/units/works/oldowan-chopper.md`。

### 图1.02（L60，图题 L64，无版权行）

| 字段 | 值 | 依据 |
|---|---|---|
| title | 阿舍利手斧 | L64 |
| date | 公元前 500000–公元前 300000 年间 | L64 |
| medium | null | 图题未标；正文 L44 谈阿舍利工具的材料，未专指本件 |
| collection | null | 未标 |
| format | 手斧 | L64 |
| credit | null | 无版权行（见 defects D6） |
| image_assets | `images/fig-1-02.jpg` | processing manifest |

- `missing_fields`：`medium`、`collection`、`credit`

### 图1.03（L67，图题 L71，版权 L72）

| 字段 | 值 | 依据 |
|---|---|---|
| title | 奥瑞纳Mode4工具 | L71 |
| date | 公元前 37000–公元前 28000 年间 | L71 |
| medium | null | 图题未标；正文 L77 谈奥瑞纳工具的材料，未专指本件 |
| collection | null | 未标 |
| format | Mode 4 工具 | L71 |
| credit | Didier Descouens/Wikimedia Commons | L72 |
| image_assets | `images/fig-1-03.jpg` | processing manifest |

- `missing_fields`：`medium`、`collection`

### 图 1.04（L85，图题 L89，版权 L93）

| 字段 | 值 | 依据 |
|---|---|---|
| title | 绿岩斧，兰代尔派克（Langdale Pike）斧头工场产品。 | L89 |
| date | 公元前 3500–公元前 2100 年间 | L89 |
| medium | 绿岩 | L89 图题明写「绿岩斧」 |
| collection | null | 未标；Portable Antiquities Scheme 为记录计划，不作收藏单位 |
| format | 斧 | L89 |
| credit | Portable Antiquities Scheme, Foreman | L93 |
| image_assets | `images/fig-1-04.jpg` | processing manifest |

- `missing_fields`：`collection`
- 说明：图号写作「图 1.04」带空格，见 defects D7；规范化只在索引层，不改原文。

### 图1.05（L102，图题 L106，版权 L107）

| 字段 | 值 | 依据 |
|---|---|---|
| title | 陶制炊具，早期绳文文化时期 | L106 |
| date | 约公元前 5000 年 | L106「约公元前5000年」，按 §6.6 保留「约」 |
| medium | 陶 | L106 图题明写「陶制」 |
| collection | null | 版权行只署名权利机构，不作收藏根据 |
| format | 炊具 | L106 |
| credit | The Trustees of the British Museum | L107 |
| image_assets | `images/fig-1-05.jpg` | processing manifest |

- `missing_fields`：`creator`、`collection`
- 已建卡：`04-knowledge/units/works/jomon-pottery.md`。

## 三、卡点

1. ~~契约 §6.1 未规定公元前区间的结构化写法~~ —— **已解决**：2026-11-17 回补契约 §6.6「考古学年代」，本表 4 个年代已按原文回填。
2. **`work` 表无图版专用字段**（`plate_no`、`credit`）。建卡时暂以扩展字段写入，是否正式纳入 §7.3 待定。
3. **版权行的证据地位**：按 defects D3，`credit` 只作来源信息，不参与 claim 证据等级；`collection` 不得由版权行反推。
