# 来源目录

每个来源放在 `02-sources/<doc-id>/`，命名与结构见 `01-domain/naming-conventions.md`。

`02-sources/` 只追加，不改写、不删除原始来源。

## 登记表

| doc_id | 来源名 | 路径 | 类型 | 独立性分组 | 获取方式 | 图片本地化 | 语言 | 状态 | 登记日期 |
|---|---|---|---|---|---|---|---|---|---|
| `prehistory-ch01` | 《第1章 史前时代》（设计史教材章节，MinerU OCR） | `02-sources/prehistory-ch01/` | 二次综述（教材章节） | `g1-设计史-综述教材` | 用户提供本地 Markdown（MinerU 提取），逐行复制为 `full.md` | 6/6 已本地化 | zh | 已登记，未阅读 | 2026-11-17 |
| `design-history-lec01` | 《设计史论·第一讲 AI 时代的设计史论科研基础设施》（课程讲义，MinerU OCR） | `02-sources/design-history-lec01/` | 课程讲义（幻灯片 PDF） | `g2-设计史-课程课件` | 用户提供 PDF + MinerU 云端 API（vlm）重新 OCR，逐字节复制为 `full.md` | 19/19 已在库内 | zh | 已处理并验收（边界测试 5 项判据全 PASS；7 KU / 0 claim / 3 relation / 10 evidence）；预计无后续来源，证据不累积 | 2026-11-17 |
| `early-civilizations-ch02` | 《第2章 早期文明》（用户提供MinerU Markdown；未附PDF） | `02-sources/early-civilizations-ch02/` | 二次综述（教材章节） | `g1-设计史-综述教材` | 用户提供Markdown，逐字节留存 | 0/11，远程链接未获取 | zh | processed_pending_user_review | 2026-11-20 |


| `web-2026-leakey-foundation-louis-leakey` | 利基基金会《The Leakey Family》之 Louis Leakey 传记摘录 | `02-sources/web-2026-leakey-foundation-louis-leakey/` | institutional_biography_excerpt | `g-web-2026-leakey-foundation-louis-leakey` | 网页定向阅读与短引归档 | 无图 | en | processed_pending_user_review | 2026-12-04 |
| `1964-leakey-tobias-napier-olduvai-homo-citation` | Leakey、Tobias 和 Napier 的1964年奥杜韦论文书目 | `02-sources/1964-leakey-tobias-napier-olduvai-homo-citation/` | article_bibliographic_record | `g-1964-leakey-tobias-napier-olduvai-homo-citation` | 网页定向阅读与短引归档 | 无图 | en | processed_pending_user_review | 2026-12-04 |

| `web-2026-apollo-salgarella-linear-a` | Salgarella《Linear A》书目与摘要摘录 | `02-sources/web-2026-apollo-salgarella-linear-a/` | academic_abstract_excerpt | `g-web-2026-apollo-salgarella-linear-a` | 网页定向阅读与短引归档 | 无图 | en | processed_pending_user_review | 2026-12-04 |
| `web-2026-ashmolean-linear-a-an1938-872` | 阿什莫林博物馆线形文字A石碗残片 AN1938.872 | `02-sources/web-2026-ashmolean-linear-a-an1938-872/` | museum_catalogue_excerpt | `g-web-2026-ashmolean-linear-a-an1938-872` | 网页定向阅读与短引归档 | 无图 | en | processed_pending_user_review | 2026-12-04 |
| `web-2026-cambridge-linear-b-decipherment` | 剑桥大学《The Decipherment of Linear B》摘录 | `02-sources/web-2026-cambridge-linear-b-decipherment/` | research_project_excerpt | `g-web-2026-cambridge-linear-b-decipherment` | 网页定向阅读与短引归档 | 无图 | en | processed_pending_user_review | 2026-12-04 |
| `web-2026-ashmolean-linear-b-an1910-213` | 阿什莫林博物馆线形文字B泥板 AN1910.213 | `02-sources/web-2026-ashmolean-linear-b-an1910-213/` | museum_catalogue_excerpt | `g-web-2026-ashmolean-linear-b-an1910-213` | 网页定向阅读与短引归档 | 无图 | en | processed_pending_user_review | 2026-12-04 |

