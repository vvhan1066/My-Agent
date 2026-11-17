#!/usr/bin/env python3
"""只读仓库审计（回归用，不阻断单次写回）。

检查的都是机械事实，共九组：

  1. 每张 KU 的 frontmatter 可解析；
  2. KU 的 `type` 与所在目录一致（目录 → 类型映射写死在本文件）；
  3. KU 的 `id` 全库唯一；
  4. relation 的 id 唯一、`subject` / `object` 能解析到 KU；
  5. relation 的 `predicate` 已在 `01-domain/rules/predicates.yml` 登记且状态为 approved；
  6. claim 的 id 唯一、`subject_refs` 能解析到 KU；
  7. `.agents/skills/` 下 18 个 SKILL.md 的 frontmatter 四个键齐全且 `name` == 目录名；
  8. 每张 KU 的 `source_refs` 指向的文件存在；
  9. `06-runtime/state/current-health.json` 的计数与磁盘事实一致。

**不评价**知识质量、置信度或类型判定对错——只报告结构事实。
不修改任何文件。

用法：
    python scripts/audit_repo.py [--root .]

退出码：0＝全部通过，1＝有失败项。
"""

from __future__ import annotations

import argparse
import importlib.util
import json
import pathlib
import sys

import yaml

DIR_TYPES = {
    "persons": "person", "families": "family", "institutions": "institution",
    "polities": "polity", "buildings": "building", "places": "place",
    "works": "work", "publications": "publication", "archives": "archive",
    "terms": "term", "procedures": "procedure", "events": "event",
    "projects": "project", "tools": "tool", "datasets": "dataset",
    "models": "model", "standards": "standard", "agents": "agent",
}
SKILL_KEYS = ["name", "kind", "triggers", "description"]
EXPECTED_SKILLS = 18


