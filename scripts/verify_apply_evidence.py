#!/usr/bin/env python3
"""evidence 写回器：预检 → dry-run → 原子 apply（含失败回滚）。

**只做机械检查**：9 字段合法性、`quote` 是否为 `location` 覆盖行的逐字子串、
状态迁移是否合法、change-set 是否已批准、id 是否冲突、引用是否可解析。
**不判断**证据是否支持断言、不评价证据强弱——那属于语义审。

change-set 格式（手工撰写、用户批准后才可 apply）：

```json
{
  "changeset_id": "cs-20261118-001",
  "approved": true,
  "approved_by": "user",
  "approved_at": "2026-11-18",
  "reviewer": "agent",
  "staged_file": "03-processing/<doc>/evidence-staged.jsonl",
  "target_file": "04-knowledge/quality/evidence/<doc>.jsonl",
  "log_defaults": {"claim_scope": "single_source",
                   "verification_level": "source_backed_only"},
  "log_targets": {"ev-20261118-001": "ku-term-x / rel-20261118-001"}
}
```

`log_targets` 必须覆盖每条证据：日志行的 `target` 列是语义判断结果，
脚本不猜，缺映射即判失败。

硬规则（K11）：写回证据与追加日志行在**同一事务**内完成，
证据写了、日志没写，等同未完成。日志行同时是 `verify` 写回留痕。

用法：
    python scripts/verify_apply_evidence.py <changeset.json> [--root .] [--apply]

退出码：0＝预检通过（dry-run）或写回成功；1＝预检失败，未写盘；
2＝用法错误；3＝写盘中途失败，已回滚。
"""

from __future__ import annotations

import argparse
import datetime as _dt
import json
import os
import pathlib
import re
import sys

import yaml

REQUIRED_FIELDS = [
    "evidence_id", "claim_id", "source_ref", "location", "quote",
    "interpretation", "status", "collected_at", "collected_by",
]
EVIDENCE_ID = re.compile(r"^ev-\d{8}-\d{3}$")
DATE = re.compile(r"^\d{4}-\d{2}-\d{2}$")
ALLOWED_TRANSITIONS = {("collected", "applied")}
LOG_HEADER_MARK = "evidence_id"


def _read_jsonl(path: pathlib.Path) -> tuple[list[dict], list[str]]:
    records: list[dict] = []
    errors: list[str] = []
    for lineno, raw in enumerate(path.read_text(encoding="utf-8").splitlines(), 1):
        if not raw.strip():
            continue
        try:
            record = json.loads(raw)
        except json.JSONDecodeError as exc:
            errors.append(f"{path.name}:{lineno} 解析失败: {exc}")
            continue
        if not isinstance(record, dict):
            errors.append(f"{path.name}:{lineno} 不是 JSON 对象")
            continue
        records.append(record)
    return records, errors


def _claim_ids(root: pathlib.Path) -> set[str]:
    path = root / "04-knowledge" / "quality" / "claim-registry.yml"
    if not path.exists():
        return set()
    data = yaml.safe_load(path.read_text(encoding="utf-8")) or {}
    return {str(claim.get("id")) for claim in (data.get("claims") or [])}


def append_log_rows(text: str, rows: list[str]) -> str:
    """把日志行插到「带 evidence_id 的表」的最后一行之后。"""
    lines = text.splitlines()
    for index, line in enumerate(lines):
        if line.lstrip().startswith("|") and LOG_HEADER_MARK in line:
            cursor = index + 2  # 跳过分隔行
            while cursor < len(lines) and lines[cursor].lstrip().startswith("|"):
                cursor += 1
            lines[cursor:cursor] = rows
            return "\n".join(lines).rstrip("\n") + "\n"
    raise ValueError("verification-log.md 中找不到带 evidence_id 的表格")


