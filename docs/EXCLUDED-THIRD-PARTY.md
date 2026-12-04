# 排除的第三方版权材料

> 以下材料因第三方版权原因**不进版本控制**，仅在本机留存。
> 第一批材料于 2026-11-17 从历史中移除。2026-12-04 批次的第三方原件在首次纳入版本控制前排除。文件均在本机保留。

## 一、排除清单

| 路径 | 内容 | 原因 |
|---|---|---|
| `02-sources/design-history-lec01/original.pdf` | 《设计史论·第一讲》课程讲义原件，8289546 字节 | 第三方课程讲义，版权归讲者 / 机构；本地留存用于溯源与重新 OCR，不随仓库分发 |
| `docs/references/知识元分析/`（整目录 40 个文件＝39 个外部参照文件＋本库 `README.md`） | 老师提供的知识元分析包（`INFO-KU/`、`PNP-KU/`） | 第三方材料，仅作格式对照与校验压测；不是来源、不摄入、不建卡（见该目录 `README.md`） |

`original.pdf` 的 SHA-256：

```text
ccc38e65f4cff93f6939938d974ed7f6729e93fae50ca7f52e8c7806f2de4b27
```

来源：`02-sources/design-history-lec01/manifest.json` 的 `original_sha256` 与 `original_bytes`（8289546）。

第一批所保留的来源正文和配图包括 `02-sources/prehistory-ch01/` 的 `full.md` 与 6 张图、`02-sources/design-history-lec01/full.md`。

## 二、后果（有意为之，不是仓库损坏）

克隆本仓库后：

1. **机械校验不会因此判失败**——这点必须说清，免得误判。`write_health.py` 与 `audit_repo.py` 校验的是 `full.md` 的 SHA-256 与 `manifest.json` 的 `body_sha256` 是否一致；`full.md` 在仓库内，所以该来源仍计为「已登记」。`audit_repo` 的 `source_refs` 检查同样只指向 `full.md`。
2. **`audit_repo` 会将缺件汇总为 warning，不阻断**：来源的 `manifest.json` 声明了 `original_sha256` 与 `original_file` 时，审计会检查该归档路径。消息会点名这是第三方材料的有意排除并指回本文件；退出码仍为 0，缺件计入 warning 汇总，不进入 `blocking` 判定。
3. **缺件与坏件分开判**：文件**在**但 SHA-256 与 manifest 不符，是 `blocking`——原件被替换或损坏意味着证据链已断，不能只给 warning。本机（原件在位且哈希相符）不产生任何 warning 噪声。
4. **能力缺口仍在**：没有原件就无法重新 OCR 复现 `full.md`，`citation.md` 中关于原件的外传记录也无法就地对原件复核。

## 三、恢复方法

- 原件：按清单放回原路径。第一批课程讲义按上文核对 SHA-256，其余文件以相应来源或补充材料记录中的 SHA-256 为准（如有）。
- 参照包：整目录放回 `docs/references/知识元分析/`。

上述路径均由 `.gitignore` 覆盖。

## 四、2026-12-04 追加清单

本批只在本机保留 14 份第三方 PDF（含后补章节原件）和 67 份原始 Markdown 输入（含 OCR 转换稿及归档版本）。用于检索、引用和校验的 `full.md`、配图与溯源记录随库保留。

### PDF 原件（14 份）

- `02-sources/2009-wang-accessible-information-platform/original.pdf`
- `02-sources/2011-li-eye-controlled-painting/original.pdf`
- `02-sources/2017-gu-accessible-living-room-furniture/original.pdf`
- `02-sources/2025-zhang-humanized-interaction-design/original.pdf`
- `02-sources/design-history-ch26-scandinavia/original-chapter-supplement-20261126.pdf`
- `02-sources/design-history-ch36-japan/original-chapter-supplement-20261126.pdf`
- `02-sources/design-history-ch37-second-world-war/original-chapter-supplement-20261126.pdf`
- `02-sources/design-history-vol2-introduction/original-chapter-supplement-20261126.pdf`
- `02-sources/undated-chen-smart-interactive-packaging/original.pdf`
- `02-sources/undated-fang-sensory-compensation-packaging/original.pdf`
- `02-sources/undated-liu-context-aware-vui-design/original.pdf`
- `02-sources/undated-wang-color-recognition-interaction/original.pdf`
- `02-sources/undated-wang-digital-reading-networks/original.pdf`
- `02-sources/undated-yang-materializing-morality-apps/original.pdf`

### 原始 Markdown 输入（67 份）

