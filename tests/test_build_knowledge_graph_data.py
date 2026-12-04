#!/usr/bin/env python3
"""`scripts/build_knowledge_graph_data.py` 的回归测试（标准库 unittest + PyYAML）。

用一个自建的最小仓库验证三件事：

1. 只画谓词已 `approved` 的边，未批准谓词与悬空端点进 `gaps.dropped_edges`；
2. 没有关系的对象只保留节点，不补边；
3. `--out-dir` 下产出 graph.json + graph.html，页面内嵌同一份 JSON。

不触碰真实的 `04-knowledge/`；`--now` 固定时间戳以便断言可复现。
"""

from __future__ import annotations

import importlib.util
import json
import pathlib
import tempfile
import unittest

TESTS_DIR = pathlib.Path(__file__).resolve().parent
SCRIPTS = TESTS_DIR.parent / "scripts"


def _load(name: str):
    spec = importlib.util.spec_from_file_location(name, SCRIPTS / f"{name}.py")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


GRAPH = _load("build_knowledge_graph_data")

CARD = """---
id: {id}
title: {title}
type: {type}
sub_type: null
summary: 夹具对象
aliases: []
topic_memberships: []
source_refs:
  - "02-sources/fixture/full.md#L1"
source_count: 1
verification_status: source_backed_only
created: 2026-11-17
updated: 2026-11-17
missing_fields: []
field_notes: {{}}
---

## 概述

夹具。

## 要点

- 一条 [S1, L1]
- 两条 [S1, L1]
- 三条 [S1, L1]

## 关系

无

## 来源

- S1 `02-sources/fixture/full.md#L1`

## 未解决项

无
"""

PREDICATES = """version: 1
predicates:
  - id: instantiates
    label_zh: 是……的实例
    definition: 夹具
    status: approved
  - id: half_baked
    label_zh: 半成品谓词
    definition: 未批准
    status: candidate
"""

RELATIONS = """relations:
  - id: rel-ok
    subject: ku-work-a
    predicate: instantiates
    object: ku-term-b
    evidence_refs: [ev-1]
    confidence: source_backed_only
    created: 2026-11-17
  - id: rel-unapproved
    subject: ku-work-a
    predicate: half_baked
    object: ku-term-b
    evidence_refs: [ev-2]
    confidence: source_backed_only
    created: 2026-11-17
  - id: rel-dangling
    subject: ku-work-a
    predicate: instantiates
    object: ku-term-ghost
    evidence_refs: [ev-3]
    confidence: source_backed_only
    created: 2026-11-17
"""


def make_repo(root: pathlib.Path) -> None:
    (root / "01-domain/rules").mkdir(parents=True)
    (root / "04-knowledge/units/works").mkdir(parents=True)
    (root / "04-knowledge/units/terms").mkdir(parents=True)
    (root / "04-knowledge/quality").mkdir(parents=True)
    (root / "01-domain/rules/predicates.yml").write_text(PREDICATES, encoding="utf-8")
    (root / "04-knowledge/quality/relations.yml").write_text(RELATIONS, encoding="utf-8")
    (root / "04-knowledge/units/works/a.md").write_text(
        CARD.format(id="ku-work-a", title="夹具作品", type="work"), encoding="utf-8")
    (root / "04-knowledge/units/terms/b.md").write_text(
        CARD.format(id="ku-term-b", title="夹具术语", type="term"), encoding="utf-8")
    (root / "04-knowledge/units/terms/c.md").write_text(
        CARD.format(id="ku-term-c", title="无关系术语", type="term"), encoding="utf-8")


class BuildGraphTest(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.root = pathlib.Path(self.tmp.name)
        make_repo(self.root)

    def tearDown(self):
        self.tmp.cleanup()

    def build(self):
        return GRAPH.build(self.root, now="2026-11-20T00:00:00+00:00")

    def test_nodes_and_edges_counts(self):
        payload = self.build()
        self.assertEqual(payload["counts"]["nodes"], 3)
        self.assertEqual(payload["counts"]["edges"], 1)
        self.assertEqual(payload["counts"]["isolated"], 1)
        self.assertEqual(payload["counts"]["dropped_edges"], 2)
        self.assertEqual([e["id"] for e in payload["edges"]], ["rel-ok"])

    def test_dropped_reasons(self):
        payload = self.build()
        reasons = {row["id"]: row["reason"] for row in payload["gaps"]["dropped_edges"]}
        self.assertEqual(reasons["rel-unapproved"], "predicate_not_approved")
        self.assertEqual(reasons["rel-dangling"], "dangling_endpoint")

    def test_degree_and_isolates(self):
        payload = self.build()
        degree = {n["id"]: n["degree"] for n in payload["nodes"]}
        self.assertEqual(degree["ku-work-a"], 1)
        self.assertEqual(degree["ku-term-b"], 1)
        self.assertEqual(degree["ku-term-c"], 0)
        self.assertEqual(payload["gaps"]["isolated_nodes"], ["ku-term-c"])

    def test_no_edge_is_invented(self):
        payload = self.build()
        pairs = {(e["subject"], e["object"]) for e in payload["edges"]}
        self.assertEqual(pairs, {("ku-work-a", "ku-term-b")})

    def test_dry_run_reports_diff_without_writing(self):
        out = self.root / "05-outputs/graph"
        rc = GRAPH.main(["--root", str(self.root)])
        self.assertEqual(rc, 1)
        self.assertFalse((out / "graph.json").exists())
        self.assertFalse((out / "graph.html").exists())

    def test_fix_writes_json_and_page(self):
        out = self.root / "05-outputs/graph"
        rc = GRAPH.main(["--root", str(self.root), "--now", "2026-11-20T00:00:00+00:00", "--fix"])
        self.assertEqual(rc, 0)
        data = json.loads((out / "graph.json").read_text(encoding="utf-8"))
        page = (out / "graph.html").read_text(encoding="utf-8")
        self.assertEqual(data["schema"], "knowledge-graph/v1")
        self.assertEqual(data["generated_at"], "2026-11-20T00:00:00+00:00")
        self.assertIn('"id": "ku-work-a"', page)
        self.assertNotIn("__GRAPH_JSON__", page)
        self.assertNotIn("@AT@", page)

    def test_second_run_is_idempotent(self):
        args = ["--root", str(self.root), "--now", "2026-11-20T00:00:00+00:00", "--fix"]
        self.assertEqual(GRAPH.main(args), 0)
        self.assertEqual(GRAPH.main(["--root", str(self.root)]), 0)

    def test_legend_counts_only_approved(self):
        payload = self.build()
        legend = {row["id"]: row["edges"] for row in payload["predicate_legend"]}
        self.assertEqual(legend["instantiates"], 1)
        self.assertNotIn("half_baked", legend)


if __name__ == "__main__":
    unittest.main()
