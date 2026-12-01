#!/usr/bin/env python3
"""Polite, resumable crawler for bg3.wiki article pages.

Follows https://bg3.wiki/robots.txt: only plain /wiki/<Title> pages listed in
the sitemap are fetched (no /w/api.php, no ?action=, no Special: pages).
Requests are strictly sequential with a minimum interval between them.

Raw HTML is cached gzipped under .cache/html/ (git-ignored); an append-only
index (.cache/index.jsonl) records each fetch so runs can resume.

Fetch order: pages reachable within --priority-depth links from the seed
pages (planner-relevant hubs) first, in BFS order; then every other sitemap
page.
"""
from __future__ import annotations

import argparse
import gzip
import hashlib
import json
import re
import sys
import time
import urllib.error
import urllib.parse
import urllib.request
from collections import deque
from datetime import datetime, timezone
from pathlib import Path

BASE = "https://bg3.wiki"
SITEMAP_INDEX = f"{BASE}/sitemap.xml"
USER_AGENT = "bg3-ko-mirror/0.1 (personal non-commercial mirror; follows robots.txt; ~1 req/2s)"

ROOT = Path(__file__).resolve().parent.parent
CACHE = ROOT / ".cache"
HTML_DIR = CACHE / "html"
INDEX = CACHE / "index.jsonl"
QUEUE_STATE = CACHE / "queue.json"
SITEMAP_TSV = ROOT / "data" / "manifest" / "sitemap.tsv"
REDIRECT_QUEUE = CACHE / "redirect_queue.txt"   # titles to resolve, one per line
REDIRECTS_TSV = CACHE / "redirects.tsv"   # copied to data/manifest by build.py

# Hub pages for the first scope (core rules + build-planner data).
SEEDS = [
    "Gameplay_mechanics", "D&D_5e_rule_changes", "Dice_rolls", "Attack_roll",
    "Damage_roll", "Saving_throw", "Ability_check", "Advantage", "Disadvantage",
    "Ability_scores", "Ability_score_modifier", "Abilities", "Skills",
    "Proficiency", "Proficiency_bonus", "Action", "Bonus_action", "Reaction",
    "Resources", "Resting", "Concentration", "Initiative", "Armour_Class",
    "Damage_types", "Conditions", "Inspiration", "Weapon_actions",
    "Illithid_powers", "Alchemy", "Permanent_bonuses", "Character_creation",
    "Races", "Classes", "Subclasses", "Multiclassing", "Backgrounds", "Feats",
    "Origins", "Spells", "List_of_all_spells", "Cantrips", "Weapons", "Armour",
    "Light_armour", "Medium_armour", "Heavy_armour", "Shields", "Clothing",
    "Helmets", "Cloaks", "Gloves", "Boots", "Amulets", "Rings", "Items",
    "Equipment", "Experience", "Level_progression", "Barbarian", "Bard",
    "Cleric", "Druid", "Fighter", "Monk", "Paladin", "Ranger", "Rogue",
    "Sorcerer", "Warlock", "Wizard", "Actions", "Attacks", "Damage",
    "Damage_mechanics", "Gloves_(Equipment)", "Footwear", "Headwear",
    "List_of_simple_weapons", "List_of_martial_weapons", "Cantrip_set",
]

RLCONF_KEYS = ("wgTitle", "wgPageName", "wgCategories", "wgRevisionId",
               "wgArticleId", "wgIsRedirect", "wgNamespaceNumber", "wgRedirectedFrom",
               "wgInternalRedirectTargetUrl")


def norm_title(t: str) -> str:
    t = urllib.parse.unquote(t).replace(" ", "_")
    return t[:1].upper() + t[1:] if t else t


SAFE_CHARS = ":_()',!-.&"


def title_url(title: str) -> str:
    return f"{BASE}/wiki/" + urllib.parse.quote(title, safe=SAFE_CHARS)


def cache_name(title: str) -> str:
    return hashlib.md5(title.encode("utf-8")).hexdigest() + ".html.gz"


