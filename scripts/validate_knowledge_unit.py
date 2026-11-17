#!/usr/bin/env python3
"""KU 单卡门禁校验（P0 门禁，Step 4 门禁化）。

校验一个 KU 文件是否符合 `01-domain/knowledge-unit-field-contract.md` v1.1：
frontmatter 必有键、type/id/目录约束、正文五节、证据标记、来源计数、
验证状态与未知值规则。

门禁语义：待校验卡片的路径必须**显式给出**（不传参不再回落样例卡）；
退出码 0＝全部检查通过，1＝有检查失败，2＝用法错误。
本脚本只做只读机械校验：全绿只代表格式、计数、引用对应关系成立，
**不代表**类型判得对、证据真的支持断言等语义结论。

2026-11-17 修复两个盲点：
  ① 「要点每条带 [S#, L#]」在 0 条 bullet 时因 all([]) 空真通过；
  ② 「全文标记 ≥3」只认一种记法，其他形似引用静默计 0、完全不报。

用法：
    python scripts/validate_knowledge_unit.py <file.md> [file.md ...]
"""

from __future__ import annotations

import argparse
import datetime as _dt
import pathlib
import re
import sys

import yaml

TYPES = {
    "person", "family", "institution", "polity", "building", "place", "work",
    "publication", "archive", "term", "procedure", "event", "project", "tool",
    "dataset", "model", "standard", "agent",
}

REQUIRED = [
    "id", "title", "type", "sub_type", "summary", "aliases", "topic_memberships",
    "source_refs", "verification_status", "created", "updated",
    "missing_fields", "field_notes",
]

STATUS = {"unverified", "model_supported", "source_backed_only", "tentative",
          "externally_verified", "confirmed", "disputed"}

SECTIONS = ["概述", "要点", "关系", "来源", "未解决项"]

MARK = re.compile(r"\[S\d+,\s*(?:L\d+(?:-L?\d+)?|p\.\d+)\]")
# 形似引用但不一定合规的方括号记号，用于把「异体记法」显式报出来，而不是静默计 0
MARK_LIKE = re.compile(r"\[S\d+[^\]\n]*\]")
PLACEHOLDERS = {"", "待补", "N/A", "n/a", "?", "null"}

PERSON_REQUIRED = ["roles", "affiliations", "active_period"]


def _section(body: str, name: str) -> str:
    """取某个 `## name` 节的正文，止于下一个 `## ` 或文末。"""
    match = re.search(rf"^## {name}\s*$(.*?)(?=^## |\Z)", body, re.M | re.S)
    return match.group(1) if match else ""


def _iso(value):
    if isinstance(value, (_dt.date, _dt.datetime)):
        return value.isoformat()
    return value


def _walk(value):
    if isinstance(value, dict):
        for item in value.values():
            yield from _walk(item)
    elif isinstance(value, list):
        for item in value:
            yield from _walk(item)
    else:
        yield value