- `02-sources/2009-wang-accessible-information-platform/original.md`
- `02-sources/2011-li-eye-controlled-painting/original.md`
- `02-sources/2017-gu-accessible-living-room-furniture/original.md`
- `02-sources/2023-sun-context-vui-design/original.md`
- `02-sources/2024-li-hearing-media-representation/original.md`
- `02-sources/2025-wang-hearing-sensory-compensation/original.md`
- `02-sources/2025-zhang-humanized-interaction-design/original.md`
- `02-sources/2026-feng-inclusive-hearing-ride-hailing/original.md`
- `02-sources/2026-wang-accessible-visual-communication/original.md`
- `02-sources/classical-byzantine-ch03/original.md`
- `02-sources/classical-byzantine-ch03/versions/20261125-local-folder/original.md`
- `02-sources/design-history-ch04-medieval-europe-islam/original.md`
- `02-sources/design-history-ch05-asia-africa-americas/original.md`
- `02-sources/design-history-ch06-renaissance-ottoman/original.md`
- `02-sources/design-history-ch07-cultural-encounters/original.md`
- `02-sources/design-history-ch08-industrial-revolution/original.md`
- `02-sources/design-history-ch09-exhibitions-britain/original.md`
- `02-sources/design-history-ch10-crafts-arts-movements/original.md`
- `02-sources/design-history-ch11-exhibitions-europe/original.md`
- `02-sources/design-history-ch12-art-nouveau-ornament/original.md`
- `02-sources/design-history-ch13-united-states/original.md`
- `02-sources/design-history-ch14-canada-australia-new-zealand/original.md`
- `02-sources/design-history-ch15-early-industrialization/original.md`
- `02-sources/design-history-ch16-asia-africa-preindustrial/original.md`
- `02-sources/design-history-ch17-modern-design-europe-america/original.md`
- `02-sources/design-history-ch18-avant-garde-art-literature/original.md`
- `02-sources/design-history-ch19-first-world-war/original.md`
- `02-sources/design-history-ch20-soviet-union/original.md`
- `02-sources/design-history-ch21-weimar-germany/original.md`
- `02-sources/design-history-ch22-france/original.md`
- `02-sources/design-history-ch23-britain/original.md`
- `02-sources/design-history-ch24-western-southern-europe/original.md`
- `02-sources/design-history-ch25-central-eastern-europe/original.md`
- `02-sources/design-history-ch26-scandinavia/original.md`
- `02-sources/design-history-ch27-italy-germany-ussr-portugal/original.md`
- `02-sources/design-history-ch28-united-states/original.md`
- `02-sources/design-history-ch29-cuba-mexico-brazil/original.md`
- `02-sources/design-history-ch30-chile-argentina/original.md`
- `02-sources/design-history-ch31-canada-australia-new-zealand/original.md`
- `02-sources/design-history-ch32-near-middle-east/original.md`
- `02-sources/design-history-ch33-africa/original.md`
- `02-sources/design-history-ch34-india-burma-regions/original.md`
- `02-sources/design-history-ch35-china-siam/original.md`
- `02-sources/design-history-ch36-japan/original.md`
- `02-sources/design-history-ch37-second-world-war/original.md`
- `02-sources/design-history-supplement-contents/original.md`
- `02-sources/design-history-supplement-general-introduction/original.md`
- `02-sources/design-history-supplement-personal-note/original.md`
- `02-sources/design-history-supplement-prefaces/original.md`
- `02-sources/design-history-vol2-bibliography/original.md`
- `02-sources/design-history-vol2-contents/original.md`
- `02-sources/design-history-vol2-introduction/original.md`
- `02-sources/early-civilizations-ch02/original.md`
- `02-sources/undated-chang-sign-language-memory/original.md`
- `02-sources/undated-chen-smart-interactive-packaging/original.md`
- `02-sources/undated-fang-sensory-compensation-packaging/original.md`
- `02-sources/undated-hu-low-vision-interactive-guidance/original.md`
- `02-sources/undated-li-smart-mobility-review/original.md`
- `02-sources/undated-liu-context-aware-vui-design/original.md`
- `02-sources/undated-liu-multimodal-job-app/original.md`
- `02-sources/undated-liu-multimodal-job-app/versions/20261122-wechat-markdown/original.md`
- `02-sources/undated-su-accessible-campus-wayfinding/original.md`
- `02-sources/undated-wan-accessible-taxi-app/original.md`
- `02-sources/undated-wang-color-recognition-interaction/original.md`
- `02-sources/undated-wang-digital-reading-networks/original.md`
- `02-sources/undated-yang-materializing-morality-apps/original.md`
- `02-sources/undated-zhang-accessible-live-streaming/original.md`
