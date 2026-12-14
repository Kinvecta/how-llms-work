"""The handout figures on the website, drawn for the dark theme.

The PDF handouts draw about 100 figures (tools/handout-kit/figures/epNN/handout.py, review-part-N/handout.py),
each computed from the episode's own numbers, in the paper palette (navy text, white background, pale tints).
This module renders them again at build time, recolours every colour with the exact map below, and places them
on the pages that the kit says: the same places as on paper. Nothing is committed twice and the handout code is
only imported, never changed.

    worksheet pages (episodes and the two review sheets): WORKSHEET Places by anchor, WORKSPACE figures with
        their problem; an "answer:N" figure goes inside answer N and nowhere else
    summary pages:   the SUMMARY Places by slot, and the PROCEDURE as a strip of chevron cards
    overview pages:  one hero figure after the facts row, and the PROCEDURE strip under "How it works"
    translated pages: the same figures, in the same places, with their words swapped for the page's language by
                     tools/i18n (Translator.svg; the strings are data in tools/i18n/epNN_<lang>.json). Only an episode
                     that has such a table gets figures; a missing string is a build error. The sections are found by
                     their translated heading ids (tools/i18n/<lang>.json "site_sections").
    inline figures:  an English page's markdown may place a figure anywhere with a marker comment on its own line:
                         <!--fig ep06:contour-map | Caption.-->            a kit figure (the worksheet variant)
                         <!--fig ep06:eta:answer | Caption.-->             its answer variant (eta -> eta-answer)
                         <!--fig new:ep06-NAME | Caption.-->               a site-only figure, tools/site_figures_new.py
                     An unknown name is a build error. The hero figure of an overview page is skipped when the same
                     figure is placed inline, and an answer figure may not sit in "Check your understanding" outside
                     its <details> (check_answer_figures).

build_site.Site.insert_figures calls place_figures(); Site.check calls check_answer_figures().
"""
from __future__ import annotations

import html
import importlib.util
import re
import sys
from collections import Counter
from collections.abc import Callable
from dataclasses import dataclass, field
from html.parser import HTMLParser
from pathlib import Path

TOOLS = Path(__file__).resolve().parent
KIT = TOOLS / "handout-kit"
if str(TOOLS) not in sys.path:
    sys.path.insert(0, str(TOOLS))
import i18n  # tools/i18n: the translated editions' strings

PANEL = "#0b1c32"        # the figure card; equals the white of the paper figures
INK = "#e6edf7"          # the site's text colour

# Paper palette (tools/handout-kit/figures/svgkit.py) -> dark palette. Every colour literal that occurs in the
# rendered figures is here; recolour() raises on any other, so a new colour in a kit fails the build by name.
# Contrast against PANEL: INK 14.5, GREY 8.5, GREY_L 5.3, the five inks 5.2 to 10.7 (text needs 4.5, lines 3).
DARK = {
    "#0a1a2f": INK,                          # NAVY      text, axes, outlines, dots
    "#5b6878": "#a9b8cf",                    # GREY      secondary text
    "#a9b4c2": "#7f90aa",                    # GREY_L    guide lines, faint curves
    "#d5dce5": "rgba(230,237,247,.20)",      # RULE      gridlines
    "#eef2f7": "rgba(230,237,247,.10)",      #           faint separators
    "#cfd8e6": "rgba(230,237,247,.16)",      #           grey bars
    "#e8ecf1": "rgba(230,237,247,.10)",
    "#f1f4f8": "rgba(230,237,247,.07)",      #           light grey panels
    "#f3f6fa": "rgba(230,237,247,.07)",
    "#ffffff": PANEL,                        # white     open dots, masks behind labels, text halos, text on dots
    "#2f5e9e": "#8fb4e8",                    # STEEL_INK
    "#0e8a60": "#43e0a8",                    # MINT_INK
    "#9a6f00": "#ffc400",                    # GOLD_INK
    "#6a4cc7": "#b69cff",                    # VIOLET_INK
    "#d93a2b": "#ff7a6e",                    # FLAME_INK
    "#ffc400": "#ffc400",                    # GOLD      (brand accents keep their value)
    "#43e0a8": "#43e0a8",                    # MINT
    "#8fb4e8": "#8fb4e8",                    # STEEL
    "#b69cff": "#b69cff",                    # VIOLET
    "#ff4d3d": "#ff4d3d",                    # FLAME
    "#e3edfa": "rgba(143,180,232,.16)",      # STEEL_T   tints become low-alpha accents
    "#d9f8ec": "rgba(67,224,168,.15)",       # MINT_T
    "#fff3c4": "rgba(255,196,0,.15)",        # GOLD_T
    "#eee7ff": "rgba(182,156,255,.18)",      # VIOLET_T
    "#ffe1de": "rgba(255,77,61,.18)",        # FLAME_T
    "rgba(255,77,61,0.25)": "rgba(255,77,61,.25)",
}
KEEP = {"none", "currentcolor", "transparent", "inherit"}
PAINT = re.compile(r'\b(fill|stroke|stop-color|flood-color|color)="([^"]*)"')
HEX_LEFT = re.compile(r"#[0-9a-fA-F]{3,8}\b")

