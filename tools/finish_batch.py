#!/usr/bin/env python3
"""Wrap up a finished translation batch.

  python3 tools/finish_batch.py <batch.txt> [newterms.tsv]

1. merge the batch's new terms into the glossary (add-only), then align
   name families (terms.py align) and apply the renames to data/ko
2. enforce glossary link texts on the batch's Korean pages (particles fixed)
3. promote pages from .cache/ko-staging into data/ko (only if verify passes)
4. print verify results for the batch's pages in data/ko
"""
from __future__ import annotations

import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
STAGING = ROOT / ".cache" / "ko-staging"
KO = ROOT / "data" / "ko"


def run(*args: str) -> str:
    r = subprocess.run([sys.executable, *args], cwd=ROOT, capture_output=True, text=True)
    return (r.stdout + r.stderr).strip()


def main(argv: list[str]) -> int:
    batch = Path(argv[0])
    rels = [l.strip()[len("data/en/"):] for l in batch.read_text().splitlines() if l.strip()]
    staged_now = [str(STAGING / r) for r in rels if (STAGING / r).exists()]
    if len(argv) > 1 and Path(argv[1]).exists():
        # reconcile: a "new" term that another batch already put in the glossary
        # with a different Korean name is rewritten to the glossary's name
        import csv
        gl = {}
        with (ROOT / "data" / "glossary" / "terms.tsv").open(encoding="utf-8") as f:
            for row in csv.DictReader(f, delimiter="\t"):
                gl[row["en"].lower()] = row["ko"]
        fixes = 0
        for line in Path(argv[1]).read_text(encoding="utf-8").splitlines():
            parts = line.split("\t")
            if len(parts) < 2:
                continue
            en, ko = parts[0].strip().lower(), parts[1].strip()
            want = gl.get(en)
            if want and ko and want != ko and "|" not in want and len(ko) >= 5 \
                    and (" " in ko or len(ko) >= 7) and staged_now:
                out = run("tools/termfix.py", "replace", ko, want, "--apply", *staged_now)
                fixes += int(out.splitlines()[-1].split()[0]) if out else 0
        print(f"reconciled with existing glossary: {fixes}")
        print(run("tools/terms.py", "merge", argv[1]).splitlines()[-1])
    print("align:", run("tools/terms.py", "align", "--apply").splitlines()[-1])
    print(run("tools/compound.py", "--apply").splitlines()[-1])
    pairs = ROOT / ".cache" / "align_pairs.tsv"
    if pairs.exists():
        for line in pairs.read_text(encoding="utf-8").splitlines():
            old, _, new = line.partition("\t")
            if old and new:
                run("tools/termfix.py", "replace", old, new, "--apply", str(KO),
                    *[str(STAGING / r) for r in rels if (STAGING / r).exists()])
    staged = [str(STAGING / r) for r in rels if (STAGING / r).exists()]
    renames = ROOT / "data" / "glossary" / "renames.tsv"
    if staged and renames.exists():
        n = 0
        for line in renames.read_text(encoding="utf-8").splitlines()[1:]:
            old, new = (line.split("\t") + [""])[:2]
            if old and new:
                out = run("tools/termfix.py", "replace", old, new, "--apply", *staged)
                n += int(out.splitlines()[-1].split()[0]) if out else 0
        print(f"renames applied to staged pages: {n}")
    in_ko = [str(KO / r) for r in rels if (KO / r).exists() and not (STAGING / r).exists()]
    targets = staged + in_ko
    if not targets:
        print("no Korean pages found for this batch")
        return 1
    print(run("tools/termfix.py", "links", "--apply", *targets).splitlines()[-1])
    print(run("tools/propnames.py", "--apply", *targets).splitlines()[-1])
    if staged:
        print(run("tools/promote.py", *staged).splitlines()[-1])
    final = [str(KO / r) for r in rels if (KO / r).exists()]
    missing = [r for r in rels if not (KO / r).exists()]
    print(run("tools/verify.py", *final).splitlines()[-1] if final else "nothing in data/ko")
    if missing:
        print("missing or not promoted:", ", ".join(missing))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
