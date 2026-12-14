"""Copy the shared playground kit into every playground page.

Each playground is one self-contained HTML file (it works offline and on GitHub Pages with no other
files). The shared look and engine live in tools/playground-kit/ and are copied into each page between
<style id="pg-kit"> ... </style> and <script id="pg-kit"> ... </script>. Run this after editing the kit:

    python tools/sync_playground_kit.py          # update every Episode NN/playground.html and the hub
    python tools/sync_playground_kit.py --check  # exit 1 if any page is out of date (used in CI)
    python tools/sync_playground_kit.py --root DIR   # work on a copy of the page tree (Episode */ and docs/interactive/ under DIR)
    python tools/sync_playground_kit.py --only PATH ...  # just these pages (paths relative to the root)

Besides the kit, sync writes two things that come from the handout figures (tools/handout-kit/figures/epNN):
  - each Episode NN/playground.html gets <template id="pg-hero-fig"> right after the kit script: the episode's concept
    figure, recoloured for the dark theme, which kit.js shows in the right of the page header on a wide screen;
  - docs/interactive/index.html gets the same figure as the cover of each episode card (between <!--pg-cover--> markers).
Both are inlined, so every page stays one self-contained file. FIGS below says which figure each episode uses.

Translated playgrounds (es/Episodio NN - .../playground.html, <html lang="es">) get the same kit, plus
<script id="pg-i18n"> right before it: window.PG_I18N, the kit's interface text in the page's language, from
tools/i18n/<lang>.json "playground_kit" (kit.js looks every label up there, keyed on <html lang>). Their hero figure,
if FIGS gives the episode one, is drawn with its words translated (tools/i18n/epNN_<lang>.json).
Translated hub pages (tools/i18n/<lang>.json "hub_pages", e.g. es/interactivo/index.html, repaso.html, reto-parte-1.html,
certificado.html) are synced the same way; the translated hub's card covers are drawn with the episode's words translated.

The playgrounds are predict-first, so a figure on the page or on the episode's hub card must never show a mission's
answer. tools/sync_playground_kit.py only places figures that were audited against the missions (see FIGS); the audit
table is kept in the pull request that last changed FIGS. A figure is picked, cropped and thinned (`drop`) so that
  - no number, outcome word or formula in its text answers a mission,
  - the smallest text renders at 10 px or more in the page header (at 1440 px wide) and at 9 px or more on a hub card.
"""
import argparse
import html
import math
import random
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
TOOLS = ROOT / "tools"
KIT = TOOLS / "playground-kit"
SRC = ROOT   # where the pages live; --root DIR moves it, the kit and the figures always come from this repo

