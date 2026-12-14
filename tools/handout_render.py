"""Designed printable handouts: worksheet, summary and review sheet, laid out as real handouts.

Used by tools/build_handouts.py --design. The sources stay the markdown files (worksheet.md, summary.md,
docs/review-part-N.md); this module reads their fixed structure, builds an HTML document with the
handout-kit template and stylesheet, lets paginate.js place the blocks on Letter pages, and prints the
result with Chromium. The website (tools/site/*) is not involved.

    tools/handout-kit/handout.css        the handout stylesheet (print only; not the site's)
    tools/handout-kit/paginate.js        places blocks on pages, grows the last writing box on a page to fill it,
                                         keeps section heads with the next block, numbers the pages
    tools/handout-kit/icons.py           line icons (inline SVG)
    tools/handout-kit/figures/svgkit.py  helpers for the figures (palette, axes, arrows)
    tools/handout-kit/figures/handout_types.py   Place, Table, Dots, Lines, Template, Ticks, Matrix, Chain, Fig, Row
    tools/handout-kit/figures/epNN/handout.py    one per episode (review-part-N/ for the review sheets): the figures,
                                         where they go, the work areas, the summary's step flow

An episode without a handout.py still builds: no figures, and a default dot-grid writing space per problem.
"""
from __future__ import annotations

import base64
import html
import importlib.util
import os
import re
import subprocess
import sys
from dataclasses import dataclass, field
from pathlib import Path
from urllib.parse import unquote

TOOLS = Path(__file__).resolve().parent
KIT = TOOLS / "handout-kit"
sys.path.insert(0, str(KIT / "figures"))
sys.path.insert(0, str(KIT))
import handout_types as HT
from icons import icon

sys.path.insert(0, str(TOOLS))
import build_site
import i18n

BLANK = ""           # placeholder for "__" while markdown runs
LOGO = (TOOLS / "playground-kit" / "logo.svg").read_text().replace('fill="white"', 'fill="#0A1A2F"')
LOGO_URI = "data:image/svg+xml;base64," + base64.b64encode(LOGO.encode()).decode()
SITE_SHORT = "kinvecta.github.io/how-llms-work"

L = {  # interface text (English; another language's comes from tools/i18n/<lang>.json "handout", see use_language)
    "practice": "Practice", "one_page": "On one page", "review": "Review",
    "how": "How to use this sheet", "name": "Name", "date": "Date",
    "flow": [("video", "Watch", "the episode first"), ("predict", "Predict", "write a guess down"),
             ("pencil", "Work it", "in the space given"), ("hint", "Check the hint", "only when stuck"),
             ("play", "Play the mission", "check it live"), ("check", "Check answers", "at the back")],
    "flow_review": [("predict", "Recall", "which episode?"), ("pencil", "Work it", "in the space given"),
                    ("hint", "Check the hint", "only when stuck"), ("check", "Check answers", "at the back"),
                    ("video", "Rewatch", "the episode named")],
    "before": "Before you start", "before_sub": "what you need from the video",
    "worked": "Problem 0", "worked_sub": "worked for you: read it first",
    "problems": "Problems", "hint": "Hint", "live": "Check it live", "code": "In code", "link": "See",
    "guess": "My guess, before I calculate:", "work": "work", "answers": "Answers",
    "answers_sub": "Try every problem before you look. Check the method as well as the number.",
    "answers_chip": "Answers on page", "problems_n": "{n} problems",
    "ans_ref": "answer p. {p}", "prob_ref": "problem on p. {p}",
    "notes": "Notes and questions from the video",
    "fig_ref": "Use the figure with Problem {n}, on page {p}.",
    # print wording for the web wording of the sources (the answers are at the back of a printed sheet)
    "print_words": [("check the answers at the bottom", "check the answers at the back")],
    "idea": "The big idea", "rules": "The rules", "example": "The worked example", "procedure": "The procedure",
    "mistake": "The mistake to avoid", "terms": "Key terms", "next": "Where to go next",
    "episode_map": "Episode map", "page": "Page {p} of {n}", "foot": "How Large Language Models Work · a free course by Kinvecta",
}
LEVEL = {"core": ("Core", 1), "stretch": ("Stretch", 2), "earlier": ("From earlier", 0), "pro": ("Professional", 3)}
# The fixed wording of the markdown sources that the parsers below look for (headings, labels, the hint and link lines).
# A translated worksheet or summary uses its own language's words: tools/i18n/<lang>.json "handout_markdown".
KW = {"before": "before you start", "worked": "problem 0", "problems": "problems", "answers": "answers",
      "hint": "> **Hint.**", "need": "**You need:**", "back": "**Back to:**", "time": "**Time:**",
      "step": r"\*\*Step \d+: (.+?)\*\*\s*(.*)$", "step_start": "**Step", "live": "Check it live:", "code": "In code:",
      "minutes": r"\(about (\d+)(?: more)? minutes\)", "review_minutes": r"about (\d+) minutes", "predict": "predict first",
      "title": r"Episode (\d+) (?:practice|on one page): (.+)$", "title_review": r"Part (\w+) review: (.+)$",
      "badge": "Episode {n} · ", "part_badge": "Part {n} · ", "idea": "the big idea", "rules": "the rules",
      "example": "the worked example", "terms": "key terms", "next": "where to go next", "mistake": "the mistake to avoid",
      "definitions": "Definitions", "core": "core", "stretch": "stretch", "earlier": "earlier", "pro": "professional",
      "notebook": "notebook"}
_EN = (L, KW, LEVEL)


def use_language(lang: str) -> None:
    """Point L, KW and LEVEL at one language's words (English: the dicts above, unchanged). render() calls it for each
    handout and puts English back afterwards."""
    global L, KW, LEVEL
    if lang == "en":
        L, KW, LEVEL = _EN
        return
    t = i18n.shared(lang)
    L = {**_EN[0], **t.get("handout", {})}
    KW = {**_EN[1], **t.get("handout_markdown", {})}
    LEVEL = {k: (t.get("handout_levels", {}).get(k, v[0]), v[1]) for k, v in _EN[2].items()}


DEFAULT_SPACE = {"core": "M", "stretch": "L", "earlier": "M", "pro": "L", "": "M"}


# ------------------------------------------------------------------ markdown
_MD = None


def _md():
    global _MD
    if _MD is None:
        from markdown_it import MarkdownIt
        _MD = MarkdownIt("commonmark", {"html": True, "typographer": False}).enable("table")
    return _MD