| `web-2026-va-constantinople-city-guide` | V&A《从君士坦丁堡到伊斯坦布尔》展览导览短引 | `02-sources/web-2026-va-constantinople-city-guide/` | museum_exhibition_excerpt | `g-web-2026-va-constantinople-city-guide` | 网页定向阅读与短引归档 | 无图 | en | processed_pending_user_review | 2026-12-04 |
| `web-2026-seuso-constantinople-dedication` | 匈牙利国家博物馆 Seuso 项目：君士坦丁堡启用纪事摘录 | `02-sources/web-2026-seuso-constantinople-dedication/` | museum_chronology_excerpt | `g-web-2026-seuso-constantinople-dedication` | 网页定向阅读与短引归档 | 无图 | en | processed_pending_user_review | 2026-12-04 |
| `web-2026-unesco-istanbul-historic-areas` | 联合国教科文组织伊斯坦布尔历史区说明摘录 | `02-sources/web-2026-unesco-istanbul-historic-areas/` | world_heritage_record_excerpt | `g-web-2026-unesco-istanbul-historic-areas` | 网页定向阅读与短引归档 | 无图 | en | processed_pending_user_review | 2026-12-04 |

| `web-2026-anthropic-context-windows` | Anthropic《Context windows》技术说明摘录 | `02-sources/web-2026-anthropic-context-windows/` | platform_documentation_excerpt | `g-web-2026-anthropic-context-windows` | 网页定向阅读与短引归档 | 无图 | en | processed_pending_user_review | 2026-12-04 |
| `2024-liu-lost-in-the-middle-abstract` | Liu 等《Lost in the Middle》论文摘要摘录 | `02-sources/2024-liu-lost-in-the-middle-abstract/` | research_abstract_excerpt | `g-2024-liu-lost-in-the-middle-abstract` | 网页定向阅读与短引归档 | 无图 | en | processed_pending_user_review | 2026-12-04 |

| `1965-fagg-taruga-excavation-abstract` | Bernard Fagg《尼日利亚北部诺克文化的放射性碳定年》摘要摘录 | `02-sources/1965-fagg-taruga-excavation-abstract/` | excavation_abstract_excerpt | `g-taruga-excavation-and-reanalysis` | 网页定向阅读与短引归档 | 无图 | en | processed_pending_user_review | 2026-12-04 |
| `2017-fagg-rackham-taruga-reanalysis-abstract` | Fagg Rackham 等《早期西非冶铁：塔鲁加与诺克新研究》摘要摘录 | `02-sources/2017-fagg-rackham-taruga-reanalysis-abstract/` | archaeology_reanalysis_abstract_excerpt | `g-taruga-excavation-and-reanalysis` | 网页定向阅读与短引归档 | 无图 | en | processed_pending_user_review | 2026-12-04 |

## 明细

### prehistory-ch01

| 项 | 值 |
|---|---|
| 来源名 | 《第1章 史前时代》 |
| 路径 | `02-sources/prehistory-ch01/` |
| 正文 | `full.md`（145 行，SHA-256 `304c24d0…ee344`） |
| 书目信息 | `citation.md`（原书书名 / 作者 / 出版信息未知，未推测补全） |
| 指纹与资产 | `manifest.json` |
| 篇幅 | 10113 字 / 63 段 / 6 节 / 6 图（用户口径）；本库按 145 行、6 节、6 图登记 |
| 独立性分组 | `g1-设计史-综述教材` —— 二次综述；参考文献 Honour & Fleming 1995、Ponting 2000、Roberts 1993、Stokstad 1995 若入库，同组，不计独立佐证 |
| 获取方式 | 用户提供 `D:\MinerU_markdown_5第1章史前时代_2122601769166020608.md`；2026-11-17 复制入库；6 处图片链接改为本地相对路径，正文其余未改 |
| 图片本地化状态 | 6/6 已本地化到 `images/`，均为有效 JPEG，尺寸与 SHA-256 见 `manifest.json` |
| 已知缺陷 | `03-processing/prehistory-ch01/defects.md`：跨页截断、无行内引用、孤立版权行等 |
| 图版字段 | `03-processing/prehistory-ch01/figures.md` |
| 证据等级上限 | `source_backed_only`（正文无行内引用标记，仅章节末尾列参考文献） |
| 作废来源 | `D:\5第1章史前时代.md` —— 用户声明作废，不登记、不入库 |

### design-history-lec01

