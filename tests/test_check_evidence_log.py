#!/usr/bin/env python3
"""`scripts/check_evidence_log.py` 的回归测试（标准库 unittest）。

每个用例在临时目录里搭一个最小仓库（证据 + 日志 + 关系 + claim），
覆盖：全对应、缺行（K11 场景）、多行、id 重复、状态不一致、引用悬空。
"""

from __future__ import annotations

import contextlib
import importlib.util
import io
import json
import pathlib
import tempfile
import unittest

import yaml

TESTS_DIR = pathlib.Path(__file__).resolve().parent
SCRIPT = TESTS_DIR.parent / "scripts" / "check_evidence_log.py"


def _load_module():
    spec = importlib.util.spec_from_file_location("check_evidence_log", SCRIPT)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


CEL = _load_module()

LOG_HEADER = (
    "| timestamp | evidence_id | target | claim_scope | verification_level "
    "| outcome | reviewer | evidence_file |\n"
    "|---|---|---|---|---|---|---|---|\n"
)


def _evidence(eid: str, status: str = "applied", claim_id: str | None = None) -> dict:
    return {
        "evidence_id": eid, "claim_id": claim_id,
        "source_ref": "02-sources/fixture-doc/full.md",
        "location": {"start": 1, "end": 1}, "quote": "夹具原文",
        "interpretation": "合成夹具", "status": status,
        "collected_at": "2026-11-17", "collected_by": "agent",
    }


def _log_row(eid: str, outcome: str = "applied",
             evidence_file: str = "04-knowledge/quality/evidence/fixture.jsonl") -> str:
    return (f"| 2026-11-17 | {eid} | ku-term-fixture | single_source | source_backed_only "
            f"| {outcome} | agent | {evidence_file} |\n")


def build_repo(root: pathlib.Path, evidence: list[dict], log_rows: list[str],
               relations: list[dict] | None = None,
               claims: list[dict] | None = None) -> None:
    quality = root / "04-knowledge" / "quality"
    (quality / "evidence").mkdir(parents=True, exist_ok=True)
    body = "\n".join(json.dumps(row, ensure_ascii=False) for row in evidence)
    (quality / "evidence" / "fixture.jsonl").write_text(body + "\n", encoding="utf-8")
    (quality / "verification-log.md").write_text(
        "# 验证日志\n\n" + LOG_HEADER + "".join(log_rows), encoding="utf-8")
    (quality / "relations.yml").write_text(
        yaml.safe_dump({"relations": relations or []}, allow_unicode=True), encoding="utf-8")
    (quality / "claim-registry.yml").write_text(
        yaml.safe_dump({"claims": claims or []}, allow_unicode=True), encoding="utf-8")


class CheckEvidenceLogTest(unittest.TestCase):
    def setUp(self):
        self._tmp = tempfile.TemporaryDirectory()
        self.root = pathlib.Path(self._tmp.name)

    def tearDown(self):
        self._tmp.cleanup()

    def run_gate(self) -> tuple[int, str]:
        buffer = io.StringIO()
        with contextlib.redirect_stdout(buffer):
            code = CEL.main(["--root", str(self.root)])
        return code, buffer.getvalue()

    def test_all_correspond(self):
        build_repo(self.root, [_evidence("ev-1"), _evidence("ev-2")],
                   [_log_row("ev-1"), _log_row("ev-2")])
        code, out = self.run_gate()
        self.assertEqual(code, 0, out)
        self.assertIn("2 条 / 日志行 2 行", out)

    # —— K11 场景：写回了但没记日志 ——
    def test_missing_log_row_fails(self):
        build_repo(self.root, [_evidence("ev-1"), _evidence("ev-2")], [_log_row("ev-1")])
        code, out = self.run_gate()
        self.assertEqual(code, 1, out)
        self.assertIn("[FAIL] applied evidence 均有日志行（K11）", out)
        self.assertIn("ev-2", out)

    # 日志行比证据多：要么证据丢了，要么日志被手写
    def test_log_row_without_evidence_fails(self):
        build_repo(self.root, [_evidence("ev-1")], [_log_row("ev-1"), _log_row("ev-9")])
        code, out = self.run_gate()
        self.assertEqual(code, 1, out)
        self.assertIn("[FAIL] 日志行指向的 evidence 存在", out)
        self.assertIn("ev-9", out)

    def test_duplicate_log_rows_fail(self):
        build_repo(self.root, [_evidence("ev-1")], [_log_row("ev-1"), _log_row("ev-1")])
        code, out = self.run_gate()
        self.assertEqual(code, 1, out)
        self.assertIn("[FAIL] 日志行 evidence_id 不重复", out)

    def test_duplicate_evidence_id_fails(self):
        build_repo(self.root, [_evidence("ev-1"), _evidence("ev-1")], [_log_row("ev-1")])
        code, out = self.run_gate()
        self.assertEqual(code, 1, out)
        self.assertIn("[FAIL] evidence JSONL 可解析且字段齐全", out)

    def test_outcome_mismatch_fails(self):
        build_repo(self.root, [_evidence("ev-1", status="collected")], [_log_row("ev-1")])
        code, out = self.run_gate()
        self.assertEqual(code, 1, out)
        self.assertIn("[FAIL] 日志 outcome 与 evidence status 一致", out)

    def test_missing_evidence_file_fails(self):
        build_repo(self.root, [_evidence("ev-1")],
                   [_log_row("ev-1", evidence_file="04-knowledge/quality/evidence/gone.jsonl")])
        code, out = self.run_gate()
        self.assertEqual(code, 1, out)
        self.assertIn("[FAIL] 日志 evidence_file 路径存在", out)

    def test_dangling_relation_ref_fails(self):
        build_repo(self.root, [_evidence("ev-1")], [_log_row("ev-1")],
                   relations=[{"id": "rel-1", "evidence_refs": ["ev-404"]}])
        code, out = self.run_gate()
        self.assertEqual(code, 1, out)
        self.assertIn("[FAIL] relations.yml 的 evidence_refs 可解析", out)
        self.assertIn("ev-404", out)

    def test_dangling_claim_ref_fails(self):
        build_repo(self.root, [_evidence("ev-1")], [_log_row("ev-1")],
                   claims=[{"id": "clm-1", "evidence_refs": ["ev-404"]}])
        code, out = self.run_gate()
        self.assertEqual(code, 1, out)
        self.assertIn("[FAIL] claim-registry.yml 的 evidence_refs 可解析", out)

    def test_evidence_pointing_to_missing_claim_fails(self):
        build_repo(self.root, [_evidence("ev-1", claim_id="clm-404")], [_log_row("ev-1")])
        code, out = self.run_gate()
        self.assertEqual(code, 1, out)
        self.assertIn("[FAIL] evidence.claim_id 指向的 claim 存在", out)

    def test_empty_evidence_dir_fails(self):
        quality = self.root / "04-knowledge" / "quality"
        (quality / "evidence").mkdir(parents=True)
        (quality / "verification-log.md").write_text("# 验证日志\n", encoding="utf-8")
        code, out = self.run_gate()
        self.assertEqual(code, 1, out)
        self.assertIn("[FAIL] evidence JSONL 可解析且字段齐全", out)


if __name__ == "__main__":
    unittest.main()
