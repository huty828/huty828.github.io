#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
为 GitHub Pages 站点生成静态目录索引。

作用
----
GitHub Pages 是纯静态托管，访问一个没有 index.html 的目录只会得到 404。
本脚本扫描仓库里的内容目录，为「每一个目录」生成一个 index.html，
页面上列出该目录下的全部子文件夹与文件：

  * 子文件夹 -> 链接到子文件夹自己的 index.html，可以逐级点进去（无限层）
  * 文本文件（.py/.md/.txt/.json …）-> 打开根目录的 viewer.html 在线查看源码
  * 其他文件 -> 直接打开原文件，同时提供「下载」按钮

用法
----
在仓库根目录执行：

    python tools/build_site.py
    git add -A
    git commit -m "更新目录索引"
    git push

新增/删除文件后重新运行一次即可。生成物（各目录的 index.html）需要提交到仓库。
"""

from __future__ import annotations

import html
import re
import sys
from pathlib import Path
from urllib.parse import quote

ROOT = Path(__file__).resolve().parents[1]

SITE_NAME = "胡天阳"
SITE_TAGLINE = "课程作业与学习资料归档"
REPO_URL = "https://github.com/huty828/huty828.github.io"

# 扫描时跳过的目录 / 文件（站点自身的基础设施，不属于课程内容）
ROOT_SKIP_DIRS = {"assets", "tools", "node_modules"}
ROOT_SKIP_FILES = {"README.md", "readme.md", "LICENSE", "LICENSE.md", "viewer.html"}
# 任何层级都跳过：生成的索引页本身、系统垃圾文件
SKIP_FILES = {"index.html", ".nojekyll", ".DS_Store", "Thumbs.db", "desktop.ini"}

# 首页卡片上给顶层目录写的一句说明（key 为目录名）
DESCRIPTIONS = {
    "25316081-胡天阳-第三次作业": "Python 程序设计 · 第 9 章课后作业（HM9_2 ～ HM9_15）",
}

TEXT_EXT = {
    ".py", ".pyw", ".txt", ".md", ".markdown", ".csv", ".tsv", ".json", ".xml",
    ".yaml", ".yml", ".html", ".htm", ".css", ".js", ".mjs", ".ts", ".c", ".h",
    ".cpp", ".hpp", ".java", ".sql", ".sh", ".bat", ".ps1", ".ini", ".cfg",
    ".toml", ".log", ".tex", ".r", ".go", ".rs",
}

KIND_BY_EXT = {
    ".py": "code", ".pyw": "code", ".js": "code", ".mjs": "code", ".ts": "code",
    ".html": "code", ".htm": "code", ".css": "code", ".json": "code", ".xml": "code",
    ".c": "code", ".h": "code", ".cpp": "code", ".hpp": "code", ".java": "code",
    ".sql": "code", ".sh": "code", ".bat": "code", ".ps1": "code",
    ".png": "image", ".jpg": "image", ".jpeg": "image", ".gif": "image",
    ".svg": "image", ".webp": "image", ".bmp": "image",
    ".pdf": "pdf",
    ".doc": "doc", ".docx": "doc", ".md": "doc", ".txt": "doc",
    ".zip": "archive", ".rar": "archive", ".7z": "archive", ".tar": "archive", ".gz": "archive",
    ".pyc": "bin", ".exe": "bin", ".dll": "bin", ".bin": "bin", ".pkl": "bin",
    ".npy": "bin", ".h5": "bin", ".class": "bin",
}

FOLDER_ICON = (
    '<path d="M3.5 7.5A2.5 2.5 0 0 1 6 5h3.6c.62 0 1.2.24 1.63.68l1.07 1.1c.2.2.47.32.75.32H18a2.5 2.5 0 0 1 2.5 2.5v7.9A2.5 2.5 0 0 1 18 20H6a2.5 2.5 0 0 1-2.5-2.5z" '
    'fill="currentColor" fill-opacity=".16"/>'
    '<path d="M3.5 7.5A2.5 2.5 0 0 1 6 5h3.6c.62 0 1.2.24 1.63.68l1.07 1.1c.2.2.47.32.75.32H18a2.5 2.5 0 0 1 2.5 2.5v7.9A2.5 2.5 0 0 1 18 20H6a2.5 2.5 0 0 1-2.5-2.5z" '
    'fill="none" stroke="currentColor" stroke-width="1.6" stroke-linejoin="round"/>'
)

FILE_ICON = (
    '<path d="M6.2 3.6h6.7l5.9 5.9v10.9H6.2z" fill="none" stroke="currentColor" '
    'stroke-width="1.6" stroke-linejoin="round"/>'
    '<path d="M12.9 3.6v5.9h5.9" fill="none" stroke="currentColor" stroke-width="1.6" '
    'stroke-linejoin="round"/>'
)


# --------------------------------------------------------------------------- #
# 工具函数
# --------------------------------------------------------------------------- #

def esc(text: str) -> str:
    return html.escape(str(text), quote=True)


def quote_path(path: str) -> str:
    """把 a/b/中文.py 编码成可放进 href 的形式。"""
    return "/".join(quote(seg) for seg in path.split("/"))


def human_size(size: int) -> str:
    if size < 1024:
        return f"{size} B"
    value = size / 1024.0
    for unit in ("KB", "MB", "GB", "TB"):
        if value < 1024 or unit == "TB":
            return f"{value:.1f} {unit}" if value < 10 else f"{value:.0f} {unit}"
        value /= 1024.0
    return f"{size} B"


def natural_key(name: str):
    parts = re.split(r"(\d+)", name.lower())
    return [(0, int(p), "") if p.isdigit() else (1, 0, p) for p in parts if p != ""]


def icon(kind: str) -> str:
    if kind == "folder":
        return f'<svg class="icon folder" viewBox="0 0 24 24" aria-hidden="true">{FOLDER_ICON}</svg>'
    return f'<svg class="icon {kind}" viewBox="0 0 24 24" aria-hidden="true">{FILE_ICON}</svg>'


def kind_of(name: str) -> str:
    return KIND_BY_EXT.get(Path(name).suffix.lower(), "file")


# --------------------------------------------------------------------------- #
# 扫描
# --------------------------------------------------------------------------- #

def scan(path: Path, depth: int = 0) -> dict:
    node = {"name": path.name, "dirs": [], "files": [], "n_files": 0, "bytes": 0}

    try:
        entries = sorted(path.iterdir(), key=lambda p: p.name.lower())
    except OSError as exc:  # 权限等问题不应中断整个构建
        print(f"  ! 跳过 {path}: {exc}", file=sys.stderr)
        return node

    for entry in entries:
        name = entry.name
        try:
            is_dir = entry.is_dir()
        except OSError:
            continue

        if is_dir:
            if name in ROOT_SKIP_DIRS and depth == 0:
                continue
            if name.startswith("."):
                continue
            child = scan(entry, depth + 1)
            node["dirs"].append(child)
            node["n_files"] += child["n_files"]
            node["bytes"] += child["bytes"]
        else:
            if name in SKIP_FILES:
                continue
            if name in ROOT_SKIP_FILES and depth == 0:
                continue
            if name.startswith("."):
                continue
            try:
                size = entry.stat().st_size
            except OSError:
                size = 0
            node["files"].append({"name": name, "size": size})
            node["n_files"] += 1
            node["bytes"] += size

    node["dirs"].sort(key=lambda d: (d["name"].startswith("__"), natural_key(d["name"])))
    node["files"].sort(key=lambda f: natural_key(f["name"]))
    return node


# --------------------------------------------------------------------------- #
# 页面片段
# --------------------------------------------------------------------------- #

def page(title: str, rel_root: str, body: str, description: str = "") -> str:
    desc = f'\n<meta name="description" content="{esc(description)}">' if description else ""
    return f"""<!DOCTYPE html>