@dataclass
class Ctx:
    site: build_site.Site
    page: build_site.Page
    kit: object | None
    text: str
    colab: set = field(default_factory=set)
    tr: object = None           # the i18n.Translator of a translated sheet, None for English
    n_fig: int = 0
    errors: list = field(default_factory=list)

    def uid(self, name: str) -> str:
        self.n_fig += 1
        return f"f{self.n_fig}-{re.sub(r'[^a-z0-9]', '', name.lower())}"


def _links(body: str, ctx: Ctx) -> str:
    def sub(m):
        return f'{m.group(1)}="{ctx.site.rewrite_link(html.unescape(m.group(2)), ctx.page, ctx.colab)}"'
    return re.sub(r'\b(href)="([^"]*)"', sub, body)


def blanks(s: str) -> str:
    s = s.replace(BLANK, '<span class="blank"></span>')
    # list items that start "a) ", "b) ": the letter becomes a badge
    return re.sub(r"<li>(\s*<p>)?([a-h])\) ", lambda m: f'<li class="sub">{(m.group(1) or "").strip()}<span class="sl">{m.group(2)}</span>', s)


_TABLE = re.compile(r"<table>(.*?)</table>", re.DOTALL)
_CELL = re.compile(r"<(t[hd])([^>]*)>(.*?)</t[hd]>", re.DOTALL)
_WORDY = re.compile(r"[A-Za-z]{3,}")


def _numeric(cell_html: str) -> bool:
    """A cell of numbers, symbols or a short calculation (no word of 3+ letters): printed centred."""
    text = re.sub(r"<[^>]+>", "", cell_html).strip()
    return bool(text) and not _WORDY.search(text)


def style_tables(body: str) -> str:
    """Markdown tables (problem text, Before you start, answers) as handout tables: class "md", centred numeric
    columns, a tinted header, a tinted first column when the table reads sideways (a label column, then numbers),
    full width when it has 6+ columns. Wrapped in div.tbl; paginate.js shrinks a table that is still too wide."""
    def one(m):
        inner = m.group(1)
        rows = re.findall(r"<tr>(.*?)</tr>", inner, re.DOTALL)
        cells = [_CELL.findall(r) for r in rows]
        ncol = max((len(c) for c in cells), default=0)
        body_rows = [c for c in cells if c and c[0][0] == "td"]
        head = next((c for c in cells if c and c[0][0] == "th"), [])
        num_col = []
        for j in range(ncol):
            col = [r[j][2] for r in body_rows if j < len(r) and re.sub(r"<[^>]+>", "", r[j][2]).strip()]
            num_col.append(bool(col) and sum(_numeric(x) for x in col) * 2 >= len(col))
        # read sideways: the header row is data (numbers after a label), each row is one labelled quantity
        sideways = (ncol >= 3 and len(head) == ncol and 1 <= len(body_rows) <= 5
                    and all(_numeric(h[2]) for h in head[1:]))
        def cell(mc, j):
            tag, attrs, txt = mc.group(1), mc.group(2), mc.group(3)
            cls = []
            if j < ncol and (num_col[j] or (sideways and j)) and not (sideways and j == 0) and "text-align" not in attrs:
                cls.append("num")
            if sideways and j == 0:
                cls.append("rh")
            return f'<{tag}{attrs}{f" class={chr(34)}{chr(32).join(cls)}{chr(34)}" if cls else ""}>{txt}</{tag}>'
        def row(mr):
            k = iter(range(10 ** 6))
            return "<tr>" + _CELL.sub(lambda mc: cell(mc, next(k)), mr.group(1)) + "</tr>"
        inner = re.sub(r"<tr>(.*?)</tr>", row, inner, flags=re.DOTALL)
        cls = "md" + (" sideways" if sideways else "") + (" wide" if ncol >= 6 else "")
        return f'<div class="tbl{" wide" if ncol >= 6 else ""}"><table class="{cls}">{inner}</table></div>'
    return _TABLE.sub(one, body)


_CAPTIONED = r'<p>(?:(?!</p>).)*</p>\s*<div class="tbl">(?:(?!</div>).)*</table></div>'
_CAPTIONED_RUN = re.compile(rf"(?:{_CAPTIONED}\s*){{2,}}", re.DOTALL)


def table_rows(body: str) -> str:
    """Two or more captioned tables in a row (a paragraph, then its table: "Table 1. ...", "Table 2. ...") sit
    side by side when they fit (div.tbl-row wraps), instead of stacking down the page."""
    def one(m):
        groups = re.findall(_CAPTIONED, m.group(0), re.DOTALL)
        return '<div class="tbl-row">' + "".join(f'<div class="tbl-cap">{g}</div>' for g in groups) + "</div>\n"
    return _CAPTIONED_RUN.sub(one, body)


def md(text: str, ctx: Ctx) -> str:
    return blanks(table_rows(style_tables(_links(_md().render(text.replace("__", BLANK)), ctx))))


def mdi(text: str, ctx: Ctx) -> str:
    return blanks(_links(_md().renderInline(text.replace("__", BLANK)), ctx))


def esc(s: str) -> str:
    return html.escape(s, quote=True)


# ------------------------------------------------------------------ parsing
H2 = re.compile(r"^## (.+)$", re.MULTILINE)
PROB = re.compile(r"^\*\*(\d+)\. (.+?)\*\*[ \t]*(.*)$")
def linkline(ln: str) -> bool:
    return ln.startswith((KW["live"], KW["code"]))


@dataclass
class Problem:
    n: int
    title: str
    body: str
    hint: str = ""
    links: list = field(default_factory=list)      # (kind, label, href)
    level: str = ""


def sections(text: str) -> tuple[str, str, list[tuple[str, str]]]:
    text = re.sub(r"\A---\n.*?\n---\n", "", text, flags=re.DOTALL)
    m = re.match(r"# (.+)\n", text)
    title = m.group(1).strip() if m else ""
    rest = text[m.end():] if m else text
    parts = H2.split(rest)
    pre = parts[0].strip()
    secs = [(parts[i].strip(), parts[i + 1].strip()) for i in range(1, len(parts), 2)]
    return title, pre, secs


