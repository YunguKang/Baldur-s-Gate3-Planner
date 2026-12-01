#!/usr/bin/env python3
"""Build data/en/ Markdown files from the crawl cache.

- Slugs are stable: data/manifest/pages.tsv keeps title → slug/section.
- Only rewrites a file when its source revision or the converter changed.

Usage:
  python3 tools/build.py                 # build everything in the cache
  python3 tools/build.py --section core-rules
"""
from __future__ import annotations

import argparse
import csv
import gzip
import json
import re
import sys
import unicodedata
from pathlib import Path

import yaml

sys.path.insert(0, str(Path(__file__).resolve().parent))
import taxonomy  # noqa: E402
import wikihtml  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent
CACHE = ROOT / ".cache"
DATA = ROOT / "data"
PAGES_TSV = DATA / "manifest" / "pages.tsv"
LICENSE = "CC BY-NC-SA 4.0 (source: bg3.wiki contributors)"
FIELDS = ["title", "slug", "section", "revid", "lastmod", "retrieved"]


def slugify(title: str) -> str:
    t = title.replace("_", " ")
    t = t.replace("&", " and ").replace("+", " plus ")
    t = unicodedata.normalize("NFKD", t).encode("ascii", "ignore").decode()
    t = re.sub(r"['’]", "", t).lower()
    t = re.sub(r"[^a-z0-9]+", "-", t).strip("-")
    return t or "page"


def load_registry() -> dict[str, dict]:
    reg = {}
    if PAGES_TSV.exists():
        with PAGES_TSV.open(encoding="utf-8") as f:
            for row in csv.DictReader(f, delimiter="\t"):
                reg[row["title"]] = row
    return reg


def save_registry(reg: dict[str, dict]):
    PAGES_TSV.parent.mkdir(parents=True, exist_ok=True)
    with PAGES_TSV.open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=FIELDS, delimiter="\t", lineterminator="\n")
        w.writeheader()
        for t in sorted(reg):
            w.writerow({k: reg[t].get(k, "") for k in FIELDS})


def load_index() -> dict[str, dict]:
    idx = {}
    for line in (CACHE / "index.jsonl").read_text(encoding="utf-8").splitlines():
        rec = json.loads(line)
        if rec.get("status") == 200:
            idx[rec["title"]] = rec
    return idx


def content_categories(cats: list[str] | None) -> list[str]:
    return [c for c in (cats or []) if not wikihtml.MAINTENANCE_CATEGORY_PATTERNS.match(c)]


def frontmatter(meta: dict) -> str:
    return "---\n" + yaml.safe_dump(meta, allow_unicode=True, sort_keys=False,
                                    width=1000) + "---\n\n"


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--section", help="only build pages whose section starts with this")
    ap.add_argument("--force", action="store_true")
    args = ap.parse_args()

    red_cache = CACHE / "redirects.tsv"
    if red_cache.exists():
        (DATA / "manifest" / "redirects.tsv").write_text(
            red_cache.read_text(encoding="utf-8"), encoding="utf-8")
    idx = load_index()
    reg = load_registry()
    used = {(r["section"], r["slug"]) for r in reg.values()}
    built = skipped = 0
    for title, rec in sorted(idx.items()):
        if rec.get("redirect"):
            continue
        section = taxonomy.assign(title, rec.get("categories"))
        if args.section and not section.startswith(args.section):
            continue
        entry = reg.get(title)
        moved = False
        if entry and entry["section"] != section:
            moved = True
            # section changed by a taxonomy update: move the file(s)
            for lang in ("en", "ko"):
                old = DATA / lang / entry["section"] / f"{entry['slug']}.md"
                if old.exists():
                    new = DATA / lang / section / f"{entry['slug']}.md"
                    new.parent.mkdir(parents=True, exist_ok=True)
                    old.rename(new)
            used.discard((entry["section"], entry["slug"]))
            entry["section"] = section
            used.add((section, entry["slug"]))
        if not entry:
            base = slugify(title)
            slug, n = base, 2
            while (section, slug) in used:
                slug, n = f"{base}-{n}", n + 1
            used.add((section, slug))
            entry = {"title": title, "slug": slug, "section": section}
            reg[title] = entry
        out = DATA / "en" / section / f"{entry['slug']}.md"
        if (out.exists() and not args.force and not moved
                and str(entry.get("revid")) == str(rec.get("revid"))):
            skipped += 1
            continue
        html = gzip.decompress((CACHE / "html" / rec["file"]).read_bytes()).decode(
            "utf-8", "replace")
        conv = wikihtml.convert(html)
        meta = {
            "id": entry["slug"],
            "title_en": conv["title"] or title.replace("_", " "),
            "section": section,
            "source_url": f"https://bg3.wiki/wiki/{title}",
            "source_revision": rec.get("revid"),
            "source_lastmod": rec.get("lastmod"),
            "retrieved": (rec.get("fetched") or "")[:10],
            "license": LICENSE,
            "wiki_categories": content_categories(rec.get("categories")),
        }
        if conv["uids"]:
            meta["uids"] = conv["uids"]
        if conv["properties"]:
            meta["properties"] = conv["properties"]
        out.parent.mkdir(parents=True, exist_ok=True)
        body = f"# {meta['title_en']}\n\n" + conv["body"]
        out.write_text(frontmatter(meta) + body, encoding="utf-8")
        entry.update(revid=rec.get("revid"), lastmod=rec.get("lastmod"),
                     retrieved=meta["retrieved"])
        built += 1
    save_registry(reg)
    print(f"built {built}, unchanged {skipped}, registry {len(reg)}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
