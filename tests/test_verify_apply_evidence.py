#!/usr/bin/env python3
"""`scripts/verify_apply_evidence.py` 的回归测试（标准库 unittest）。

覆盖：dry-run 不写盘、原子写回（证据 + 日志同事务）、未批准 change-set 拒绝、
quote 非逐字子串拒绝、状态迁移拒绝、缺日志映射拒绝、中途失败回滚。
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
SCRIPTS = TESTS_DIR.parent / "scripts"

SOURCE = "02-sources/d/full.md"
TARGET = "04-knowledge/quality/evidence/d.jsonl"
LOG = "04-knowledge/quality/verification-log.md"


def _load(name: str):
    spec = importlib.util.spec_from_file_location(name, SCRIPTS / f"{name}.py")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


VAF = _load("verify_apply_evidence")
CHECK = _load("check_evidence_log")


def _record(eid: str, status: str = "collected", quote: str = "本段二\n本段三") -> dict:
    return {
        "evidence_id": eid, "claim_id": "clm-20261118-001",
        "source_ref": SOURCE, "location": {"start": 2, "end": 3},
        "quote": quote, "interpretation": "夹具",
        "status": status, "collected_at": "2026-11-18", "collected_by": "agent",
    }


LOG_HEADER = (
    "| timestamp | evidence_id | target | claim_scope | verification_level "
    "| outcome | reviewer | evidence_file |\n"
    "|---|---|---|---|---|---|---|---|\n"
    "| 2026-11-17 | ev-20261118-001 | ku-term-x | single_source | source_backed_only "
    "| applied | agent | 04-knowledge/quality/evidence/d.jsonl |\n"
)


class VerifyApplyEvidenceTest(unittest.TestCase):
    def setUp(self):
        self._tmp = tempfile.TemporaryDirectory()
        self.root = pathlib.Path(self._tmp.name)
        self.build_repo()

    def tearDown(self):
        self._tmp.cleanup()

    def build_repo(self) -> None:
        (self.root / "02-sources" / "d").mkdir(parents=True)
        (self.root / SOURCE).write_text("本段一\n本段二\n本段三\n本段四\n", encoding="utf-8")
        quality = self.root / "04-knowledge" / "quality"
        (quality / "evidence").mkdir(parents=True)
        (quality / "evidence" / "d.jsonl").write_text(
            json.dumps(_record("ev-20261118-001", status="applied"), ensure_ascii=False) + "\n",
            encoding="utf-8")
        (quality / "claim-registry.yml").write_text(yaml.safe_dump({"claims": [
            {"id": "clm-20261118-001", "subject_refs": ["ku-term-x"]},
        ]}, allow_unicode=True), encoding="utf-8")
        (self.root / LOG).write_text("# 验证日志\n\n" + LOG_HEADER, encoding="utf-8")

        staging = self.root / "03-processing" / "d"
        staging.mkdir(parents=True)
        (staging / "staged.jsonl").write_text(
            json.dumps(_record("ev-20261118-002"), ensure_ascii=False) + "\n", encoding="utf-8")

        self.changeset = {
            "changeset_id": "cs-20261118-001",
            "approved": True,
            "approved_by": "user",
            "approved_at": "2026-11-18",
            "reviewer": "agent",
            "staged_file": "03-processing/d/staged.jsonl",
            "target_file": TARGET,
            "log_defaults": {"claim_scope": "single_source",
                             "verification_level": "source_backed_only"},
            "log_targets": {"ev-20261118-002": "ku-term-x"},
        }
        self.write_changeset()

    def write_changeset(self, **overrides) -> pathlib.Path:
        payload = dict(self.changeset, **overrides)
        path = self.root / "changeset.json"
        path.write_text(json.dumps(payload, ensure_ascii=False), encoding="utf-8")
        return path

    def run_cli(self, *extra: str, path: pathlib.Path | None = None) -> tuple[int, str]:
        changeset = path or self.write_changeset()
        buffer = io.StringIO()
        with contextlib.redirect_stdout(buffer):
            code = VAF.main([str(changeset), "--root", str(self.root), *extra])
        return code, buffer.getvalue()

    def target_text(self) -> str:
        return (self.root / TARGET).read_text(encoding="utf-8")

    def log_text(self) -> str:
        return (self.root / LOG).read_text(encoding="utf-8")

    # —— dry-run ——
    def test_dry_run_does_not_write(self):
        before_target, before_log = self.target_text(), self.log_text()
        code, out = self.run_cli()
        self.assertEqual(code, 0, out)
        self.assertIn("dry-run", out)
        self.assertEqual(before_target, self.target_text())
        self.assertEqual(before_log, self.log_text())

    # —— 写回 ——
    def test_apply_writes_evidence_and_log_together(self):
        code, out = self.run_cli("--apply")
        self.assertEqual(code, 0, out)
        target = self.target_text()
        self.assertIn("ev-20261118-002", target)
        self.assertIn('"status": "applied"', target)
        log = self.log_text()
        self.assertIn("ev-20261118-002", log)
        self.assertLess(log.index("ev-20261118-001"), log.index("ev-20261118-002"),
                        "日志行应追加在主表末尾")

    def test_apply_keeps_log_gate_green(self):
        self.run_cli("--apply")
        buffer = io.StringIO()
        with contextlib.redirect_stdout(buffer):
            code = CHECK.main(["--root", str(self.root)])
        self.assertEqual(code, 0, buffer.getvalue())
        self.assertIn("2 条 / 日志行 2 行", buffer.getvalue())

    # —— 拒绝路径 ——
    def test_unapproved_changeset_is_rejected(self):
        self.write_changeset(approved=False)
        code, out = self.run_cli("--apply", path=self.root / "changeset.json")
        self.assertEqual(code, 1, out)
        self.assertIn("change-set 已批准", out)
        self.assertNotIn("ev-20261118-002", self.target_text())

    def test_quote_must_be_exact_substring(self):
        (self.root / "03-processing/d/staged.jsonl").write_text(
            json.dumps(_record("ev-20261118-002", quote="改写过的一句话"),
                       ensure_ascii=False) + "\n", encoding="utf-8")
        code, out = self.run_cli("--apply")
        self.assertEqual(code, 1, out)
        self.assertIn("quote 是覆盖行的逐字子串", out)
        self.assertNotIn("ev-20261118-002", self.target_text())

    def test_status_must_start_from_collected(self):
        (self.root / "03-processing/d/staged.jsonl").write_text(
            json.dumps(_record("ev-20261118-002", status="applied"), ensure_ascii=False) + "\n",
            encoding="utf-8")
        code, out = self.run_cli("--apply")
        self.assertEqual(code, 1, out)
        self.assertIn("状态迁移合法", out)

    def test_missing_log_mapping_is_rejected(self):
        self.write_changeset(log_targets={})
        code, out = self.run_cli("--apply", path=self.root / "changeset.json")
        self.assertEqual(code, 1, out)
        self.assertIn("日志 target 映射", out)

    def test_duplicate_evidence_id_is_rejected(self):
        (self.root / "03-processing/d/staged.jsonl").write_text(
            json.dumps(_record("ev-20261118-001"), ensure_ascii=False) + "\n", encoding="utf-8")
        self.changeset["log_targets"] = {"ev-20261118-001": "ku-term-x"}
        self.write_changeset()
        code, out = self.run_cli("--apply", path=self.root / "changeset.json")
        self.assertEqual(code, 1, out)
        self.assertIn("不与目标文件重复", out)

    # —— 回滚 ——
    def test_commit_rolls_back_on_midway_failure(self):
        first = self.root / "a.txt"
        second = self.root / "b.txt"
        first.write_text("旧A", encoding="utf-8")
        second.write_text("旧B", encoding="utf-8")

        calls = {"n": 0}

        def flaky_replace(src, dst):
            calls["n"] += 1
            if calls["n"] == 2:
                raise OSError("模拟写盘中断")
            pathlib.Path(dst).write_bytes(pathlib.Path(src).read_bytes())

        with self.assertRaises(OSError):
            VAF.commit({first: "新A", second: "新B"}, replace=flaky_replace)

        self.assertEqual(first.read_text(encoding="utf-8"), "旧A", "已写入的文件必须回滚")
        self.assertEqual(second.read_text(encoding="utf-8"), "旧B")


if __name__ == "__main__":
    unittest.main()
