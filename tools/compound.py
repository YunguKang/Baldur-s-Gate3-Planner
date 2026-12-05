#!/usr/bin/env python3
"""Keep compound glossary names consistent with their base term.

  python3 tools/compound.py [--apply]

A compound is "Legendary Action: X", "X (condition)" or both, where X is itself
a glossary entry. Its Korean must contain the Korean of X. With --apply, the
compound row is rewritten around the base term's Korean, the old middle part
is added to data/glossary/renames.tsv, and pages in data/ko and
.cache/ko-staging are updated with tools/termfix.py replace.
"""
from __future__ import annotations

import csv
import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
GLOSSARY = ROOT / "data" / "glossary" / "terms.tsv"
RENAMES = ROOT / "data" / "glossary" / "renames.tsv"
EN_PAT = re.compile(r"^(Legendary Action: )?(.+?)( \((?:condition|status group|feat|spell|feature|passive)\))?$")
KO_PAT = re.compile(r"^(전설적 행동: )?(.+?)( \([^()]+\))?$")


def main(argv: list[str]) -> int:
    apply = "--apply" in argv
    with GLOSSARY.open(encoding="utf-8", newline="") as f:
        rows = list(csv.reader(f, delimiter="\t"))
    ko_of = {r[0]: r[1] for r in rows[1:] if len(r) > 1}
    fixes = []  # (row index, old middle, new middle)
    for i, r in enumerate(rows[1:], 1):
        if len(r) < 2:
            continue
        m = EN_PAT.match(r[0])
        if not m or not (m.group(1) or m.group(3)):
            continue
        base_ko = ko_of.get(m.group(2))
        if not base_ko or "|" in base_ko or base_ko in r[1]:
            continue
        k = KO_PAT.match(r[1])
        if not k or bool(k.group(1)) != bool(m.group(1)) or bool(k.group(3)) != bool(m.group(3)):
            print(f"cannot fix: {r[0]}\t{r[1]}\t(base {base_ko})")
            continue
        fixes.append((i, k.group(2), base_ko))
        print(f"{r[0]}: {k.group(2)} -> {base_ko}")
    if apply and fixes:
        for i, old, new in fixes:
            rows[i][1] = rows[i][1].replace(old, new, 1)
        with GLOSSARY.open("w", encoding="utf-8", newline="") as f:
            csv.writer(f, delimiter="\t", lineterminator="\n").writerows(rows)
        with RENAMES.open("a", encoding="utf-8") as f:
            for _, old, new in fixes:
                f.write(f"{old}\t{new}\tcompound follows base term\n")
        for _, old, new in fixes:
            subprocess.run([sys.executable, str(ROOT / "tools" / "termfix.py"), "replace", old, new,
                            "--apply"], cwd=ROOT, check=True, stdout=subprocess.DEVNULL)
    print(f"compound mismatches: {len(fixes)}{' fixed' if apply else ''}")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