| 项 | 值 |
|---|---|
| 来源名 | 《设计史论·第一讲 AI 时代的设计史论科研基础设施》 |
| 路径 | `02-sources/design-history-lec01/` |
| 原件 | `original.pdf`（25 页，8289546 字节，SHA-256 `ccc38e65…de4b27`） |
| 正文 | `full.md`（680 行，13485 字符，SHA-256 `8a05ee8a…b8de`） |
| 书目信息 | `citation.md`（授课人冯白帆，安徽工程大学·设计学院；课件，无出版信息） |
| 指纹与资产 | `manifest.json` |
| 篇幅 | 25 页幻灯片 / 680 行 / 81 个标题块 / 19 张图片（7 大幅 + 12 小图标） |
| 独立性分组 | `g2-设计史-课程课件` —— 与 `g1` 不同底本、不同体裁；若课件引用 `g1` 同批著作，按实际引用再判，不自动视为独立佐证 |
| 获取方式 | 用户提供微信文件 PDF；2026-11-17 用 MinerU 云端 API（vlm）重新 OCR，`full.md` 与 OCR 输出逐字节一致 |
| 图片本地化状态 | 19/19 均在库内 `images/`，尺寸与 SHA-256 见 `manifest.json` |
| 已知缺陷 | 已登记 D1–D7（`03-processing/design-history-lec01/defects.md`）：模板装饰文字、空标题、多栏乱序、符号丢失、标题层级压平、引号不配对、19 张图版无图题 |
| 证据等级上限 | 单条引文最多 `source_backed_only`；课件观点不得升格为 claim，建卡按「该不该建卡」边界测试另行判断 |

### early-civilizations-ch02

- 来源：《第2章 早期文明》；368行，55634字节。
- 原件：`original.md`；正文：`full.md`；二者SHA-256：`8f7abc673582ede83ea5f8c5a177dc18b8e84ef2eada54f15b621f42c4fd35ec`。原PDF未提供。
- 图片：11个远程URL未本地化；图像本体不作证据。彩图2、3未附。
- 已处理：35个覆盖块、35个语义单元、19个新KU、71条mention、11个deferred候选、36条collected证据；0 claim/0 relation写回。
- 状态：processed_pending_user_review；无孤儿行或重叠行；未做外部验证。
- 缺陷：见`03-processing/early-civilizations-ch02/defects.md`。本章与第一章同组，不互为独立佐证。

### classical-byzantine-ch03

| doc_id | 来源名 | 路径 | 类型 | 独立性分组 | 获取方式 | 图片本地化 | 语言 | 状态 | 登记日期 |
|---|---|---|---|---|---|---|---|---|---|
| `classical-byzantine-ch03` | 《第3章 古典时期和早期拜占庭》 | `02-sources/classical-byzantine-ch03/` | 二次综述（教材章节） | `g1-设计史-综述教材` | 用户提供MinerU Markdown，逐字节留存 | 0/7，未获取 | zh | processed_pending_user_review | 2026-11-20 |

- 原件original.md与正文full.md：252行、34933字节；SHA-256 `90953df09cf2ca6047f58025ad9178c6a5d77a336b414ddc742dc6a999938c07`。
- 30覆盖块、30语义单元、13新KU、91 mention、9 deferred、3 no_delta、17 collected证据；0 claim / 0 relation / 0结构写回。
- 文本覆盖无孤儿、无重叠；图像本体未读；已知问题见处理包defects.md。


## 2026-11-21 视障与残障交互设计文献摄入