def _load_changeset(path: pathlib.Path) -> tuple[dict | None, str]:
    if not path.exists():
        return None, f"change-set 不存在: {path}"
    try:
        data = json.loads(path.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as exc:
        return None, f"change-set 无法解析: {exc}"
    if not isinstance(data, dict):
        return None, "change-set 顶层必须是对象"
    return data, ""


def evaluate(root: pathlib.Path, changeset_path: pathlib.Path) -> tuple[list[tuple[str, bool, str]], dict]:
    results: list[tuple[str, bool, str]] = []

    def emit(name: str, ok: bool, detail: str = "") -> None:
        results.append((name, bool(ok), detail))

    changeset, error = _load_changeset(changeset_path)
    if changeset is None:
        emit("change-set 可解析", False, error)
        return results, {}

    problems: list[str] = []
    if not str(changeset.get("changeset_id") or "").strip():
        problems.append("缺 changeset_id")
    if changeset.get("approved") is not True:
        problems.append("approved 不是 true")
    if not str(changeset.get("approved_by") or "").strip():
        problems.append("缺 approved_by")
    if not DATE.match(str(changeset.get("approved_at") or "")):
        problems.append("approved_at 不是 YYYY-MM-DD")
    defaults = changeset.get("log_defaults") or {}
    for key in ("claim_scope", "verification_level"):
        if not str(defaults.get(key) or "").strip():
            problems.append(f"缺 log_defaults.{key}")
    if not str(changeset.get("staged_file") or "").strip():
        problems.append("缺 staged_file")
    if not str(changeset.get("target_file") or "").strip():
        problems.append("缺 target_file")
    emit("change-set 已批准且字段齐全", not problems, "; ".join(problems))

    reviewer = str(changeset.get("reviewer") or "agent")
    staged_path = root / str(changeset.get("staged_file") or "")
    target_path = root / str(changeset.get("target_file") or "")
    log_path = root / "04-knowledge" / "quality" / "verification-log.md"

    if not staged_path.exists():
        emit("staged_file 存在", False, str(staged_path))
        return results, {}
    emit("staged_file 存在", True)

    records, parse_errors = _read_jsonl(staged_path)
    emit("staged evidence 每行可解析", not parse_errors, "; ".join(parse_errors))

    missing = [f"{rec.get('evidence_id') or '<无 id>'}: {[k for k in REQUIRED_FIELDS if k not in rec]}"
               for rec in records if any(k not in rec for k in REQUIRED_FIELDS)]
    emit("evidence 9 字段齐全", not missing, f"缺字段: {missing}")

    bad_ids = [str(rec.get("evidence_id")) for rec in records
               if not EVIDENCE_ID.match(str(rec.get("evidence_id") or ""))]
    dup_staged = sorted({eid for eid in (str(r.get("evidence_id")) for r in records)
                         if [str(x.get("evidence_id")) for x in records].count(eid) > 1})
    emit("evidence_id 格式合法且批次内不重复", not bad_ids and not dup_staged,
         f"非法: {bad_ids} 重复: {dup_staged}")

    bad_status = [f"{rec.get('evidence_id')}: {rec.get('status')}" for rec in records
                  if rec.get("status") != "collected"]
    emit("状态迁移合法（只允许 collected → applied）", not bad_status,
         f"非法起始状态: {bad_status}")

    missing_sources = [f"{rec.get('evidence_id')}: {rec.get('source_ref')}" for rec in records
                       if not (root / str(rec.get("source_ref") or "").split("#", 1)[0]).exists()]
    emit("source_ref 指向的文件存在", not missing_sources, f"缺失: {missing_sources}")

    bad_locations: list[str] = []
    bad_quotes: list[str] = []
    for rec in records:
        loc = rec.get("location") or {}
        start, end = loc.get("start"), loc.get("end")
        eid = rec.get("evidence_id")
        if not (isinstance(start, int) and isinstance(end, int) and 1 <= start <= end):
            bad_locations.append(f"{eid}: {loc}")
            continue
        source = root / str(rec.get("source_ref") or "").split("#", 1)[0]
        if not source.exists():
            continue
        lines = source.read_text(encoding="utf-8").splitlines()
        if end > len(lines):
            bad_locations.append(f"{eid}: end {end} > 文件行数 {len(lines)}")
            continue
        covered = "\n".join(lines[start - 1:end])
        quote = str(rec.get("quote") or "")
        if not quote or quote not in covered:
            bad_quotes.append(f"{eid}: quote 不是 L{start}-L{end} 的逐字子串")
    emit("location 合法", not bad_locations, f"非法: {bad_locations}")
    emit("quote 是覆盖行的逐字子串", not bad_quotes, f"不符: {bad_quotes}")

    claims = _claim_ids(root)
    dangling_claims = [f"{rec.get('evidence_id')}: {rec.get('claim_id')}" for rec in records
                       if rec.get("claim_id") and str(rec["claim_id"]) not in claims]
    emit("claim_id 可解析", not dangling_claims, f"悬空: {dangling_claims}")

    existing_ids: set[str] = set()
    if target_path.exists():
        existing, target_errors = _read_jsonl(target_path)
        emit("target_file 可解析", not target_errors, "; ".join(target_errors))
        existing_ids = {str(rec.get("evidence_id")) for rec in existing}
    collisions = sorted({str(rec.get("evidence_id")) for rec in records} & existing_ids)
    emit("evidence_id 不与目标文件重复", not collisions, f"冲突: {collisions}")

    log_targets = {str(k): str(v) for k, v in (changeset.get("log_targets") or {}).items()}
    unmapped = [str(rec.get("evidence_id")) for rec in records
                if not log_targets.get(str(rec.get("evidence_id")), "").strip()]
    emit("每条证据都有日志 target 映射", not unmapped, f"缺映射: {unmapped}")

    if not log_path.exists():
        emit("verification-log.md 存在", False, str(log_path))
        return results, {}

    failures = [name for name, ok, _ in results if not ok]
    if failures:
        return results, {}

    # —— 构造写回内容（尚未落盘）——
    new_target_text = ""
    if target_path.exists():
        new_target_text = target_path.read_text(encoding="utf-8")
        if new_target_text and not new_target_text.endswith("\n"):
            new_target_text += "\n"
    for rec in records:
        applied = dict(rec)
        applied["status"] = "applied"
        new_target_text += json.dumps(applied, ensure_ascii=False) + "\n"

    log_rows = []
    for rec in records:
        eid = str(rec["evidence_id"])
        log_rows.append(
            f"| {changeset['approved_at']} | {eid} | {log_targets[eid]} | "
            f"{defaults['claim_scope']} | {defaults['verification_level']} | applied | "
            f"{reviewer} | {changeset['target_file']} |")
    log_text = append_log_rows(log_path.read_text(encoding="utf-8"), log_rows)

    plan = {
        "records": records,
        "log_rows": log_rows,
        "changes": {target_path: new_target_text, log_path: log_text},
    }
    return results, plan


def commit(changes: dict[pathlib.Path, str], replace=os.replace) -> None:
    """先备份再逐个替换；任一步失败则把已替换的文件恢复原样。"""
    backups = {path: (path.read_bytes() if path.exists() else None) for path in changes}
    written: list[pathlib.Path] = []
    temps: list[pathlib.Path] = []
    try:
        for path, text in changes.items():
            path.parent.mkdir(parents=True, exist_ok=True)
            tmp = path.with_name(path.name + ".tmp")
            tmp.write_text(text, encoding="utf-8", newline="\n")
            temps.append(tmp)
            replace(tmp, path)
            written.append(path)
    except Exception:
        for path in written:
            data = backups[path]
            if data is None:
                path.unlink(missing_ok=True)
            else:
                path.write_bytes(data)
        for tmp in temps:
            tmp.unlink(missing_ok=True)
        raise
    for tmp in temps:
        tmp.unlink(missing_ok=True)


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("changeset", type=pathlib.Path, help="已批准的 change-set JSON")
    parser.add_argument("--root", type=pathlib.Path, default=pathlib.Path("."))
    parser.add_argument("--apply", action="store_true",
                        help="预检通过后真正写回；不带此参数只做 dry-run")
    args = parser.parse_args(argv)

    root = args.root.resolve()
    if not root.is_dir():
        parser.error(f"根目录不存在: {root}")

    results, plan = evaluate(root, args.changeset.resolve())
    width = max((len(name) for name, _, _ in results), default=0)
    fails = 0
    print(f"== verify_apply_evidence @ {args.changeset.name}")
    for name, ok, detail in results:
        print(f"[{'PASS' if ok else 'FAIL'}] {name:<{width}} {'' if ok else '-> ' + detail}")
        fails += int(not ok)
    print(f"   {len(results) - fails}/{len(results)} passed")

    if fails:
        print("   预检未通过：未写盘。")
        return 1

    records = plan["records"]
    log_rows = plan["log_rows"]
    print(f"   待写回 {len(records)} 条证据；将同时追加 {len(log_rows)} 行日志（K11）。")
    for row in log_rows:
        print(f"   {row}")

    if not args.apply:
        print("   dry-run：未写盘。确认后加 --apply 写回。")
        return 0

    try:
        commit(plan["changes"])
    except Exception as exc:  # 回滚已在 commit 内完成
        print(f"[FAIL] 写回失败，已回滚: {exc}")
        return 3

    for path in plan["changes"]:
        print(f"[FIXED] {path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
