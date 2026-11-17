#!/usr/bin/env python3
"""生成 `05-outputs/index/index.md`（K9 输出索引）。

扫描 `05-outputs/` 下除 `index/` 与 `README.md` 之外的 Markdown，取头部元数据
（`output_id` / `title` / `status` / `created` / `file_back`）生成索引表。

两段式：默认只报告与现有索引的差异，不写盘（退出码 0＝一致，1＝有差异）；
加 `--fix` 才写。生成内容**不含时间戳**，所以二次运行必须逐字节幂等。

机械校验（只查格式与唯一性，不评价输出质量）：
`output_id` 形如 `out-YYYYMMDD-NNN` 且全库唯一、`title` 非空、`created` 为日期、
`file_back` 存在。缺 frontmatter 的文件判失败，而不是悄悄跳过。

**不判断**输出内容好坏、证据是否充分——那是 compose 与审阅的职责。

用法：
    python scripts/build_output_index.py [--root .] [--fix]

生成器落地前若该目录出现过手工索引，文件头必须标注「手工登记，可能滞后」；
本脚本写出的索引带「由脚本生成，不要手改」，两者不得混淆。
"""

from __future__ import annotations

import argparse
import pathlib
import re

import yaml

OUTPUT_ROOT = pathlib.Path("05-outputs")
INDEX = OUTPUT_ROOT / "index" / "index.md"
OUTPUT_ID = re.compile(r"^out-\d{8}-\d{3}$")
DATE = re.compile(r"^\d{4}-\d{2}-\d{2}$")

HEADER = (
    "# 输出索引\n"
    "\n"
    "> 本文件由 `scripts/build_output_index.py` 生成，**不要手改**；手改内容会在下次 `--fix` 被覆盖。\n"
    "> 手工登记时代留下的索引会标注「手工登记，可能滞后」，与本文件的生成标记不同，二者不得混淆。\n"
    "> 索引只是运行信号：出现在这里不代表输出已验证、已发布或可直接引用。\n"
    "\n"
    "| output_id | title | status | created | file_back | file |\n"
    "|---|---|---|---|---|---|\n"
)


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


def collect(root: pathlib.Path) -> tuple[list[dict], list[str]]:
    """返回 (条目, 问题描述)。"""
    entries: list[dict] = []
    problems: list[str] = []
    output_root = root / OUTPUT_ROOT
    if not output_root.exists():
        return entries, problems
    for path in sorted(output_root.rglob("*.md")):
        rel = path.relative_to(root).as_posix()
        if path.relative_to(root) == INDEX or path.name == "README.md":
            continue
        data = frontmatter(path)
        if data is None:
            problems.append(f"{rel}: 缺 frontmatter")
            continue
        entry = {
            "output_id": str(data.get("output_id") or ""),
            "title": str(data.get("title") or ""),
            "status": str(data.get("status") or ""),
            "created": str(data.get("created") or ""),
            "file_back": str(data.get("file_back") or ""),
            "path": path.relative_to(output_root).as_posix(),
        }
        missing = [key for key in ("output_id", "title", "status", "created", "file_back")
                   if not entry[key]]
        if missing:
            problems.append(f"{rel}: 缺字段 {missing}")
        if entry["output_id"] and not OUTPUT_ID.match(entry["output_id"]):
            problems.append(f"{rel}: output_id 格式非法 {entry['output_id']}")
        if entry["created"] and not DATE.match(entry["created"]):
            problems.append(f"{rel}: created 不是 YYYY-MM-DD")
        entries.append(entry)
    ids = [entry["output_id"] for entry in entries if entry["output_id"]]
    for dup in sorted({oid for oid in ids if ids.count(dup := oid) > 1}):
        problems.append(f"output_id 重复: {dup}")
    return entries, problems


def render(entries: list[dict]) -> str:
    rows = []
    for entry in sorted(entries, key=lambda e: (e["created"], e["output_id"]), reverse=True):
        link = f"[{entry['path']}](../{entry['path']})"
        cells = [entry["output_id"], entry["title"], entry["status"],
                 entry["created"], entry["file_back"], link]
        rows.append("| " + " | ".join(cell.replace("|", "\\|") for cell in cells) + " |")
    return HEADER + ("\n".join(rows) + "\n" if rows else "")


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", type=pathlib.Path, default=pathlib.Path("."))
    parser.add_argument("--fix", action="store_true",
                        help="写回索引；不带此参数只报告差异，不写盘")
    args = parser.parse_args(argv)

    root = args.root.resolve()
    entries, problems = collect(root)

    for item in problems:
        print(f"[FAIL] {item}")
    if entries:
        print(f"   共 {len(entries)} 个输出条目")

    index_path = root / INDEX
    existing = index_path.read_text(encoding="utf-8") if index_path.exists() else None

    if problems:
        print("   条目层有问题：未生成索引。先修前端，别让索引替它遮丑。")
        return 1

    text = render(entries)
    if existing == text:
        print(f"[OK] {INDEX.as_posix()} 与输出目录一致，未写盘")
        return 0

    print(f"[DIFF] {INDEX.as_posix()} "
          f"{'不存在' if existing is None else '内容过期'}")
    if not args.fix:
        print("       未写盘。确认后加 --fix 写回。")
        return 1

    index_path.parent.mkdir(parents=True, exist_ok=True)
    tmp = index_path.with_name(index_path.name + ".tmp")
    tmp.write_text(text, encoding="utf-8", newline="\n")
    tmp.replace(index_path)
    print(f"[FIXED] 已写回 {INDEX.as_posix()}（{len(entries)} 条）")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