| doc_id | 来源名 | 路径 | 类型 | 独立性分组 | 获取方式 | 图片本地化 | 语言 | 状态 | 登记日期 |
|---|---|---|---|---|---|---|---|---|---|
| `undated-chen-smart-interactive-packaging` | 《针对残障人士的智能交互包装设计探索》 | `02-sources/undated-chen-smart-interactive-packaging/` | 研究文章（MinerU解析） | `g-undated-chen-smart-interactive-packaging` | 经用户授权云端转换，本次本地逐字节摄入 | 8/8 已归档 | zh | processed_pending_user_review | 2026-11-21 |
| `2009-wang-accessible-information-platform` | 《视力残障人士信息交互平台》 | `02-sources/2009-wang-accessible-information-platform/` | 研究文章（MinerU解析） | `g-2009-wang-accessible-information-platform` | 经用户授权云端转换，本次本地逐字节摄入 | 6/6 已归档 | zh | processed_pending_user_review | 2026-11-21 |
| `2011-li-eye-controlled-painting` | 《面向残障人士的基于眼动交互的绘画系统》 | `02-sources/2011-li-eye-controlled-painting/` | 研究文章（MinerU解析） | `g-2011-li-eye-controlled-painting` | 经用户授权云端转换，本次本地逐字节摄入 | 12/12 已归档 | zh | processed_pending_user_review | 2026-11-21 |
| `2025-zhang-humanized-interaction-design` | 《基于人性化设计理念的交互创新设计研究》 | `02-sources/2025-zhang-humanized-interaction-design/` | 研究文章（MinerU解析） | `g-2025-zhang-humanized-interaction-design` | 经用户授权云端转换，本次本地逐字节摄入 | 8/8 已归档 | zh | processed_pending_user_review | 2026-11-21 |
| `undated-fang-sensory-compensation-packaging` | 《感官代偿视域下视障群体包装多模态交互设计研究》 | `02-sources/undated-fang-sensory-compensation-packaging/` | 研究文章（MinerU解析） | `g-undated-fang-sensory-compensation-packaging` | 经用户授权云端转换，本次本地逐字节摄入 | 8/8 已归档 | zh | processed_pending_user_review | 2026-11-21 |
| `2017-gu-accessible-living-room-furniture` | 《残障人客厅家具交互设计研究》 | `02-sources/2017-gu-accessible-living-room-furniture/` | 研究文章（MinerU解析） | `g-2017-gu-accessible-living-room-furniture` | 经用户授权云端转换，本次本地逐字节摄入 | 12/12 已归档 | zh | processed_pending_user_review | 2026-11-21 |
| `undated-liu-context-aware-vui-design` | 《基于情境分析的视障人群语音用户界面设计方法研究》 | `02-sources/undated-liu-context-aware-vui-design/` | 研究文章（MinerU解析） | `g-undated-liu-context-aware-vui-design` | 经用户授权云端转换，本次本地逐字节摄入 | 1/1 已归档 | zh | processed_pending_user_review | 2026-11-21 |
| `undated-wang-digital-reading-networks` | 《未见之见：视障者数字阅读界面的网络联结及秩序协商》 | `02-sources/undated-wang-digital-reading-networks/` | 研究文章（MinerU解析） | `g-undated-wang-digital-reading-networks` | 经用户授权云端转换，本次本地逐字节摄入 | 4/4 已归档 | zh | processed_pending_user_review | 2026-11-21 |
| `undated-yang-materializing-morality-apps` | 《道德物化视阈下视障者智能手机应用程序的伦理困境审思》 | `02-sources/undated-yang-materializing-morality-apps/` | 研究文章（MinerU解析） | `g-undated-yang-materializing-morality-apps` | 经用户授权云端转换，本次本地逐字节摄入 | 2/2 已归档 | zh | processed_pending_user_review | 2026-11-21 |
| `undated-wang-color-recognition-interaction` | 《面向视障者的交互设计色彩识别研究》 | `02-sources/undated-wang-color-recognition-interaction/` | 研究文章（MinerU解析） | `g-undated-wang-color-recognition-interaction` | 经用户授权云端转换，本次本地逐字节摄入 | 6/6 已归档 | zh | processed_pending_user_review | 2026-11-21 |

本批记录：`06-runtime/automation/20261121-accessible-design-literature/summary.md`。正文、图片、原PDF指纹见各manifest；共享引用不自动计独立证据。


## 2026-11-22 新来源登记（待完整阅读）

| doc_id | 来源名 | 路径 | 状态 |
|---|---|---|---|
| `undated-li-smart-mobility-review` | 视障人群智能出行产品设计现状及发展趋势_李艳乔 | `02-sources/undated-li-smart-mobility-review/` | registered_pending_reading |
| `undated-chang-sign-language-memory` | 基于卡通动物形象的聋哑儿童手语记忆创新设计研究——以《心育》APP为实践案例_常宝丹 | `02-sources/undated-chang-sign-language-memory/` | registered_pending_reading |
| `undated-liu-multimodal-job-app` | 无障碍设计理念下视障用户求职APP多模态界面构建与实证研究_刘庆立 | `02-sources/undated-liu-multimodal-job-app/` | registered_pending_reading |
| `undated-wan-accessible-taxi-app` | 针对视障人群的打车出行APP设计研究_万金 | `02-sources/undated-wan-accessible-taxi-app/` | registered_pending_reading |


## 2026-11-22 三篇无障碍文献摄入

| doc_id | 来源 | 路径 | 状态 |
|---|---|---|---|
| `undated-hu-low-vision-interactive-guidance` | 低视力人群交互导识设计需求与策略研究 | `02-sources/undated-hu-low-vision-interactive-guidance/` | processed_pending_user_review |
| `2023-sun-context-vui-design` | 基于情境分析的视障者语音用户界面设计方法研究 | `02-sources/2023-sun-context-vui-design/` | processed_pending_user_review |
| `2026-feng-inclusive-hearing-ride-hailing` | 包容性设计视角下听障用户网约车APP界面设计研究 | `02-sources/2026-feng-inclusive-hearing-ride-hailing/` | processed_pending_user_review |


## 2026-11-22 校园与直播来源登记