class Fetcher:
    def __init__(self, interval: float):
        self.interval = interval
        self.last = 0.0

    def get(self, url: str) -> tuple[int, bytes]:
        wait = self.last + self.interval - time.monotonic()
        if wait > 0:
            time.sleep(wait)
        self.last = time.monotonic()
        req = urllib.request.Request(url, headers={"User-Agent": USER_AGENT,
                                                   "Accept-Encoding": "gzip"})
        try:
            with urllib.request.urlopen(req, timeout=60) as r:
                body = r.read()
                if r.headers.get("Content-Encoding") == "gzip":
                    body = gzip.decompress(body)
                return r.status, body
        except urllib.error.HTTPError as e:
            return e.code, b""
        except Exception as e:  # network errors, timeouts
            print(f"network error for {url}: {e!r}", flush=True)
            return 0, b""


def load_sitemap(fetcher: Fetcher) -> dict[str, str]:
    """Return {title: lastmod} for main-namespace articles."""
    _, idx = fetcher.get(SITEMAP_INDEX)
    locs = re.findall(r"<loc>([^<]+)</loc>", idx.decode())
    ns0 = [u for u in locs if "NS_0-" in u]
    pages: dict[str, str] = {}
    for sm in ns0:
        _, body = fetcher.get(sm)
        for loc, lastmod in re.findall(
                r"<loc>([^<]+)</loc>\s*<lastmod>([^<]+)</lastmod>", body.decode()):
            if "/wiki/" not in loc:
                continue
            pages[norm_title(loc.split("/wiki/", 1)[1])] = lastmod
    SITEMAP_TSV.parent.mkdir(parents=True, exist_ok=True)
    with SITEMAP_TSV.open("w", encoding="utf-8") as f:
        f.write("title\tlastmod\n")
        for t in sorted(pages):
            f.write(f"{t}\t{pages[t]}\n")
    return pages


def parse_meta(html: str) -> dict:
    meta = {}
    for k in RLCONF_KEYS:
        m = re.search(r'"%s":(\[[^\]]*\]|"(?:[^"\\]|\\.)*"|[^,}]+)' % k, html)
        if m:
            try:
                meta[k] = json.loads(m.group(1))
            except json.JSONDecodeError:
                meta[k] = m.group(1)
    return meta


def content_links(html: str) -> list[str]:
    i = html.find('id="mw-content-text"')
    body = html[i:] if i >= 0 else html
    out = []
    for href in re.findall(r'<a href="/wiki/([^"#?]+)', body):
        out.append(norm_title(href))
    return out


def load_redirects() -> dict[str, str]:
    out = {}
    if REDIRECTS_TSV.exists():
        for line in REDIRECTS_TSV.read_text(encoding="utf-8").splitlines()[1:]:
            a, _, b = line.partition("\t")
            out[a] = b
    return out


def save_redirects(red: dict[str, str]):
    with REDIRECTS_TSV.open("w", encoding="utf-8") as f:
        f.write("from\tto\n")
        for a in sorted(red):
            f.write(f"{a}\t{red[a]}\n")