def validate(path: pathlib.Path) -> list[tuple[str, bool, str]]:
    results: list[tuple[str, bool, str]] = []

    def check(name: str, cond: bool, detail: str = "") -> None:
        results.append((name, bool(cond), detail))

    text = path.read_text(encoding="utf-8")
    lines = text.splitlines()
    if not lines or lines[0].strip() != "---":
        check("frontmatter 起始 ---", False, "首行不是 ---")
        return results
    try:
        end = next(i for i in range(1, len(lines)) if lines[i].strip() == "---")
    except StopIteration:
        check("frontmatter 结束 ---", False, "未找到结束 ---")
        return results

    try:
        fm = yaml.safe_load("\n".join(lines[1:end])) or {}
    except yaml.YAMLError as exc:
        check("frontmatter YAML 可解析", False, str(exc))
        return results
    check("frontmatter YAML 可解析", isinstance(fm, dict), type(fm).__name__)
    if not isinstance(fm, dict):
        return results
    body = "\n".join(lines[end + 1:])

    missing = [k for k in REQUIRED if k not in fm]
    check("13 必有键齐全", not missing, f"缺: {missing}")

    ktype = fm.get("type")
    check("type 属于 18 类", ktype in TYPES, str(ktype))

    slug = path.stem
    expected_id = f"ku-{ktype}-{slug}"
    check("id = ku-<type>-<slug> 且 slug 与文件名一致",
          fm.get("id") == expected_id, f"{fm.get('id')} vs {expected_id}")

    if ktype == "person":
        for key in PERSON_REQUIRED:
            check(f"person 专有必填存在: {key}", key in fm)

    check("title 非空", bool(str(fm.get("title", "")).strip()))
    check("summary 非空", bool(str(fm.get("summary", "")).strip()))

    status = fm.get("verification_status")
    check("verification_status 合法",
          status in STATUS, str(status))
    check("新建/未 apply 不写 confirmed/externally_verified",
          status not in {"confirmed", "externally_verified"}, str(status))

    for key in ("created", "updated"):
        value = _iso(fm.get(key))
        check(f"{key} 日期格式",
              isinstance(value, str) and re.fullmatch(r"\d{4}-\d{2}-\d{2}", value) is not None,
              str(value))

    refs = fm.get("source_refs") or []
    doc_ids = set()
    for ref in refs:
        match = re.match(r"02-sources/([^/]+)/", str(ref))
        if match:
            doc_ids.add(match.group(1))
    check("source_refs 非空", len(refs) > 0, str(len(refs)))
    check("source_count = 去重 doc_id 数",
          fm.get("source_count") == len(doc_ids),
          f"{fm.get('source_count')} vs {len(doc_ids)} {sorted(doc_ids)}")

    leaked = [k for k in ("relations", "relation", "claim", "claims", "evidence") if k in fm]
    check("frontmatter 不含 relation/claim/evidence", not leaked, str(leaked))

    check("aliases 不含类型名",
          not (set(map(str, fm.get("aliases") or [])) & TYPES),
          str(fm.get("aliases")))

    sections = re.findall(r"^## (.+)$", body, re.M)
    check("正文五节齐且顺序正确", sections == SECTIONS, str(sections))

    points = _section(body, "要点")
    bullets = [l for l in points.splitlines() if l.strip().startswith("- ")]
    check("要点 ≥3 条", len(bullets) >= 3, str(len(bullets)))
    unmarked = [b for b in bullets if not MARK.search(b)]
    check("要点每条带 [S#, L#]",
          bool(bullets) and not unmarked,
          "要点无 bullet：空真不算通过" if not bullets else str(unmarked))
    marks = MARK.findall(body)
    check("全文标记 ≥3", len(marks) >= 3, str(len(marks)))
    # 盲点 2 修复：形似引用但不在受认记法内的一律显式报出（来源节是书目清单，不算正文引用）
    foreign = [t for t in MARK_LIKE.findall(body.replace(_section(body, "来源"), ""))
               if not MARK.fullmatch(t)]
    check("标记记法可识别（[S#, L#] / [S#, L#-L#] / [S#, p.N]）",
          not foreign, f"不识别: {foreign}")

    relations = _section(body, "关系")
    groups = re.findall(r"^### (.+)$", relations, re.M)
    check("关系按宾语类型分组（≥1 个 ### 组）", len(groups) >= 1, str(groups))

    listed = re.findall(r"\[S(\d+)\]", _section(body, "来源"))
    used = set(re.findall(r"\[S(\d+),", body))
    check("来源节 S# 覆盖正文用到的 S#", used.issubset(set(listed)),
          f"used={sorted(used)} listed={sorted(set(listed))}")

    placeholders = [v for v in _walk(fm)
                    if isinstance(v, str) and v.strip() in PLACEHOLDERS]
    check("frontmatter 无占位符字符串", not placeholders, str(placeholders))

    missing_fields = fm.get("missing_fields") or []
    notes_map = fm.get("field_notes") or {}
    bad_null = [k for k in missing_fields if k not in fm or fm[k] is not None]
    check("missing_fields 对应字段存在且为 null", not bad_null, str(bad_null))
    no_note = [k for k in missing_fields if not str(notes_map.get(k, "")).strip()]
    check("missing_fields 每项在 field_notes 有说明", not no_note, str(no_note))

    return results


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("files", nargs="*", type=pathlib.Path,
                        help="待校验的 KU markdown 文件（必须显式给出）")
    args = parser.parse_args(argv)

    if not args.files:
        # 门禁不许回落默认文件：静默校验另一张卡会让「过了」变成假信号
        parser.error("必须显式给出待校验卡片路径，不再默认校验样例卡")

    files = args.files
    total_fail = 0
    for path in files:
        results = validate(path)
        width = max((len(name) for name, _, _ in results), default=0)
        fails = 0
        print(f"== {path}")
        for name, ok, detail in results:
            print(f"[{'PASS' if ok else 'FAIL'}] {name:<{width}} {'' if ok else '-> ' + detail}")
            fails += int(not ok)
        print(f"   {len(results) - fails}/{len(results)} passed\n")
        total_fail += fails
    return 1 if total_fail else 0


if __name__ == "__main__":
    raise SystemExit(main())
