#!/usr/bin/env python3
"""`scripts/write_health.py` 的两段式回写测试（标准库 unittest）。

覆盖：空仓库可生成、默认不写盘、`--fix` 前后 diff、`generated_at` 不触发差异。
"""

from __future__ import annotations

import contextlib
import importlib.util
import io
import json
import pathlib
import tempfile
import unittest

TESTS_DIR = pathlib.Path(__file__).resolve().parent
SCRIPT = TESTS_DIR.parent / "scripts" / "write_health.py"


def _load_module():
    spec = importlib.util.spec_from_file_location("write_health", SCRIPT)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


HEALTH = _load_module()
SNAPSHOT = pathlib.Path("06-runtime/state/current-health.json")


class WriteHealthTest(unittest.TestCase):
    def setUp(self):
        self._tmp = tempfile.TemporaryDirectory()
        self.root = pathlib.Path(self._tmp.name)

    def tearDown(self):
        self._tmp.cleanup()

    def run_cli(self, *extra: str) -> tuple[int, str]:
        buffer = io.StringIO()
        with contextlib.redirect_stdout(buffer):
            code = HEALTH.main(["--root", str(self.root), *extra])
        return code, buffer.getvalue()

    def snapshot(self) -> pathlib.Path:
        return self.root / SNAPSHOT

    def test_empty_repo_reports_missing_snapshot_without_writing(self):
        code, out = self.run_cli()
        self.assertEqual(code, 1, out)
        self.assertIn("文件不存在", out)
        self.assertFalse(self.snapshot().exists(), "默认模式不得写盘")

    def test_empty_repo_fix_generates_snapshot(self):
        code, out = self.run_cli("--fix")
        self.assertEqual(code, 0, out)
        self.assertTrue(self.snapshot().exists())
        payload = json.loads(self.snapshot().read_text(encoding="utf-8"))
        self.assertEqual(payload["sources"]["count"], 0)
        self.assertEqual(payload["knowledge"]["units"], 0)
        self.assertEqual(payload["knowledge"]["evidence"], 0)

    def test_second_run_is_idempotent(self):
        self.run_cli("--fix")
        before = self.snapshot().read_bytes()
        code, out = self.run_cli()
        self.assertEqual(code, 0, out)
        self.assertIn("一致", out)
        self.assertEqual(before, self.snapshot().read_bytes())

    def test_generated_at_alone_is_not_a_difference(self):
        self.run_cli("--fix")
        payload = json.loads(self.snapshot().read_text(encoding="utf-8"))
        payload["generated_at"] = "2000-01-01T00:00:00+00:00"
        self.snapshot().write_text(
            json.dumps(payload, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
        code, out = self.run_cli()
        self.assertEqual(code, 0, out)
        self.assertIn("一致", out)

    def test_disk_change_is_reported_then_fixed(self):
        self.run_cli("--fix")
        units = self.root / "04-knowledge" / "units" / "terms"
        units.mkdir(parents=True)
        (units / "new-card.md").write_text("---\nid: ku-term-new-card\n---\n", encoding="utf-8")

        code, out = self.run_cli()
        self.assertEqual(code, 1, out)
        self.assertIn("knowledge", out)
        self.assertNotEqual(
            json.loads(self.snapshot().read_text(encoding="utf-8"))["knowledge"]["units"], 1,
            "默认模式不得写盘")

        code, out = self.run_cli("--fix")
        self.assertEqual(code, 0, out)
        payload = json.loads(self.snapshot().read_text(encoding="utf-8"))
        self.assertEqual(payload["knowledge"]["units"], 1)


if __name__ == "__main__":
    unittest.main()
