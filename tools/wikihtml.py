"""Convert a cached bg3.wiki article HTML page into clean Markdown + metadata.

Removes images, videos, galleries, navboxes, TOC and edit links. Keeps text,
tables (rowspan/colspan expanded), lists, notes/bugs sections. Internal links
become absolute https://bg3.wiki/wiki/<Title> URLs; tools/links.py later
rewrites those that exist locally into relative paths.
"""
from __future__ import annotations

import re
import urllib.parse

from bs4 import BeautifulSoup, Comment, NavigableString, Tag

BASE = "https://bg3.wiki"

REMOVE_SELECTORS = [
    ".mw-editsection", "#toc", ".toc", "figure", "picture", "img", "video",
    "audio", ".mw-file-source", "[typeof='mw:File']", "[typeof='mw:File/Frameless']",
    ".bg3wiki-icon", ".gallery", "ul.gallery", ".navbox", "table.navbox",
    ".navbox-styles", ".mw-empty-elt", "style", "script", ".printfooter",
    ".embedvideo", ".embedvideo-wrapper", ".mw-default-size", ".thumb",
    ".catlinks", "#catlinks", ".mw-kartographer-maplink", "map", ".noprint",
    ".mobileonly",  # duplicates of desktop content (e.g. the "Honour" label next to <abbr>H</abbr>)
]

DROP_SECTIONS = {"gallery", "visuals", "images", "screenshots", "video", "videos",
                 "external links"}

MAINTENANCE_CATEGORY_PATTERNS = re.compile(
    r"^(Pages? |Articles? |Stubs?$|Lists?$|Disambiguation|Hidden|"
    r"Pages with|Articles with|Articles needing|Articles using|Content with)",
    re.I)

ZW = dict.fromkeys(map(ord, "\u200b\u00ad\ufeff"), None)
ZW.update({0x2060: " ", 0x202F: " ", 0x00A0: " "})  # joiners/nbsp around icons -> space

NAMESPACES = ("File:", "Category:", "Special:", "Template:", "Help:", "User:",
              "User_talk:", "Talk:", "Module:", "MediaWiki:", "Widget:",
              "bg3wiki:", "Media:")


def clean_text(s: str) -> str:
    return s.translate(ZW)


def tidy(text: str) -> str:
    text = re.sub(r"[ \t]+", " ", text).strip()
    text = re.sub(r"\( +", "(", text)
    text = re.sub(r" +([.,;:!?)])", r"\1", text)
    return text


def bold(t: str) -> str:
    t = t.strip()
    if t.startswith("**") and t.endswith("**") and len(t) > 4:
        return t
    return f"**{t}**"


def wiki_href(href: str) -> str | None:
    """Return an absolute bg3.wiki URL for internal article links, else None."""
    if href.startswith("/wiki/"):
        path = href[len("/wiki/"):]
        title = urllib.parse.unquote(path.split("#", 1)[0])
        if title.startswith(NAMESPACES):
            return None
        return BASE + href
    if href.startswith("//bg3.wiki/wiki/"):
        return "https:" + href
    if href.startswith("https://bg3.wiki/wiki/"):
        return href
    return None


