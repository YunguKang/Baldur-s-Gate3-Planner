#!/usr/bin/env python3
"""Keep status property names in English on Korean condition pages.

  python3 tools/propnames.py [--apply] ko_page.md...

The "[More properties](...)" line lists engine identifiers (DisableCombatlog,
ApplyToDead, ...). In the Korean page only the first link text is translated
(추가 속성); every later link text is copied from the English page.
"""
from __future__ import annotations

import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
EN = ROOT / "data" / "en"
KO = ROOT / "data" / "ko"
STAGING = ROOT / ".cache" / "ko-staging"
LINK_RE = re.compile(r"\[([^\]]+)\]\(((?:[^()\s]|\([^()\s]*\))+)\)")


def rel_of(p: Path) -> Path:
    p = p.resolve()
    return p.relative_to(STAGING if p.is_relative_to(STAGING) else KO)


def fix(ko: Path) -> bool:
    en = EN / rel_of(ko)
    if not en.exists():
        return False
    en_lines = [l for l in en.read_text(encoding="utf-8").splitlines()
                if l.startswith("[More properties](")]
    text = ko.read_text(encoding="utf-8")
    ko_lines = [l for l in text.splitlines() if l.startswith("[추가 속성](")]
    if len(en_lines) != 1 or len(ko_lines) != 1:
        return False
    en_links = LINK_RE.findall(en_lines[0])
    ms = list(LINK_RE.finditer(ko_lines[0]))
    if len(en_links) != len(ms) or len(ms) < 2:
        return False
    line = ko_lines[0]
    out = line[:ms[0].end()]
    for i in range(1, len(ms)):
        out += line[ms[i - 1].end():ms[i].start()] + f"[{en_links[i][0]}]({ms[i].group(2)})"
    out += line[ms[-1].end():]
    if out == line:
        return False
    ko.write_text(text.replace(line, out, 1), encoding="utf-8")
    return True


def main(argv: list[str]) -> int:
    apply = "--apply" in argv
    paths = [Path(a) for a in argv if a != "--apply"]
    n = 0
    for p in paths:
        if apply:
            n += fix(p)
    print(f"status property names restored: {n}")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
