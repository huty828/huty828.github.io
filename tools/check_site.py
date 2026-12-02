#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
检查生成结果：确认每个页面里的链接都指向真实存在的文件或目录。

    python tools/check_site.py

退出码 0 表示全部链接有效。
"""

from __future__ import annotations

import re
import sys
from pathlib import Path
from urllib.parse import unquote, urlparse

ROOT = Path(__file__).resolve().parents[1]
SKIP_DIRS = {".git", "assets", "tools"}

HREF_RE = re.compile(r'(?:href|src)="([^"]+)"')


def pages() -> list[Path]:
    found = []
    for path in ROOT.rglob("*.html"):
        parts = set(path.relative_to(ROOT).parts[:-1])
        if parts & SKIP_DIRS:
            continue
        found.append(path)
    return sorted(found)


def check(page: Path) -> list[str]:
    problems: list[str] = []
    text = page.read_text(encoding="utf-8")

    for raw in HREF_RE.findall(text):
        if raw.startswith(("http://", "https://", "mailto:", "#", "javascript:")):
            continue

        parsed = urlparse(raw)
        target = unquote(parsed.path)

        if target in ("", "./"):
            continue

        # viewer.html?file=<仓库内相对路径>
        if target.endswith("viewer.html"):
            rel_file = Path(unquote(parsed.query.split("file=", 1)[-1])) if "file=" in parsed.query else None
            if rel_file is None:
                problems.append(f"{page.relative_to(ROOT)}: viewer 链接缺少 file 参数 -> {raw}")
            elif not (ROOT / rel_file).is_file():
                problems.append(f"{page.relative_to(ROOT)}: 预览目标不存在 -> {rel_file.as_posix()}")
            continue

        resolved = (page.parent / target).resolve()

        if target.endswith("/"):
            if not (resolved / "index.html").is_file():
                problems.append(f"{page.relative_to(ROOT)}: 目录缺少 index.html -> {target}")
        elif not resolved.is_file():
            problems.append(f"{page.relative_to(ROOT)}: 文件不存在 -> {target}")

    return problems


def main() -> int:
    all_problems: list[str] = []
    page_list = pages()

    for page in page_list:
        all_problems.extend(check(page))

    # 反向检查：仓库里的每个文件，都应该出现在它所在目录的页面中
    for html_page in page_list:
        if html_page.name != "index.html":
            continue
        folder = html_page.parent
        body = html_page.read_text(encoding="utf-8")
        for child in folder.iterdir():
            if child.name in {"index.html"} or child.name.startswith("."):
                continue
            if folder == ROOT and child.name in {"viewer.html", "assets", "tools"}:
                continue
            if child.name not in body:
                all_problems.append(f"{html_page.relative_to(ROOT)}: 页面未列出 {child.name}")

    print(f"检查 {len(page_list)} 个页面 …")
    if all_problems:
        print(f"发现 {len(all_problems)} 个问题：")
        for item in all_problems:
            print("  - " + item)
        return 1

    print("全部链接有效，页面条目完整。")
    return 0


if __name__ == "__main__":
    sys.exit(main())