# Which handout figure goes where, per episode:
#   hero:    (figure, viewBox crop or None, drop, header height in px or None) or None for no figure in the page header.
#            The header height is the figure's own box (default: as tall as the header text, about 129 px). It is only
#            raised on pages with no Run row on any tab, so Run never moves.
#   cover:   (figure, viewBox crop or None, drop) for the card on the hub page.
#   caption: what the hero is called under it.
# `drop` is a list of regular expressions: a <text> whose content matches one is removed ("." removes all text); an
# entry starting with "el:" removes the shapes whose tag matches the rest instead. A crop keeps the part of a figure
# whose text stays readable at the size it is shown (hero: 10 px, cover: 9 px, measured at 1440 x 900).
# Only concept figures: never an answer variant (*-answer, *-ans1) or a blank worksheet (*-blank, *-template), never a
# figure the handout places at an "answer:N" anchor (figure_svg checks the kit's WORKSHEET), and never a figure whose
# text gives away a mission (see the audit in the pull request).
FIGS = {
    1: {"hero": ("greedy-strip", "0 0 450 44", [], None),
            "cover": ("greedy-strip", "0 0 358 128", ["the loop from the video"]),
            "caption": "The loop: predict, pick, append, repeat"},
    2: {"hero": None,
            "cover": ("rogue", None, []),
            "caption": "Two vectors, coordinate by coordinate"},
    3: {"hero": ("reference-strip", "0 0 470 102", [], 150),
            "cover": ("reference-strip", "0 0 232 102", []),
            "caption": "Two rules for multiplying matrices"},
    4: {"hero": None,
            "cover": ("surprisal", None, ["mark your four answers", r"^0\.25$", 'el:x1="97.5"']),
            "caption": "Surprise is minus the log of the probability"},
    5: {"hero": ("surprisal", "0 0 320 138", [], 190),
            "cover": ("surprisal", None, []),
            "caption": "Surprisal and its tangent at p = 0.50"},
    6: {"hero": ("prob-target", "0 0 320 130", [], 190),
            "cover": ("prob-target", "0 0 320 130", []),
            "caption": "Four probabilities and a one-hot target"},
    7: {"hero": None,
            "cover": ("lines-abc", "0 0 330 236", [r"^[Ll]ine [ABC]"]),
            "caption": "Two lines through three dots"},
    8: {"hero": None,
            "cover": ("bell-bare", None, []),
            "caption": "A constant plus a square part"},
    9: {"hero": None,
            "cover": ("zigzag", None, ["factors", "down, then up"]),
            "caption": "A steep knob makes the walk zigzag"},
    10: {"hero": None,
             "cover": ("two-dots", None, []),
             "caption": "Two dots and a line"},
    11: {"hero": None,
             "cover": ("saddle", None, ["arrows: the downhill"]),
             "caption": "Downhill arrows around a saddle"},
    12: {"hero": None,
             "cover": ("summary-stairs", "0 0 305 168", ["."]),
             "caption": "Speed climbing to a top speed"},
    13: {"hero": None,
             "cover": ("dots-models", "0 8 317 244", [r"^\d$", "input u", "new dot", "never trained", 'el:stroke="#ffc400"']),
             "caption": "Three models and the dots they trained on"},
}

# Names the figure picker refuses (see figure_svg). "bare" is a blank worksheet in general; bell-bare is the one
# exception: it is Episode 8's worksheet plot with its axes and two named curves, nothing to fill in.
BARE_OK = {"bell-bare"}

def topo() -> str:
    rnd = random.Random(7)
    paths = []
    for cx, cy, n in [(220, 260, 9), (690, 610, 8), (760, 140, 5), (120, 760, 6)]:
        ph = [rnd.uniform(0, 6.28) for _ in range(4)]
        for k in range(1, n + 1):
            r = 26 * k
            pts = []
            for i in range(73):
                a = i / 72 * 2 * math.pi
                rr = r * (1 + .10 * math.sin(3 * a + ph[0] + k * .3) + .06 * math.sin(5 * a + ph[1]) + .04 * math.sin(2 * a + ph[2]))
                pts.append(f"{cx + rr * math.cos(a):.0f} {cy + rr * math.sin(a):.0f}")
            paths.append("M" + " L".join(pts) + "Z")
    svg = ("<svg xmlns='http://www.w3.org/2000/svg' width='900' height='900' viewBox='0 0 900 900'>"
           "<path d='" + " ".join(paths) + "' fill='none' stroke='%238FB4E8' stroke-opacity='.07' stroke-width='1.2'/></svg>")
    return 'url("data:image/svg+xml,' + svg.replace('"', "'").replace("<", "%3C").replace(">", "%3E").replace("#", "%23") + '")'

def strip(js: str) -> str:
    """Drop indentation and comments (except the leading doc block) from the inlined kit; kit.js itself stays readable."""
    head, sep, body = js.partition("'use strict';")
    body = re.sub(r"^[ \t]+", "", body, flags=re.MULTILINE)
    body = re.sub(r"^//.*\n", "", body, flags=re.MULTILINE)
    body = re.sub(r"[ \t]*/\*[^\n]*?\*/", "", body)
    body = re.sub(r"\n\s*\n", "\n", body)
    return head + sep + body

def kit():
    css = (KIT / "kit.css").read_text().replace(":root{", ":root{--topo:" + topo() + ";", 1)
    logo = (KIT / "logo.svg").read_text().strip().replace("\\", "\\\\").replace("'", "\\'")
    js = (KIT / "kit.js").read_text().replace("__LOGO_SVG__", logo)
    return css, strip(js)