def parse_links(line: str) -> list:
    out = []
    for seg in re.split(f"(?={re.escape(KW['live'])}|{re.escape(KW['code'])})", line):
        for label, href in re.findall(r"\[([^\]]+)\]\(([^)]+)\)", seg):
            kind = "live" if "playground" in href or "interactive/" in href else (
                "code" if "colab" in href or href.endswith(".ipynb") or KW["notebook"] in label.lower() else "link")
            out.append((kind, label, href))
    return out


def level_of(group: str) -> str:
    g = group.lower()
    return ("core" if g.startswith(KW["core"]) else "stretch" if g.startswith(KW["stretch"]) else
            "earlier" if KW["earlier"] in g else "pro" if KW["pro"] in g else "")


def parse_problems(body: str) -> list[tuple[str, list[Problem]]]:
    groups: list[tuple[str, list[Problem]]] = []
    cur: list[Problem] | None = None
    prob: Problem | None = None
    lines: list[str] = []

    def close():
        nonlocal prob, lines
        if prob is None:
            return
        body_l, hint_l, in_hint = [], [], False
        for ln in lines:
            if ln.startswith(KW["hint"]):
                in_hint = True
                hint_l.append(ln[len(KW["hint"]):].strip())
            elif in_hint and ln.startswith(">"):
                hint_l.append(ln[1:].strip())
            elif linkline(ln):
                in_hint = False
                prob.links += parse_links(ln)
            else:
                in_hint = False
                body_l.append(ln)
        prob.body = "\n".join(body_l).strip()
        prob.hint = " ".join(hint_l).strip()
        prob = None
        lines = []

    for ln in body.splitlines():
        if ln.startswith("### "):
            close()
            groups.append((ln[4:].strip(), []))
            cur = groups[-1][1]
            continue
        m = PROB.match(ln)
        if m:
            close()
            if cur is None:
                groups.append(("", []))
                cur = groups[-1][1]
            prob = Problem(int(m.group(1)), m.group(2).strip().rstrip("."), "", level=level_of(groups[-1][0]))
            cur.append(prob)
            lines = [m.group(3)] if m.group(3) else []
            continue
        if prob is not None:
            lines.append(ln)
    close()
    return groups


def parse_answers(body: str) -> tuple[str, list[tuple[int, str, str]]]:
    body = re.sub(r"</?details>|<summary>.*?</summary>", "", body, flags=re.DOTALL)
    intro, out, cur = [], [], None
    for ln in body.splitlines():
        m = PROB.match(ln)
        if m:
            cur = [int(m.group(1)), m.group(2).strip().rstrip("."), [m.group(3)] if m.group(3) else []]
            out.append(cur)
        elif cur is not None:
            cur[2].append(ln)
        else:
            intro.append(ln)
    return "\n".join(intro).strip(), [(n, t, "\n".join(b).strip()) for n, t, b in out]