# CSS px a figure gets on a 390px phone (page, card and figure padding taken off): in a section card, inside an
# answer (its figure bleeds 14px into the answer's padding, see style.css), and on an overview page (no card)
PHONE_W = {"problem": 306, "workspace": 306, "summary": 306, "answer": 297, "hero": 340, "inline": 306}
MIN_TEXT = 8.5           # px: a figure whose smallest label would print smaller than this on a phone scrolls inside
SCROLL_TEXT = 9.0        # its own frame instead of shrinking, at the width where that label is 9px
SCALE = 1.35             # desktop size: viewBox units to CSS px (the paper prints about 0.96 px per unit)

# Alt text taken from the Place caption, not the drawing's own label, for a problem figure whose label would state
# an answer. Empty: the kits' worksheet-variant labels no longer give answers away (ep05 surprisal fixed in its kit).
ALT_FROM_CAPTION: set[tuple[str, str]] = set()

ANSWER_NAME = re.compile(r"answer|(^|-)ans\d*($|-)")

RANGE = re.compile(r"^problem:(\d+)-(\d+)$")
PROBLEM = re.compile(r'<p class="problem"><strong>(\d+)\. ')
STOP = re.compile(r'<details class="hint"|<p class="problem">|<h[23]\b')


class FigureError(Exception):
    pass


# ---------------------------------------------------------------------------------------- recolouring
def recolour(svg: str, where: str = "") -> str:
    """The figure on the dark palette: every fill / stroke / stop-color through DARK, nothing else touched."""
    def sub(m: re.Match) -> str:
        v = m.group(2).strip()
        key = v.lower()
        if key in KEEP or key.startswith("url("):
            return m.group(0)
        if key not in DARK:
            raise FigureError(f"{where}: colour {v!r} in {m.group(1)}= has no entry in site_figures.DARK")
        return f'{m.group(1)}="{DARK[key]}"'
    out = PAINT.sub(sub, svg)
    rest = re.sub(r'url\(#[^)]*\)|\b(?:id|href|xlink:href)="[^"]*"', "", PAINT.sub("", svg))
    left = HEX_LEFT.findall(rest)
    if left:
        raise FigureError(f"{where}: colour literal(s) outside fill/stroke were not recoloured: {sorted(set(left))}")
    return out


def svg_facts(svg: str) -> tuple[float, float]:
    """(viewBox width, smallest text size) of a figure, in its own units."""
    m = re.search(r'viewBox="\s*[-\d.]+\s+[-\d.]+\s+([\d.]+)\s+([\d.]+)"', svg)
    sizes = [float(x) for x in re.findall(r'<text\b[^>]*\bfont-size="([\d.]+)"', svg)]
    return (float(m.group(1)) if m else 0.0), (min(sizes) if sizes else 10.0)