class MD:
    """Small HTML → Markdown renderer tuned for bg3.wiki markup."""

    def __init__(self):
        self.out: list[str] = []

    # ---------- inline ----------
    def inline(self, node) -> str:
        if isinstance(node, Comment):
            return ""
        if isinstance(node, NavigableString):
            return re.sub(r"\s+", " ", clean_text(str(node)))
        if not isinstance(node, Tag):
            return ""
        name = node.name
        if name == "br":
            return "<br>"
        if name in ("ul", "ol", "dl", "table", "div", "p") and node.find(True):
            # block inside inline context (e.g. table cell): flatten
            parts = [self.inline(c) for c in node.children]
            txt = "".join(parts).strip()
            if name in ("ul", "ol"):
                items = [self.inline(li).strip() for li in node.find_all("li", recursive=False)]
                return "<br>".join(f"• {i}" for i in items if i)
            return txt
        inner = "".join(self.inline(c) for c in node.children)
        if name in ("b", "strong"):
            s = inner.strip()
            return f"**{s}**" if s else ""
        if name in ("i", "em"):
            s = inner.strip()
            return f"*{s}*" if s else ""
        if name == "abbr" and not inner.strip():
            return node.get("title", "")
        if name == "abbr" and "bg3wiki-damage-rider-source" in node.get("class", []) \
                and node.get("title", "").endswith("mode only"):
            # difficulty marker icon ("H" = Honour mode only, "T" = Tactician and Honour)
            return f" ({node['title']})"
        if name == "code":
            if node.find("a"):
                return inner
            return f"`{node.get_text().strip()}`"
        if name == "sup" and "reference" in node.get("class", []):
            return inner.strip()
        if name == "a":
            href = node.get("href", "")
            text = inner.strip()
            if not text:
                return ""
            if "new" in node.get("class", []) or "action=edit" in href:
                return text
            url = wiki_href(href)
            if url:
                return f"[{text}]({url})"
            if href.startswith(("http://", "https://")):
                return f"[{text}]({href})"
            return text
        return inner

    # ---------- blocks ----------
    def para(self, text: str):
        text = tidy(text)
        text = re.sub(r"\s*<br>\s*", "<br>", text).strip()
        text = re.sub(r"^(<br>)+|(<br>)+$", "", text)
        if text:
            self.out.append(text)

    def block(self, node, depth: int = 0):
        if isinstance(node, Comment):
            return
        if isinstance(node, NavigableString):
            t = re.sub(r"\s+", " ", clean_text(str(node)))
            if t.strip():
                self.para(t)
            return
        if not isinstance(node, Tag):
            return
        name = node.name
        if re.fullmatch(r"h[1-6]", name):
            level = int(name[1])
            text = self.inline(node).strip()
            if text:
                self.out.append("#" * level + " " + text)
            return
        if name == "p":
            self.para(self.inline(node))
            return
        if name in ("ul", "ol"):
            lines = self.list_lines(node, 0)
            if lines:
                self.out.append("\n".join(lines))
            return
        if name == "dl":
            lines = self.dl_lines(node)
            if lines:
                self.out.append("\n".join(lines))
            return
        if name == "table":
            t = self.table(node)
            if t:
                self.out.append(t)
            return
        if name == "blockquote" or (name == "div" and "hatnote" in node.get("class", [])):
            text = self.inline(node).strip()
            if text:
                self.out.append("> " + tidy(text).replace("<br>", "\n> "))
            return
        if name == "pre":
            self.out.append("```\n" + node.get_text() + "\n```")
            return
        if name == "dt":  # stray <dt> outside a <dl> (malformed wiki markup)
            text = tidy(self.inline(node))
            if text:
                self.out.append(bold(text))
            return
        if name == "dd":
            self.para(self.inline(node))
            return
        if name == "hr":
            self.out.append("---")
            return
        self.container(node, depth)

    INLINE_TAGS = {"a", "b", "strong", "i", "em", "code", "span", "abbr", "sup", "sub",
                   "small", "s", "u", "br", "kbd", "var", "q", "cite", "time", "bdi",
                   "mark", "del", "ins"}
    BLOCK_TAGS = ["p", "ul", "ol", "dl", "table", "div", "blockquote", "pre", "hr",
                  "section", "center", "aside", "figure", "h1", "h2", "h3", "h4", "h5", "h6"]

    def _is_block(self, c, root: bool) -> bool:
        if not isinstance(c, Tag):
            return False
        if root:
            # at the page root only genuinely inline nodes are joined into a
            # paragraph; everything else (aside infoboxes, ...) stays a block
            return c.name not in self.INLINE_TAGS or c.find(self.BLOCK_TAGS) is not None
        return (c.name in ("p", "ul", "ol", "dl", "table", "div", "blockquote", "pre", "hr",
                           "section", "center") or re.fullmatch(r"h[1-6]", c.name) is not None)

    def container(self, node, depth: int = 0, root: bool = False):
        """Mixed inline + block children: runs of inline nodes form one paragraph."""
        buf: list[str] = []
        for c in node.children:
            if self._is_block(c, root):
                if buf:
                    self.para("".join(buf))
                    buf = []
                self.block(c, depth + 1)
            else:
                buf.append(self.inline(c))
        if buf:
            self.para("".join(buf))

    def list_lines(self, node: Tag, level: int) -> list[str]:
        lines = []
        ordered = node.name == "ol"
        n = 0
        for li in node.find_all("li", recursive=False):
            n += 1
            head, subs = [], []
            for c in li.children:
                if isinstance(c, Tag) and c.name in ("ul", "ol"):
                    subs.extend(self.list_lines(c, level + 1))
                elif isinstance(c, Tag) and c.name == "dl":
                    subs.extend("  " * (level + 1) + x for x in self.dl_lines(c))
                else:
                    head.append(self.inline(c))
            text = tidy(re.sub(r"\s+", " ", "".join(head)))
            text = re.sub(r"^(<br>)+|(<br>)+$", "", text)
            marker = f"{n}." if ordered else "-"
            if text or subs:
                lines.append("  " * level + f"{marker} {text}".rstrip())
                lines.extend(subs)
        return lines

    def dl_lines(self, node: Tag) -> list[str]:
        lines = []
        pending_dt = None
        dds: list[str] = []

        def flush():
            nonlocal pending_dt, dds
            if pending_dt is None and not dds:
                return
            if pending_dt is not None and len(dds) == 1:
                lines.append(f"- {bold(pending_dt)}: {dds[0]}")
            elif pending_dt is not None:
                lines.append(f"- {bold(pending_dt)}")
                lines.extend(f"  - {d}" for d in dds)
            else:
                lines.extend(f"- {d}" for d in dds)
            pending_dt, dds = None, []

        for c in node.children:
            if not isinstance(c, Tag):
                continue
            if c.name == "dt":
                flush()
                pending_dt = tidy(self.inline(c)) or None
            elif c.name == "dd":
                t = tidy(re.sub(r"\s+", " ", self.inline(c)))
                if t:
                    dds.append(t)
        flush()
        return lines

    def table(self, node: Tag) -> str:
        rows = []
        for tr in node.find_all("tr"):
            if tr.find_parent("table") is not node:
                continue
            rows.append(tr)
        grid: list[list[str | None]] = []
        header_rows = 0
        spans: dict[tuple[int, int], str] = {}
        for r, tr in enumerate(rows):
            row: list[str] = []
            col = 0
            cells = tr.find_all(["td", "th"], recursive=False)
            if cells and all(c.name == "th" for c in cells) and r == header_rows:
                header_rows += 1
            for cell in cells:
                while (r, col) in spans:
                    row.append(spans.pop((r, col)))
                    col += 1
                text = tidy(re.sub(r"\s+", " ", self.inline(cell)))
                text = text.replace("|", "\\|")
                cs = int(cell.get("colspan", 1) or 1) if str(cell.get("colspan", "1")).isdigit() else 1
                rs = int(cell.get("rowspan", 1) or 1) if str(cell.get("rowspan", "1")).isdigit() else 1
                for k in range(cs):
                    row.append(text)
                    for dr in range(1, rs):
                        spans[(r + dr, col + k)] = text
                col += cs
            while (r, col) in spans:
                row.append(spans.pop((r, col)))
                col += 1
            if any(x for x in row):
                grid.append(row)
        if not grid:
            return ""
        width = max(len(r) for r in grid)
        grid = [r + [""] * (width - len(r)) for r in grid]
        if width == 1:
            return "\n".join(f"- {r[0]}" for r in grid if r[0])
        if header_rows == 0:
            header = grid[0]
            body = grid[1:]
        else:
            header = grid[header_rows - 1]
            body = grid[header_rows:]
        out = ["| " + " | ".join(header) + " |", "|" + "---|" * width]
        out += ["| " + " | ".join(r) + " |" for r in body]
        return "\n".join(out)