| doc_id | 路径 | 状态 |
|---|---|---|
| `undated-su-accessible-campus-wayfinding` | `02-sources/undated-su-accessible-campus-wayfinding/` | registered_pending_reading |
| `undated-zhang-accessible-live-streaming` | `02-sources/undated-zhang-accessible-live-streaming/` | registered_pending_reading |


## 2026-11-22 三篇无障碍文献摄入

| doc_id | 来源 | 路径 | 状态 |
|---|---|---|---|
| `undated-su-accessible-campus-wayfinding` | 江苏高校智慧校园导视系统中的信息无障碍设计研究 | `02-sources/undated-su-accessible-campus-wayfinding/` | processed_pending_user_review |
| `undated-zhang-accessible-live-streaming` | 人机融合智能视域下视障用户群体的无障碍直播平台的交互设计 | `02-sources/undated-zhang-accessible-live-streaming/` | processed_pending_user_review |


## 2026-11-22 听障与视觉传播三份来源

| doc_id | 来源 | 路径 | 状态 |
|---|---|---|---|
| `2025-wang-hearing-sensory-compensation` | 面向听障用户的感官代偿交互设计研究 | `02-sources/2025-wang-hearing-sensory-compensation/` | registered_pending_reading |
| `2024-li-hearing-media-representation` | 《中国青年报》媒体矩阵中的听障群体形象研究 | `02-sources/2024-li-hearing-media-representation/` | registered_pending_reading |
| `2026-wang-accessible-visual-communication` | 无障碍视觉传达设计的原则与实践面向特殊群体的信息传播优化策略 | `02-sources/2026-wang-accessible-visual-communication/` | registered_pending_reading |


### 本批处理状态追加

- `2025-wang-hearing-sensory-compensation`：processed_pending_user_review；12个语义单元、7条collected证据，图片缺失未读。
- `2024-li-hearing-media-representation`：processed_pending_user_review；57个语义单元、8条collected证据，图片缺失未读。
- `2026-wang-accessible-visual-communication`：processed_pending_user_review；11个语义单元、6条collected证据，图片缺失未读。


## 2026-11-25 设计史文件夹摄入登记

| doc_id | 来源 | 路径 | 状态 |
|---|---|---|---|
| `design-history-ch04-medieval-europe-islam` | 第4章 中世纪欧洲和伊斯兰世界 | `02-sources/design-history-ch04-medieval-europe-islam/` | registered_pending_reading |
| `design-history-ch05-asia-africa-americas` | 第5章亚洲、非洲和美洲 | `02-sources/design-history-ch05-asia-africa-americas/` | registered_pending_reading |
| `design-history-ch06-renaissance-ottoman` | 第6章 欧洲文艺复兴与奥斯曼帝国 | `02-sources/design-history-ch06-renaissance-ottoman/` | registered_pending_reading |
| `design-history-ch07-cultural-encounters` | 第7章文化的交汇 | `02-sources/design-history-ch07-cultural-encounters/` | registered_pending_reading |
| `design-history-ch08-industrial-revolution` | 第8章 欧洲与美国的工业革命 | `02-sources/design-history-ch08-industrial-revolution/` | registered_pending_reading |
| `design-history-ch09-exhibitions-britain` | 第9章博览会时代：英国 | `02-sources/design-history-ch09-exhibitions-britain/` | registered_pending_reading |
| `design-history-ch10-crafts-arts-movements` | 第10章手工艺理想与艺术运动：英国及其他地区 | `02-sources/design-history-ch10-crafts-arts-movements/` | registered_pending_reading |
| `design-history-ch11-exhibitions-europe` | 第11章 博览会时代：英国之外的欧洲 | `02-sources/design-history-ch11-exhibitions-europe/` | registered_pending_reading |
| `design-history-ch12-art-nouveau-ornament` | 第12章 新艺术和装饰的冲动 | `02-sources/design-history-ch12-art-nouveau-ornament/` | registered_pending_reading |
| `design-history-ch13-united-states` | 第13章美国 | `02-sources/design-history-ch13-united-states/` | registered_pending_reading |
| `design-history-ch14-canada-australia-new-zealand` | 第14章 加拿大、澳大利亚和新西兰 | `02-sources/design-history-ch14-canada-australia-new-zealand/` | registered_pending_reading |
| `design-history-ch15-early-industrialization` | 第15章其他各个地区的初步工业化 | `02-sources/design-history-ch15-early-industrialization/` | registered_pending_reading |
| `design-history-ch16-asia-africa-preindustrial` | 第16章亚非地区及前工业化国家 | `02-sources/design-history-ch16-asia-africa-preindustrial/` | registered_pending_reading |
| `design-history-ch17-modern-design-europe-america` | 第17章 欧美现代设计 | `02-sources/design-history-ch17-modern-design-europe-america/` | registered_pending_reading |
| `design-history-ch18-avant-garde-art-literature` | 第18章 先锋派的艺术与文学 | `02-sources/design-history-ch18-avant-garde-art-literature/` | registered_pending_reading |
| `design-history-ch19-first-world-war` | 第19章第一次世界大战 | `02-sources/design-history-ch19-first-world-war/` | registered_pending_reading |