def _load_sibling(name: str):
    """按路径加载同目录脚本，避免依赖 sys.path。"""
    path = pathlib.Path(__file__).resolve().with_name(f"{name}.py")
    spec = importlib.util.spec_from_file_location(name, path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def frontmatter(path: pathlib.Path) -> dict | None:
    lines = path.read_text(encoding="utf-8").splitlines()
    if not lines or lines[0].strip() != "---":
        return None
    try:
        end = next(i for i in range(1, len(lines)) if lines[i].strip() == "---")
    except StopIteration:
        return None
    try:
        data = yaml.safe_load("\n".join(lines[1:end]))
    except yaml.YAMLError:
        return None
    return data if isinstance(data, dict) else None


def check(root: pathlib.Path) -> list[tuple[str, bool, str]]:
    results: list[tuple[str, bool, str]] = []

    def emit(name: str, ok: bool, detail: str = "") -> None:
        results.append((name, bool(ok), detail))

    units_dir = root / "04-knowledge" / "units"
    unit_files = sorted(units_dir.rglob("*.md")) if units_dir.exists() else []

    # 1–3. KU 结构
    units: dict[str, dict] = {}
    unparsable: list[str] = []
    wrong_dir: list[str] = []
    duplicates: list[str] = []
    source_ref_missing: list[str] = []
    for path in unit_files:
        data = frontmatter(path)
        if data is None:
            unparsable.append(path.relative_to(root).as_posix())
            continue
        uid = str(data.get("id"))
        if uid in units:
            duplicates.append(uid)
        units[uid] = {"data": data, "path": path}
        expected = DIR_TYPES.get(path.parent.name)
        if expected and data.get("type") != expected:
            wrong_dir.append(f"{path.name}: {data.get('type')} != {expected}")
        for ref in data.get("source_refs") or []:
            target = str(ref).split("#", 1)[0]
            if not (root / target).exists():
                source_ref_missing.append(f"{uid}: {target}")

    emit("KU frontmatter 可解析", not unparsable, f"不可解析: {unparsable}")
    emit("KU type 与目录一致", not wrong_dir, f"不一致: {wrong_dir}")
    emit("KU id 全库唯一", not duplicates, f"重复: {duplicates}")
    emit("KU source_refs 指向的文件存在", not source_ref_missing,
         f"缺失: {source_ref_missing}")

    # 4–5. 关系
    relations_path = root / "04-knowledge" / "quality" / "relations.yml"
    predicates_path = root / "01-domain" / "rules" / "predicates.yml"
    relations = (yaml.safe_load(relations_path.read_text(encoding="utf-8")) or {}).get(
        "relations", []) if relations_path.exists() else []
    vocabulary = {
        str(item.get("id"))
        for item in ((yaml.safe_load(predicates_path.read_text(encoding="utf-8")) or {})
                     .get("predicates") or [])
        if item.get("status") == "approved"
    } if predicates_path.exists() else set()

    rel_ids = [str(rel.get("id")) for rel in relations]
    dup_rel = sorted({rid for rid in rel_ids if rel_ids.count(rid) > 1})
    emit("relation id 唯一", not dup_rel, f"重复: {dup_rel}")

    dangling = sorted({
        f"{rel.get('id')}: {endpoint}"
        for rel in relations
        for endpoint in (rel.get("subject"), rel.get("object"))
        if str(endpoint) not in units
    })
    emit("relation 两端可解析到 KU", not dangling, f"悬空: {dangling}")

    unknown_pred = sorted({
        f"{rel.get('id')}: {rel.get('predicate')}"
        for rel in relations
        if str(rel.get("predicate")) not in vocabulary
    })
    emit("relation predicate 已登记且 approved", not unknown_pred,
         f"未登记: {unknown_pred}")

    # 6. claim
    claims_path = root / "04-knowledge" / "quality" / "claim-registry.yml"
    claims = (yaml.safe_load(claims_path.read_text(encoding="utf-8")) or {}).get(
        "claims", []) if claims_path.exists() else []
    claim_ids = [str(claim.get("id")) for claim in claims]
    dup_claim = sorted({cid for cid in claim_ids if claim_ids.count(cid) > 1})
    emit("claim id 唯一", not dup_claim, f"重复: {dup_claim}")
    dangling_claims = sorted({
        f"{claim.get('id')}: {ref}"
        for claim in claims for ref in (claim.get("subject_refs") or [])
        if str(ref) not in units
    })
    emit("claim subject_refs 可解析到 KU", not dangling_claims,
         f"悬空: {dangling_claims}")

    # 7. Skill
    skill_files = sorted((root / ".agents" / "skills").glob("*/*/SKILL.md"))
    bad_skills: list[str] = []
    for path in skill_files:
        data = frontmatter(path)
        if data is None:
            bad_skills.append(f"{path.parent.name}: frontmatter 不可解析")
            continue
        missing = [key for key in SKILL_KEYS if key not in data]
        if missing:
            bad_skills.append(f"{path.parent.name}: 缺 {missing}")
        if str(data.get("name")) != path.parent.name:
            bad_skills.append(f"{path.parent.name}: name != 目录名")
    emit(f"SKILL.md 结构（{len(skill_files)} 个，期望 {EXPECTED_SKILLS}）",
         not bad_skills and len(skill_files) == EXPECTED_SKILLS,
         f"问题: {bad_skills}" if bad_skills
         else ("" if len(skill_files) == EXPECTED_SKILLS
               else f"数量 {len(skill_files)} != {EXPECTED_SKILLS}"))

    # 8. 健康快照口径
    health_path = root / "06-runtime" / "state" / "current-health.json"
    if not health_path.exists():
        emit("health 快照与磁盘事实一致", False, "快照不存在")
    else:
        try:
            snapshot = json.loads(health_path.read_text(encoding="utf-8"))
        except (OSError, json.JSONDecodeError) as exc:
            emit("health 快照与磁盘事实一致", False, f"无法解析: {exc}")
        else:
            write_health = _load_sibling("write_health")
            current = write_health.build(root)
            pairs = [
                ("sources.count", snapshot.get("sources", {}).get("count"),
                 current["sources"]["count"]),
                ("sources.unregistered_count",
                 snapshot.get("sources", {}).get("unregistered_count"),
                 current["sources"]["unregistered_count"]),
                ("independent_groups.count",
                 snapshot.get("independent_groups", {}).get("count"),
                 current["independent_groups"]["count"]),
                ("knowledge.units", snapshot.get("knowledge", {}).get("units"),
                 current["knowledge"]["units"]),
                ("knowledge.claims", snapshot.get("knowledge", {}).get("claims"),
                 current["knowledge"]["claims"]),
                ("knowledge.relations", snapshot.get("knowledge", {}).get("relations"),
                 current["knowledge"]["relations"]),
                ("knowledge.evidence", snapshot.get("knowledge", {}).get("evidence"),
                 current["knowledge"]["evidence"]),
            ]
            stale = [f"{name}: 快照 {old} != 磁盘 {new}"
                     for name, old, new in pairs if old != new]
            emit("health 快照与磁盘事实一致", not stale,
                 f"过期: {stale}" if stale else "")

    return results


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", type=pathlib.Path, default=pathlib.Path("."))
    args = parser.parse_args(argv)

    root = args.root.resolve()
    if not root.is_dir():
        parser.error(f"根目录不存在: {root}")

    results = check(root)
    width = max((len(name) for name, _, _ in results), default=0)
    fails = 0
    print(f"== audit_repo @ {root}")
    for name, ok, detail in results:
        print(f"[{'PASS' if ok else 'FAIL'}] {name:<{width}} {'' if ok else '-> ' + detail}")
        fails += int(not ok)
    print(f"   {len(results) - fails}/{len(results)} passed")
    print("   只读审计：全绿只代表结构事实成立，不代表知识正确。")
    return 1 if fails else 0


if __name__ == "__main__":
    raise SystemExit(main())
