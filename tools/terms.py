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

  python3 tools/terms.py align [--apply]
      Unify name families: "Prefix: X" entries share the prefix's Korean
      (the prefix's own entry wins, else the most common form) and plural
      entries take their singular's Korean. Prints old→new Korean pairs;
      with --apply, updates the glossary and writes the pairs to
      .cache/align_pairs.tsv for tools/termfix.py replace.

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



def _jamo(s: str) -> str:
    out = []
    for ch in s:
        o = ord(ch) - 0xAC00
        if 0 <= o < 11172:
            out.append(chr(0x1100 + o // 588) + chr(0x1161 + (o % 588) // 28)
                       + (chr(0x11A7 + o % 28) if o % 28 else ""))
        else:
            out.append(ch)
    return "".join(out)


PROPER_NOTES = ("character", "location", "creature", "race", "quest", "faction",
                "deity", "npc", "place", "monster")


def _translit_pairs(g: dict) -> list:
    """Names: a compound containing a proper name uses the name's exact spelling."""
    import difflib
    pairs = []
    names = {k: r["ko"] for k, r in g.items()
             if " " not in k and len(k) >= 3 and r["ko"] and "|" not in r["ko"]
             and " " not in r["ko"] and len(r["ko"]) >= 2
             and any(t in (r.get("note") or "").lower() for t in PROPER_NOTES)}
    for k, r in g.items():
        if r.get("status") == "verified" or "|" in r["ko"] or " " not in k:
            continue
        words = re.findall(r"[a-z']+", k)
        ko = r["ko"]
        for w in words:
            name = names.get(w)
            if not name or name in ko:
                continue
            for tok in re.findall(r"[\uac00-\ud7a3]+", ko):
                if tok == name:
                    break
                ratio = difflib.SequenceMatcher(None, _jamo(tok), _jamo(name)).ratio()
                if ratio >= 0.8 or (abs(len(tok) - len(name)) <= 1 and (tok in name or name in tok)):
                    new = ko.replace(tok, name)
                    if new != ko:
                        pairs.append((ko, new))
                        ko = new
                    break
        if ko != r["ko"]:
            r["ko"] = ko
    return pairs

def align(apply: bool):
    from collections import Counter
    g = load()
    pairs = []
    # colon families
    fam: dict[str, list] = {}
    for k, r in g.items():
        if r["en"].count(": ") == 1 and r["ko"].count(": ") == 1 and "|" not in r["ko"]:
            a = r["en"].split(": ")[0].lower()
            fam.setdefault(a, []).append(r)
    for a, rs in fam.items():
        base = g.get(a)
        if base and base["ko"] and "|" not in base["ko"]:
            want = base["ko"]
        else:
            want = Counter(r["ko"].split(": ")[0] for r in rs).most_common(1)[0][0]
            if len(rs) > 1 and a not in g:
                g[a] = {"en": rs[0]["en"].split(": ")[0], "ko": want, "status": "draft",
                        "confidence": "low", "note": "family base (align)"}
        for r in rs:
            ka, kb = r["ko"].split(": ")
            # the part after the colon reuses its own entry when there is one
            b_en = r["en"].split(": ", 1)[1].lower()
            b = g.get(b_en)
            if b and b["ko"] and "|" not in b["ko"] and b is not r:
                kb = b["ko"]
            if f"{want}: {kb}" != r["ko"]:
                pairs.append((r["ko"], f"{want}: {kb}"))
                r["ko"] = f"{want}: {kb}"
    # parenthesised variants: "Name (Melee)" shares the Korean of "Name"
    for k, r in g.items():
        m_en = re.match(r"^(.+?) \(([^()]+)\)$", r["en"])
        m_ko = re.match(r"^(.+?) \(([^()]+)\)$", r["ko"])
        if not (m_en and m_ko) or "|" in r["ko"]:
            continue
        base = g.get(m_en.group(1).lower())
        if base and base["ko"] and "|" not in base["ko"] and m_ko.group(1) != base["ko"] \
                and r.get("status") != "verified":
            new = f"{base['ko']} ({m_ko.group(2)})"
            pairs.append((r["ko"], new))
            r["ko"] = new
    # "The X" takes the Korean of "X"
    for k, r in g.items():
        if k.startswith("the ") and "|" not in r["ko"] and r.get("status") != "verified":
            base = g.get(k[4:])
            if base and base["ko"] and "|" not in base["ko"] and base["ko"] != r["ko"]:
                pairs.append((r["ko"], base["ko"]))
                r["ko"] = base["ko"]
    # plurals
    for k, r in g.items():
        for sing in {re.sub(r"(?<=\w)s$", "", k), re.sub(r"(?<=\w)es$", "", k),
                     k.replace("dice", "die")}:
            sr = g.get(sing)
            if len(sing) < 4:  # "us" -> "uses", "blind" verbs etc. are not plurals
                continue
            if sing != k and sr and sr["ko"] and "|" not in sr["ko"] and "|" not in r["ko"] \
                    and sr["ko"] != r["ko"] and r.get("status") != "verified":
                pairs.append((r["ko"], sr["ko"]))
                r["ko"] = sr["ko"]
    # never rename short or Latin-only strings globally (e.g. "NPC")
    pairs = [(o, n) for o, n in pairs if len(o) >= 3 and re.search(r"[\uac00-\ud7a3]", o)]
    for old, new in pairs:
        print(f"{old} -> {new}")
    print(f"{len(pairs)} changes")
    if apply:
        save(g)
        with open(ROOT / ".cache" / "align_pairs.tsv", "w", encoding="utf-8") as f:
            for old, new in pairs:
                f.write(f"{old}\t{new}\n")
        with open(GLOSSARY.parent / "renames.tsv", "a", encoding="utf-8") as f:
            for old, new in pairs:
                f.write(f"{old}\t{new}\talign\n")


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
    elif cmd == "names":  # report-only: proper-name spelling variants in compounds
        for old, new in _translit_pairs(load()):
            print(f"{old} -> {new}")
    elif cmd == "align":
        align("--apply" in sys.argv)
    elif cmd == "check":
        check()
    elif cmd == "merge":
        merge(sys.argv[2])
    else:
        print(__doc__)
        sys.exit(2)