第3章以同正文版本追加至classical-byzantine-ch03/versions/20261125-local-folder；不新增来源或独立证据组。


### 本批处理状态追加

- `design-history-ch04-medieval-europe-islam`：processed_pending_user_review；15个语义单元、6条collected证据，图片已归档未判读。


### 本批处理状态追加

- `design-history-ch05-asia-africa-americas`：processed_pending_user_review；20个语义单元、8条collected证据，图片已归档未判读。
- `design-history-ch06-renaissance-ottoman`：processed_pending_user_review；46个语义单元、12条collected证据，图片已归档未判读。
- `design-history-ch07-cultural-encounters`：processed_pending_user_review；35个语义单元、11条collected证据，图片已归档未判读。
- `design-history-ch08-industrial-revolution`：processed_pending_user_review；37个语义单元、13条collected证据，图片已归档未判读。
- `design-history-ch09-exhibitions-britain`：processed_pending_user_review；21个语义单元、11条collected证据，图片已归档未判读。


### 本批处理状态追加

- `design-history-ch10-crafts-arts-movements`：processed_pending_user_review；29个语义单元、11条collected证据，图片已归档未判读。
- `design-history-ch11-exhibitions-europe`：processed_pending_user_review；33个语义单元、12条collected证据，图片已归档未判读。
- `design-history-ch12-art-nouveau-ornament`：processed_pending_user_review；42个语义单元、13条collected证据，图片已归档未判读。
- `design-history-ch13-united-states`：processed_pending_user_review；42个语义单元、16条collected证据，图片已归档未判读。
- `design-history-ch14-canada-australia-new-zealand`：processed_pending_user_review；26个语义单元、12条collected证据，图片已归档未判读。
- `design-history-ch15-early-industrialization`：processed_pending_user_review；27个语义单元、11条collected证据，图片已归档未判读。
- `design-history-ch16-asia-africa-preindustrial`：processed_pending_user_review；25个语义单元、13条collected证据，图片已归档未判读。
- `design-history-ch17-modern-design-europe-america`：processed_pending_user_review；49个语义单元、23条collected证据，图片已归档未判读。
- `design-history-ch18-avant-garde-art-literature`：processed_pending_user_review；28个语义单元、18条collected证据，图片已归档未判读。
- `design-history-ch19-first-world-war`：processed_pending_user_review；12个语义单元、11条collected证据，图片已归档未判读。


## 2026-11-25 设计史第二文件夹登记

