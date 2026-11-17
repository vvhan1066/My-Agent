#!/usr/bin/env python3
"""生成 06-runtime/state/current-health.json（Step 3 最小版：只做来源计数）。

来源计数口径（写死在本文件，不由外部配置覆盖）：

1. 一个目录要计入「已登记来源」，必须同时满足三条：
   a. `02-sources/_catalog.md` 的登记表里有该 doc-id 的登记行；
   b. 该目录下有 `manifest.json`；
   c. `full.md`（或 manifest 指定的 canonical_body）的 SHA-256 与
      manifest 的 `body_sha256` 完全一致。
2. 只有目录、不满足上述任一条件的，单列为「未登记/未校验目录」，
   不计入来源数。
3. 同时输出「独立组数量」。来源数不等于独立证据数：
   同一独立性分组下的多个章节不构成相互独立的佐证。

本版只统计来源；知识规模是文件级计数（KU 文件数、claim / relation id 数、
evidence 行数），不代表已验证知识，也不参与任何真伪判定。

派生回写两段式：默认只**报告**与现有快照的差异，不写盘（退出码 0＝无差异，
1＝有差异）；加 `--fix` 才写回。`generated_at` 不参与差异比较，否则每次运行都会「有差异」。

用法：
    python scripts/write_health.py [--root .] [--out PATH] [--fix]

本脚本不选择 KU 类型、不裁决 claim 真伪、不提升验证状态。
"""

from __future__ import annotations

import argparse
import datetime as _dt
import hashlib
import json
import pathlib
import re

SCHEMA = "current-health/v1"
GENERATOR = "scripts/write_health.py"
SOURCE_ROOT = "02-sources"
CATALOG = "02-sources/_catalog.md"
DEFAULT_OUT = "06-runtime/state/current-health.json"
NOTE_INDEPENDENCE = "来源数不等于独立证据数，同组多章节不构成独立佐证。"


