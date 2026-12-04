#!/usr/bin/env python3
"""Enforce glossary terms in Korean pages, fixing the particle that follows.

  python3 tools/termfix.py links [--apply] [paths...]
      For every link, compare the Korean link text with the glossary entry for
      the English link text of the same link (paired by target, in order).
      Report mismatches; with --apply, replace the link text.

  python3 tools/termfix.py replace OLD NEW [--apply] [paths...]
      Replace a Korean term everywhere in data/ko bodies (e.g. after the user
      corrects a glossary entry). Without --apply, only report.

  python3 tools/termfix.py titles [--apply]
      Make title_ko match the glossary entry for title_en.

Particles directly after a replaced term (을/를, 이/가, 은/는, 과/와, 으로/로,
이나/나, 이라/라) are adjusted to the new term's final syllable.
"""
from __future__ import annotations

import csv
import re
import sys
from collections import defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
EN = ROOT / "data" / "en"
KO = ROOT / "data" / "ko"
STAGING = ROOT / ".cache" / "ko-staging"


def rel_of(ko: Path) -> Path:
    return ko.relative_to(STAGING if ko.is_relative_to(STAGING) else KO)
GLOSSARY = ROOT / "data" / "glossary" / "terms.tsv"
LINK_RE = re.compile(r"\[([^\]]+)\]\(((?:[^()\s]|\([^()\s]*\))+)\)")

# (with final consonant, without final consonant)
PARTICLES = [("으로", "로"), ("이나", "나"), ("이라", "라"), ("을", "를"), ("은", "는"),
             ("과", "와"), ("이", "가")]


def has_batchim(word: str) -> bool | None:
    for ch in reversed(word):
        if "가" <= ch <= "힣":
            return (ord(ch) - 0xAC00) % 28 != 0
        if ch.isdigit():
            return ch in "013678"  # 영, 일, 삼, 육, 칠, 팔
        if ch.isalpha():
            return None
    return None


def rieul_final(word: str) -> bool:
    for ch in reversed(word):
        if "가" <= ch <= "힣":
            return (ord(ch) - 0xAC00) % 28 == 8
    return False


def fix_particle(new_word: str, rest: str) -> str:
    """rest = text right after the replaced term (after ')' for links)."""
    b = has_batchim(new_word)
    if b is None:
        return rest
    for with_b, without_b in PARTICLES:
        for cur in (with_b, without_b):
            if rest.startswith(cur):
                after = rest[len(cur):]
                # avoid touching words such as 이다/이것/가장 — require a boundary
                if after and not re.match(r"[\s.,;:!?)\]*_<|]", after[0]):
                    if cur in ("이", "가"):
                        return rest
                want = with_b if b else without_b
                if with_b == "으로" and b and rieul_final(new_word):
                    want = "로"
                return want + after
    return rest


def load_glossary() -> dict[str, str]:
    g = {}
    with GLOSSARY.open(encoding="utf-8") as f:
        for row in csv.DictReader(f, delimiter="\t"):
            if row["ko"] and "|" not in row["ko"]:
                g[row["en"].lower()] = row["ko"]
    return g


def body_split(text: str) -> tuple[str, str]:
    if text.startswith("---\n"):
        end = text.index("\n---\n", 4) + 5
        return text[:end], text[end:]
    return "", text


def clean(s: str) -> str:
    return re.sub(r"[*_`]", "", s).strip()


sys.path.insert(0, str(Path(__file__).resolve().parent))
import links as linkmod  # noqa: E402

_MAPS = None


def _maps():
    global _MAPS
    if _MAPS is None:
        _MAPS = linkmod.load_maps()
    return _MAPS


def _norm(s: str) -> str:
    """Compare link text with a page title: case, underscores, a trailing
    "(...)" qualifier and plural endings are ignored."""
    s = re.sub(r"\s*\([^)]*\)\s*$", "", s.replace("_", " ")).strip().lower()
    return re.sub(r"(es|s)$", "", s)


def files(args: list[str]) -> list[Path]:
    paths = [Path(a).resolve() for a in args] or [KO]
    out = []
    for p in paths:
        out += sorted(p.rglob("*.md")) if p.is_dir() else [p]
    return out


def cmd_links(args, apply):
    g = load_glossary()
    total = 0
    for ko in files(args):
        en = EN / rel_of(ko)
        if not en.exists():
            continue
        _, en_body = body_split(en.read_text(encoding="utf-8"))
        head, ko_body = body_split(ko.read_text(encoding="utf-8"))
        # expected Korean text per (url, occurrence index). Only enforce the
        # glossary when the English link text names the page it points to
        # (so "Turn" linking to the Turned condition is left alone).
        rel_dir = str(rel_of(ko).parent)
        expected = defaultdict(list)
        for text, url in LINK_RE.findall(en_body):
            tt = linkmod.target_title(url, rel_dir, *_maps()[1:])
            same = tt is not None and _norm(clean(text)) == _norm(tt[0])
            expected[url.split("#")[0].rsplit("/", 1)[-1]].append(clean(text) if same else None)
        seen = defaultdict(int)
        out, pos, changed = [], 0, 0
        for m in LINK_RE.finditer(ko_body):
            key = m.group(2).split("#")[0].rsplit("/", 1)[-1]
            i = seen[key]
            seen[key] += 1
            en_texts = expected.get(key, [])
            want = g.get(en_texts[i].lower()) if i < len(en_texts) and en_texts[i] else None
            cur = m.group(1)
            if not want or clean(cur) == want or want in cur:
                continue
            total += 1
            print(f"{ko.relative_to(ROOT)}: [{cur}] -> [{want}]  (en: {en_texts[i]})")
            if apply and m.start() >= pos:
                out.append(ko_body[pos:m.start()])
                out.append(f"[{want}]({m.group(2)})")
                pos = m.end()
                # only the particle right after the link may change; never
                # consume into a following link
                nxt = ko_body.find("[", pos)
                limit = 3 if nxt == -1 else min(3, nxt - pos)
                rest = ko_body[pos:pos + limit]
                out.append(fix_particle(want, rest))
                pos += len(rest)
                changed += 1
        if apply and changed:
            out.append(ko_body[pos:])
            ko.write_text(head + "".join(out), encoding="utf-8")
    print(f"{total} link texts differ from the glossary" + (" (fixed)" if apply else ""))


