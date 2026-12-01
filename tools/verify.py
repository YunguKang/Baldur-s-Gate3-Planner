#!/usr/bin/env python3
"""Check Korean translations in data/ko against their English sources in data/en.

Errors (must fix): frontmatter changed, link URLs / dice / code spans differ,
numbers from the source missing, heading/table/list structure differs,
missing title_ko or translation block.
Warnings: a lot of untranslated English left in the body.

Usage: python3 tools/verify.py [paths under data/ko ...]   (default: all of data/ko)
"""
from __future__ import annotations

import os
import re
import sys
from collections import Counter
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parent.parent
EN = ROOT / "data" / "en"
KO = ROOT / "data" / "ko"
STAGING = ROOT / ".cache" / "ko-staging"   # agents write here; promote.py moves verified pages

LINK_RE = re.compile(r"\]\(((?:[^()\s]|\([^()\s]*\))+)\)")
DICE_RE = re.compile(r"(?<![A-Za-z0-9])\d*d\d+(?!\d)")
CODE_RE = re.compile(r"`[^`\n]+`")
NUM_RE = re.compile(r"\d+(?:\.\d+)?")
HANGUL_RE = re.compile(r"[가-힣]")
ENG_WORD_RE = re.compile(r"\b[A-Za-z]{3,}\b")
ADDED_KEYS = {"title_ko", "translation"}


sys.path.insert(0, str(Path(__file__).resolve().parent))
import links as linkmod  # noqa: E402

_MAPS = None


def link_keys(body: str, rel_dir: str) -> Counter:
    """Links normalised to their target title, so a relative link and a
    bg3.wiki URL pointing at the same page compare equal."""
    global _MAPS
    if _MAPS is None:
        _MAPS = linkmod.load_maps()
    _, by_path, redirects = _MAPS
    keys = Counter()
    for url in LINK_RE.findall(body):
        tt = linkmod.target_title(url, rel_dir, by_path, redirects)
        keys[("wiki", tt[0]) if tt else ("url", url)] += 1
    return keys


def split(text: str) -> tuple[dict, str]:
    if not text.startswith("---\n"):
        return {}, text
    end = text.index("\n---\n", 4)
    return yaml.safe_load(text[4:end]) or {}, text[end + 5:]


def strip_links(body: str) -> str:
    return LINK_RE.sub("]", body)


def structure(body: str):
    lines = body.splitlines()
    heads = Counter(len(m.group(1)) for l in lines if (m := re.match(r"^(#{1,6}) ", l)))
    table_rows = [l.count("|") - l.count("\\|") for l in lines if l.startswith("|")]
    items = sum(1 for l in lines if re.match(r"^\s*(?:[-*]|\d+\.) ", l))
    return heads, table_rows, items


def check(ko_path: Path) -> tuple[list[str], list[str]]:
    errors, warns = [], []
    tree = STAGING if ko_path.is_relative_to(STAGING) else KO
    rel = ko_path.relative_to(tree)
    en_path = EN / rel
    if not en_path.exists():
        return [f"no English source {en_path.relative_to(ROOT)}"], []
    en_fm, en_body = split(en_path.read_text(encoding="utf-8"))
    try:
        ko_fm, ko_body = split(ko_path.read_text(encoding="utf-8"))
    except Exception as e:  # malformed YAML etc.
        return [f"cannot parse frontmatter: {e}"], []

    for k, v in en_fm.items():
        if ko_fm.get(k) != v:
            errors.append(f"frontmatter '{k}' differs from source")
    extra = set(ko_fm) - set(en_fm) - ADDED_KEYS
    if extra:
        errors.append(f"unexpected frontmatter keys {sorted(extra)}")
    if not ko_fm.get("title_ko") or not HANGUL_RE.search(str(ko_fm.get("title_ko"))):
        errors.append("missing/invalid title_ko")
    if not isinstance(ko_fm.get("translation"), dict):
        errors.append("missing translation block")

    rel_dir = str(rel.parent).replace(os.sep, "/")
    en_links, ko_links = link_keys(en_body, rel_dir), link_keys(ko_body, rel_dir)
    if en_links != ko_links:
        miss = list((en_links - ko_links).elements())[:3]
        add = list((ko_links - en_links).elements())[:3]
        errors.append(f"link URLs differ (missing {miss}, added {add})")

    en_plain, ko_plain = strip_links(en_body), strip_links(ko_body)
    en_code, ko_code = Counter(CODE_RE.findall(en_plain)), Counter(CODE_RE.findall(ko_plain))
    if en_code != ko_code:
        errors.append(f"code spans differ (missing {list((en_code - ko_code).elements())[:3]})")
    en_dice, ko_dice = Counter(DICE_RE.findall(en_plain)), Counter(DICE_RE.findall(ko_plain))
    if en_dice != ko_dice:
        errors.append(f"dice differ (missing {list((en_dice - ko_dice).elements())[:3]}, "
                      f"added {list((ko_dice - en_dice).elements())[:3]})")
    en_nums = Counter(NUM_RE.findall(CODE_RE.sub("", en_plain)))
    ko_nums = Counter(NUM_RE.findall(CODE_RE.sub("", ko_plain)))
    missing_nums = en_nums - ko_nums
    if missing_nums:
        errors.append(f"numbers missing in translation {list(missing_nums.elements())[:6]}")

    eh, et, ei = structure(en_body)
    kh, kt, ki = structure(ko_body)
    if eh != kh:
        errors.append(f"headings differ {dict(eh)} vs {dict(kh)}")
    if et != kt:
        errors.append(f"table rows/columns differ ({len(et)} vs {len(kt)} rows)")
    if ei != ki:
        errors.append(f"list item count differs ({ei} vs {ki})")

    first = ko_body.lstrip().splitlines()[0] if ko_body.strip() else ""
    if not (first.startswith("# ") and HANGUL_RE.search(first)):
        errors.append("first heading should be '# 한국어 제목 (English Title)'")

    text = CODE_RE.sub("", ko_plain)
    text = re.sub(r"\([^()]*[A-Za-z][^()]*\)", "", text)  # parenthesised originals are fine
    eng = len(ENG_WORD_RE.findall(text))
    han = len(HANGUL_RE.findall(text))
    if eng > 20 and eng > han / 4:
        warns.append(f"much untranslated English ({eng} words vs {han} hangul chars)")
    return errors, warns


def main(argv: list[str]) -> int:
    targets = [Path(a).resolve() for a in argv] or [KO]
    files: list[Path] = []
    for t in targets:
        files += sorted(t.rglob("*.md")) if t.is_dir() else [t]
    bad = 0
    for f in files:
        errors, warns = check(f)
        rel = f.relative_to(ROOT) if f.is_relative_to(ROOT) else f
        if errors:
            bad += 1
            print(f"FAIL {rel}")
            for e in errors:
                print(f"     - {e}")
        for w in warns:
            print(f"WARN {rel}: {w}")
    print(f"checked {len(files)}, failed {bad}")
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
