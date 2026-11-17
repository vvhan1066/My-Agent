#!/usr/bin/env python3
"""`scripts/audit_repo.py` 的回归测试（标准库 unittest）。

用一个自建的最小仓库先证明「干净时全绿」，再逐项打坏一处，
证明失败被准确定位（悬挂引用、未登记谓词、目录类型不符、快照过期）。

原件两类判定单测：缺件＝warning（退出码仍 0）、坏件＝blocking（FAIL）。
两者都在临时仓库里做，不触碰真实的 `02-sources/`。
"""

from __future__ import annotations

import contextlib
import hashlib
import importlib.util
import io
import json
import pathlib
import tempfile
import unittest

import yaml

TESTS_DIR = pathlib.Path(__file__).resolve().parent
SCRIPTS = TESTS_DIR.parent / "scripts"


def _load(name: str):
    spec = importlib.util.spec_from_file_location(name, SCRIPTS / f"{name}.py")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


AUDIT = _load("audit_repo")
HEALTH = _load("write_health")

CARD = """---
id: ku-term-x
title: 夹具术语
type: term
sub_type: concept
summary: 审计夹具。
aliases: []
topic_memberships: []
source_refs:
  - "02-sources/d/full.md#L1-L3"
source_count: 1
verification_status: source_backed_only
created: 2026-11-17
updated: 2026-11-17
missing_fields: []
field_notes: {}
---
"""

SKILL = """---
name: {name}
kind: leaf
triggers: 测试
description: 审计夹具 Skill。
---

## 一

## 二

## 三

## 四
"""


def build_repo(root: pathlib.Path) -> None:
    (root / "02-sources" / "d").mkdir(parents=True)
    (root / "02-sources" / "d" / "full.md").write_text(
        "L1\nL2\nL3\n", encoding="utf-8")
    original = root / "02-sources" / "d" / "original.bin"
    original.write_bytes(b"fixture-original")
    (root / "02-sources" / "d" / "manifest.json").write_text(
        json.dumps({"canonical_body": "full.md",
                    "body_sha256": HEALTH.sha256_file(root / "02-sources" / "d" / "full.md"),
                    "independence_group": "g1",
                    "original_file": "original.bin",
                    "original_sha256": hashlib.sha256(
                        original.read_bytes()).hexdigest()}), encoding="utf-8")
    (root / "02-sources" / "_catalog.md").write_text(
        "| doc-id |\n|---|\n| `d` |\n", encoding="utf-8")

    units = root / "04-knowledge" / "units" / "terms"
    units.mkdir(parents=True)
    (units / "x.md").write_text(CARD, encoding="utf-8")

    quality = root / "04-knowledge" / "quality"
    quality.mkdir(parents=True)
    (quality / "relations.yml").write_text(yaml.safe_dump({"relations": [
        {"id": "rel-20261117-001", "subject": "ku-term-x",
         "predicate": "instantiates", "object": "ku-term-x"},
    ]}, allow_unicode=True), encoding="utf-8")
    (quality / "claim-registry.yml").write_text(yaml.safe_dump({"claims": [
        {"id": "clm-20261117-001", "subject_refs": ["ku-term-x"]},
    ]}, allow_unicode=True), encoding="utf-8")
    (quality / "evidence").mkdir()
    (quality / "verification-log.md").write_text("# 日志\n", encoding="utf-8")

    rules = root / "01-domain" / "rules"
    rules.mkdir(parents=True)
    (rules / "predicates.yml").write_text(yaml.safe_dump({"predicates": [
        {"id": "instantiates", "status": "approved"},
    ]}, allow_unicode=True), encoding="utf-8")

    for index in range(18):
        name = f"skill-{index}"
        directory = root / ".agents" / "skills" / "01-intake" / name
        directory.mkdir(parents=True)
        (directory / "SKILL.md").write_text(SKILL.format(name=name), encoding="utf-8")

    payload = HEALTH.build(root)
    snapshot = root / "06-runtime" / "state" / "current-health.json"
    snapshot.parent.mkdir(parents=True)
    snapshot.write_text(json.dumps(payload, ensure_ascii=False), encoding="utf-8")


