#!/usr/bin/env python3
"""派生生成器的冒烟测试（标准库 unittest）。

当前覆盖 `scripts/build_output_index.py`（K9）：默认只报告、`--fix` 才写、
二次运行逐字节幂等；条目层格式问题不生成索引。

后续派生脚本（skill_registry / runtime_index / graph_data）落地时并入本文件。
"""

from __future__ import annotations

import contextlib
import importlib.util
import io
import pathlib
import tempfile
import unittest

TESTS_DIR = pathlib.Path(__file__).resolve().parent
SCRIPT = TESTS_DIR.parent / "scripts" / "build_output_index.py"


def _load_module():
    spec = importlib.util.spec_from_file_location("build_output_index", SCRIPT)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


INDEXER = _load_module()
INDEX = pathlib.Path("05-outputs/index/index.md")


def draft(output_id: str, title: str, status: str, created: str,
          file_back: str = "pending", body: str = "# 草稿\n") -> str:
    return (
        "---\n"
        f"output_id: {output_id}\n"
        f"title: {title}\n"
        f"status: {status}\n"
        f"created: {created}\n"
        f"file_back: {file_back}\n"
        "---\n"
        f"{body}"
    )


class BuildOutputIndexTest(unittest.TestCase):
    def setUp(self):
        self._tmp = tempfile.TemporaryDirectory()
        self.root = pathlib.Path(self._tmp.name)
        self.outputs = self.root / "05-outputs"
        (self.outputs / "drafts").mkdir(parents=True)
        (self.outputs / "index").mkdir()
        (self.outputs / ".gitkeep").write_text("", encoding="utf-8")

    def tearDown(self):
        self._tmp.cleanup()

    def run_cli(self, *extra: str) -> tuple[int, str]:
        buffer = io.StringIO()
        with contextlib.redirect_stdout(buffer):
            code = INDEXER.main(["--root", str(self.root), *extra])
        return code, buffer.getvalue()

    def index(self) -> pathlib.Path:
        return self.root / INDEX

    def write_draft(self, name: str, text: str) -> pathlib.Path:
        path = self.outputs / "drafts" / name
        path.write_text(text, encoding="utf-8")
        return path

    def test_missing_index_reported_and_not_written(self):
        code, out = self.run_cli()
        self.assertEqual(code, 1, out)
        self.assertIn("不存在", out)
        self.assertFalse(self.index().exists(), "默认模式不得写盘")

    def test_fix_writes_index_and_second_run_is_idempotent(self):
        self.write_draft("brief-a.md",
                         draft("out-20261117-001", "石器工具简报", "draft", "2026-11-17",
                               body="# 简报\n[→ file_back pending]\n"))
        code, out = self.run_cli("--fix")
        self.assertEqual(code, 0, out)
        text = self.index().read_text(encoding="utf-8")
        self.assertIn("不要手改", text)
        self.assertIn("out-20261117-001", text)
        self.assertIn("石器工具简报", text)
        self.assertIn("../drafts/brief-a.md", text)

        before = self.index().read_bytes()
        code, out = self.run_cli()
        self.assertEqual(code, 0, out)
        self.assertIn("一致", out)
        self.assertEqual(before, self.index().read_bytes(), "二次运行必须逐字节幂等")

    def test_fix_output_has_no_timestamp(self):
        self.write_draft("brief-a.md",
                         draft("out-20261117-001", "简报", "draft", "2026-11-17"))
        self.run_cli("--fix")
        text = self.index().read_text(encoding="utf-8")
        self.assertNotIn("generated_at", text)
        self.assertNotIn("2026-11-17T", text)

    def test_entries_sorted_by_created_desc(self):
        self.write_draft("old.md",
                         draft("out-20261110-001", "旧", "draft", "2026-11-10"))
        self.write_draft("new.md",
                         draft("out-20261117-001", "新", "draft", "2026-11-17"))
        self.run_cli("--fix")
        text = self.index().read_text(encoding="utf-8")
        self.assertLess(text.index("out-20261117-001"), text.index("out-20261110-001"))

    def test_stale_index_reported_then_fixed(self):
        self.write_draft("brief-a.md",
                         draft("out-20261117-001", "简报", "draft", "2026-11-17"))
        self.run_cli("--fix")
        self.write_draft("brief-b.md",
                         draft("out-20261117-002", "第二篇", "draft", "2026-11-17"))

        code, out = self.run_cli()
        self.assertEqual(code, 1, out)
        self.assertIn("内容过期", out)
        self.assertNotIn("out-20261117-002", self.index().read_text(encoding="utf-8"),
                         "默认模式不得写盘")

        code, out = self.run_cli("--fix")
        self.assertEqual(code, 0, out)
        self.assertIn("out-20261117-002", self.index().read_text(encoding="utf-8"))

    def test_missing_frontmatter_blocks_generation(self):
        self.write_draft("loose.md", "# 没有 frontmatter 的草稿\n")
        code, out = self.run_cli("--fix")
        self.assertEqual(code, 1, out)
        self.assertIn("[FAIL]", out)
        self.assertIn("缺 frontmatter", out)
        self.assertFalse(self.index().exists(), "条目层失败时不得生成索引")

    def test_duplicate_output_id_blocks_generation(self):
        self.write_draft("a.md", draft("out-20261117-001", "甲", "draft", "2026-11-17"))
        self.write_draft("b.md", draft("out-20261117-001", "乙", "draft", "2026-11-17"))
        code, out = self.run_cli("--fix")
        self.assertEqual(code, 1, out)
        self.assertIn("output_id 重复", out)
        self.assertFalse(self.index().exists())

    def test_bad_id_format_and_date_are_reported(self):
        self.write_draft("a.md", draft("out-2026-001", "甲", "draft", "2026/11/17"))
        code, out = self.run_cli()
        self.assertEqual(code, 1, out)
        self.assertIn("output_id 格式非法", out)
        self.assertIn("created 不是 YYYY-MM-DD", out)

    def test_readme_and_index_are_not_entries(self):
        (self.outputs / "README.md").write_text("# 输出层\n", encoding="utf-8")
        self.write_draft("a.md", draft("out-20261117-001", "甲", "draft", "2026-11-17"))
        self.run_cli("--fix")
        text = self.index().read_text(encoding="utf-8")
        self.assertNotIn("05-outputs/README.md", text)
        self.assertNotIn("index/index.md", text)

    def test_pipe_in_title_is_escaped(self):
        self.write_draft("a.md",
                         draft("out-20261117-001", "甲 | 乙", "draft", "2026-11-17"))
        self.run_cli("--fix")
        row = [line for line in self.index().read_text(encoding="utf-8").splitlines()
               if "out-20261117-001" in line][0]
        self.assertEqual(row.count(" | "), 5, row)
        self.assertIn("甲 \\| 乙", row)


if __name__ == "__main__":
    unittest.main()
