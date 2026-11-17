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

1. **机械校验不会因此变红**——这点必须说清，免得误判。`write_health.py` 与 `audit_repo.py` 校验的是 `full.md` 的 SHA-256 与 `manifest.json` 的 `body_sha256` 是否一致；`full.md` 在仓库内，所以该来源仍计为「已登记」。`audit_repo` 的 `source_refs` 检查同样只指向 `full.md`。
2. **但能力确有缺口**：没有原件就无法重新 OCR 复现 `full.md`，无法核对 `original_sha256`；`citation.md` 中关于原件的外传记录也无法就地对原件复核。
3. 因此「克隆后 `audit_repo` 报设计史论来源缺原件」**当前不会发生**——脚本还没有这条检查。若需要「原件缺失即被判出来」，应在 `audit_repo` 增加一条 `original_sha256` 存在性检查（建议作为 `warning` 而非 `blocking`，否则干净克隆会恒红）。本轮未做，登记在案。

## 三、恢复方法

- 原件：放回 `02-sources/design-history-lec01/original.pdf`，核对 SHA-256 是否为上值。
- 参照包：整目录放回 `docs/references/知识元分析/`。

两条路径都已在 `.gitignore` 中，放回后不会被重新纳入版本控制。