def sha256_file(path: pathlib.Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        for chunk in iter(lambda: handle.read(1 << 20), b""):
            digest.update(chunk)
    return digest.hexdigest()


def registered_doc_ids(catalog: pathlib.Path) -> set[str]:
    """从 _catalog.md 登记表第一列提取 doc-id（反引号包裹）。"""
    if not catalog.exists():
        return set()
    ids: set[str] = set()
    for line in catalog.read_text(encoding="utf-8").splitlines():
        if not line.lstrip().startswith("|"):
            continue
        first = line.strip().strip("|").split("|")[0].strip()
        match = re.fullmatch(r"`([a-z0-9][a-z0-9-]*)`", first)
        if match:
            ids.add(match.group(1))
    return ids


def inspect_source(directory: pathlib.Path, catalog_ids: set[str]) -> dict:
    doc_id = directory.name
    reasons: list[str] = []
    entry: dict = {"doc_id": doc_id, "path": directory.as_posix()}

    if doc_id not in catalog_ids:
        reasons.append("_catalog.md 无该 doc-id 的登记行")

    manifest_path = directory / "manifest.json"
    manifest: dict | None = None
    if not manifest_path.exists():
        reasons.append("缺 manifest.json")
    else:
        try:
            manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
        except (OSError, json.JSONDecodeError) as exc:
            reasons.append(f"manifest.json 无法解析: {exc}")

    if manifest is not None:
        body_name = str(manifest.get("canonical_body") or "full.md")
        body_path = directory / body_name
        if not body_path.exists():
            reasons.append(f"缺正文本体 {body_name}")
        else:
            actual = sha256_file(body_path)
            expected = str(manifest.get("body_sha256") or "")
            entry["body"] = body_name
            entry["body_sha256"] = actual
            if not expected:
                reasons.append("manifest 未记录 body_sha256")
            elif actual != expected:
                reasons.append("full.md SHA-256 与 manifest 不一致")
        entry["independence_group"] = manifest.get("independence_group")

    entry["registered"] = not reasons
    if reasons:
        entry["reasons"] = reasons
    return entry


def count_knowledge(root: pathlib.Path) -> dict:
    units_dir = root / "04-knowledge/units"
    units = len(list(units_dir.rglob("*.md"))) if units_dir.exists() else 0

    def count_ids(path: pathlib.Path, prefix: str) -> int:
        if not path.exists():
            return 0
        return len(re.findall(rf"\b{prefix}-\d{{8}}-\d{{3}}\b", path.read_text(encoding="utf-8")))

    evidence_dir = root / "04-knowledge/quality/evidence"
    evidence = 0
    if evidence_dir.exists():
        for part in evidence_dir.glob("*.jsonl"):
            evidence += sum(1 for line in part.read_text(encoding="utf-8").splitlines()
                            if line.strip())

    return {
        "note": "文件级计数，不代表已验证知识，不参与真伪判定。",
        "units": units,
        "claims": count_ids(root / "04-knowledge/quality/claim-registry.yml", "clm"),
        "relations": count_ids(root / "04-knowledge/quality/relations.yml", "rel"),
        "evidence": evidence,
    }


def build(root: pathlib.Path) -> dict:
    source_root = root / SOURCE_ROOT
    catalog_ids = registered_doc_ids(root / CATALOG)

    registered: list[dict] = []
    unregistered: list[dict] = []
    if source_root.exists():
        for directory in sorted(p for p in source_root.iterdir() if p.is_dir()):
            entry = inspect_source(directory, catalog_ids)
            entry["path"] = directory.relative_to(root).as_posix()
            (registered if entry["registered"] else unregistered).append(entry)

    groups: dict[str, list[str]] = {}
    for entry in registered:
        group = str(entry.get("independence_group") or "ungrouped")
        groups.setdefault(group, []).append(entry["doc_id"])

    return {
        "schema": SCHEMA,
        "generator": GENERATOR,
        "generated_at": _dt.datetime.now(_dt.timezone.utc).isoformat(timespec="seconds"),
        "rule": {
            "counted_as_registered": [
                "_catalog.md 有该 doc-id 的登记行",
                "该目录存在 manifest.json",
                "full.md 的 SHA-256 与 manifest 的 body_sha256 一致",
            ],
            "not_counted": "只有目录但不满足上述任一条的，列为未登记/未校验目录",
            "note": NOTE_INDEPENDENCE,
        },
        "sources": {
            "count": len(registered),
            "registered": registered,
            "unregistered_dirs": unregistered,
            "unregistered_count": len(unregistered),
            "total_dirs": len(registered) + len(unregistered),
        },
        "independent_groups": {
            "count": len(groups),
            "groups": [{"id": key, "doc_ids": value} for key, value in sorted(groups.items())],
            "note": NOTE_INDEPENDENCE,
        },
        "knowledge": count_knowledge(root),
    }


def _canonical(payload: dict) -> dict:
    """去掉每次都会变的 `generated_at`，只比内容。"""
    data = dict(payload)
    data.pop("generated_at", None)
    return data


def diff_payload(old: dict, new: dict) -> list[str]:
    """按顶层键比较，返回差异描述（机械比较，不解释差异含义）。"""
    diffs: list[str] = []
    for key in sorted(set(old) | set(new)):
        if old.get(key) != new.get(key):
            diffs.append(key)
    return diffs


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", type=pathlib.Path, default=pathlib.Path("."))
    parser.add_argument("--out", type=pathlib.Path, default=None)
    parser.add_argument("--fix", action="store_true",
                        help="写回快照；不带此参数只报告差异，不写盘")
    args = parser.parse_args(argv)

    root = args.root.resolve()
    out = args.out or (root / DEFAULT_OUT)
    payload = build(root)

    existing: dict | None = None
    if out.exists():
        try:
            existing = json.loads(out.read_text(encoding="utf-8"))
        except (OSError, json.JSONDecodeError) as exc:
            print(f"[FAIL] 现有快照无法解析: {exc}")
            return 1

    if existing is None:
        diffs = ["（文件不存在）"]
    else:
        diffs = diff_payload(_canonical(existing), _canonical(payload))

    sources = payload["sources"]
    groups = payload["independent_groups"]
    knowledge = payload["knowledge"]
    print(f"快照: {out}")
    print(f"已登记来源: {sources['count']}（目录总数 {sources['total_dirs']}，"
          f"未登记/未校验 {sources['unregistered_count']}）")
    print(f"独立组: {groups['count']} {[g['id'] for g in groups['groups']]}")
    print(f"知识（文件级计数）: {knowledge['units']} KU / "
          f"{knowledge['claims']} claim / {knowledge['relations']} relation / "
          f"{knowledge['evidence']} evidence")
    print(NOTE_INDEPENDENCE)

    if not diffs:
        print("[OK] 快照与磁盘事实一致，未写盘")
        return 0

    print(f"[DIFF] 与现有快照不一致的顶层字段: {diffs}")
    if not args.fix:
        print("      未写盘。确认后加 --fix 写回。")
        return 1

    out.parent.mkdir(parents=True, exist_ok=True)
    text = json.dumps(payload, ensure_ascii=False, indent=2) + "\n"
    tmp = out.with_name(out.name + ".tmp")
    tmp.write_text(text, encoding="utf-8", newline="\n")
    tmp.replace(out)
    print(f"[FIXED] 已写回 {out}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