# ---------------------------------------------------------------------------------------- kits
def load_kit(key: str):
    """tools/handout-kit/figures/<key>/handout.py as a module (None when the episode has none)."""
    for p in (KIT / "figures", KIT):
        if str(p) not in sys.path:
            sys.path.insert(0, str(p))
    path = KIT / "figures" / key / "handout.py"
    if not path.exists():
        return None
    spec = importlib.util.spec_from_file_location(f"site_{key.replace('-', '_')}", path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def workspace_figs(kit) -> dict[int, list]:
    """problem number -> the Fig items of its WORKSPACE, in order."""
    import handout_types as HT
    out: dict[int, list] = {}
    for n, spec in (getattr(kit, "WORKSPACE", {}) or {}).items():
        for part in spec if isinstance(spec, list) else [spec]:
            for sub in part.parts if isinstance(part, HT.Row) else [part]:
                if isinstance(sub, HT.Fig):
                    out.setdefault(n, []).append(sub)
    return out


def kit_key(page) -> str:
    """"ep05"; a review sheet: its file name ("review-part-1"), or for a translation the English sheet's (page.kit)."""
    return f"ep{page.ep:02d}" if page.ep is not None else (getattr(page, "kit", "") or Path(page.src).stem)


def kit_errors(key: str, kit) -> list[str]:
    """Names placed at an answer anchor must not be placed anywhere else, and a figure named like an answer
    must not sit at a problem or in the workspace."""
    figs = getattr(kit, "FIGURES", {}) or {}
    ans = {p.figure for p in getattr(kit, "WORKSHEET", []) if p.anchor.startswith("answer:")}
    open_names = {p.figure for p in getattr(kit, "WORKSHEET", []) if not p.anchor.startswith("answer:")}
    open_names |= {f.name for fs in workspace_figs(kit).values() for f in fs}
    open_names |= {p.figure for p in getattr(kit, "SUMMARY", [])}
    errs = [f"{key}: figure {n!r} is placed both inside an answer and outside the answers" for n in sorted(ans & open_names)]
    errs += [f"{key}: figure {n!r} looks like an answer variant but is placed outside the answers"
             for n in sorted(open_names) if ANSWER_NAME.search(n)]
    errs += [f"{key}: figure {n!r} is not in FIGURES" for n in sorted((ans | open_names) - set(figs))]
    return errs


# ---------------------------------------------------------------------------------------- html
@dataclass
class Page:
    """What place_figures needs about one page (kept apart from build_site.Page so this module imports nothing from it)."""
    key: str
    kind: str                # "worksheet" | "summary" | "overview"
    body: str
    labels: dict
    inline: Callable[[str], str]
    stats: Counter = field(default_factory=Counter)
    errors: list = field(default_factory=list)
    n: int = 0
    prefix: str = "f"        # "f" for the figures the kit places, "i" for inline markers: ids never clash on one page
    lang: str = "en"         # the page's language: its section ids come from tools/i18n

    def sec(self, en_id: str) -> str:
        """The id of an English section heading ("before-you-start") on this page (its translation, on a translated page)."""
        return i18n.section(self.lang, en_id)

    def uid(self, name: str) -> str:
        self.n += 1
        return f"{self.prefix}{self.n}-{re.sub(r'[^a-z0-9]', '', name.lower())}"


PHONE_STACK_TEXT = 10.0   # px: the smallest label of a stacked (phone) version must print at least this big at PHONE_W


def figure(pg: Page, kit, name: str, caption: str, variant: str, extra_cls: str = "", fn=None, attrs: str = "",
           stacked=None) -> str:
    """One recoloured figure in <figure class="fig dark">: the drawing is inline (its ids carry a per-page uid).
    fn: the drawing function when it is not kit.FIGURES[name] (a site-only figure); attrs: extra attributes.
    stacked: a second drawing for phones (the panels one above the other). Both are in the page; CSS shows the wide
    one on a wide screen and in print, the stacked one at 640px and below, and the stacked one never scrolls."""
    fn = fn or kit.FIGURES[name]
    where = f"{pg.key}/{name}"
    svg = fn(pg.uid(name))
    try:
        svg = recolour(svg, where)
    except FigureError as e:
        pg.errors.append(str(e))
        return ""
    width, smallest = svg_facts(svg)
    phone = ""
    if stacked is not None:
        try:
            svg2 = recolour(stacked(pg.uid(name) + "m"), where + " (phone)")
        except FigureError as e:
            pg.errors.append(str(e))
            return ""
        w2, s2 = svg_facts(svg2)
        if w2 and s2 * PHONE_W[variant] / w2 < PHONE_STACK_TEXT:
            pg.errors.append(f"{where}: the phone version has a {s2}-unit label in a {w2}-unit drawing, which prints at "
                             f"{s2 * PHONE_W[variant] / w2:.1f}px on a 390px phone (need {PHONE_STACK_TEXT}px)")
        svg2 = svg2.replace("<svg ", '<svg aria-hidden="true" focusable="false" ', 1)
        svg2 = re.sub(r"<title>.*?</title>", "", svg2, count=1, flags=re.DOTALL)
        svg2 = re.sub(r'\saria-label="[^"]*"', "", svg2, count=1)
        phone = f'<div class="fig-scroll fig-stack" style="--fw:{w2 * SCALE:.0f}px">{svg2}</div>'
    if "data-inline" in attrs and not phone and width and smallest * PHONE_W[variant] / width < PHONE_STACK_TEXT:
        # a figure placed inline in the reading text must be readable on a phone without scrolling: 10px or more
        pg.errors.append(f"{where}: inline figure has a {smallest}-unit label in a {width}-unit drawing, which prints at "
                         f"{smallest * PHONE_W[variant] / width:.1f}px on a 390px phone (need {PHONE_STACK_TEXT}px)")
    alt = re.search(r'aria-label="([^"]*)"', svg)
    if (pg.key, name) in ALT_FROM_CAPTION or not alt:
        text = html.escape(caption or name, quote=True)
        svg = re.sub(r'\saria-label="[^"]*"', "", svg, count=1)
        svg = svg.replace("<svg ", f'<svg aria-label="{text}" ', 1)
        svg = re.sub(r"<title>.*?</title>", f"<title>{text}</title>", svg, count=1, flags=re.DOTALL)
    style = f"--fw:{width * SCALE:.0f}px"
    cls = f"fig dark{(' ' + extra_cls) if extra_cls else ''}"
    hint = ""
    phone_w = PHONE_W["hero" if "hero" in extra_cls else variant]
    if width and not phone and smallest * phone_w / width < MIN_TEXT:   # would print under about 9px on a phone: scroll, do not shrink
        need = width * SCROLL_TEXT / smallest
        style += f";--fmin:{need:.0f}px"
        cls += " scrolls"
        hint = f'<p class="fig-hint">{html.escape(pg.labels["fig_swipe"])}</p>'
    cap = f"<figcaption>{html.escape(caption)}</figcaption>" if caption else ""
    return (f'<figure class="{cls}" style="{style}" data-fig="{html.escape(name)}" data-variant="{variant}"{attrs}>'
            f'<div class="fig-scroll{" fig-wide" if phone else ""}">{svg}</div>{phone}{hint}{cap}</figure>')


def procedure(pg: Page, steps: list, label: str = "") -> str:
    """The PROCEDURE as chevron cards: a row on a wide screen (wrapping when it must), a vertical list on a phone."""
    items = "".join(f'<li><span class="n">{html.escape(pg.labels["step"])} {i}</span>'
                    f'<span class="t">{pg.inline(a)}</span><span class="d">{pg.inline(b)}</span></li>'
                    for i, (a, b) in enumerate(steps, 1))
    head = f'<p class="proc-label">{html.escape(label)}</p>' if label else ""
    n = len(steps)
    mid = n if n <= 3 else -(-n // 2)         # on a medium screen: two balanced rows, never a lone card
    wide = n if n <= 5 else -(-n // 2)        # on a wide one: one row up to five steps, else two balanced rows
    return f'<div class="proc">{head}<ol class="proc-strip" style="--nm:{mid};--nw:{wide}">{items}</ol></div>'


# ---------------------------------------------------------------------------------------- placement
class Edits:
    """Insertions into one body string by position; applied from the end so earlier positions stay valid."""

    def __init__(self, body: str):
        self.body = body
        self.items: list[tuple[int, int, str]] = []

    def add(self, pos: int, text: str) -> None:
        if text:
            self.items.append((pos, len(self.items), text))

    def apply(self) -> str:
        out = self.body
        for pos, _, text in sorted(self.items, reverse=True):
            out = out[:pos] + "\n" + text + "\n" + out[pos:]
        return out


def h2_span(body: str, prefix: str) -> tuple[int, int] | None:
    """Start of the <h2 id="prefix..."> and the position where its section ends (the next <h2>, or the end)."""
    m = re.search(rf'<h2 id="{re.escape(prefix)}[^"]*"', body)
    if not m:
        return None
    nxt = body.find("<h2", m.end())
    return m.start(), len(body) if nxt < 0 else nxt


def problem_ends(body: str, answers_id: str = "answers") -> dict[int, int]:
    """problem number -> where its statement ends (before its hint, the next problem or the next heading)."""
    limit = body.find(f'<h2 id="{answers_id}"')
    limit = len(body) if limit < 0 else limit
    out = {}
    for m in PROBLEM.finditer(body, 0, limit):
        stop = STOP.search(body, m.end(), limit)
        out[int(m.group(1))] = stop.start() if stop else limit
    return out


def answer_ends(body: str) -> dict[int, int]:
    """answer number -> the position of the </details> that closes it."""
    out = {}
    for m in re.finditer(r'<details class="answer" id="answer-(\d+)">', body):
        end = body.find("</details>", m.end())
        inner = body.find("<details", m.end())
        if end >= 0 and (inner < 0 or inner > end):
            out[int(m.group(1))] = end
    return out


def place_worksheet(pg: Page, kit) -> str:
    ed = Edits(pg.body)
    places = list(getattr(kit, "WORKSHEET", []) or [])
    wfigs = workspace_figs(kit)
    ends = problem_ends(pg.body, pg.sec("answers"))
    answers = answer_ends(pg.body)

    def put(pos: int | None, where: str, name: str, caption: str, variant: str) -> None:
        if pos is None:
            pg.errors.append(f"{pg.key}: no place for {name!r} at {where}")
            return
        html_ = figure(pg, kit, name, caption, variant)
        ed.add(pos, html_)
        if html_:
            pg.stats[variant] += 1

    for p in places:
        a = p.anchor
        rg = RANGE.match(a)
        if a == "before":
            span = h2_span(pg.body, pg.sec("before-you-start"))
            put(span[1] if span else None, a, p.figure, p.caption, "problem")
        elif a == "problem:0":
            span = h2_span(pg.body, pg.sec("problem-0"))
            put(span[1] if span else None, a, p.figure, p.caption, "problem")
        elif a.startswith("problem:") or rg:
            n = int(rg.group(1)) if rg else int(a[8:])
            put(ends.get(n), a, p.figure, p.caption, "problem")
            if rg:      # the later problems point back to the shared figure
                for k in range(int(rg.group(1)) + 1, int(rg.group(2)) + 1):
                    if k in ends:
                        ed.add(ends[k], f'<p class="fig-ref">{html.escape(pg.labels["fig_ref"].format(n=int(rg.group(1))))}</p>')
        elif a.startswith("answer:"):
            put(answers.get(int(a[7:])), a, p.figure, p.caption, "answer")
        else:
            pg.errors.append(f"{pg.key}: anchor {a!r} is not understood")
    for n, figs in sorted(wfigs.items()):
        for f in figs:
            put(ends.get(n), f"workspace {n}", f.name, f.caption, "workspace")
    return ed.apply()


def summary_places(kit, slot: str) -> list:
    return [p for p in getattr(kit, "SUMMARY", []) or [] if p.anchor == slot]


def place_summary(pg: Page, kit) -> str:
    ed = Edits(pg.body)
    slots = {"rules": "the-rules", "example": "the-worked-example", "mistake": "the-mistake-to-avoid"}
    for p in getattr(kit, "SUMMARY", []) or []:
        target = "the-worked-example" if p.anchor == "figure" else slots.get(p.anchor)
        span = h2_span(pg.body, pg.sec(target)) if target else None
        if span is None:
            pg.errors.append(f"{pg.key}: no section for the summary figure {p.figure!r} (slot {p.anchor!r})")
            continue
        # the "example" slot sits inside the example, the "figure" slot closes the example's section
        ed.add(span[1], figure(pg, kit, p.figure, p.caption, "summary"))
        pg.stats["summary"] += 1
    steps = getattr(kit, "PROCEDURE", None)
    span = h2_span(pg.body, pg.sec("the-big-idea"))
    if steps and span:
        ed.add(span[1], procedure(pg, steps, pg.labels["procedure"]))
        pg.stats["procedure"] += 1
    return ed.apply()


def place_overview(pg: Page, kit, inline_names: frozenset = frozenset()) -> str:
    """inline_names: the kit figures the page's markdown already places inline; the hero is skipped when it is one
    of them (the same figure is never shown twice on a page). The procedure strip stays."""
    ed = Edits(pg.body)
    hero = next(iter(summary_places(kit, "figure")), None) or next(iter(getattr(kit, "SUMMARY", []) or []), None)
    if hero and hero.figure in inline_names:
        hero = None
    m = re.search(r'<ul class="facts">.*?</ul>', pg.body, flags=re.DOTALL)
    if hero and m:
        ed.add(m.end(), figure(pg, kit, hero.figure, hero.caption, "summary", "hero"))
        pg.stats["overview"] += 1
    elif hero:
        pg.errors.append(f"{pg.key}: no facts row to put the overview figure after")
    steps = getattr(kit, "PROCEDURE", None)
    span = next((s for s in (h2_span(pg.body, pg.sec(i)) for i in ("worked-by-hand", "key-ideas", "key-terms")) if s), None)
    if steps and span and 'id="how-it-works"' not in pg.body:
        label = pg.labels["how_it_works"]
        ed.add(span[0], f'<h2 id="how-it-works">{html.escape(label)}</h2>\n{procedure(pg, steps)}')
        pg.stats["overview_procedure"] += 1
    elif steps:
        pg.errors.append(f"{pg.key}: no section to put the procedure before")
    return ed.apply()


# ---------------------------------------------------------------------------------------- inline markers
# <!--fig epNN:NAME[:answer] | Caption.-->   a kit figure (epNN or review-part-N), recoloured for dark
# <!--fig new:epNN-NAME | Caption.-->        a site-only figure from tools/site_figures_new.NEW_FIGURES
INLINE_MARK = re.compile(r"(?:<p>\s*)?<!--\s*fig\b((?:(?!-->).)*)-->(?:\s*</p>)?", re.DOTALL)
KIT_SPEC = re.compile(r"^(ep\d{2}|review-part-\d+):([A-Za-z0-9][A-Za-z0-9_-]*?)(?::(answer))?$")
NEW_SPEC = re.compile(r"^new:([A-Za-z0-9][A-Za-z0-9_-]*)$")
WORKSHEET_SUFFIX = ("-blank", "-bare", "-template")
CHECK_SECTION = "check-your-understanding"


def new_figures() -> dict[str, Callable[[str], str]]:
    """tools/site_figures_new.NEW_FIGURES, imported on first use."""
    if str(TOOLS) not in sys.path:
        sys.path.insert(0, str(TOOLS))
    import site_figures_new
    return site_figures_new.NEW_FIGURES


def new_stacked() -> dict[str, Callable[[str], str]]:
    """tools/site_figures_new.NEW_STACKED: the phone version (panels stacked) of a site figure that has one."""
    new_figures()
    import site_figures_new
    return site_figures_new.NEW_STACKED


def resolve_kit_name(figs: dict, name: str, answer: bool) -> str | None:
    """The FIGURES key a marker means. Without :answer: NAME, or NAME-blank / NAME-bare / NAME-template (the worksheet
    variant). With :answer: NAME-answer (NAME may also carry a worksheet suffix, "eta-blank:answer" is "eta-answer"),
    or NAME itself when it is already an answer variant ("stair-ans1"); a worksheet figure is never passed off as one."""
    base = name
    for sfx in WORKSHEET_SUFFIX + ("-answer",):
        if name.endswith(sfx):
            base = name[: -len(sfx)]
    if answer:
        cands = [f"{base}-answer"] + ([name] if ANSWER_NAME.search(name) else [])
    else:
        cands = [name] + [name + sfx for sfx in WORKSHEET_SUFFIX]
    return next((c for c in cands if c in figs), None)


def inline_figures(key: str, body: str, labels: dict, inline: Callable[[str], str],
                   stats: Counter, errors: list, tr: i18n.Translator | None = None) -> tuple[str, frozenset]:
    """Replace every <!--fig ...--> marker of a page by its figure. Returns the new body and the names of
    the page's own kit (key) figures that were placed, so the hero figure is not drawn twice. Any problem (unknown
    kit or name, no caption, the same figure twice) is appended to errors and the marker is dropped.
    tr: on a translated page, the Translator that puts the figures' words in the page's language (its missing
    strings are reported by the caller)."""
    if not INLINE_MARK.search(body):
        return body, frozenset()
    pg = Page(key, "inline", body, labels, inline, prefix="i")
    kits: dict[str, object] = {}
    seen: set[tuple[str, str]] = set()
    placed: set[str] = set()

    def repl(m: re.Match) -> str:
        head, bar, caption = m.group(1).partition("|")
        spec, caption = head.strip(), caption.strip()
        mark = f"<!--fig {spec} | ...-->"
        if not bar or not caption:
            errors.append(f"{key}: figure marker {mark} needs a caption: <!--fig SPEC | Caption.-->")
            return ""
        if (new := NEW_SPEC.match(spec)):
            name = new.group(1)
            figs = new_figures()
            if name not in figs:
                errors.append(f"{key}: unknown site figure {name!r} in {mark}; tools/site_figures_new.NEW_FIGURES has: "
                              f"{', '.join(sorted(figs)) or '(nothing yet)'}")
                return ""
            ident, kit_key, fn, is_answer = ("new", name), None, figs[name], bool(ANSWER_NAME.search(name))
            fn = tr.fn(fn, name) if tr else fn
            shown = name
        elif (g := KIT_SPEC.match(spec)):
            kit_key, name, flag = g.group(1), g.group(2), bool(g.group(3))
            if kit_key not in kits:
                kits[kit_key] = tr.kit(load_kit(kit_key)) if tr else load_kit(kit_key)
            kit = kits[kit_key]
            if kit is None:
                errors.append(f"{key}: no figure kit {kit_key!r} in {mark}")
                return ""
            figs = getattr(kit, "FIGURES", {}) or {}
            shown = resolve_kit_name(figs, name, flag)
            if shown is None:
                what = f"answer variant of {name!r}" if flag else f"figure {name!r}"
                errors.append(f"{key}: unknown {what} in {mark}; {kit_key} has: {', '.join(sorted(figs))}")
                return ""
            ident, fn, is_answer = (kit_key, shown), figs[shown], flag or bool(ANSWER_NAME.search(shown))
        else:
            errors.append(f"{key}: cannot read the figure marker {mark}; use <!--fig epNN:NAME[:answer] | Caption.--> "
                          f"or <!--fig new:epNN-NAME | Caption.-->")
            return ""
        if ident in seen:
            errors.append(f"{key}: the figure {ident[1]!r} is placed twice on this page ({mark})")
            return ""
        seen.add(ident)
        attrs = f' data-inline="{"answer" if is_answer else ("new" if kit_key is None else "kit")}"'
        stacked = new_stacked().get(name) if kit_key is None else None
        out = figure(pg, kits.get(kit_key), shown, caption, "inline", fn=fn, attrs=attrs,
                     stacked=tr.fn(stacked, name) if tr and stacked else stacked)
        if out:
            stats["inline"] += 1
            if kit_key == key:
                placed.add(shown)
        return "\n" + out + "\n" if out else ""
    return INLINE_MARK.sub(repl, body), frozenset(placed)


def place_figures(key: str, sub: str, body: str, labels: dict, inline: Callable[[str], str],
                  stats: Counter, errors: list, lang: str = "en") -> str:
    """The body of one page with its figures. key is "ep05" or "review-part-1"; sub is the page's
    "worksheet", "summary" or "" (overview). Inline markers are placed first (on every page that comes here); then
    the kit's own places. A page without a kit, or of another kind, comes back with only its inline figures.
    lang: a translated page ("es") gets the same figures with translated words (tools/i18n), or a build error naming
    each string that has no translation."""
    tr = i18n.Translator(key, lang) if lang != "en" else None
    body, inline_names = inline_figures(key, body, labels, inline, stats, errors, tr)
    kind = {"worksheet": "worksheet", "summary": "summary", "": "overview"}.get(sub)
    kit = load_kit(key) if kind else None
    if kit is None:
        errors += tr.errors() if tr else []
        return body
    kit = tr.kit(kit) if tr else kit
    pg = Page(key, kind, body, labels, inline, lang=lang)
    pg.errors += kit_errors(key, kit)
    if kind == "overview":
        out = place_overview(pg, kit, inline_names)
    else:
        out = {"worksheet": place_worksheet, "summary": place_summary}[kind](pg, kit)
    stats.update({f"{kind}:{k}": v for k, v in pg.stats.items()})
    errors += pg.errors + (tr.errors() if tr else [])
    return out


# ---------------------------------------------------------------------------------------- the leak check
class _Answers(HTMLParser):
    """Walks a page and records where the answer-variant figures are: inside <details class="answer"> or not, and
    where an inline answer figure (data-inline="answer") sits in "Check your understanding"."""

    def __init__(self):
        super().__init__()
        self.depth = 0            # open <details class="answer">
        self.stack: list[bool] = []
        self.outside: list[str] = []
        self.inside = 0
        self.section = ""         # id of the current <h2>
        self.open_details = 0     # open <details> of any kind
        self.check_leaks: list[str] = []

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if tag == "h2":
            self.section = a.get("id") or ""
        elif tag == "details":
            is_ans = "answer" in (a.get("class") or "").split()
            self.stack.append(is_ans)
            self.depth += is_ans
            self.open_details += 1
        elif tag == "figure" and a.get("data-variant") == "answer":
            if self.depth:
                self.inside += 1
            else:
                self.outside.append(a.get("data-fig", "?"))
        elif tag == "figure" and a.get("data-inline") == "answer" and not self.open_details:
            self.check_leaks.append(a.get("data-fig", "?"))

    def handle_endtag(self, tag):
        if tag == "details" and self.stack:
            self.depth -= self.stack.pop()
            self.open_details -= 1


def check_answer_figures(files: dict[str, str]) -> list[str]:
    """files: page path -> page HTML. An answer-variant figure (data-variant="answer") may only sit inside an
    answer (<details class="answer">) of a worksheet or review page; it is an error anywhere else, and so is a
    non-answer figure whose name or caption looks like an answer variant. An inline answer figure
    (<!--fig epNN:NAME:answer | ...-->, data-inline="answer") may not sit outside a <details> anywhere on the page,
    not only in "Check your understanding": it would give an answer away before the reader has tried it."""
    errs = []
    for where, text in files.items():
        if "data-variant=" not in text and 'data-inline="answer"' not in text:
            continue
        w = _Answers()
        w.feed(text)
        errs += [f"{where}: answer figure {n!r} is outside the answers" for n in w.outside]
        errs += [f"{where}: answer figure {n!r} sits outside a <details>; it would give the answer away" for n in w.check_leaks]
        for m in re.finditer(r'<figure class="[^"]*" style="[^"]*" data-fig="([^"]*)" data-variant="(problem|workspace|summary)"', text):
            if ANSWER_NAME.search(m.group(1)):
                errs.append(f"{where}: figure {m.group(1)!r} is named like an answer but is not in the answers")
    return errs