# link targets "](...)" and code spans are never rewritten
PROTECTED_RE = re.compile(r"\]\((?:[^()\s]|\([^()\s]*\))+\)|`[^`\n]*`")


def _replace_text(text: str, pat: re.Pattern, new: str) -> tuple[str, int]:
    """Replace in plain text only; fix the particle right after each hit,
    looking past a following link target "](...)" if there is one."""
    out, n, pos = [], 0, 0
    spans = [(m.start(), m.end()) for m in PROTECTED_RE.finditer(text)]

    def protected(i: int) -> bool:
        return any(a <= i < b for a, b in spans)

    # when the new term contains the old one (까마귀 -> 큰까마귀), skip hits
    # that are already part of the new term
    old_s = pat.pattern.replace("\\", "")
    idx = new.find(old_s) if old_s and old_s in new else -1
    for m in pat.finditer(text):
        if protected(m.start()) or m.start() < pos:
            continue
        if idx >= 0 and text[m.start() - idx:m.start() - idx + len(new)] == new:
            continue
        out.append(text[pos:m.start()])
        out.append(new)
        pos = m.end()
        lead = re.match(r"(\]\((?:[^()\s]|\([^()\s]*\))+\))?", text[pos:])
        lead_s = lead.group(0) if lead else ""
        rest = text[pos + len(lead_s):pos + len(lead_s) + 3]  # particle (≤2) + boundary
        out.append(lead_s + fix_particle(new, rest))
        pos += len(lead_s) + len(rest)
        n += 1
    out.append(text[pos:])
    return "".join(out), n


def cmd_replace(old, new, args, apply):
    total = 0
    pat = re.compile(re.escape(old))
    for ko in files(args):
        head, body = body_split(ko.read_text(encoding="utf-8"))
        new_body, n = _replace_text(body, pat, new)
        # the Korean title in the frontmatter follows the same rename
        m_t = re.search(r"^title_ko: .*$", head, re.M)
        if m_t and old in m_t.group(0):
            t_new, k = _replace_text(m_t.group(0), pat, new)
            if k:
                head = head.replace(m_t.group(0), t_new, 1)
                n += k
        if not n:
            continue
        total += n
        print(f"{ko.relative_to(ROOT) if ko.is_relative_to(ROOT) else ko}: {n}")
        if apply:
            ko.write_text(head + new_body, encoding="utf-8")
    print(f"{total} occurrences of '{old}'" + (f" replaced with '{new}'" if apply else ""))


def cmd_titles(apply):
    g = load_glossary()
    n = 0
    for ko in files([]):
        text = ko.read_text(encoding="utf-8")
        m_en = re.search(r"^title_en: (.+)$", text, re.M)
        m_ko = re.search(r"^title_ko: (.+)$", text, re.M)
        if not (m_en and m_ko):
            continue
        en_t = m_en.group(1).strip().strip("'\"")
        want = g.get(en_t.lower())
        # titles must contain Hangul (verify.py); keep e.g. "SG Rage 상태 그룹"
        if want and not re.search(r"[\uac00-\ud7a3]", want):
            continue
        if want and m_ko.group(1).strip().strip("'\"") != want:
            n += 1
            print(f"{ko.relative_to(ROOT)}: {m_ko.group(1)} -> {want}")
            if apply:
                val = f"'{want}'" if re.search(r": |^[\[{'\"&*!|>%@`#-]| #", want) else want
                text = text.replace(m_ko.group(0), f"title_ko: {val}", 1)
                old = m_ko.group(1).strip().strip("'\"")
                text = re.sub(rf"^# {re.escape(old)} \(", f"# {want} (", text, count=1, flags=re.M)
                ko.write_text(text, encoding="utf-8")
    print(f"{n} titles differ from the glossary")


if __name__ == "__main__":
    argv = sys.argv[1:]
    apply = "--apply" in argv
    argv = [a for a in argv if a != "--apply"]
    if not argv:
        print(__doc__)
        sys.exit(2)
    if argv[0] == "links":
        cmd_links(argv[1:], apply)
    elif argv[0] == "replace" and len(argv) >= 3:
        cmd_replace(argv[1], argv[2], argv[3:], apply)
    elif argv[0] == "titles":
        cmd_titles(apply)
    else:
        print(__doc__)
        sys.exit(2)
