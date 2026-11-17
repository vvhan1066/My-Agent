#!/usr/bin/env python3
"""仓库级日志完整性门禁（P0 门禁 2，K11 根因）。

只读核对机械对应关系，共四组：

  1. evidence JSONL：每行可解析、必有 `evidence_id` 与 `status`、id 全仓库唯一；
  2. 写回与日志：每条 `status=applied` 的 evidence 在 `verification-log.md` 有**唯一**日志行，
     且该行 `outcome=applied`（写回与记日志是同一动作的两半，只做一半算未完成）；
  3. 反向与落点：每条日志行的 `evidence_id` 能解析到证据、`outcome` 与证据 `status` 一致、
     所指 `evidence_file` 路径存在；
  4. 引用可解析：`relations.yml` 与 `claim-registry.yml` 的 `evidence_refs` 全部能解析，
     `evidence.claim_id` 指向的 claim 存在。

**不判断**证据是否支持断言、不评价证据强弱、不改任何文件——语义判断仍归 Agent / 人审。

用法：
    python scripts/check_evidence_log.py [--root <仓库根>]

退出码：0＝全部通过，1＝有失败项，2＝用法错误。
"""

from __future__ import annotations

import argparse
import json
import pathlib
import re
import sys

import yaml

QUALITY = pathlib.Path("04-knowledge/quality")
_SEPARATOR = re.compile(r"^\|[\s:|-]+\|$")


def _cells(line: str) -> list[str]:
    return [cell.strip() for cell in line.strip().strip("|").split("|")]


def parse_log_rows(path: pathlib.Path) -> tuple[list[dict[str, str]], str | None]:
    """解析 verification-log.md 中所有带 `evidence_id` 列的 Markdown 表。"""
    if not path.exists():
        return [], f"日志文件不存在: {path}"
    lines = path.read_text(encoding="utf-8").splitlines()
    rows: list[dict[str, str]] = []
    index = 0
    while index < len(lines):
        line = lines[index]
        if line.lstrip().startswith("|") and "evidence_id" in line:
            header = _cells(line)
            index += 1
            if index < len(lines) and _SEPARATOR.match(lines[index].strip()):
                index += 1
            while index < len(lines) and lines[index].lstrip().startswith("|"):
                cells = _cells(lines[index])
                if len(cells) == len(header):
                    rows.append(dict(zip(header, cells)))
                index += 1
            continue
        index += 1
    return rows, None


def load_evidence(directory: pathlib.Path) -> tuple[dict[str, dict], list[str]]:
    """返回 (evidence_id -> 记录, 解析错误列表)。"""
    records: dict[str, dict] = {}
    errors: list[str] = []
    files = sorted(directory.glob("*.jsonl")) if directory.exists() else []
    if not files:
        errors.append(f"未找到任何 evidence JSONL: {directory}")
    for path in files:
        for lineno, raw in enumerate(path.read_text(encoding="utf-8").splitlines(), 1):
            if not raw.strip():
                continue
            try:
                record = json.loads(raw)
            except json.JSONDecodeError as exc:
                errors.append(f"{path.name}:{lineno} JSON 解析失败: {exc}")
                continue
            evidence_id = record.get("evidence_id")
            if not evidence_id or not record.get("status"):
                errors.append(f"{path.name}:{lineno} 缺 evidence_id 或 status")
                continue
            if evidence_id in records:
                errors.append(f"evidence_id 重复: {evidence_id}（{path.name}:{lineno}）")
                continue
            record["_file"] = path.name
            records[evidence_id] = record
    return records, errors


def _load_yaml(path: pathlib.Path, key: str) -> list[dict]:
    if not path.exists():
        return []
    data = yaml.safe_load(path.read_text(encoding="utf-8")) or {}
    return list(data.get(key) or [])