def pending_redirects(sitemap: dict, red: dict) -> list[str]:
    if not REDIRECT_QUEUE.exists():
        return []
    todo = []
    for t in REDIRECT_QUEUE.read_text(encoding="utf-8").splitlines():
        t = norm_title(t.strip())
        if t and t not in sitemap and t not in red and t not in todo:
            todo.append(t)
    return todo


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--interval", type=float, default=2.0)
    ap.add_argument("--max-seconds", type=float, default=6600)
    ap.add_argument("--priority-depth", type=int, default=2)
    ap.add_argument("--refresh-sitemap", action="store_true")
    args = ap.parse_args()

    HTML_DIR.mkdir(parents=True, exist_ok=True)
    fetcher = Fetcher(args.interval)
    start = time.monotonic()

    if args.refresh_sitemap or not SITEMAP_TSV.exists():
        sitemap = load_sitemap(fetcher)
    else:
        sitemap = {}
        for line in SITEMAP_TSV.read_text(encoding="utf-8").splitlines()[1:]:
            t, lm = line.split("\t")
            sitemap[t] = lm
    print(f"sitemap: {len(sitemap)} pages", flush=True)

    done: set[str] = set()
    if INDEX.exists():
        for line in INDEX.read_text(encoding="utf-8").splitlines():
            rec = json.loads(line)
            if rec.get("status") in (200, 404):
                done.add(rec["title"])

    if QUEUE_STATE.exists():
        st = json.loads(QUEUE_STATE.read_text())
        prio = deque(tuple(x) for x in st["prio"])
        seen = set(st["seen"])
    else:
        prio = deque((s, 0) for s in SEEDS if s in sitemap)
        seen = {s for s, _ in prio}
    rest = [t for t in sorted(sitemap) if t not in done]

    def save_state():
        QUEUE_STATE.write_text(json.dumps({"prio": list(prio), "seen": sorted(seen)}))

    fails = 0
    fetched = 0
    red = load_redirects()
    red_todo = pending_redirects(sitemap, red)
    if red_todo:
        print(f"redirects to resolve: {len(red_todo)}", flush=True)
    idx_f = INDEX.open("a", encoding="utf-8")
    try:
        while True:
            if time.monotonic() - start > args.max_seconds:
                print("time budget reached", flush=True)
                break
            if fetched and fetched % 200 == 0 and not red_todo:
                red_todo = pending_redirects(sitemap, red)
            if red_todo:
                src = red_todo.pop(0)
                status, body = fetcher.get(title_url(src))
                if status == 200:
                    html = body.decode("utf-8", "replace")
                    meta = parse_meta(html)
                    target = norm_title(str(meta.get("wgPageName") or src))
                    frag = ""
                    iu = meta.get("wgInternalRedirectTargetUrl")
                    if isinstance(iu, str) and "#" in iu:
                        frag = "#" + iu.split("#", 1)[1]
                    red[src] = target + frag
                    if target not in done and target in sitemap:
                        # the response is the target page itself: keep it
                        (HTML_DIR / cache_name(target)).write_bytes(gzip.compress(body))
                        rec = {"title": target, "status": 200, "file": cache_name(target),
                               "depth": 99, "lastmod": sitemap.get(target),
                               "fetched": datetime.now(timezone.utc).isoformat(timespec="seconds"),
                               "revid": meta.get("wgRevisionId"),
                               "categories": meta.get("wgCategories"), "redirect": False}
                        idx_f.write(json.dumps(rec, ensure_ascii=False) + "\n")
                        idx_f.flush()
                        done.add(target)
                elif status == 404:
                    red[src] = ""
                else:
                    print(f"HTTP {status} resolving {src}", flush=True)
                fetched += 1
                if fetched % 50 == 0:
                    save_redirects(red)
                continue
            if prio:
                title, depth = prio.popleft()
            else:
                while rest and rest[-1] in done:
                    rest.pop()
                if not rest:
                    print("ALL DONE", flush=True)
                    break
                title, depth = rest.pop(), 99
            if title in done:
                continue
            status, body = fetcher.get(title_url(title))
            if status == 200:
                html = body.decode("utf-8", "replace")
                (HTML_DIR / cache_name(title)).write_bytes(gzip.compress(body))
                meta = parse_meta(html)
                if depth < args.priority_depth:
                    for link in content_links(html):
                        if link in sitemap and link not in seen and link not in done:
                            seen.add(link)
                            prio.append((link, depth + 1))
                rec = {"title": title, "status": 200, "file": cache_name(title),
                       "depth": depth, "lastmod": sitemap.get(title),
                       "fetched": datetime.now(timezone.utc).isoformat(timespec="seconds"),
                       "revid": meta.get("wgRevisionId"),
                       "categories": meta.get("wgCategories"),
                       "redirect": meta.get("wgIsRedirect")}
                fails = 0
            elif status == 404:
                rec = {"title": title, "status": 404}
            else:
                fails += 1
                print(f"HTTP {status} for {title} (fail {fails})", flush=True)
                if fails >= 5:
                    print("too many consecutive failures; stopping", flush=True)
                    prio.appendleft((title, depth))
                    break
                prio.appendleft((title, depth))
                time.sleep(min(300, 30 * 2 ** (fails - 1)))
                continue
            idx_f.write(json.dumps(rec, ensure_ascii=False) + "\n")
            idx_f.flush()
            done.add(title)
            fetched += 1
            if fetched % 100 == 0:
                save_state()
                print(f"progress: {len(done)}/{len(sitemap)} done, prio queue {len(prio)}",
                      flush=True)
    finally:
        save_state()
        save_redirects(red)
        idx_f.close()
    print(f"run finished: fetched {fetched}, total {len(done)}/{len(sitemap)}", flush=True)
    return 0


if __name__ == "__main__":
    sys.exit(main())
