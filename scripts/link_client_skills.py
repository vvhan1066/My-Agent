#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""把 .agents/skills 下的技能以目录链接方式暴露到客户端发现路径。

支持两个客户端（两者都只扫「一层」，故需拍平）：
    .claude/skills/<name>  → Claude Code
    .codex/skills/<name>   → Codex CLI / Codex 桌面版

职责（纯机械）：建立 / 刷新目录链接，使客户端能发现技能。
不做的事：不复制 SKILL.md、不改技能内容、不写任何语义规则。

唯一事实源是 .agents/skills/；.claude/skills/ 与 .codex/skills/ 只是本机适配层，
均已加入 .gitignore。改技能只改 .agents/skills/，链接自动生效（除非新增/删除技能）。

用法：
    python scripts/link_client_skills.py                    # 两个客户端都建立/刷新
    python scripts/link_client_skills.py --client codex     # 只做 Codex
    python scripts/link_client_skills.py --client claude    # 只做 Claude Code
    python scripts/link_client_skills.py --check            # 只检查，不写
    python scripts/link_client_skills.py --remove           # 移除本脚本建立的链接
"""

import argparse
import os
import subprocess
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SRC = os.path.join(ROOT, ".agents", "skills")

CLIENTS = {
    "claude": os.path.join(ROOT, ".claude", "skills"),
    "codex": os.path.join(ROOT, ".codex", "skills"),
}


def discover():
    """返回 [(skill_name, abs_source_path)]，按名字排序。"""
    found = []
    for group in sorted(os.listdir(SRC)):
        group_dir = os.path.join(SRC, group)
        if not os.path.isdir(group_dir):
            continue
        for name in sorted(os.listdir(group_dir)):
            skill_dir = os.path.join(group_dir, name)
            if os.path.isfile(os.path.join(skill_dir, "SKILL.md")):
                found.append((name, skill_dir))
    return found


def is_link(path):
    """Windows junction 与 POSIX symlink 都算链接。"""
    if os.path.islink(path):
        return True
    if sys.platform == "win32":
        try:
            out = subprocess.run(
                ["cmd", "/c", "dir", "/AL", os.path.dirname(path)],
                capture_output=True, text=True, encoding="gbk", errors="replace",
            ).stdout
            return os.path.basename(path) in out
        except Exception:
            return False
    return False


def make_link(src, dst):
    os.makedirs(os.path.dirname(dst), exist_ok=True)
    if os.path.exists(dst) or is_link(dst):
        if not is_link(dst):
            raise SystemExit(
                "拒绝覆盖真实目录（可能是复制品，请先人工处理）：%s" % dst
            )
        remove_link(dst)
    if sys.platform == "win32":
        r = subprocess.run(
            ["cmd", "/c", "mklink", "/J", dst, src],
            capture_output=True, text=True, encoding="gbk", errors="replace",
        )
        if r.returncode != 0:
            raise SystemExit("mklink 失败：%s\n%s" % (dst, r.stdout + r.stderr))
    else:
        os.symlink(src, dst, target_is_directory=True)


def remove_link(dst):
    if sys.platform == "win32":
        # 目录链接用 rmdir 移除，不会删到目标内容
        subprocess.run(["cmd", "/c", "rmdir", dst], capture_output=True)
    else:
        os.unlink(dst)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--check", action="store_true", help="只检查不写")
    ap.add_argument("--remove", action="store_true", help="移除链接")
    ap.add_argument("--client", choices=sorted(CLIENTS), help="只处理某个客户端，默认全部")
    args = ap.parse_args()

    targets = [args.client] if args.client else sorted(CLIENTS)

    skills = discover()
    if not skills:
        raise SystemExit("未在 %s 下找到任何 SKILL.md" % SRC)

    if args.remove:
        n = 0
        for client in targets:
            for name, _ in skills:
                dst = os.path.join(CLIENTS[client], name)
                if is_link(dst):
                    remove_link(dst)
                    n += 1
        print("已移除 %d 个链接（%s）" % (n, ", ".join(targets)))
        return 0

    if args.check:
        rc = 0
        for client in targets:
            bad = []
            for name, _ in skills:
                dst = os.path.join(CLIENTS[client], name)
                if not (is_link(dst) and os.path.isfile(os.path.join(dst, "SKILL.md"))):
                    bad.append(name)
            if bad:
                print("[FAIL] %s 未就绪：%s" % (client, ", ".join(bad)))
                rc = 1
            else:
                print("[OK] %s：%d/%d 个技能链接就绪" % (client, len(skills), len(skills)))
        return rc

    for client in targets:
        dst_root = CLIENTS[client]
        for name, src in skills:
            make_link(src, os.path.join(dst_root, name))
        print("已建立 %d 个技能链接 → %s" % (len(skills), dst_root))
    print("唯一事实源：%s（改技能只改这里）" % SRC)
    return 0


if __name__ == "__main__":
    sys.exit(main())
