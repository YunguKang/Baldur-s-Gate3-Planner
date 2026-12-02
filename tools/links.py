#!/usr/bin/env python3
"""Rewrite internal links between local pages.

Every internal link is either
  - a relative path to another .md file in the same language tree, or
  - an absolute https://bg3.wiki/wiki/<Title> URL (target not available locally yet).

This pass is idempotent: run it after each build/translation batch so links to
newly added pages become local, and links to moved pages are repaired.

  python3 tools/links.py            # both data/en and data/ko
  python3 tools/links.py ko
"""
from __future__ import annotations

import csv
import os
import re
import sys
import urllib.parse
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "data"
PAGES_TSV = DATA / "manifest" / "pages.tsv"
REDIRECTS_TSV = DATA / "manifest" / "redirects.tsv"
WIKI = "https://bg3.wiki/wiki/"
LINK_RE = re.compile(r"\]\(((?:[^()\s]|\([^()\s]*\))+)\)")


def norm_title(t: str) -> str:
    t = urllib.parse.unquote(t).replace(" ", "_")
    return t[:1].upper() + t[1:] if t else t


def load_maps():
    by_title, by_path, slugs = {}, {}, {}
    with PAGES_TSV.open(encoding="utf-8") as f:
        for row in csv.DictReader(f, delimiter="\t"):
            rel = f"{row['section']}/{row['slug']}.md"
            by_title[row["title"]] = rel
            by_path[rel] = row["title"]
            slugs.setdefault(row["slug"], []).append(row["title"])
    # pages that moved between sections: old paths still resolve by unique slug
    by_path["__slug__"] = {k: v[0] for k, v in slugs.items() if len(v) == 1}
    redirects = {}
    if REDIRECTS_TSV.exists():
        with REDIRECTS_TSV.open(encoding="utf-8") as f:
            for row in csv.DictReader(f, delimiter="\t"):
                redirects[row["from"]] = row["to"]
    return by_title, by_path, redirects


def target_title(url: str, file_rel_dir: str, by_path: dict, redirects: dict):
    """Return (title, fragment) for an internal link, or None for external links."""
    if url.startswith(WIKI):
        page, _, frag = url[len(WIKI):].partition("#")
        title = norm_title(page)
        if title in redirects:
            title, _, rfrag = redirects[title].partition("#")
            frag = frag or rfrag
        return title, frag
    if url.endswith(".md") or ".md#" in url:
        path, _, frag = url.partition("#")
        rel = os.path.normpath(os.path.join(file_rel_dir, path)).replace(os.sep, "/")
        if rel in by_path:
            return by_path[rel], frag
        slug = rel.rsplit("/", 1)[-1][:-3]
        if slug in by_path.get("__slug__", {}):
            return by_path["__slug__"][slug], frag
    return None


def rewrite_file(f: Path, tree: Path, by_title, by_path, redirects) -> int:
    text = f.read_text(encoding="utf-8")
    rel_dir = str(f.parent.relative_to(tree)).replace(os.sep, "/")
    changed = 0

    def repl(m):
        nonlocal changed
        url = m.group(1)
        tt = target_title(url, rel_dir, by_path, redirects)
        if not tt:
            return m.group(0)
        title, frag = tt
        rel = by_title.get(title)
        if rel and (tree / rel).exists():
            new = os.path.relpath(tree / rel, f.parent).replace(os.sep, "/")
        else:
            new = WIKI + urllib.parse.quote(title, safe=":_()',!-.&/") + (f"#{frag}" if frag else "")
        if new != url:
            changed += 1
            return f"]({new})"
        return m.group(0)

    # only touch the body, never the frontmatter
    if text.startswith("---\n"):
        end = text.index("\n---\n", 4) + 5
        head, body = text[:end], text[end:]
    else:
        head, body = "", text
    new_body = LINK_RE.sub(repl, body)
    if changed:
        f.write_text(head + new_body, encoding="utf-8")
    return changed


def main(langs: list[str]) -> int:
    by_title, by_path, redirects = load_maps()
    for lang in langs or ["en", "ko"]:
        tree = DATA / lang
        if not tree.exists():
            continue
        files = changed_links = 0
        for f in tree.rglob("*.md"):
            n = rewrite_file(f, tree, by_title, by_path, redirects)
            files += bool(n)
            changed_links += n
        print(f"{lang}: rewrote {changed_links} links in {files} files")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
