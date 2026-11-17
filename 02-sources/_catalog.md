# 来源目录

每个来源放在 `02-sources/<doc-id>/`，命名与结构见 `01-domain/naming-conventions.md`。

`02-sources/` 只追加，不改写、不删除原始来源。

## 登记表

| doc_id | 来源名 | 路径 | 类型 | 独立性分组 | 获取方式 | 图片本地化 | 语言 | 状态 | 登记日期 |
|---|---|---|---|---|---|---|---|---|---|
| `prehistory-ch01` | 《第1章 史前时代》（设计史教材章节，MinerU OCR） | `02-sources/prehistory-ch01/` | 二次综述（教材章节） | `g1-设计史-综述教材` | 用户提供本地 Markdown（MinerU 提取），逐行复制为 `full.md` | 6/6 已本地化 | zh | 已登记，未阅读 | 2026-11-17 |
| `design-history-lec01` | 《设计史论·第一讲 AI 时代的设计史论科研基础设施》（课程讲义，MinerU OCR） | `02-sources/design-history-lec01/` | 课程讲义（幻灯片 PDF） | `g2-设计史-课程课件` | 用户提供 PDF + MinerU 云端 API（vlm）重新 OCR，逐字节复制为 `full.md` | 19/19 已在库内 | zh | 已处理并验收（边界测试 5 项判据全 PASS；7 KU / 0 claim / 3 relation / 10 evidence）；预计无后续来源，证据不累积 | 2026-11-17 |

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