| doc_id | 来源 | 路径 | 状态 |
|---|---|---|---|
| `design-history-vol2-bibliography` | 参考文献 | `02-sources/design-history-vol2-bibliography/` | registered_pending_reading |
| `design-history-vol2-introduction` | 导论 | `02-sources/design-history-vol2-introduction/` | registered_pending_reading |
| `design-history-vol2-contents` | 目录 | `02-sources/design-history-vol2-contents/` | registered_pending_reading |
| `design-history-ch20-soviet-union` | 第20章苏联 | `02-sources/design-history-ch20-soviet-union/` | registered_pending_reading |
| `design-history-ch21-weimar-germany` | 第21章魏玛德国 | `02-sources/design-history-ch21-weimar-germany/` | registered_pending_reading |
| `design-history-ch22-france` | 第22章法国 | `02-sources/design-history-ch22-france/` | registered_pending_reading |
| `design-history-ch23-britain` | 第23章英国 | `02-sources/design-history-ch23-britain/` | registered_pending_reading |
| `design-history-ch24-western-southern-europe` | 第24章西欧与南欧 | `02-sources/design-history-ch24-western-southern-europe/` | registered_pending_reading |
| `design-history-ch25-central-eastern-europe` | 第25章中欧和东欧 | `02-sources/design-history-ch25-central-eastern-europe/` | registered_pending_reading |
| `design-history-ch26-scandinavia` | 第26章 斯堪的纳维亚 | `02-sources/design-history-ch26-scandinavia/` | registered_pending_reading |
| `design-history-ch27-italy-germany-ussr-portugal` | 第27章意大利、德国、苏联和葡萄牙 | `02-sources/design-history-ch27-italy-germany-ussr-portugal/` | registered_pending_reading |
| `design-history-ch28-united-states` | 第28章美国 | `02-sources/design-history-ch28-united-states/` | registered_pending_reading |
| `design-history-ch29-cuba-mexico-brazil` | 第29章 拉丁美洲：古巴、墨西哥和巴西 | `02-sources/design-history-ch29-cuba-mexico-brazil/` | registered_pending_reading |
| `design-history-ch30-chile-argentina` | 第30章 拉丁美洲：智利、阿根廷 | `02-sources/design-history-ch30-chile-argentina/` | registered_pending_reading |
| `design-history-ch31-canada-australia-new-zealand` | 第31章英联邦国家：加拿大、澳大利亚和新西兰 | `02-sources/design-history-ch31-canada-australia-new-zealand/` | registered_pending_reading |
| `design-history-ch32-near-middle-east` | 第32章 近东及中东地区 | `02-sources/design-history-ch32-near-middle-east/` | registered_pending_reading |
| `design-history-ch33-africa` | 第33章非洲 | `02-sources/design-history-ch33-africa/` | registered_pending_reading |
| `design-history-ch34-india-burma-regions` | 第34章 亚洲：印度、缅甸及其他地区 | `02-sources/design-history-ch34-india-burma-regions/` | registered_pending_reading |
| `design-history-ch35-china-siam` | 第35章亚洲：中国和暹罗 | `02-sources/design-history-ch35-china-siam/` | registered_pending_reading |
| `design-history-ch36-japan` | 第36章亚洲：日本 | `02-sources/design-history-ch36-japan/` | registered_pending_reading |
| `design-history-ch37-second-world-war` | 第37章二战时期 | `02-sources/design-history-ch37-second-world-war/` | registered_pending_reading |


### 本批处理状态追加

- `design-history-vol2-introduction`：processed_pending_user_review；5个语义单元、4条collected证据，图片已归档未判读。
- `design-history-ch20-soviet-union`：processed_pending_user_review；27个语义单元、19条collected证据，图片已归档未判读。
- `design-history-ch21-weimar-germany`：processed_pending_user_review；37个语义单元、23条collected证据，图片已归档未判读。

目录与参考文献两份导航材料已完整阅读，processed_pending_user_review；不新增独立文献知识卡。


### 本批处理状态追加

- `design-history-ch22-france`：processed_pending_user_review；28个语义单元、21条collected证据，图片已归档未判读。


### 本批处理状态追加

- `design-history-ch23-britain`：processed_pending_user_review；33个语义单元、25条collected证据，图片已归档未判读。


### 本批处理状态追加

- `design-history-ch24-western-southern-europe`：processed_pending_user_review；51个语义单元、38条collected证据，图片已归档未判读。


### 本批处理状态追加

- `design-history-ch25-central-eastern-europe`：processed_pending_user_review；51个语义单元、37条collected证据，图片已归档未判读。


### 本批处理状态追加

- `design-history-ch26-scandinavia`：processed_pending_user_review；32个语义单元、29条collected证据，图片已归档未判读。


### 本批处理状态追加

- `design-history-ch27-italy-germany-ussr-portugal`：processed_pending_user_review；43个语义单元、46条collected证据，图片已归档未判读。


### 本批处理状态追加

- `design-history-ch28-united-states`：processed_pending_user_review；67个语义单元、82条collected证据，图片已归档未判读。


### 本批处理状态追加

- `design-history-ch29-cuba-mexico-brazil`：processed_pending_user_review；38个语义单元、36条collected证据，图片已归档未判读。


### 本批处理状态追加

- `design-history-ch30-chile-argentina`：processed_pending_user_review；38个语义单元、44条collected证据，图片已归档未判读。


### 本批处理状态追加

- `design-history-ch31-canada-australia-new-zealand`：processed_pending_user_review；57个语义单元、70条collected证据，图片已归档未判读。


### 本批处理状态追加

- `design-history-ch32-near-middle-east`：processed_pending_user_review；74个语义单元、78条collected证据，图片已归档未判读。


### 本批处理状态追加

- `design-history-ch33-africa`：processed_pending_user_review；37个语义单元、60条collected证据，图片已归档未判读。


### 本批处理状态追加

- `design-history-ch34-india-burma-regions`：processed_pending_user_review；25个语义单元、39条collected证据，图片已归档未判读。


### 本批处理状态追加

