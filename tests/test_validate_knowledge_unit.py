#!/usr/bin/env python3
"""`scripts/validate_knowledge_unit.py` 的回归测试（标准库 unittest）。

覆盖两个已修盲点的回归用例：
  ① 盲点 1：0 条 bullet 时「要点每条带 [S#, L#]」不得空真通过。
     修复前实测：`empty-key-points.md` 22/23，其中该项为 PASS（`all([])` 为真）。
  ② 盲点 2：异体引用记法必须报「记法不识别」，不得静默忽略。
     修复前实测：`foreign-marker.md` 23/23 全 PASS，`[S1 §6]` 完全不可见。

夹具全部是合成的最小卡（`tests/fixtures/`），不引用 `02-sources/` 真实文件。
"""

from __future__ import annotations

import importlib.util
import pathlib
import subprocess
import sys
import unittest

TESTS_DIR = pathlib.Path(__file__).resolve().parent
ROOT = TESTS_DIR.parent
FIXTURES = TESTS_DIR / "fixtures"
SCRIPT = ROOT / "scripts" / "validate_knowledge_unit.py"


def _load_module():
    spec = importlib.util.spec_from_file_location("validate_knowledge_unit", SCRIPT)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


VKU = _load_module()


def _results(fixture: str) -> list[tuple[str, bool, str]]:
    return VKU.validate(FIXTURES / fixture)


def _named(results: list[tuple[str, bool, str]], needle: str) -> list[tuple[str, bool, str]]:
    return [item for item in results if needle in item[0]]


def _run_cli(*args: str) -> subprocess.CompletedProcess:
    return subprocess.run(
        [sys.executable, str(SCRIPT), *args],
        capture_output=True, text=True, encoding="utf-8", errors="replace",
    )


class ValidatorTest(unittest.TestCase):
    def test_valid_card_passes_every_check(self):
        results = _results("valid-card.md")
        failed = [(name, detail) for name, ok, detail in results if not ok]
        self.assertEqual(failed, [], f"合法夹具不应有失败项: {failed}")
        self.assertGreaterEqual(len(results), 20, "检查项数量异常，可能被意外删减")

    # —— 盲点 1 回归：空要点不得空真通过 ——
    def test_empty_key_points_does_not_pass_vacuously(self):
        results = _results("empty-key-points.md")
        marks = _named(results, "要点每条带")
        self.assertEqual(len(marks), 1, "应恰有一条「要点每条带标记」检查")
        name, ok, detail = marks[0]
        self.assertFalse(ok, "0 条 bullet 时该检查必须失败，不能因 all([]) 为真而通过")
        self.assertIn("空真", detail, f"失败原因应点明空真，实际: {detail}")

    def test_empty_key_points_also_fails_bullet_count(self):
        results = _results("empty-key-points.md")
        counts = _named(results, "要点 ≥3 条")
        self.assertEqual(len(counts), 1)
        self.assertFalse(counts[0][1])

    # —— 盲点 2 回归：异体记法必须显式报错 ——
    def test_foreign_marker_is_reported(self):
        results = _results("foreign-marker.md")
        notation = _named(results, "记法")
        self.assertEqual(len(notation), 1, "应恰有一条「标记记法可识别」检查")
        name, ok, detail = notation[0]
        self.assertFalse(ok, "存在异体记法时必须失败，不能静默计 0")
        self.assertIn("[S1 §6]", detail, f"失败详情应列出未识别的记号，实际: {detail}")

    def test_foreign_marker_card_otherwise_clean(self):
        """隔离性：除记法检查外其余全过，证明失败定位准确。"""
        results = _results("foreign-marker.md")
        failed = [name for name, ok, _ in results if not ok]
        self.assertEqual(len(failed), 1, f"只应有记法一项失败，实际: {failed}")

    # —— 基础回归：缺键与五节顺序 ——
    def test_missing_required_key(self):
        results = _results("missing-key.md")
        keys = _named(results, "13 必有键")
        self.assertFalse(keys[0][1])
        self.assertIn("summary", keys[0][2])

    def test_wrong_section_order(self):
        results = _results("wrong-section-order.md")
        order = _named(results, "五节")
        self.assertFalse(order[0][1])
        self.assertIn("要点", order[0][2])

    # —— 门禁语义：退出码与必填路径 ——
    def test_cli_exit_zero_on_valid_card(self):
        proc = _run_cli(str(FIXTURES / "valid-card.md"))
        self.assertEqual(proc.returncode, 0, proc.stdout + proc.stderr)
        self.assertIn("passed", proc.stdout)

    def test_cli_exit_one_on_failing_card(self):
        proc = _run_cli(str(FIXTURES / "empty-key-points.md"))
        self.assertEqual(proc.returncode, 1, proc.stdout + proc.stderr)

    def test_cli_without_path_is_usage_error(self):
        proc = _run_cli()
        self.assertEqual(proc.returncode, 2, "门禁不许回落默认文件，缺参数应按用法错误退出")
        self.assertIn("显式", proc.stderr)


if __name__ == "__main__":
    unittest.main()