# ------------------------------------------------------------------ kit
def load_kit(key: str):
    path = KIT / "figures" / key / "handout.py"
    if not path.exists():
        return None
    spec = importlib.util.spec_from_file_location(f"handout_{key.replace('-', '_')}", path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


SUMMARY_ANCHORS = ("figure", "example", "mistake", "rules")
RANGE = re.compile(r"^problem:(\d+)-(\d+)$")


def css_px(v: str) -> float | None:
    """A CSS length in in/px/pt (as the kits write them) in CSS px; None for "", "full" or a percentage."""
    m = re.match(r"^\s*([\d.]+)\s*(in|px|pt)\s*$", v or "")
    return float(m.group(1)) * {"in": 96, "px": 1, "pt": 4 / 3}[m.group(2)] if m else None


def svg_ratio(svg: str) -> float:
    m = re.search(r'viewBox="\s*[-\d.]+\s+[-\d.]+\s+([\d.]+)\s+([\d.]+)"', svg)
    return float(m.group(1)) / float(m.group(2)) if m and float(m.group(2)) else 0.0


def validate_kit(ctx: Ctx, probs: list | None = None, answers: list | None = None) -> None:
    """Catch the easy mistakes in a handout.py early and by name (a wrong anchor would otherwise drop a
    figure silently). Problems go into ctx.errors, which fail the build."""
    kit = ctx.kit
    if kit is None:
        return
    name = Path(kit.__file__).relative_to(TOOLS.parent) if Path(kit.__file__).is_relative_to(TOOLS.parent) else kit.__file__
    figs = getattr(kit, "FIGURES", {}) or {}
    err = ctx.errors.append
    for k, fn in figs.items():
        if not callable(fn):
            err(f"{name}: FIGURES[{k!r}] is not a function")
    if probs is not None:                       # worksheet
        nums = {p.n for p in probs}
        ans = {n for n, _, _ in (answers or [])}
        for pl in getattr(kit, "WORKSHEET", []) or []:
            if pl.figure not in figs:
                err(f"{name}: WORKSHEET figure {pl.figure!r} is not in FIGURES")
            a = pl.anchor
            rg = RANGE.match(a)
            ok = a == "before" or (a.startswith("problem:") and a[8:].isdigit() and (int(a[8:]) in nums or a == "problem:0")) \
                or (a.startswith("answer:") and a[7:].isdigit() and int(a[7:]) in ans) \
                or (rg is not None and int(rg.group(1)) < int(rg.group(2)) and int(rg.group(1)) in nums and int(rg.group(2)) in nums)
            if not ok:
                err(f"{name}: WORKSHEET anchor {a!r} (figure {pl.figure!r}) matches nothing: use 'before', "
                    f"'problem:N' (N in {sorted(nums | {0})}), 'problem:N-M' or 'answer:N' (N in {sorted(ans)})")
            for attr in ("width", "height"):
                v = getattr(pl, attr, "")
                if v and v != "full" and css_px(v) is None and not v.endswith("%"):
                    err(f"{name}: WORKSHEET Place({pl.figure!r}) {attr}={v!r} is not a length like '3.2in' or '300px'")
        for n, spec in (getattr(kit, "WORKSPACE", {}) or {}).items():
            if n not in nums:
                err(f"{name}: WORKSPACE has problem {n}, which the worksheet does not have")
            for part in (spec if isinstance(spec, list) else [spec]):
                for sub in (part.parts if isinstance(part, HT.Row) else [part]):
                    if isinstance(sub, HT.Fig) and sub.name not in figs:
                        err(f"{name}: WORKSPACE[{n}] Fig {sub.name!r} is not in FIGURES")
                    size = sub.size if isinstance(sub, HT.Dots) else sub
                    if isinstance(size, str) and size not in HT.SIZES:
                        err(f"{name}: WORKSPACE[{n}] size {size!r} is not one of {list(HT.SIZES)} (or a number of inches)")
                    if not isinstance(sub, (str, int, float, HT.Dots, HT.Lines, HT.Template, HT.Ticks, HT.Matrix,
                                            HT.Chain, HT.Fig, HT.Table)):
                        err(f"{name}: WORKSPACE[{n}] has {type(sub).__name__}, not a work part (see handout_types.py)")
    else:                                       # summary
        for pl in getattr(kit, "SUMMARY", []) or []:
            if pl.figure not in figs:
                err(f"{name}: SUMMARY figure {pl.figure!r} is not in FIGURES")
            if pl.anchor not in SUMMARY_ANCHORS:
                err(f"{name}: SUMMARY anchor {pl.anchor!r} should be one of {SUMMARY_ANCHORS}")
            for attr in ("width", "height"):
                v = getattr(pl, attr, "")
                if v and css_px(v) is None:
                    err(f"{name}: SUMMARY Place({pl.figure!r}) {attr}={v!r} is not a length like '4in' or '300px'")
        proc = getattr(kit, "PROCEDURE", None)
        if proc is not None and (not 3 <= len(proc) <= 6 or any(len(x) != 2 for x in proc)):
            err(f"{name}: PROCEDURE should be 3 to 6 (step, detail) pairs")


def kit_places(ctx: Ctx, attr: str, anchor: str) -> list:
    """The kit's Places at an anchor. "problem:N" also finds a range Place "problem:N-M" (printed with its first problem)."""
    if not ctx.kit:
        return []
    out = []
    for p in getattr(ctx.kit, attr, []) or []:
        rg = RANGE.match(p.anchor)
        if p.anchor == anchor or (rg and anchor == f"problem:{rg.group(1)}"):
            out.append(p)
    return out


def range_refs(ctx: Ctx, n: int) -> list[int]:
    """The problems whose shared figure (a "problem:N-M" Place) is printed with an earlier problem."""
    out = []
    for p in (getattr(ctx.kit, "WORKSHEET", []) or []) if ctx.kit else []:
        rg = RANGE.match(p.anchor)
        if rg and int(rg.group(1)) < n <= int(rg.group(2)):
            out.append(int(rg.group(1)))
    return sorted(set(out))


def fig_cap_px(place, svg: str, width_px: float | None = None) -> float | None:
    """The widest the figure may print: its width cap, and its height cap turned into a width (same proportions)."""
    caps = [width_px] if width_px else []
    h = css_px(getattr(place, "height", "") or "")
    r = svg_ratio(svg)
    if h and r:
        caps.append(h * r)
    return min(caps) if caps else None


def figure(ctx: Ctx, place, cls: str = "fig", width_px: float | None = None) -> str:
    """One figure. Place.height (and width_px, a slot's own cap) limit its printed size: the <figure> gets a
    max-width and is centred, so the drawing keeps its proportions and its labels' scale is what prints."""
    fn = ctx.kit.FIGURES.get(place.figure)
    if fn is None:
        return ""                               # reported by validate_kit
    svg = fn(ctx.uid(place.figure))
    write_figure_file(ctx, place.figure, fn)
    cap = f"<figcaption>{mdi(place.caption, ctx)}</figcaption>" if place.caption else ""
    w = fig_cap_px(place, svg, width_px)
    style = f' style="max-width:{w:.1f}px;margin-left:auto;margin-right:auto"' if w else ""
    return f'<figure class="{cls}"{style}>{svg}{cap}</figure>'


def write_figure_file(ctx: Ctx, name: str, fn) -> None:
    """Keep a standalone copy of every figure next to its generator (reviewable, diffable). English only: a translated
    sheet draws the same figures with other words, and the English copies stay the reviewed ones."""
    if ctx.page.lang != "en":
        return
    folder = Path(ctx.kit.__file__).parent / "svg"
    folder.mkdir(exist_ok=True)
    svg = fn(name).replace("<svg ", '<svg font-family="Inter, Helvetica, Arial, sans-serif" ', 1)
    target = folder / f"{name}.svg"
    if not target.exists() or target.read_text() != svg:
        target.write_text(svg)


# ------------------------------------------------------------------ pieces
def header_band(ctx: Ctx, badge: str, ep_line: str, title: str, chips: str, meta: str, worksheet: bool) -> str:
    name = (f'<div class="name-line">{L["name"]}<span></span> {L["date"]}<span class="short"></span></div>'
            if worksheet else f'<div class="course">{esc(L.get("course_full", build_site.COURSE_FULL))}</div>')
    return (f'<header class="band" data-block="band"><div class="band-top"><img class="logo" src="{LOGO_URI}" alt="Kinvecta">'
            f'<span class="badge"><i></i>{esc(badge)}</span>{name}</div>'
            f'<h1>{f"<span class=ep>{esc(ep_line)}</span>" if ep_line else ""}{esc(title)}</h1>'
            f'<div class="chips">{chips}</div>{meta}</header>')


def chip(ic: str, text: str, cls: str = "", attrs: str = "") -> str:
    return f'<span class="chip {cls}"{attrs}>{icon(ic)}{text}</span>'


def links_row(pre_line: str, ctx: Ctx) -> str:
    items = []
    for label, href in re.findall(r"\[([^\]]+)\]\(([^)]+)\)", pre_line):
        ic = "video" if "youtu" in href else "page"
        url = ctx.site.rewrite_link(href, ctx.page, ctx.colab)
        items.append(f'<a href="{url}">{icon(ic)}{esc(label[:1].upper() + label[1:])}</a>')
    return f'<div class="links-row">{"".join(items)}</div>' if items else ""


def flow_strip(steps) -> str:
    out = "".join(f'<div class="step"><div class="bub">{icon(ic)}</div><div class="t">{esc(t)}</div>'
                  f'<div class="d">{esc(d)}</div></div>' for ic, t, d in steps)
    return f'<div class="flow">{out}</div>'


def dots_html(level_text: str, n: int) -> str:
    return '<span class="dots">' + "".join(f'<i class="{"on" if i < n else ""}"></i>' for i in range(3)) + "</span>"


def inches(size) -> float:
    """S/M/L/XS/XL or inches; an unknown letter (reported by validate_kit) falls back to M."""
    return HT.SIZES.get(size, HT.SIZES["M"]) if isinstance(size, str) else float(size)


def grow_attr(part) -> str:
    """data-grow for a writing box: "yes" (designated: takes the leftover height), "no" (never grows), "" (default)."""
    g = getattr(part, "grow", None)
    return "yes" if g is True else "no" if g is False else ""


def work_part(part, ctx: Ctx) -> str:
    if isinstance(part, (int, float, str)) and not isinstance(part, bool):
        part = HT.Dots(part)
    if isinstance(part, HT.Dots):
        return (f'<div class="ws" data-grow="{grow_attr(part)}" data-label="{esc(part.label)}" '
                f'style="height:{inches(part.size):.2f}in"></div>')
    if isinstance(part, HT.Lines):
        lab = f'<div class="work-lead">{mdi(part.label, ctx)}</div>' if part.label else ""
        return f'{lab}<div class="ruled" data-grow="{grow_attr(part)}" style="height:{part.n * 30}px"></div>'
    if isinstance(part, HT.Template):
        return "".join(f'<div class="tpl">{mdi(t, ctx)}</div>' for t in part.text.split("\n"))
    if isinstance(part, HT.Ticks):
        opts = "".join(f'<span class="opt"><span class="box"></span>{mdi(o, ctx)}</span>' for o in part.options)
        return f'<div class="ticks">{icon("predict")}<span class="q">{mdi(part.question, ctx)}</span>{opts}</div>'
    if isinstance(part, HT.Matrix):
        cells = "".join('<span></span>' for _ in range(part.rows * part.cols))
        lab = f'<span class="mlabel">{mdi(part.label, ctx)}</span>' if part.label else ""
        return (f'<div class="matrix-wrap">{lab}<span class="matrix" style="grid-template-columns:repeat({part.cols},1.05in)">'
                f'{cells}</span></div>')
    if isinstance(part, HT.Chain):
        ops = part.ops or ["×"] * (len(part.boxes) - 2) + ["="]
        labels = getattr(part, "labels", None) or []
        out = []
        for i, b in enumerate(part.boxes):
            out.append(f'<span class="cbox"><span class="cin"></span><span class="clab">{mdi(b, ctx)}</span></span>')
            if i < len(part.boxes) - 1:
                op = esc(ops[i] if i < len(ops) else "→")
                lab = labels[i] if i < len(labels) else ""
                out.append(f'<span class="cop lab"><span class="cop-lab">{mdi(lab, ctx)}</span><span class="cop-op">{op}</span></span>'
                           if lab else f'<span class="cop">{op}</span>')
        return f'<div class="chain">{"".join(out)}</div>'
    if isinstance(part, HT.Fig):
        fn = ctx.kit.FIGURES.get(part.name) if ctx.kit else None
        if fn is None:
            return ""                           # reported by validate_kit
        write_figure_file(ctx, part.name, fn)
        cap = f"<figcaption>{mdi(part.caption, ctx)}</figcaption>" if part.caption else ""
        return f'<figure class="fig wfig" style="width:{part.width}">{fn(ctx.uid(part.name))}{cap}</figure>'
    if isinstance(part, HT.Table):
        lead = f'<div class="work-lead">{mdi(part.lead, ctx)}</div>' if part.lead else ""
        head = "".join(f"<th>{mdi(h, ctx)}</th>" for h in part.head)
        rows = "".join("<tr>" + "".join(
            f'<td class="{"given" if c else ""}">{mdi(c, ctx)}</td>' for c in (r + [""] * (len(part.head) - len(r))))
            + "</tr>" for r in part.rows)
        cls = "fill" + (" wide" if part.wide else "") + (" full" if part.full else "")
        space = (f'<div class="ws" data-grow data-label="{L["work"]}" style="height:{inches(part.space):.2f}in"></div>'
                 if part.space else "")
        return f'{lead}<table class="{cls}"><thead><tr>{head}</tr></thead><tbody>{rows}</tbody></table>{space}'
    if isinstance(part, HT.Row):
        cells = []
        for p in part.parts:
            fill = isinstance(p, (HT.Dots, HT.Lines, int, float, str))
            # a writing box beside a table matches the table's height; paginate.js grows it only when the
            # card has no writing box of its own below
            cells.append(f'<div class="{"stretch" if fill else ""}">{work_part(p, ctx)}</div>')
        return '<div class="wrow">' + "".join(cells) + "</div>"
    ctx.errors.append(f"problem work area: {type(part).__name__} is not a work part (see handout_types.py)")
    return ""


def work_area(p: Problem, ctx: Ctx) -> str:
    spec = (getattr(ctx.kit, "WORKSPACE", {}) or {}).get(p.n) if ctx.kit else None
    if spec is None:
        spec = [DEFAULT_SPACE[p.level]]
    elif not isinstance(spec, list):
        spec = [spec]
    parts = []
    has_ticks = any(isinstance(s, HT.Ticks) for s in spec)
    if KW["predict"] in p.title.lower() and not has_ticks:  # the predict-first problems; "Predict a secant slope" is a calculation
        parts.append(f'<div class="guess">{icon("predict")}{L["guess"]}<span class="line"></span></div>')
    parts += [work_part(s, ctx) for s in spec]
    if not any("data-grow" in x for x in parts):
        parts.append(f'<div class="ws" data-grow data-label="{L["work"]}" style="height:0.6in"></div>')
    return f'<div class="work">{"".join(parts)}</div>'


def problem_card(p: Problem, ctx: Ctx) -> str:
    tag = ""
    if p.level:
        name, n = LEVEL[p.level]
        tag = f'<span class="tag {p.level}">{dots_html(name, n) if n else icon("loop", "ic")}{name}</span>'
    figs = kit_places(ctx, "WORKSHEET", f"problem:{p.n}")
    side = [f for f in figs if f.width != "full"]
    full = [f for f in figs if f.width == "full"]
    body = md(p.body, ctx)
    # a problem that uses a figure printed with an earlier problem ("problem:N-M") names where it is
    body += "".join(f'<p class="fig-ref">{icon("page")}<span data-ref-fig="{m}">{L["fig_ref"].format(n=m, p="?")}</span></p>'
                    for m in range_refs(ctx, p.n))
    if side:
        w = side[0].width or "3.2in"
        body = (f'<div class="prob-body with-fig" style="grid-template-columns:1fr {w}"><div>{body}</div>'
                f'<div class="side-figs">{"".join(figure(ctx, f) for f in side)}</div></div>')
    else:
        body = f'<div class="prob-body">{body}</div>'
    # full-width figures: across the card, under the text (and under any side figure), above the work area
    body += "".join(figure(ctx, f, "fig prob-fig") for f in full)
    hint = (f'<aside class="hint">{icon("hint")}<div><b>{L["hint"]}.</b> {mdi(p.hint, ctx)}</div></aside>'
            if p.hint else '<div style="flex:1"></div>')
    lks = []
    for kind, label, href in p.links:
        ic = {"live": "play", "code": "code"}.get(kind, "page")
        k = {"live": L["live"], "code": L["code"]}.get(kind, L["link"])
        lks.append(f'<a class="lk {kind}" href="{ctx.site.rewrite_link(href, ctx.page, ctx.colab)}">{icon(ic)}'
                   f'<span><span class="k">{k}:</span> {esc(label)}</span></a>')
    links = f'<nav class="links">{"".join(lks)}</nav>' if lks else ""
    foot = f'<footer class="prob-foot">{hint}{links}</footer>' if (p.hint or lks) else ""
    ref = ""
    return (f'<article class="prob {p.level}" id="p{p.n}"><header class="prob-head"><span class="pnum">{p.n}</span>'
            f'<h3>{mdi(p.title, ctx)}</h3>{ref}{tag}</header>{body}{work_area(p, ctx)}{foot}</article>')


def group_head(group: str, probs: list[Problem]) -> str:
    m = re.match(r"^(.*?)(?::\s*(.*?))?(?:\s*\(([^)]*)\))?$", group)
    name, sub, time = (m.group(1) or group).strip(), (m.group(2) or "").strip(), (m.group(3) or "").strip()
    lvl = level_of(group)
    dots = dots_html("", LEVEL[lvl][1]) if lvl and LEVEL[lvl][1] else ""
    chip_t = chip("clock", esc(time)) if time else ""
    return (f'<div class="sec-head lvl-{lvl}" data-keep><h2>{esc(name)}</h2>{dots}'
            f'<span class="sub">{esc(sub)}</span>{chip_t}</div>')


# ------------------------------------------------------------------ documents
def title_parts(title: str, kind: str, ctx: Ctx) -> tuple[str, str, str]:
    m = re.match(KW["title"], title)
    if m:
        badge = KW["badge"].format(n=int(m.group(1))) + (L["practice"] if kind == "worksheet" else L["one_page"])
        t = m.group(2)
        # "Gradient Descent, Part 1: The Learning Rate, by Hand" -> two lines when it has a subtitle
        return badge, "", t
    m = re.match(KW["title_review"], title)
    if m:
        t = m.group(2)   # a standalone title starts with a capital ("episodios 1 al 6" after a colon in Spanish)
        return KW["part_badge"].format(n=m.group(1)) + L["review"], "", t[:1].upper() + t[1:]
    return kind.title(), "", title


def document(body_blocks: list[str], ctx: Ctx, kind: str, title: str, run_where: str) -> str:
    css = (KIT / "handout.css").read_text()
    js = (KIT / "paginate.js").read_text()
    foot_l = f'<span><b>{esc(L["foot"])}</b> · <a href="{build_site.SITE_URL}">{SITE_SHORT}</a> · CC BY 4.0</span>'
    tpl = (f'<template id="page-tpl"><section class="page"><header class="run"><img class="logo" src="{LOGO_URI}" alt="Kinvecta">'
           f'<span class="where">{run_where}</span></header><div class="content"><div class="col"></div></div>'
           f'<footer class="foot">{foot_l}<span class="pno"></span></footer></section></template>')
    return (f'<!DOCTYPE html><html lang="{build_site.LANG_TAG[ctx.page.lang]}"><head><meta charset="utf-8"><title>{esc(title)}</title>'
            f'<style>{css}</style></head><body class="{kind}"><div id="flow">{"".join(body_blocks)}</div>{tpl}'
            f'<script>window.PAGE_LABEL = {L["page"]!r}; window.REF_LABELS = {{ans: {L["ans_ref"]!r}, '
            f'prob: {L["prob_ref"]!r}, notes: {L["notes"]!r}, fig: {L["fig_ref"]!r}, work: {L["work"]!r}}};</script><script>{js}</script></body></html>')


def build_worksheet(ctx: Ctx) -> tuple[str, str]:
    title, pre, secs = sections(ctx.text)
    review = ctx.page.ep is None
    badge, ep_line, t = title_parts(title, "worksheet", ctx)
    paras = [p.strip() for p in re.split(r"\n\s*\n", pre) if p.strip()]
    need = next((p for p in paras if p.startswith(KW["need"])), "")
    back = next((p for p in paras if p.startswith(KW["back"])), "")
    lead = [p for p in paras if p not in (need, back)]
    for web, printed in L["print_words"]:
        lead = [p.replace(web, printed) for p in lead]
    groups = []
    answers_intro, answers = "", []
    before = worked = None
    for h, b in secs:
        hl = h.lower()
        if hl.startswith(KW["before"]):
            before = b
        elif hl.startswith(KW["worked"]):
            worked = b
        elif hl.startswith(KW["problems"]):
            groups = parse_problems(b)
        elif hl.startswith(KW["answers"]):
            answers_intro, answers = parse_answers(b)
    probs = [p for _, ps in groups for p in ps]
    validate_kit(ctx, probs, answers)
    # chips: time per group, problem count, where the answers are
    chips = []
    for g, ps in groups:
        m = re.search(KW["minutes"], g)
        if m:
            nm = re.match(r"^(\w+)", g).group(1)
            chips.append(chip("clock", f"{esc(nm)} ≈ {m.group(1)} min"))
    if review:
        m = re.search(KW["review_minutes"], pre)
        if m:
            chips.append(chip("clock", f"≈ {m.group(1)} min"))
    chips.append(chip("list", L["problems_n"].format(n=len(probs))))
    chips.append(chip("check", f'{L["answers_chip"]} <b data-answers-page>?</b>', "dark"))
    # "You need" only; the time is in the chips
    need_html = f'<div class="need">{mdi(need.split(KW["time"])[0].strip(), ctx)}</div>' if need else ""
    meta = f'<div class="band-meta">{need_html}</div>' if need_html else ""
    blocks = [header_band(ctx, badge, ep_line, t, "".join(chips) + links_row(back, ctx), meta, True)]
    # how to use this sheet
    how_b = f'<b>{L["how"]}.</b> '
    lead_html = "".join(f'<p class="lead">{how_b if i == 0 else ""}{mdi(p, ctx)}</p>'
                        for i, p in enumerate(lead))
    blocks.append(f'<div class="flow-box">{flow_strip(L["flow_review"] if review else L["flow"])}'
                  f'{f"<div class=flow-lead>{lead_html}</div>" if lead_html else ""}</div>')
    if before:
        figs = kit_places(ctx, "WORKSHEET", "before")
        blocks.append(f'<section class="card recall"><div class="lbl">{icon("rules")}{L["before"]}'
                      f'<span class="sub">{L["before_sub"]}</span></div>{md(before, ctx)}'
                      f'{"".join(figure(ctx, f, "fig inset") for f in figs)}</section>')
    if worked:
        paras = [p.strip() for p in re.split(r"\n\s*\n", worked) if p.strip()]
        q = [p for p in paras if not p.startswith(KW["step_start"])]
        steps = [p for p in paras if p.startswith(KW["step_start"])]
        items = []
        for s in steps:
            m = re.match(KW["step"], s, re.DOTALL)
            head, rest = (m.group(1).rstrip("."), m.group(2)) if m else ("", s)
            head = head[:1].upper() + head[1:] + ("" if head.endswith(("?", "!")) else ".")
            items.append(f'<li><span class="h">{mdi(head, ctx)}</span> {mdi(rest, ctx)}</li>')
        figs = kit_places(ctx, "WORKSHEET", "problem:0")
        steps_html = f'<ol class="wsteps">{"".join(items)}</ol>'
        label = (f'<div class="lbl">{icon("star")}{L["worked"]}<span class="sub">{L["worked_sub"]}</span></div>')
        text = f'{label}<div class="q">{"".join(md(x, ctx) for x in q)}</div>{steps_html}'
        inner = (f'<div class="grid"><div>{text}</div><div>{"".join(figure(ctx, f) for f in figs)}</div></div>'
                 if figs else text)
        blocks.append(f'<section class="card worked">{inner}</section>')
    for g, ps in groups:
        if g:
            blocks.append(group_head(g, ps))
        elif review:
            blocks.append(f'<div class="sec-head" data-keep><h2>{L["problems"]}</h2>'
                          f'<span class="sub">{L.get("mixed", "{n} problems, mixed").format(n=len(ps))}</span></div>')
        blocks += [problem_card(p, ctx) for p in ps]
    # answers, from a fresh page
    emap = getattr(ctx.kit, "EPISODE_MAP", None) if ctx.kit else None
    map_html = ""
    if emap:
        map_html = ('<div class="emap"><span class="lbl">' + L["episode_map"] + "</span>" +
                    "".join(f'<span class="chip"><b>{esc(str(n))}</b>&nbsp;{esc(skill)} <span class="k">{esc(ep)}</span></span>'
                            for n, skill, ep in emap) + "</div>")
    blocks.append(f'<div class="ans-divider" data-break="page" data-answers>{icon("check")}<div><h2>{L["answers"]}</h2>'
                  f'<p>{L["answers_sub"]}</p></div></div>')
    if map_html:
        blocks.append(map_html)
    if answers_intro:
        blocks.append(f'<div class="ans-intro">{md(answers_intro, ctx)}</div>')
    for n, at, ab in answers:
        figs = kit_places(ctx, "WORKSHEET", f"answer:{n}")
        side = [f for f in figs if f.width != "full"]
        below = [f for f in figs if f.width == "full"]
        cls = "ans has-fig" if side else "ans"
        style = f' style="grid-template-columns:1fr {side[0].width}"' if side and side[0].width else ""
        side_html = f'<div>{"".join(figure(ctx, f, "fig ans-fig") for f in side)}</div>' if side else ""
        # under the answer, across the whole answer (with a side figure too: it spans both grid columns)
        below_html = "".join(figure(ctx, f, "fig ans-fig full") for f in below)
        blocks.append(f'<div class="{cls}" data-ans="{n}"{style}><div class="ans-h"><span class="pnum">{n}</span>'
                      f'<b>{mdi(at, ctx)}</b></div>'
                      f'<div class="ans-body">{md(ab, ctx)}</div>{side_html}{below_html}</div>')
    where = f'<b>{esc(badge)}</b> · {esc(t)}'
    return document(blocks, ctx, "worksheet", title, where), badge


SUMMARY_FIG_COL = 4.5 * 96      # the summary figure's column beside its note (CSS px)


def build_summary(ctx: Ctx) -> tuple[str, str]:
    title, pre, secs = sections(ctx.text)
    badge, ep_line, t = title_parts(title, "summary", ctx)
    S = {h.lower(): b for h, b in secs}
    validate_kit(ctx)
    blocks = [header_band(ctx, badge, ep_line, t, "", links_row(pre, ctx), False)]
    if KW["idea"] in S:
        blocks.append(f'<div class="idea"><div class="lbl">{icon("idea")}{L["idea"]}</div>{md(S[KW["idea"]], ctx)}</div>')
    proc = getattr(ctx.kit, "PROCEDURE", None) if ctx.kit else None
    if proc:
        cells = "".join(f'<div><span class="n">{L.get("step_chip", "STEP {n}").format(n=i + 1)}</span><span class="t">{mdi(a, ctx)}</span>'
                        f'<span class="d">{mdi(b, ctx)}</span></div>' for i, (a, b) in enumerate(proc))
        blocks.append(f'<div class="proc"><div class="lbl">{icon("loop")}{L["procedure"]}</div><div class="chev">{cells}</div></div>')
    rules = S.get(KW["rules"], "")
    ex = S.get(KW["example"], "")
    ex_paras = re.split(r"\n\s*\n", ex.strip())
    setup = [p for p in ex_paras if not re.match(r"^\d+\. ", p) and not p.startswith("**")]
    steps = [p for p in ex_paras if re.match(r"^\d+\. ", p)]
    notes = [p for p in ex_paras if p.startswith("**")]
    ex_html = (f'<div class="setup">{"".join(md(p, ctx) for p in setup)}</div>' + "".join(md(p, ctx) for p in steps)
               + "".join(figure(ctx, f, "fig in-card") for f in kit_places(ctx, "SUMMARY", "example")))
    rules_figs = "".join(figure(ctx, f, "fig in-card in-rules") for f in kit_places(ctx, "SUMMARY", "rules"))
    blocks.append(f'<div class="row2"><section class="card formula"><div class="lbl">{icon("rules")}{L["rules"]}</div>'
                  f'{md(rules, ctx)}{rules_figs}</section><section class="card worked-s"><div class="lbl">{icon("steps")}{L["example"]}</div>'
                  f'{ex_html}</section></div>')
    for f in kit_places(ctx, "SUMMARY", "figure"):
        note = "".join(md(p, ctx) for p in notes)
        if note:
            # the figure's column: 4.5in, or narrower when Place.width / Place.height cap it; the note takes the rest
            fig_html = figure(ctx, f, "fig", css_px(f.width or ""))
            m = re.search(r'max-width:([\d.]+)px', fig_html)
            col = min(float(m.group(1)), SUMMARY_FIG_COL) if m else SUMMARY_FIG_COL
            blocks.append(f'<div class="fig boxed fig-note" style="grid-template-columns:{col:.1f}px 1fr">{fig_html}'
                          f'<div class=note>{note}</div></div>')
        else:
            blocks.append(f'<div class="fig boxed">{figure(ctx, f, "fig", css_px(f.width or ""))}</div>')
        notes = []
    if notes:
        blocks.append(f'<div class="note">{"".join(md(p, ctx) for p in notes)}</div>')
    terms = S.get(KW["terms"], "")
    tm = re.split(rf"\s*{KW['definitions']}?:\s*", terms, maxsplit=1)
    chips = "".join(f'<span class="chip">{mdi(x.strip().rstrip("."), ctx)}</span>' for x in tm[0].split(" · ") if x.strip())
    defs = f'<div class="def">{KW["definitions"]}: {mdi(tm[1], ctx)}</div>' if len(tm) > 1 else ""
    nxt = S.get(KW["next"], "")
    blocks.append(f'<div class="row3"><section class="mistake"><div class="lbl">{icon("warning")}{L["mistake"]}</div>'
                  f'{md(S.get(KW["mistake"], ""), ctx)}'
                  f'{"".join(figure(ctx, f, "fig in-card") for f in kit_places(ctx, "SUMMARY", "mistake"))}</section>'
                  f'<section class="card terms"><div class="lbl">{icon("tag")}{L["terms"]}</div><div class="chips">{chips}</div>{defs}</section>'
                  f'<section class="card next"><div class="lbl"><span class="arrow">{icon("arrow")}</span>{L["next"]}</div>'
                  f'{md(nxt, ctx)}</section></div>')
    where = f'<b>{esc(badge)}</b> · {esc(t)}'
    return document(blocks, ctx, "summary", title, where), badge


# ------------------------------------------------------------------ fonts
def font_env() -> dict:
    """Inter as TrueType (Chromium embeds the CFF Inter as Type 3 fonts, which some printers reject).
    Converted once into a cache folder; without Inter on the machine the stylesheet falls back to Helvetica/Arial."""
    src_dir = next((d for d in (Path("/usr/share/fonts/opentype/inter"), Path.home() / "Library/Fonts",
                                Path("/Library/Fonts"), Path.home() / ".local/share/fonts") if (d / "Inter-Regular.otf").exists()), None)
    if src_dir is None:
        return {}
    cache = Path(os.environ.get("XDG_CACHE_HOME", Path.home() / ".cache")) / "kinvecta-handouts"
    fonts = cache / "fonts"
    fonts.mkdir(parents=True, exist_ok=True)
    for w in ("Regular", "Italic", "Medium", "MediumItalic", "SemiBold", "SemiBoldItalic", "Bold", "BoldItalic", "ExtraBold"):
        src, dst = src_dir / f"Inter-{w}.otf", fonts / f"InterTT-{w}.ttf"
        if src.exists() and not dst.exists():
            subprocess.run([sys.executable, "-I", str(KIT / "fonts" / "otf2ttf.py"), str(src), str(dst)], check=True,
                           capture_output=True)
    conf = fonts / "fonts.conf"
    conf.write_text(f'<?xml version="1.0"?>\n<!DOCTYPE fontconfig SYSTEM "fonts.dtd">\n<fontconfig>\n'
                    f'  <include ignore_missing="yes">/etc/fonts/fonts.conf</include>\n  <dir>{fonts}</dir>\n'
                    f'  <cachedir>{cache / "fccache"}</cachedir>\n</fontconfig>\n')
    return {"FONTCONFIG_FILE": str(conf)}


# ------------------------------------------------------------------ print
def make_ctx(site: build_site.Site, page: build_site.Page) -> Ctx:
    text = (build_site.ROOT / page.src).read_text(encoding="utf-8")
    key = f"ep{page.ep:02d}" if page.ep is not None else (page.kit or Path(page.src).stem)   # page.kit: a translated review sheet
    colab = {unquote(x) for x in re.findall(r"colab\.research\.google\.com/github/" + re.escape(build_site.REPO)
                                             + r"/blob/[^/]+/([^\s)\"'#]+\.ipynb)", text)}
    kit = load_kit(key)
    tr = None
    if page.lang != "en":       # a translated sheet: the same kit, with its figures' words in the page's language
        tr = i18n.Translator(key, page.lang)
        kit = tr.kit(kit)
    ctx = Ctx(site, page, kit, text, colab)
    ctx.tr = tr
    return ctx


def render(browser, site: build_site.Site, page: build_site.Page, out: Path, html_out: Path | None = None) -> dict:
    """Build one handout and print it to `out`. Returns {pages, errors, answers_page}."""
    use_language(page.lang)
    try:
        ctx = make_ctx(site, page)
        doc, _ = (build_summary if page.sub == "summary" else build_worksheet)(ctx)
        if ctx.tr is not None:
            ctx.errors += ctx.tr.errors()
    finally:
        use_language("en")
    if html_out:
        html_out.write_text(doc, encoding="utf-8")
    tab = browser.new_page(viewport={"width": 816, "height": 1056})
    tab.emulate_media(media="print")
    tab.set_content(doc, wait_until="load")
    res = tab.evaluate("window.paginate()")
    res["errors"] = ctx.errors + res["errors"]
    if html_out:   # the laid-out pages, for debugging in a browser
        html_out.with_suffix(".paged.html").write_text(tab.content(), encoding="utf-8")
    tab.pdf(path=str(out), width="8.5in", height="11in", print_background=True, prefer_css_page_size=True,
            margin={"top": "0", "bottom": "0", "left": "0", "right": "0"}, outline=True, tagged=True)
    tab.close()
    return res
