# 排除的第三方版权材料

> 以下材料因第三方版权原因**不进版本控制**，仅在本机留存。
> 排除动作于 2026-11-17 通过重写历史完成：任何提交中都不存在这些路径，工作区文件仍在本地。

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

其余材料全部保留在仓库内，包括 `02-sources/prehistory-ch01/` 的 `full.md` 与 6 张图、`02-sources/design-history-lec01/full.md`。

## 二、后果（有意为之，不是仓库损坏）

克隆本仓库后：

1. **机械校验不会因此判失败**——这点必须说清，免得误判。`write_health.py` 与 `audit_repo.py` 校验的是 `full.md` 的 SHA-256 与 `manifest.json` 的 `body_sha256` 是否一致；`full.md` 在仓库内，所以该来源仍计为「已登记」。`audit_repo` 的 `source_refs` 检查同样只指向 `full.md`。
2. **`audit_repo` 会报一条 warning 级缺件提示，不阻断**：该来源的 `manifest.json` 声明了 `original_sha256` 与 `original_file`，但原件不随仓库提供。消息会点名这是第三方材料的有意排除并指回本文件；退出码仍为 0，缺件计入 warning 汇总，不进入 `blocking` 判定。
3. **缺件与坏件分开判**：文件**在**但 SHA-256 与 manifest 不符，是 `blocking`——原件被替换或损坏意味着证据链已断，不能只给 warning。本机（原件在位且哈希相符）不产生任何 warning 噪声。
4. **能力缺口仍在**：没有原件就无法重新 OCR 复现 `full.md`，`citation.md` 中关于原件的外传记录也无法就地对原件复核。

## 三、恢复方法

- 原件：放回 `02-sources/design-history-lec01/original.pdf`，核对 SHA-256 是否为上值。
- 参照包：整目录放回 `docs/references/知识元分析/`。

两条路径都已在 `.gitignore` 中，放回后不会被重新纳入版本控制。