def _figures():
    """tools/site_figures, imported when first needed (it owns the recolouring map and the handout kit loader)."""
    if str(TOOLS) not in sys.path:
        sys.path.insert(0, str(TOOLS))
    import site_figures
    return site_figures

def _drop(svg: str, drop: list[str]) -> str:
    """The figure without the <text> (or, for "el:" entries, the shapes) that `drop` names."""
    texts = [d for d in drop if not d.startswith("el:")]
    shapes = [d[3:] for d in drop if d.startswith("el:")]
    def gone(m):
        t = html.unescape(re.sub(r"<[^>]+>", "", m.group(2)))
        return "" if any(re.search(p, t) for p in texts) else m.group(0)
    if texts:
        svg = re.sub(r"<text\b([^>]*)>(.*?)</text>", gone, svg, flags=re.DOTALL)
    for p in shapes:
        svg = re.sub(r"<(?:circle|line|path|rect|polyline|polygon|ellipse)\b[^>]*" + p + r"[^>]*/>", "", svg)
    return svg

def _prune(svg: str) -> str:
    """Remove the <text> that lies wholly outside the (cropped) viewBox, so what is left in the page is what is shown."""
    x0, y0, w, h = (float(v) for v in re.search(r'viewBox="([^"]*)"', svg).group(1).split())
    def keep(m):
        a = dict(re.findall(r'([\w-]+)="([^"]*)"', m.group(1)))
        if "x" not in a or "y" not in a:
            return m.group(0)
        fs, n = float(a.get("font-size", 10)), len(html.unescape(re.sub(r"<[^>]+>", "", m.group(2))))
        x, y, wd = float(a["x"]), float(a["y"]), n * fs * .6
        left = x - {"middle": wd / 2, "end": wd}.get(a.get("text-anchor", "start"), 0)
        outside = left >= x0 + w or left + wd <= x0 or y - fs >= y0 + h or y <= y0
        return "" if outside else m.group(0)
    return re.sub(r"<text\b([^>]*)>(.*?)</text>", keep, svg, flags=re.DOTALL)

def _clip(svg: str, uid: str) -> str:
    """Hide what lies outside the (cropped) viewBox: an svg only clips to its own box, which is larger than the crop."""
    x, y, w, h = (float(v) for v in re.search(r'viewBox="([^"]*)"', svg).group(1).split())
    head, rest = re.match(r"(<svg\b[^>]*>)(.*)</svg>\s*$", svg, re.DOTALL).groups()
    cid = f"clip-{uid}"
    return f'{head}<clipPath id="{cid}"><rect x="{x:g}" y="{y:g}" width="{w:g}" height="{h:g}"/></clipPath><g clip-path="url(#{cid})">{rest}</g></svg>'

