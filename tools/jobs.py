#!/usr/bin/env python3
"""Translation progress and batch planning.

  python3 tools/jobs.py status [section-prefix]
      Per section: English pages, Korean pages, stale Korean pages (source
      revision differs), and words still to translate.

  python3 tools/jobs.py plan <section-prefix> <out-dir> [--max-words 7000]
                            [--max-pages 40] [--prompts]
      Write batch files (one data/en path per line) for pages that have no
      Korean version or a stale one, packed up to --max-words / --max-pages
      each. With --prompts, also write <batch>.prompt.md for a translator
      agent from tools/prompts/translate_batch.md. Prints the batch base
      paths (without extension), one per line, on stdout.
"""
from __future__ import annotations

import argparse
import re
from collections import defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
EN = ROOT / "data" / "en"
KO = ROOT / "data" / "ko"
URL_RE = re.compile(r"\]\([^)]*\)")


def words(path: Path) -> int:
    text = path.read_text(encoding="utf-8")
    if text.startswith("---\n"):
        text = text[text.index("\n---\n", 4) + 5:]
    return len(URL_RE.sub("]", text).split())


def revision(path: Path) -> str:
    m = re.search(r"^source_revision: (.+)$", path.read_text(encoding="utf-8"), re.M)
    return m.group(1).strip() if m else ""


def pending(prefix: str):
    for en in sorted((EN / prefix).rglob("*.md")) if (EN / prefix).exists() else []:
        ko = KO / en.relative_to(EN)
        if not ko.exists():
            yield en, "new"
        elif revision(ko) != revision(en):
            yield en, "stale"


def status(prefix: str):
    rows = defaultdict(lambda: [0, 0, 0, 0])
    for en in sorted((EN / prefix).rglob("*.md")):
        sec = str(en.parent.relative_to(EN))
        ko = KO / en.relative_to(EN)
        r = rows[sec]
        r[0] += 1
        if ko.exists():
            r[1] += 1
            if revision(ko) != revision(en):
                r[2] += 1
                r[3] += words(en)
        else:
            r[3] += words(en)
    tot = [0, 0, 0, 0]
    print(f"{'section':32} {'en':>6} {'ko':>6} {'stale':>6} {'words left':>11}")
    for sec in sorted(rows):
        r = rows[sec]
        tot = [a + b for a, b in zip(tot, r)]
        print(f"{sec:32} {r[0]:6} {r[1]:6} {r[2]:6} {r[3]:11}")
    print(f"{'TOTAL':32} {tot[0]:6} {tot[1]:6} {tot[2]:6} {tot[3]:11}")


GLOSSARY_VERSION = "0.5-draft"


def plan(prefix: str, out: Path, max_words: int, max_pages: int = 40, prompts: bool = False):
    import sys
    out = out.resolve()
    out.mkdir(parents=True, exist_ok=True)
    items = sorted(((words(en), en) for en, _ in pending(prefix)), reverse=True)
    batches: list[list] = []  # [words, [paths]]
    for w, en in items:
        for b in batches:
            if b[0] + w <= max_words and len(b[1]) < max_pages:
                b[0] += w
                b[1].append(en)
                break
        else:
            batches.append([w, [en]])
    safe = prefix.replace("/", "_") or "all"
    tmpl = (ROOT / "tools" / "prompts" / "translate_batch.md").read_text(encoding="utf-8")
    for i, (w, paths) in enumerate(batches, 1):
        base = out / f"{safe}_{i:03d}"
        Path(f"{base}.txt").write_text("".join(str(p.relative_to(ROOT)) + "\n" for p in sorted(paths)))
        if prompts:
            Path(f"{base}.prompt.md").write_text(
                tmpl.replace("{GLOSSARY}", f"{base}.gl.tsv").replace("{BATCH}", f"{base}.txt")
                .replace("{NEWTERMS}", f"{base}.newterms.tsv").replace("{GVER}", GLOSSARY_VERSION),
                encoding="utf-8")
        print(f"{base}\t{len(paths)} pages\t{w} words", file=sys.stderr)
        print(base)


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("cmd", choices=["status", "plan"])
    ap.add_argument("prefix", nargs="?", default="")
    ap.add_argument("out", nargs="?")
    ap.add_argument("--max-words", type=int, default=7000)
    ap.add_argument("--max-pages", type=int, default=40)
    ap.add_argument("--prompts", action="store_true")
    a = ap.parse_args()
    if a.cmd == "status":
        status(a.prefix)
    else:
        plan(a.prefix, Path(a.out), a.max_words, a.max_pages, a.prompts)