def extract_properties(root: Tag) -> dict:
    props: dict = {}
    for dl in root.select(".bg3wiki-property-list dl"):
        key = None
        for c in dl.children:
            if not isinstance(c, Tag):
                continue
            if c.name == "dt":
                key = re.sub(r"\s+", " ", clean_text(c.get_text(" "))).strip()
                props.setdefault(key, [])
            elif c.name == "dd":
                val = re.sub(r"\s+", " ", clean_text(c.get_text(" "))).strip()
                val = re.sub(r"\s+([,.:;)])", r"\1", val).replace("( ", "(")
                if not val:
                    continue
                props.setdefault(key or "_", []).append(val)
    return {k: (v[0] if len(v) == 1 else v) for k, v in props.items() if v}


STRIP_MARKER = re.compile(r"'\"`UNIQ--[A-Za-z]+-[0-9A-Fa-f]+-QINU`\"'")


def convert(html: str) -> dict:
    soup = BeautifulSoup(html, "lxml")
    h1 = soup.select_one("#firstHeading")
    title = clean_text(h1.get_text(" ", strip=True)) if h1 else ""
    root = soup.select_one("#mw-content-text .mw-parser-output") or soup.select_one(
        "#mw-content-text")
    for sel in REMOVE_SELECTORS:
        for el in root.select(sel):
            el.decompose()
    for c in root.find_all(string=lambda s: isinstance(s, Comment)):
        c.extract()
    props = extract_properties(root)
    uids = [c.get_text(strip=True) for c in root.select("code.bg3wiki-uid-box")]

    md = MD()
    md.container(root, root=True)

    # drop unwanted / empty sections
    blocks = md.out
    result: list[str] = []
    skip_level = None
    for b in blocks:
        m = re.match(r"^(#{1,6}) (.*)$", b)
        if m:
            level = len(m.group(1))
            name = re.sub(r"\[.*?\]\(.*?\)", "", m.group(2)).strip().lower()
            if skip_level is not None and level > skip_level:
                continue
            skip_level = None
            if name in DROP_SECTIONS:
                skip_level = level
                continue
        elif skip_level is not None:
            continue
        result.append(b)
    # remove headings with no content beneath them (before next same/higher heading)
    cleaned: list[str] = []
    for i, b in enumerate(result):
        m = re.match(r"^(#{1,6}) ", b)
        if m:
            level = len(m.group(1))
            j = i + 1
            has = False
            while j < len(result):
                m2 = re.match(r"^(#{1,6}) ", result[j])
                if m2 and len(m2.group(1)) <= level:
                    break
                if not m2:
                    has = True
                    break
                j += 1
            if not has:
                continue
        cleaned.append(b)
    body = "\n\n".join(cleaned).strip() + "\n"
    # MediaWiki strip markers leaked by the wiki itself (refs/math inside templates)
    body = STRIP_MARKER.sub("", body)
    return {"title": title, "body": body, "properties": props, "uids": uids}
