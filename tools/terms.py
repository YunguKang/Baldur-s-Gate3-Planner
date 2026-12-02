#!/usr/bin/env python3
"""Collect glossary candidates for a section and manage data/glossary/terms.tsv.

  python3 tools/terms.py candidates core-rules > job.tsv
      Page titles in the section plus the text of every internal link in those
      pages, minus terms already in the glossary. Output: en<TAB>count<TAB>kind

  python3 tools/terms.py check
      Report compound terms whose Korean does not contain the Korean of a
      component term (e.g. "Hex (Strength)" must use the Korean of "Strength").

  python3 tools/terms.py subset batch.txt out.tsv
      Glossary rows whose English term occurs in any file listed in batch.txt
      (so a translator only needs to read the relevant part).

  python3 tools/terms.py merge new_terms.tsv
      Merge en<TAB>ko<TAB>confidence[<TAB>note] rows into terms.tsv
      Adds new terms only; with --update, also replaces existing draft rows
      (verified rows are never overwritten).
"""
from __future__ import annotations

import csv
import re
import sys
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
EN = ROOT / "data" / "en"
GLOSSARY = ROOT / "data" / "glossary" / "terms.tsv"
FIELDS = ["en", "ko", "status", "confidence", "note"]
LINK_TEXT_RE = re.compile(r"\[([^\]]+)\]\(https://bg3\.wiki/wiki/[^)\s]*(?:\([^)\s]*\))?[^)\s]*\)")


def load() -> dict[str, dict]:
    g = {}
    if GLOSSARY.exists():
        with GLOSSARY.open(encoding="utf-8") as f:
            for row in csv.DictReader(f, delimiter="\t"):
                g[row["en"].lower()] = row
    return g


def save(g: dict[str, dict]):
    GLOSSARY.parent.mkdir(parents=True, exist_ok=True)
    with GLOSSARY.open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=FIELDS, delimiter="\t", lineterminator="\n",
                           quoting=csv.QUOTE_NONE, escapechar="\\")
        w.writeheader()
        for k in sorted(g):
            w.writerow({x: g[k].get(x, "") for x in FIELDS})


def candidates(section: str):
    g = load()
    counts: Counter[str] = Counter()
    kinds: dict[str, str] = {}
    for f in sorted((EN / section).rglob("*.md")):
        text = f.read_text(encoding="utf-8")
        m = re.search(r"^title_en: (.+)$", text, re.M)
        if m:
            t = m.group(1).strip().strip("'\"")
            counts[t] += 5
            kinds[t] = "title"
        for lt in LINK_TEXT_RE.findall(text):
            lt = re.sub(r"[*`]", "", lt).strip()
            if 2 <= len(lt) <= 60 and not re.fullmatch(r"[\d\s.+-]+", lt):
                counts[lt] += 1
                kinds.setdefault(lt, "link")
    for term, n in counts.most_common():
        if term.lower() not in g:
            print(f"{term}\t{n}\t{kinds[term]}")


UPDATE = "--update" in sys.argv


def merge(path: str):
    g = load()
    added = updated = 0
    for line in Path(path).read_text(encoding="utf-8").splitlines():
        parts = line.rstrip("\n").split("\t")
        if len(parts) < 2 or parts[0].lower() == "en" or not parts[1].strip():
            continue
        en, ko = parts[0].strip(), parts[1].strip()
        conf = parts[2].strip() if len(parts) > 2 else "medium"
        note = parts[3].strip() if len(parts) > 3 else ""
        cur = g.get(en.lower())
        if cur and (cur.get("status") == "verified" or not UPDATE):
            continue
        if cur:
            updated += 1
        else:
            added += 1
        g[en.lower()] = {"en": en, "ko": ko, "status": "draft", "confidence": conf,
                         "note": note}
    save(g)
    print(f"glossary: +{added} new, {updated} updated, {len(g)} total")


def subset(batch: str, out: str):
    g = load()
    text = ""
    for line in Path(batch).read_text(encoding="utf-8").splitlines():
        if line.strip():
            text += "\n" + (ROOT / line.strip()).read_text(encoding="utf-8").lower()
    text = re.sub(r"\]\([^)]*\)", "]", text)  # ignore URLs
    rows = []
    for k, row in sorted(g.items()):
        if k in text and re.search(rf"(?<![a-z]){re.escape(k)}(?:s|es)?(?![a-z])", text):
            rows.append(row)
    with open(out, "w", encoding="utf-8") as f:
        f.write("en\tko\tconfidence\n")
        for r in rows:
            f.write(f"{r['en']}\t{r['ko']}\t{r['confidence']}\n")
    print(f"{len(rows)} of {len(g)} glossary rows -> {out}")


def check():
    g = load()
    base = {k: v for k, v in g.items() if 1 <= len(k.split()) <= 3 and len(k) >= 4}
    issues = 0
    for k, row in sorted(g.items()):
        for bk, brow in base.items():
            if bk == k or not brow["ko"]:
                continue
            if bk in k and re.search(rf"(?<![a-z]){re.escape(bk)}(?![a-z])", k) and brow["ko"] not in row["ko"]:
                print(f"{row['en']} = {row['ko']}\t<- '{brow['en']}' is '{brow['ko']}'")
                issues += 1
    print(f"{issues} possible inconsistencies")


if __name__ == "__main__":
    cmd = sys.argv[1] if len(sys.argv) > 1 else ""
    if cmd == "candidates":
        candidates(sys.argv[2])
    elif cmd == "subset":
        subset(sys.argv[2], sys.argv[3])
    elif cmd == "check":
        check()
    elif cmd == "merge":
        merge(sys.argv[2])
    else:
        print(__doc__)
        sys.exit(2)