class AuditRepoTest(unittest.TestCase):
    def setUp(self):
        self._tmp = tempfile.TemporaryDirectory()
        self.root = pathlib.Path(self._tmp.name)
        build_repo(self.root)

    def tearDown(self):
        self._tmp.cleanup()

    def audit(self) -> tuple[int, list[tuple[str, str, str]], str]:
        results = AUDIT.check(self.root)
        buffer = io.StringIO()
        with contextlib.redirect_stdout(buffer):
            code = AUDIT.main(["--root", str(self.root)])
        return code, results, buffer.getvalue()

    def failures(self, results) -> list[str]:
        return [name for level, name, _ in results if level == "fail"]

    def warnings(self, results) -> list[str]:
        return [name for level, name, _ in results if level == "warn"]

    def test_clean_repo_passes(self):
        code, results, out = self.audit()
        self.assertEqual(self.failures(results), [], out)
        self.assertEqual(self.warnings(results), [], out)
        self.assertEqual(code, 0, out)
        self.assertGreaterEqual(len(results), 13)

    def test_missing_original_is_warning_not_blocking(self):
        (self.root / "02-sources" / "d" / "original.bin").unlink()
        code, results, out = self.audit()
        self.assertEqual(code, 0, out)
        self.assertEqual(self.failures(results), [], out)
        self.assertIn("原件存在（缺件＝warning，不阻断）", self.warnings(results))
        self.assertIn("EXCLUDED-THIRD-PARTY.md", out)
        self.assertIn("warning", out)

    def test_corrupted_original_is_blocking(self):
        (self.root / "02-sources" / "d" / "original.bin").write_bytes(
            b"fixture-originaM")
        code, results, out = self.audit()
        self.assertEqual(code, 1, out)
        self.assertIn("原件 SHA-256 与 manifest 一致（已提供原件的来源）",
                      self.failures(results))
        self.assertIn("SHA-256 不符", out)

    def test_dangling_relation_is_reported(self):
        path = self.root / "04-knowledge" / "quality" / "relations.yml"
        path.write_text(yaml.safe_dump({"relations": [
            {"id": "rel-1", "subject": "ku-term-x", "predicate": "instantiates",
             "object": "ku-term-missing"},
        ]}, allow_unicode=True), encoding="utf-8")
        code, results, out = self.audit()
        self.assertEqual(code, 1)
        self.assertIn("relation 两端可解析到 KU", self.failures(results))
        self.assertIn("ku-term-missing", out)

    def test_unregistered_predicate_is_reported(self):
        path = self.root / "04-knowledge" / "quality" / "relations.yml"
        path.write_text(yaml.safe_dump({"relations": [
            {"id": "rel-1", "subject": "ku-term-x", "predicate": "related_to",
             "object": "ku-term-x"},
        ]}, allow_unicode=True), encoding="utf-8")
        code, results, _ = self.audit()
        self.assertEqual(code, 1)
        self.assertIn("relation predicate 已登记且 approved", self.failures(results))

    def test_wrong_directory_type_is_reported(self):
        card = (self.root / "04-knowledge" / "units" / "terms" / "x.md")
        card.write_text(CARD.replace("type: term", "type: work"), encoding="utf-8")
        code, results, _ = self.audit()
        self.assertEqual(code, 1)
        self.assertIn("KU type 与目录一致", self.failures(results))

    def test_missing_source_ref_is_reported(self):
        (self.root / "02-sources" / "d" / "full.md").unlink()
        code, results, _ = self.audit()
        self.assertEqual(code, 1)
        self.assertIn("KU source_refs 指向的文件存在", self.failures(results))

    def test_stale_health_snapshot_is_reported(self):
        snapshot = self.root / "06-runtime" / "state" / "current-health.json"
        payload = json.loads(snapshot.read_text(encoding="utf-8"))
        payload["knowledge"]["units"] = 999
        snapshot.write_text(json.dumps(payload, ensure_ascii=False), encoding="utf-8")
        code, results, out = self.audit()
        self.assertEqual(code, 1)
        self.assertIn("health 快照与磁盘事实一致", self.failures(results))
        self.assertIn("999", out)

    def test_skill_name_mismatch_is_reported(self):
        path = self.root / ".agents" / "skills" / "01-intake" / "skill-0" / "SKILL.md"
        path.write_text(SKILL.format(name="另一个名字"), encoding="utf-8")
        code, results, _ = self.audit()
        self.assertEqual(code, 1)
        self.assertIn("SKILL.md 结构", "".join(self.failures(results)))


if __name__ == "__main__":
    unittest.main()