<html lang="zh-CN">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{esc(title)}</title>{desc}
<link rel="stylesheet" href="{rel_root}assets/site.css">
</head>
<body>
<div class="wrap">
{body}
</div>
<script src="{rel_root}assets/site.js" defer></script>
</body>
</html>
"""


def topbar(rel_root: str, crumbs_html: str) -> str:
    home = rel_root or "./"
    return f"""  <header class="top">
    <a class="brand" href="{home}"><span class="dot"></span>{esc(SITE_NAME)}</a>
    <nav class="crumbs" aria-label="面包屑">
      {crumbs_html}
    </nav>
  </header>"""


def crumbs(segs: list[str], rel_root: str) -> str:
    parts = [f'<a href="{rel_root}">根目录</a>']
    for i, seg in enumerate(segs):
        parts.append('<span class="sep">›</span>')
        if i == len(segs) - 1:
            parts.append(f'<span class="current">{esc(seg)}</span>')
        else:
            up = "../" * (len(segs) - 1 - i)
            parts.append(f'<a href="{up}">{esc(seg)}</a>')
    return "\n      ".join(parts)


def entry_dir(child: dict, name: str) -> str:
    href = quote(name) + "/"
    count = len(child["dirs"]) + len(child["files"])
    size = f"{count} 项"
    return (
        f'<li class="entry dir" data-name="{esc(name)}">'
        f'<a class="name" href="{href}" title="{esc(name)}">{icon("folder")}'
        f'<span class="label">{esc(name)}</span><span class="chev">›</span></a>'
        f'<span class="size">{size}</span>'
        f'<span class="acts"></span>'
        f"</li>"
    )


def entry_file(name: str, size: int, rel_file: str, rel_root: str) -> str:
    ext = Path(name).suffix.lower()
    kind = kind_of(name)
    is_text = ext in TEXT_EXT
    href = f'{rel_root}viewer.html?file={quote_path(rel_file)}' if is_text else quote(name)
    chip = f'<a class="chip" href="{quote(name)}" download>下载</a>'
    return (
        f'<li class="entry file" data-name="{esc(name)}">'
        f'<a class="name" href="{href}" title="{esc(name)}">{icon(kind)}'
        f'<span class="label">{esc(name)}</span></a>'
        f'<span class="size">{human_size(size)}</span>'
        f'<span class="acts">{chip}</span>'
        f"</li>"
    )


# --------------------------------------------------------------------------- #
# 生成
# --------------------------------------------------------------------------- #

def render_dir(node: dict, segs: list[str]) -> str:
    depth = len(segs)
    rel_root = "../" * depth

    rows = [entry_dir(child, child["name"]) for child in node["dirs"]]
    for item in node["files"]:
        rel_file = "/".join(segs + [item["name"]])
        rows.append(entry_file(item["name"], item["size"], rel_file, rel_root))

    name = segs[-1]
    n_dirs = len(node["dirs"])
    n_files = len(node["files"])
    total = n_dirs + n_files

    meta_bits = [f"{n_files} 个文件", f"{n_dirs} 个子文件夹", f"共 {human_size(node['bytes'])}"]

    back_text = "← 返回根目录" if depth == 1 else f"← 返回上一级：{segs[-2]}"
    body = f"""{topbar(rel_root, crumbs(segs, rel_root))}

  <main>
    <a class="back" href="../">{esc(back_text)}</a>
    <div class="page-head">
      <h1>{esc(name)}</h1>
      <p class="meta">{' · '.join(meta_bits)}</p>
    </div>

    <div class="toolbar">
      <input id="filter" type="search" placeholder="筛选当前目录（按 / 键快速定位）" autocomplete="off" aria-label="筛选当前目录">
      <span class="count" id="count">共 {total} 项</span>
    </div>

    <ul class="list" id="list">
{chr(10).join('      ' + row for row in rows) if rows else '      <li class="entry"><span class="meta">这个文件夹是空的。</span></li>'}
    </ul>
    <p class="empty" id="empty" hidden>没有匹配的条目。</p>
  </main>

  <footer class="foot">
    <span>{n_files} 个文件 · {n_dirs} 个子文件夹 · 共 {human_size(node['bytes'])}</span>
    <a href="{REPO_URL}" target="_blank" rel="noopener">GitHub 仓库</a>
    <span>由 tools/build_site.py 生成</span>
  </footer>"""

    return page(f"{name} · {SITE_NAME}", rel_root, body, f"{name} 目录下的全部文件与子文件夹")


def render_root(tree: dict) -> str:
    cards = []
    for child in tree["dirs"]:
        name = child["name"]
        desc = DESCRIPTIONS.get(name, f"{len(child['files'])} 个文件 · 共 {human_size(child['bytes'])}")
        meta = f"{len(child['dirs'])} 个子文件夹 · {child['n_files']} 个文件 · 共 {human_size(child['bytes'])}"
        cards.append(
            f'<a class="card" href="{quote(name)}/">'
            f'<span class="card-top">{icon("folder")}<span class="card-title">{esc(name)}</span></span>'
            f'<span class="card-desc">{esc(desc)}</span>'
            f'<span class="card-meta">{meta}</span>'
            f"</a>"
        )

    total_files = tree["n_files"]
    total_bytes = human_size(tree["bytes"])

    body = f"""{topbar('', f'<a href="{REPO_URL}" target="_blank" rel="noopener">GitHub 仓库</a>')}

  <main>
    <section class="hero">
      <p class="eyebrow">25316081 · huty828 · GitHub Pages</p>
      <h1>{esc(SITE_NAME)}的学习资料</h1>
      <p class="lead">{esc(SITE_TAGLINE)}。点击下面的文件夹即可逐级浏览其中的所有文件与子文件夹，文本文件可在线查看源码，其他文件可直接下载。</p>
    </section>

    <h2 class="section-title">目录</h2>
    <div class="cards">
{chr(10).join('      ' + c for c in cards) if cards else '      <p class="empty">暂无目录。</p>'}
    </div>

    <p class="hint">共 {len(tree['dirs'])} 个顶层目录 · {total_files} 个文件 · {total_bytes}。进入任意文件夹后，用顶部的面包屑或「返回上一级」可以回到上层。</p>
  </main>

  <footer class="foot">
    <span>共 {len(tree['dirs'])} 个目录 · {total_files} 个文件</span>
    <a href="{REPO_URL}" target="_blank" rel="noopener">GitHub 仓库</a>
    <span>由 tools/build_site.py 生成</span>
  </footer>"""

    return page(SITE_NAME, "", body, "胡天阳的课程作业与学习资料，按文件夹逐级浏览")


def write_page(path: Path, content: str) -> None:
    path.write_text(content, encoding="utf-8", newline="\n")
    print(f"  + {path.relative_to(ROOT).as_posix()}")


def emit(node: dict, segs: list[str]) -> int:
    count = 0
    target = ROOT.joinpath(*segs) if segs else ROOT
    write_page(target / "index.html", render_dir(node, segs))
    count += 1
    for child in node["dirs"]:
        count += emit(child, segs + [child["name"]])
    return count


def main() -> int:
    print(f"扫描 {ROOT} …")
    tree = scan(ROOT)

    (ROOT / ".nojekyll").write_text("", encoding="utf-8", newline="\n")
    print("  + .nojekyll（关闭 Jekyll，确保 __pycache__ 等以下划线开头的目录也能访问）")

    write_page(ROOT / "index.html", render_root(tree))

    total = 1
    for child in tree["dirs"]:
        total += emit(child, [child["name"]])

    print(f"完成：生成 {total} 个目录页，{tree['n_files']} 个文件。")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
