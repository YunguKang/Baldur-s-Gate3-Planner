#!/usr/bin/env python3
"""Carry paragraph merges from a data/en rebuild over to Korean pages.

When a converter fix joins paragraphs that used to be split (e.g. the
"Conditions with the stack ID `HASTE`, only one ..." sentence came out as
four paragraphs), translated pages keep the old split. This tool aligns the
Korean page with the old English version block by block, then joins the
Korean blocks the same way. A block that was only a code value or a link
text in the new English sentence is rewritten as that code span (kept in
English, e.g. `HASTE`) or as that link.

  python3 tools/reflow.py --old-rev <git rev> [--apply] [ko pages...]

Without pages: every data/ko page whose data/en source differs from <rev>.
"""
from __future__ import annotations

import difflib
import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
EN = ROOT / "data" / "en"
KO = ROOT / "data" / "ko"
STAGING = ROOT / ".cache" / "ko-staging"
CODE_RE = re.compile(r"`([^`\n]+)`")
LINK_RE = re.compile(r"\[([^\]]+)\]\(((?:[^()\s]|\([^()\s]*\))+)\)")
PARTICLES = ("을|를|이|가|은|는|과|와|의|으로|로|에|에서|에게|도|만|처럼|보다|까지|부터|이나|나|"
             "이며|이다|이고|라는|이라는|으로써|로써|에서는|에는|으로는|로는|와는|과는|이라고|라고|"
             "인|일|입니다|이었다|였다")
NO_SPACE_BEFORE = re.compile(r"^(?:[,.;:!?)\]」』]|(?:" + PARTICLES + r")(?=[\s,.;:!?)\]]|$))")


def split(text: str) -> tuple[str, list[str]]:
    if text.startswith("---\n"):
        end = text.index("\n---\n", 4) + 5
        head, body = text[:end], text[end:]
    else:
        head, body = "", text
    return head, [b for b in body.strip("\n").split("\n\n")]


def rel_of(p: Path) -> Path:
    return p.relative_to(STAGING if p.is_relative_to(STAGING) else KO)


def old_en(rev: str, rel: Path) -> str | None:
    r = subprocess.run(["git", "show", f"{rev}:data/en/{rel.as_posix()}"], cwd=ROOT,
                       capture_output=True, text=True)
    return r.stdout if r.returncode == 0 else None


def reflow(ko: Path, rev: str) -> tuple[str, str | None]:
    rel = rel_of(ko)
    new_en_path = EN / rel
    if not new_en_path.exists():
        return "no-en", None
    old = old_en(rev, rel)
    if old is None:
        return "no-old", None
    _, ob = split(old)
    _, nb = split(new_en_path.read_text(encoding="utf-8"))
    if ob == nb:
        return "same", None
    head, kb = split(ko.read_text(encoding="utf-8"))
    if len(kb) == len(nb):
        return "already", None
    if len(kb) != len(ob):
        return f"blocks differ (ko {len(kb)}, old en {len(ob)}, new en {len(nb)})", None
    out: list[str] = []
    for tag, i1, i2, j1, j2 in difflib.SequenceMatcher(None, ob, nb, autojunk=False).get_opcodes():
        if tag == "equal":
            out += kb[i1:i2]
        elif tag == "replace" and j2 - j1 == 1:
            target = nb[j1]
            codes = set(CODE_RE.findall(target))
            links = {t: u for t, u in LINK_RE.findall(target)}
            pieces = []
            for k in range(i1, i2):
                o, piece = ob[k].strip(), kb[k].strip()
                if o in codes:
                    piece = f"`{o}`"
                elif o in links and not LINK_RE.search(piece):
                    piece = f"[{piece}]({links[o]})"
                pieces.append(piece)
            merged = pieces[0]
            for p in pieces[1:]:
                merged += ("" if NO_SPACE_BEFORE.match(p) or merged.endswith("(") else " ") + p
            out.append(merged)
        else:
            return f"cannot map change ({tag} {i2 - i1}->{j2 - j1})", None
    return "reflowed", head + "\n" + "\n\n".join(out) + "\n"


def main(argv: list[str]) -> int:
    apply = "--apply" in argv
    argv = [a for a in argv if a != "--apply"]
    rev = "HEAD"
    if "--old-rev" in argv:
        i = argv.index("--old-rev")
        rev = argv[i + 1]
        del argv[i:i + 2]
    pages = [Path(a).resolve() for a in argv] or sorted(KO.rglob("*.md"))
    counts: dict[str, int] = {}
    for ko in pages:
        status, text = reflow(ko, rev)
        key = status.split(" (")[0]
        counts[key] = counts.get(key, 0) + 1
        if status not in ("same", "already", "no-en", "no-old"):
            print(f"{ko.relative_to(ROOT)}: {status}")
        if apply and text:
            ko.write_text(text, encoding="utf-8")
    print(counts)
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