def figure_svg(ep: int, uid: str, kind: str, label: str | None = None) -> str:
    """Episode `ep`'s hero or cover figure as dark-theme inline SVG: cropped and thinned as FIGS says, ids made unique by `uid`."""
    name, crop, drop = FIGS[ep][kind][:3]
    sf = _figures()
    placed_in_answer = {p.figure for p in getattr(sf.load_kit(f"ep{ep:02d}"), "WORKSHEET", []) if p.anchor.startswith("answer:")}
    if name in placed_in_answer:
        raise SystemExit(f"FIGS[{ep}] = {name!r} is placed at an answer anchor of the worksheet: it gives an answer away")
    if sf.ANSWER_NAME.search(name) or re.search(r"blank|template", name) or ("bare" in name and name not in BARE_OK):
        raise SystemExit(f"FIGS[{ep}] = {name!r} is an answer variant or a blank worksheet: pick a concept figure")
    kit_mod = sf.load_kit(f"ep{ep:02d}")
    if kit_mod is None or name not in kit_mod.FIGURES:
        raise SystemExit(f"FIGS[{ep}]: no figure {name!r} in tools/handout-kit/figures/ep{ep:02d}/handout.py")
    svg = sf.recolour(kit_mod.FIGURES[name](uid), f"ep{ep:02d}/{name}")
    if crop:
        svg = re.sub(r'viewBox="[^"]*"', f'viewBox="{crop}"', svg, count=1)
    svg = re.sub(r'\s(?:width|height)="[^"]*"(?=[^>]*>)', "", svg, count=1)
    if drop:
        svg = _drop(svg, drop)
    if crop:
        svg = _clip(_prune(svg), uid)
    if label is None:   # the hero keeps a label: the caption (the drawing's own text may describe a part that is cropped away or numbers a mission asks for)
        text = html.escape(FIGS[ep]["caption"], quote=True)
        svg = re.sub(r'aria-label="[^"]*"', f'aria-label="{text}"', svg, count=1)
        svg = re.sub(r"<title>.*?</title>", f"<title>{text}</title>", svg, count=1, flags=re.DOTALL)
    else:               # a card cover is decoration: the card's own text names the episode
        svg = re.sub(r"<title>.*?</title>", "", svg, count=1, flags=re.DOTALL)
        svg = re.sub(r'\srole="img"|\saria-label="[^"]*"', "", svg)
        svg = svg.replace("<svg ", '<svg aria-hidden="true" focusable="false" ', 1)
    return svg

def hero_template(ep: int, lang: str = "en") -> str:
    """The <template> the page header's figure comes from, or "" for an episode with no figure in its header.
    lang: a translated page gets the figure and its caption in its language (a missing string stops the sync)."""
    hero = FIGS[ep]["hero"]
    if not hero:
        return ""
    svg, cap = figure_svg(ep, "hero", "hero"), FIGS[ep]["caption"]
    if lang != "en":
        import i18n
        tr = i18n.Translator(f"ep{ep:02d}", lang)
        svg, cap = tr.svg(svg, name=hero[0]), tr(cap)
        if tr.errors():
            raise SystemExit("\n".join(tr.errors()))
    cap = html.escape(cap, quote=True)
    h = f' data-h="{hero[3]}"' if hero[3] else ""
    return f'<template id="pg-hero-fig" data-caption="{cap}"{h}>{svg}</template>'

def cover(ep: int, lang: str = "en") -> str:
    """The figure on episode `ep`'s hub card; on a translated hub, with its words in `lang` (a missing string stops the sync)."""
    svg = figure_svg(ep, f"cv{ep}", "cover", label="")
    if lang != "en":
        import i18n
        tr = i18n.Translator(f"ep{ep:02d}", lang)
        svg = tr.svg(svg, name=FIGS[ep]["cover"][0])
        if tr.errors():
            raise SystemExit("\n".join(tr.errors()))
    return f'<!--pg-cover--><span class="cfig">{svg}</span><!--/pg-cover-->'


def translated_hubs() -> dict[str, str]:
    """{repo path of a translated hub page: its language}, from tools/i18n/<lang>.json "hub_pages"."""
    if str(TOOLS) not in sys.path:
        sys.path.insert(0, str(TOOLS))
    import i18n
    return {t: lang for lang in sorted(p.stem for p in (TOOLS / "i18n").glob("??.json"))
            for t in i18n.shared(lang).get("hub_pages", {}).values()}


def is_hub_index(path: Path) -> bool:
    """The page that lists the episode cards: docs/interactive/index.html or its translation."""
    names = ["docs/interactive/index.html"] + [t for t in translated_hubs() if t.endswith("/index.html")]
    return path.as_posix().endswith(tuple(names))

I18N_TAG = re.compile(r'<script id="pg-i18n">.*?</script>\n?', re.DOTALL)


def i18n_script(lang: str) -> str:
    """<script id="pg-i18n"> with the kit's interface text in `lang` (tools/i18n/<lang>.json "playground_kit")."""
    import json
    if str(TOOLS) not in sys.path:
        sys.path.insert(0, str(TOOLS))
    import i18n
    table = i18n.shared(lang).get("playground_kit", {})
    data = json.dumps({lang: table}, ensure_ascii=False, sort_keys=True).replace("</", "<\\/")
    return f'<script id="pg-i18n">window.PG_I18N = {data};</script>\n'