def check(root: pathlib.Path) -> list[tuple[str, bool, str]]:
    results: list[tuple[str, bool, str]] = []

    def emit(name: str, ok: bool, detail: str = "") -> None:
        results.append((name, bool(ok), detail))

    quality = root / QUALITY
    evidence, parse_errors = load_evidence(quality / "evidence")
    log_rows, log_error = parse_log_rows(quality / "verification-log.md")
    relations = _load_yaml(quality / "relations.yml", "relations")
    claims = _load_yaml(quality / "claim-registry.yml", "claims")
    claim_ids = {str(claim.get("id")) for claim in claims}

    emit("evidence JSONL 可解析且字段齐全", not parse_errors, "; ".join(parse_errors))
    emit("verification-log.md 可读取", log_error is None, log_error or "")

    # 2. applied evidence ⇄ 日志行（K11 根因）
    logged: dict[str, list[dict[str, str]]] = {}
    for row in log_rows:
        logged.setdefault(row.get("evidence_id", ""), []).append(row)

    applied = {eid for eid, rec in evidence.items() if rec.get("status") == "applied"}
    missing_logs = sorted(applied - set(logged))
    emit("applied evidence 均有日志行（K11）", not missing_logs,
         f"缺日志: {missing_logs}" if missing_logs else "")

    duplicate_logs = sorted(eid for eid, rows in logged.items() if len(rows) > 1)
    emit("日志行 evidence_id 不重复", not duplicate_logs, f"重复: {duplicate_logs}")

    dangling_logs = sorted(set(logged) - set(evidence))
    emit("日志行指向的 evidence 存在", not dangling_logs,
         f"无对应证据: {dangling_logs}")

    mismatched = sorted(
        eid for eid, rows in logged.items()
        if eid in evidence
        for row in rows
        if row.get("outcome") == "applied" and evidence[eid].get("status") != "applied"
    )
    emit("日志 outcome 与 evidence status 一致", not mismatched,
         f"日志记 applied 但证据非 applied: {sorted(set(mismatched))}")

    missing_files = sorted({
        row.get("evidence_file", "")
        for rows in logged.values() for row in rows
        if row.get("evidence_file") and not (root / row["evidence_file"]).exists()
    })
    emit("日志 evidence_file 路径存在", not missing_files, f"不存在: {missing_files}")

    # 3. 引用可解析
    relation_refs = sorted({
        str(ref) for rel in relations for ref in (rel.get("evidence_refs") or [])
        if str(ref) not in evidence
    })
    emit("relations.yml 的 evidence_refs 可解析", not relation_refs, f"悬空: {relation_refs}")

    claim_refs = sorted({
        str(ref) for claim in claims for ref in (claim.get("evidence_refs") or [])
        if str(ref) not in evidence
    })
    emit("claim-registry.yml 的 evidence_refs 可解析", not claim_refs, f"悬空: {claim_refs}")

    bad_claim_links = sorted(
        f"{eid} -> {rec.get('claim_id')}"
        for eid, rec in evidence.items()
        if rec.get("claim_id") and str(rec["claim_id"]) not in claim_ids
    )
    emit("evidence.claim_id 指向的 claim 存在", not bad_claim_links,
         f"悬空: {bad_claim_links}")

    return results


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", type=pathlib.Path, default=pathlib.Path("."),
                        help="仓库根目录（默认当前目录）")
    args = parser.parse_args(argv)

    root = args.root.resolve()
    if not root.is_dir():
        parser.error(f"根目录不存在: {root}")

    results = check(root)
    width = max((len(name) for name, _, _ in results), default=0)
    fails = 0
    print(f"== check_evidence_log @ {root}")
    for name, ok, detail in results:
        print(f"[{'PASS' if ok else 'FAIL'}] {name:<{width}} {'' if ok else '-> ' + detail}")
        fails += int(not ok)
    print(f"   {len(results) - fails}/{len(results)} passed")

    evidence, _ = load_evidence(root / QUALITY / "evidence")
    log_rows, _ = parse_log_rows(root / QUALITY / "verification-log.md")
    print(f"   证据 {len(evidence)} 条 / 日志行 {len(log_rows)} 行")
    print("   全绿只代表机械对应成立，不代表证据支持断言——语义仍由 Agent / 人审。")

    return 1 if fails else 0


if __name__ == "__main__":
    raise SystemExit(main())