- `design-history-ch35-china-siam`：processed_pending_user_review；30个语义单元、48条collected证据，图片已归档未判读。


### 本批处理状态追加

- `design-history-ch36-japan`：processed_pending_user_review；42个语义单元、65条collected证据，图片已归档未判读。


### 本批处理状态追加

- `design-history-ch37-second-world-war`：processed_pending_user_review；69个语义单元、100条collected证据，图片已归档未判读。


## 2026-11-27设计史补充登记与处理

| doc_id | 来源 | 路径 | 状态 |
|---|---|---|---|
| `design-history-supplement-contents` | 《世界设计史》第一卷目录摘录 | `02-sources/design-history-supplement-contents/` | processed_pending_user_review |
| `design-history-supplement-prefaces` | 《世界设计史》主编序与作者序（摘录） | `02-sources/design-history-supplement-prefaces/` | processed_pending_user_review |
| `design-history-supplement-general-introduction` | 《世界设计史》总论（摘录） | `02-sources/design-history-supplement-general-introduction/` | processed_pending_user_review |
| `design-history-supplement-personal-note` | 《世界设计史》个人附记及卷一叙述范围（合并摘录） | `02-sources/design-history-supplement-personal-note/` | processed_pending_user_review |

### web-2026-leakey-foundation-louis-leakey

Louis Leakey 小节的身份、教育和奥杜韦考察段落，网页提取视图L53–64。归档对象为四条短引文。 [查看来源](https://leakeyfoundation.org/about-us/the-leakey-family/)

### 1964-leakey-tobias-napier-olduvai-homo-citation

Paleo Core 书目条目19的题名、作者、卷期页和出版年，著录显示 DOI 10.1038/202007a0。 [查看来源](https://paleocore.org/references/19/)

### web-2026-apollo-salgarella-linear-a

剑桥 Apollo 的 Ester Salgarella 条目，核作者、版本以及摘要L41–45。出版物 DOI 10.1093/acrefore/9780199381135.013.8927。 [查看来源](https://www.repository.cam.ac.uk/items/f50c0df4-f355-4bc0-be2a-8e960b2bb5da)

### web-2026-ashmolean-linear-a-an1938-872

阿什莫林博物馆藏品条目L2–9，仅归档目录编号及对象说明。 [查看来源](https://minoanroom.ashmolean.org/catalogue/1938_872/)

### web-2026-cambridge-linear-b-decipherment

剑桥大学古典学系项目介绍，核对L11及L17–18两处。 [查看来源](https://www.classics.cam.ac.uk/research/projects/mycep/decipherment)

### web-2026-ashmolean-linear-b-an1910-213

阿什莫林博物馆藏品条目L2–9，仅归档馆藏编号、断代、材料和内容描述。 [查看来源](https://minoanroom.ashmolean.org/catalogue/1910_213/)

### web-2026-va-constantinople-city-guide

维多利亚与阿尔伯特博物馆展览导览的城市命名与导言，核对网页L28–35。 [来源](https://www.vam.ac.uk/info/constantinople-to-istanbul-one-city-two-empires-large-print-guide)

### web-2026-seuso-constantinople-dedication

博物馆项目《Foundation of Constantinople》网页L25–30，核对纪事与历史城市名称。 [来源](https://seuso.mnm.hu/en/the-seuso-treasuer/chronology/foundation-constantinople)

### web-2026-unesco-istanbul-historic-areas

世界遗产条目356的英文短说明，核对地理位置和两处纪念性遗存，网页L2–6。原说明标注 CC BY-SA IGO 3.0。 [来源](https://whc.unesco.org/en/list/356/)

### web-2026-anthropic-context-windows

官方文档关于对话历史与输出的L89–95及令牌计量的L113–118，按访问当日短引归档。 [来源](https://platform.claude.com/docs/en/build-with-claude/context-windows)

### 2024-liu-lost-in-the-middle-abstract

ACL Anthology 书目和原论文摘要L57–60。发表于 TACL 12（2024），157–173页，DOI 10.1162/tacl_a_00638。 [来源](https://aclanthology.org/2024.tacl-1.9/)

### 1965-fagg-taruga-excavation-abstract

Nature 原发掘作者论文摘要L30–32。书目信息为 Nature 205（1965），212页，DOI 10.1038/205212a0。 [来源](https://www.nature.com/articles/205212a0)

### 2017-fagg-rackham-taruga-reanalysis-abstract

官方出版页摘要L39–43。African Archaeological Review 34（2017），321–343页，DOI 10.1007/s10437-017-9262-2。 [来源](https://link.springer.com/article/10.1007/s10437-017-9262-2)