KIT_STYLE = re.compile(r'(<style id="pg-kit">).*?(</style>)', re.DOTALL)
KIT_SCRIPT = re.compile(r'(<script id="pg-kit">).*?(</script>)', re.DOTALL)
HERO_TPL = re.compile(r'(<script id="pg-kit">.*?</script>)(?:\n?<template id="pg-hero-fig".*?</template>)?', re.DOTALL)
CARD = re.compile(r'(<article class="card"[^>]*data-ep="(\d+)"[^>]*>\s*<a class="cover"[^>]*>)(?:<!--pg-cover-->.*?<!--/pg-cover-->|<img[^>]*>)', re.DOTALL)

def refresh(path: Path, text: str, css: str, js: str) -> tuple[str, list[str]]:
    """The page with its kit, hero figure and covers brought up to date, and what changed (for the report)."""
    out, what = text, []
    lm = re.search(r'<html\b[^>]*\blang="([a-z]{2})', text)
    lang = lm.group(1) if lm else "en"
    if lang != "en":            # a translated page: the kit's own words come from tools/i18n, just before the kit
        n = I18N_TAG.sub("", out).replace('<script id="pg-kit">', i18n_script(lang) + '<script id="pg-kit">', 1)
        if n != out:
            what.append("kit text")
        out = n
    n = KIT_STYLE.sub(lambda m: m.group(1) + "\n" + css + "\n" + m.group(2), out, count=1)
    n = KIT_SCRIPT.sub(lambda m: m.group(1) + "\n" + js + "\n" + m.group(2), n, count=1)
    if n != out:
        what.append("kit")
    out = n
    m = re.fullmatch(r"Episod(?:e|io) (\d+) - .*", path.parent.name) if path.name == "playground.html" else None
    if m and int(m.group(1)) in FIGS:
        tpl = hero_template(int(m.group(1)), lang)
        n = HERO_TPL.sub(lambda g: g.group(1) + ("\n" + tpl if tpl else ""), out, count=1)
        if n != out:
            what.append("hero figure")
        out = n
    if is_hub_index(path):
        n = CARD.sub(lambda g: g.group(1) + cover(int(g.group(2)), lang), out)
        if n != out:
            what.append("card covers")
        out = n
    return out, what

def pages(src: Path, only: list[str]) -> list[Path]:
    found = (sorted(src.glob("Episode */playground.html")) + sorted(src.glob("es/Episodio */playground.html"))
             + sorted(src.glob("docs/interactive/*.html")) + [src / t for t in sorted(translated_hubs()) if (src / t).exists()])
    if only:   # --only PATH [PATH ...]: refresh just these pages
        want = {(src / a).resolve() for a in only}
        found = [p for p in found if p.resolve() in want]
    return found

def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description="Copy the playground kit, hero figures and hub covers into the pages.")
    ap.add_argument("--check", action="store_true", help="change nothing; exit 1 and list each stale page")
    ap.add_argument("--only", nargs="+", metavar="PATH", default=[], help="just these pages (relative to the root)")
    ap.add_argument("--root", type=Path, default=SRC, help="the page tree to work on (default: this repo)")
    args = ap.parse_args(argv)
    css, js = kit()
    stale = []
    for p in pages(args.root.resolve(), args.only):
        s = p.read_text()
        n, what = refresh(p, s, css, js)
        if n != s:
            stale.append(f"{p.relative_to(args.root.resolve()).as_posix()}  ({', '.join(what)})")
            if not args.check:
                p.write_text(n)
    if args.check and stale:
        print("playground pages out of date (run tools/sync_playground_kit.py):", *stale, sep="\n  ")
        return 1
    print(f"{'checked' if args.check else 'updated'} {len(stale)} page(s)" if stale else "all up to date")
    return 0

if __name__ == "__main__":
    sys.exit(main())
