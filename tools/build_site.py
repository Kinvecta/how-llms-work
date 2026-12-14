"""Build the course website into _site/ from this repository's own markdown.

Requirements: Python 3.12+ and the packages in requirements-site.txt (markdown-it-py and its plugins).
The notebooks do not need them, and the site needs nothing else: no Node, no network at build time.

Usage:
    pip install -r requirements-site.txt
    python tools/build_site.py                       # for GitHub Pages (base path /how-llms-work/)
    python tools/build_site.py --base /              # for a local server at the root:
    python -m http.server -d _site 8000              #   then open http://localhost:8000/

What it builds (everything is found at build time; a missing file is simply skipped):
    README.md                      -> /                      (home)
    course/README.md               -> course/
    docs/*.md                      -> <name>/                (glossary/, start-where-you-are/, community/ ...)
    Episode NN - Title/README.md   -> episodes/NN/
      worksheet.md, summary.md, research-brief.md -> episodes/NN/worksheet/, summary/, brief/
      thumbnail.png, slides.pdf, worksheet.pdf, summary.pdf, transcript/ are copied beside them
      playground.html (the episode's interactive playground) and playground.jpg -> episodes/NN/
    es/README.md, es/glosario.md   -> es/, es/glosario/      (Spanish edition, lang="es-MX")
    es/<name>.md                   -> es/<name>/             a translated docs page (es/curso.md, es/empieza-donde-estas.md ...):
      tools/i18n/es.json "docs_pages" names the English page it translates, so the two link to each other (hreflang,
      language switch) and the Spanish one gets the same role (syllabus with the sidebar, review sheet as a worksheet)
    es/Episodio NN - .../README.md -> es/NN/                 (with hreflang links to episodes/NN/)
      worksheet.md, summary.md, research-brief.md, playground.html, PDFs, transcripcion/ -> as for English, under es/NN/;
      an episode with a string table in tools/i18n/ gets the English figures with Spanish words
    docs/assets/                   -> assets/
    docs/interactive/              -> interactive/           (the playground hub and redirects from old links)
    es/interactivo/                -> es/interactivo/        the Spanish hub, review, Part I challenge and completion page:
      tools/i18n/es.json "hub_pages" names the English page each one translates, so the two link to each other
      (hreflang, and an English/Español chip in the page's own header), and the Spanish nav's Playgrounds goes there
    plus practice/ and es/practica/ (an index of worksheets and summaries), sitemap.xml, robots.txt, 404.html.

Links between markdown files are rewritten to the generated URLs, and links to the public site itself
(https://kinvecta.github.io/how-llms-work/...) become site-relative so they are checked too. A link to a
notebook goes to Colab when the page itself has a Colab link for that notebook, otherwise to the file
on GitHub; any other file that is not part of the site (LICENSE, docs/releases/, .github/) goes to GitHub.
Remote images (README badges) become text chips, so the site makes no requests to other hosts.
A Mermaid "flowchart LR" is drawn as a plain HTML flow at build time; any other Mermaid block is kept as
readable source inside a collapsed <details>.

The site loads one script of its own, tools/site/site.js: it opens <details> for printing, loads a YouTube
video (youtube-nocookie.com) only when a visitor presses play, shows a "swipe" cue on wide tables, adds an
"open all answers" button to worksheets and pauses looping clips for visitors who ask for reduced motion.
It makes no request to another host until someone presses play.

Worksheets: each answer under "## Answers" (a line starting **N. Title.**) becomes its own reveal, and each
"> **Hint.** ..." line under a problem becomes a small "Hint" reveal. Everything is expanded when printed.

Optional tools, used when present (the build still works without them, and keeps the original files):
    Pillow  -> PNG screenshots and thumbnails are written as JPEG on the site (the repository keeps the PNGs)
    ffmpeg  -> README GIFs are written as MP4 and WebM loops on the site

The output is deterministic: the same checkout gives byte-identical files (no build timestamps).
Exit code: 1 if any internal link is broken (missing file, missing #anchor, or a markdown link to a
path that does not exist in the repository).
"""
from __future__ import annotations

import argparse
import html
import itertools
import json
import posixpath
import re
import shutil
import subprocess
import sys
import unicodedata
from collections import Counter
from dataclasses import dataclass
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import quote, unquote, urlsplit

import i18n  # tools/i18n: the strings of the translated editions (figures, section ids)
import site_figures  # tools/site_figures.py: the handout figures on the dark theme
from markdown_it import MarkdownIt
from markdown_it.common.utils import escapeHtml
from markdown_it.token import Token
from mdit_py_plugins.footnote import footnote_plugin
from mdit_py_plugins.tasklists import tasklists_plugin

try:                                   # optional: lighter images on the site
    from PIL import Image
except ImportError:                    # pragma: no cover
    Image = None

ROOT = Path(__file__).resolve().parent.parent
SITE_DIR = Path(__file__).resolve().parent / "site"
REPO = "Kinvecta/how-llms-work"
BRANCH = "main"
GITHUB = f"https://github.com/{REPO}"
SITE_URL = "https://kinvecta.github.io/how-llms-work/"
COURSE = "How Large Language Models Work"
COURSE_FULL = "How Large Language Models Work: From Math to Transformers"
COURSE_FULL_ES = "Cómo funcionan los modelos de lenguaje grandes: de las matemáticas a los transformers"
SITE_NAME = {"en": COURSE, "es": "Cómo funcionan los LLM"}   # header, footer, <title> suffix and og:site_name
BRAND_BY = {"en": "by Kinvecta", "es": "de Kinvecta"}
HOME_TITLE = "How LLMs Work: a free course from math to transformers | Kinvecta"
KINVECTA = "https://kinvecta.ai"
DISCUSSIONS = f"https://github.com/{REPO}/discussions"
LICENSE_CONTENT = "https://creativecommons.org/licenses/by/4.0/"
# Pages that stay out of search results and the sitemap (repo-relative markdown sources).
NOINDEX_SRC = {"docs/community-threads.md"}
# YouTube publish dates (YYYY-MM-DD) by episode number, for the VideoObject JSON-LD (Google asks for uploadDate).
# Taken from the production notes; an episode missing here (Episode 1: date not recorded) simply has no uploadDate.
# Add each new episode when it is scheduled.
UPLOAD_DATES: dict[int, str] = {
    2: "2026-10-28", 3: "2026-10-28", 4: "2026-10-29", 5: "2026-10-30", 6: "2026-10-31",
    7: "2026-11-04", 8: "2026-11-05", 9: "2026-11-06", 10: "2026-11-11",
    11: "2026-12-12", 12: "2026-12-13", 13: "2026-12-14",
}
SKIP_DIRS = {".git", ".github", "_site", "__pycache__", "node_modules", ".venv"}
FAVICON = ("data:image/svg+xml,%3Csvg xmlns=%27http://www.w3.org/2000/svg%27 viewBox=%270 0 32 32%27%3E%3Crect width=%2732%27 "
           "height=%2732%27 rx=%276%27 fill=%27%230A1A2F%27/%3E%3Ccircle cx=%2716%27 cy=%2716%27 r=%276%27 fill=%27%23FFC400%27/%3E%3C/svg%3E")
SCHEME = re.compile(r"^[A-Za-z][A-Za-z0-9+.-]*:")
EPISODE_DIR = re.compile(r"^Episode (\d+) - (.+)$")
ES_EPISODE_DIR = re.compile(r"^Episodio (\d+)\b")
COPY_EXT = (".png", ".jpg", ".jpeg", ".gif", ".svg", ".webp", ".pdf", ".txt", ".vtt", ".srt")
SUB_NAMES = {"worksheet": "worksheet", "summary": "summary", "research-brief": "brief"}
HANDOUTS = ("worksheet", "summary")
PARTS = [(1, 6, "I"), (7, 15, "II"), (16, 19, "III"), (20, 27, "IV"), (28, 31, "V"), (32, 35, "VI")]
# Live status images (CI result, star count) mean nothing as a text chip, so they are dropped with their link.
STATUS_BADGE = re.compile(r"/actions/workflows/[^\"]*/badge\.svg|img\.shields\.io/github/")
EMOJI = {"warning": "⚠️", "white_check_mark": "✅", "heavy_check_mark": "✔️", "x": "❌",
         "rocket": "\U0001f680", "bulb": "\U0001f4a1", "books": "\U0001f4da", "star": "⭐", "tada": "\U0001f389",
         "memo": "\U0001f4dd", "point_right": "\U0001f449", "eyes": "\U0001f440", "pencil2": "✏️"}
ALERT_TITLES = {"es": {"note": "Nota", "tip": "Consejo", "important": "Importante", "warning": "Advertencia",
                       "caution": "Precaución"}}
LANG_TAG = {"en": "en", "es": "es-MX"}
OG_LOCALE = {"en": "en_US", "es": "es_MX"}
LABELS = {
    "en": {"Episodes": "Episodes", "Glossary": "Glossary", "Practice": "Practice", "Playgrounds": "Playgrounds",
           "Start": "Start here", "switch": "Español", "Overview": "Overview",
           "worksheet": "Worksheet", "summary": "Summary", "brief": "Research brief", "Part": "Part",
           "prev": "Previous", "next": "Next", "view": "See this page on GitHub", "edit": "Edit",
           "skip": "Skip to content", "nav_label": "Site", "anchor": "Link to this section", "print": "Print",
           "pdf": "PDF", "foot": "Free course. Code MIT, content CC BY 4.0.",
           "Discussions": "Discussions", "answer": "Answer", "hint": "Hint", "open_all": "Open all answers",
           "close_all": "Close all answers", "swipe": "Swipe sideways to see the whole table",
           "play": "Play the video", "play_note": "Loads YouTube only when you press play.",
           "fig_swipe": "Swipe sideways to see the whole figure", "step": "Step", "procedure": "The procedure",
           "how_it_works": "How it works", "fig_ref": "Use the figure with Problem {n}, above.",
           "mermaid": "Diagram source (Mermaid). GitHub draws this diagram; this site shows it as text.",
           "deeper": "Going deeper", "deeper_tag": "for experienced readers",
           "practice_url": "practice/", "episode": "Episode",
           "practice_pdf": "the PDFs are ready to print on US Letter, with the answers on a separate page",
           "practice_print": "the pages have a print layout with the answers on a separate page",
           "practice_intro": "Every episode comes with a worksheet to work by hand and a one-page summary. "
                             "Open one here, or print it: {printing}.",
           "practice_desc": "Worksheets and one-page summaries for every episode, to work on screen or print.",
           "desc": f"{COURSE}: a free video course that builds a large language model up from the math, "
                   "one idea at a time."},
    "es": {"Episodes": "Episodios", "Glossary": "Glosario", "Practice": "Práctica", "Playgrounds": "Playgrounds",
           "Start": "Empieza aquí", "switch": "English", "Overview": "Episodio",
           "worksheet": "Hoja de ejercicios", "summary": "Resumen", "brief": "Informe de investigación", "Part": "Parte",
           "prev": "Anterior", "next": "Siguiente", "view": "Ver esta página en GitHub", "edit": "Editar",
           "skip": "Ir al contenido", "nav_label": "Sitio", "anchor": "Enlace a esta sección", "print": "Imprimir",
           "pdf": "PDF", "foot": "Curso gratuito. Código MIT, contenido CC BY 4.0.",
           "Discussions": "Discusiones", "answer": "Respuesta", "hint": "Pista", "open_all": "Abrir todas las respuestas",
           "close_all": "Cerrar todas las respuestas", "swipe": "Desliza hacia los lados para ver toda la tabla",
           "play": "Reproducir el video", "play_note": "Carga YouTube solo cuando pulsas reproducir.",
           "fig_swipe": "Desliza hacia los lados para ver toda la figura", "step": "Paso", "procedure": "El procedimiento",
           "how_it_works": "Cómo funciona", "fig_ref": "Usa la figura del problema {n}, arriba.",
           "mermaid": "Código del diagrama (Mermaid). GitHub dibuja este diagrama; este sitio lo muestra como texto.",
           "deeper": "Para profundizar", "deeper_tag": "para lectores con experiencia",
           "practice_url": "es/practica/", "episode": "Episodio",
           "practice_pdf": "los PDF están listos para imprimir en tamaño carta, con las respuestas en una hoja aparte",
           "practice_print": "las páginas tienen un formato de impresión con las respuestas en una hoja aparte",
           "practice_intro": "Cada episodio trae una hoja de ejercicios para resolver a mano y un resumen de una página. "
                             "Ábrelos aquí o imprímelos: {printing}.",
           "practice_desc": "Hojas de ejercicios y resúmenes de una página de cada episodio, para resolver en pantalla o imprimir.",
           "desc": "Cómo funcionan los modelos de lenguaje grandes: un curso gratuito en video que construye un "
                   "modelo de lenguaje desde las matemáticas, una idea a la vez."},
}


@dataclass
class Page:
    src: str | None            # repo-relative markdown path, None for generated pages
    url: str                   # site path with trailing slash, "" for home
    kind: str                  # home | course | doc | episode | es | generated | 404
    lang: str = "en"
    ep: int | None = None
    sub: str = ""              # "", worksheet, summary, brief
    title: str = ""
    html: str = ""
    description: str = ""
    noindex: bool = False
    yt: str = ""               # YouTube video id of an episode
    duration: int = 0          # video length in seconds
    kit: str = ""              # a translated review sheet: the English sheet's figure kit ("review-part-1")


def slugify(text: str) -> str:
    """URL segment for a file or folder name."""
    s = re.sub(r"[^\w\- ]", "", text.lower()).strip()
    return re.sub(r"[\s_]+", "-", s) or "page"


def github_slug(text: str) -> str:
    """Heading anchor the way github.com makes it, so in-page links keep working.

    Lower case; keep letters, combining marks, digits, "_", "-" and spaces (so "²", "·" and "?" go);
    then each space becomes "-".
    """
    keep = "".join(c for c in text.strip().lower()
                   if c in "-_ " or unicodedata.category(c)[0] in "LM" or unicodedata.category(c) in ("Nd", "Nl"))
    return keep.replace(" ", "-")


# ---------------------------------------------------------------------------------- markdown


MERMAID_ARROW = "-->"  # a Mermaid edge
MERMAID_NODE = re.compile(r'^\s*(\w+)\["(.*)"\]\s*$')
MERMAID_STYLE = re.compile(r"^\s*style\s+(\w+)\s+(.*)$")
FLOW_TAGS = re.compile(r"<(/?)(b|i|br)\s*/?>", re.IGNORECASE)


def mermaid_flow(code: str, label: str) -> str | None:
    """Draw a simple `flowchart LR` (boxes joined by arrows, with `style` colours) as an HTML list.

    Returns None for anything else (the caller then shows the source), so a diagram is never half-drawn.
    """
    lines = [ln for ln in code.splitlines() if ln.strip()]
    if not lines or not re.match(r"^\s*flowchart\s+(LR|TD|TB)\s*$", lines[0]):
        return None
    labels: dict[str, str] = {}
    order: list[str] = []
    styles: dict[str, dict[str, str]] = {}
    for ln in lines[1:]:
        st = MERMAID_STYLE.match(ln)
        if st:
            styles[st.group(1)] = dict(kv.split(":", 1) for kv in st.group(2).split(",") if ":" in kv)
            continue
        # one or more nodes joined by Mermaid arrows; each may carry a label
        # (plain str.split: this is Mermaid syntax, not HTML, so no regex is needed)
        for part in (p.strip() for p in ln.strip().split(MERMAID_ARROW)):
            m = MERMAID_NODE.match(part)
            ident = m.group(1) if m else part.strip()
            if not re.fullmatch(r"\w+", ident):
                return None
            if m:
                labels[ident] = m.group(2)
            if ident not in order:
                order.append(ident)
    if len(order) < 2 or any(i not in labels for i in order):
        return None
    items = []
    for ident in order:
        text = re.sub(r"<(?!/?(?:b|i|br)\s*/?>)[^>]*>", "", labels[ident])           # only <b>, <i>, <br/>
        text = FLOW_TAGS.sub(lambda m: f"<{m.group(1)}{m.group(2).lower()}{'/' if m.group(2).lower() == 'br' else ''}>", text)
        css = ";".join(f"--{k}:{v.strip()}" for k, v in (
            ("f", styles.get(ident, {}).get("fill", "")), ("s", styles.get(ident, {}).get("stroke", "")),
            ("c", styles.get(ident, {}).get("color", ""))) if v.strip() and re.fullmatch(r"#[0-9A-Fa-f]{3,8}", v.strip()))
        items.append(f'<li style="{css}">{text}</li>')
    return f'<ol class="flow">{"".join(items)}</ol>\n'


def _fence(self, tokens, idx, options, env):
    """Code blocks; a Mermaid flowchart is drawn as HTML, other Mermaid is shown as source in a <details>."""
    tok = tokens[idx]
    lang = tok.info.strip().split()[0] if tok.info.strip() else ""
    code = escapeHtml(tok.content)
    if lang == "mermaid":
        flow = mermaid_flow(tok.content, "Diagram")
        if flow:
            env["flow"] = env.get("flow", 0) + 1
            return flow
        env["mermaid"] = env.get("mermaid", 0) + 1
        label = LABELS[env.get("lang", "en")]["mermaid"]
        return (f'<details class="mermaid-src"><summary>{label}</summary>'
                f'<pre><code class="language-mermaid">{code}</code></pre></details>\n')
    cls = f' class="language-{escapeHtml(lang)}"' if lang else ""
    return f"<pre><code{cls}>{code}</code></pre>\n"


def _heading_ids(toks: list[Token], i: int, seen: dict[str, int]) -> None:
    """Give a heading the id github.com would give it (duplicates get -1, -2 ...)."""
    text = "".join(c.content for c in toks[i + 1].children or [] if c.type in ("text", "code_inline", "image"))
    base = github_slug(text)
    n = seen.get(base, 0)
    seen[base] = n + 1
    toks[i].attrSet("id", base if n == 0 else f"{base}-{n}")


def _alert(toks: list[Token], i: int, lang: str) -> None:
    """Turn a GitHub alert (> [!NOTE] ...) into a styled blockquote with a title line."""
    inline = toks[i + 2]
    m = re.match(r"\[!(NOTE|TIP|IMPORTANT|WARNING|CAUTION)\][ \t]*\n?", inline.content, re.IGNORECASE)
    if not m:
        return
    kind = m.group(1).lower()
    toks[i].attrSet("class", f"alert alert-{kind}")
    inline.content = inline.content[m.end():]
    kids = inline.children or []
    if kids and kids[0].type == "text":
        kids[0].content = re.sub(r"^\[!\w+\][ \t]*", "", kids[0].content)
        if len(kids) > 1 and kids[1].type in ("softbreak", "hardbreak"):
            del kids[1]
    title = Token("html_block", "", 0)
    title.content = f'<p class="alert-title">{ALERT_TITLES.get(lang, {}).get(kind, kind.capitalize())}</p>\n'
    toks.insert(i + 1, title)


def _strip_lead_strong(inline: Token) -> str | None:
    """If an inline starts with **bold**, remove it (and one following space) and return its plain text."""
    kids = inline.children or []
    while kids and kids[0].type == "text" and not kids[0].content:      # markdown-it leaves an empty text first
        del kids[0]
    if len(kids) < 3 or kids[0].type != "strong_open":
        return None
    end = next((i for i, c in enumerate(kids) if c.type == "strong_close"), None)
    if end is None:
        return None
    text = "".join(c.content for c in kids[1:end] if c.type in ("text", "code_inline"))
    del kids[:end + 1]
    if kids and kids[0].type == "text":
        kids[0].content = kids[0].content.lstrip()
        if not kids[0].content:
            del kids[0]
    inline.content = re.sub(r"^\*\*.*?\*\*\s*", "", inline.content, count=1, flags=re.DOTALL)
    return text


def _html_block(content: str) -> Token:
    t = Token("html_block", "", 0)
    t.content = content
    return t


def _hints(toks: list[Token], lang: str) -> None:
    """`> **Hint.** text` under a problem becomes its own small reveal."""
    label = LABELS[lang]["hint"]
    i = 0
    while i < len(toks):
        t = toks[i]
        if (t.type == "blockquote_open" and t.level == 0 and i + 2 < len(toks) and toks[i + 1].type == "paragraph_open"
                and re.match(r"\*\*(?:Hint|Pista)[.:]?\*\*", toks[i + 2].content or "")):
            j = i + 1
            while toks[j].type != "blockquote_close" or toks[j].level != 0:
                j += 1
            _strip_lead_strong(toks[i + 2])
            if not (toks[i + 2].children or []):
                del toks[i + 1:i + 4]       # the whole first paragraph was only "Hint."
                j -= 3
            toks[j] = _html_block("</details>\n")
            toks[i] = _html_block(f'<details class="hint"><summary>{label}</summary>\n')
        i += 1


def _answers(toks: list[Token], lang: str) -> None:
    """Under `## Answers`, each paragraph that starts **N. Title.** opens its own <details> reveal."""
    L = LABELS[lang]
    start = end = None
    for i, t in enumerate(toks):
        if t.type == "heading_open" and t.tag == "h2" and i + 1 < len(toks) and re.match(
                r"(answers|respuestas)\b", toks[i + 1].content.strip(), re.IGNORECASE):
            start = i + 3
        elif t.type == "html_block" and t.content.lstrip().startswith("<details") and re.search(
                r"(?i)answers|respuestas", t.content) and start is None:
            start = i + 1       # the older layout: all answers inside one <details>
            for k in range(i + 1, len(toks)):
                if toks[k].type == "html_block" and toks[k].content.strip().startswith("</details>"):
                    end = k
                    break
    if start is None:
        return
    end = len(toks) if end is None else end
    starts = [i for i in range(start, end) if toks[i].type == "paragraph_open" and toks[i].level == 0
              and re.match(r"\*\*\d+\.", toks[i + 1].content or "")]
    if len(starts) < 2:
        return
    out: list[Token] = list(toks[:start])
    out.append(_html_block(f'<div class="answers-list" data-open="{html.escape(L["open_all"])}" '
                           f'data-close="{html.escape(L["close_all"])}">\n'))
    bounds = starts + [end]
    if starts[0] > start:
        out.extend(toks[start:starts[0]])
    for a, b in itertools.pairwise(bounds):
        inline = toks[a + 1]
        strong = _strip_lead_strong(inline) or ""
        m = re.match(r"(\d+)\.\s*(.*?)\.?\s*$", strong)
        n, title = (m.group(1), m.group(2)) if m else ("", strong)
        summary = f'<span class="a-label">{L["answer"]} {n}</span>' + (f" {html.escape(title)}" if title else "")
        out.append(_html_block(f'<details class="answer" id="answer-{n}"><summary>{summary}</summary>\n'))
        body = toks[a:b]
        if not (inline.children or []):
            body = toks[a + 3:b]            # the paragraph held only the number and title
        out.extend(body)
        out.append(_html_block("</details>\n"))
    out.append(_html_block("</div>\n"))
    out.extend(toks[end:])
    toks[:] = out


def _site_extras(state) -> None:
    """Core rule: heading ids, GitHub alerts and :emoji: shortcodes."""
    toks = state.tokens
    if state.env.get("sub") == "worksheet":
        _hints(toks, state.env.get("lang", "en"))
        _answers(toks, state.env.get("lang", "en"))
    seen: dict[str, int] = {}
    for i, t in enumerate(toks):
        if t.type == "heading_open" and i + 1 < len(toks):
            _heading_ids(toks, i, seen)
        elif t.type == "blockquote_open" and i + 2 < len(toks) and toks[i + 1].type == "paragraph_open":
            _alert(toks, i, state.env.get("lang", "en"))
        if t.type == "inline" and t.children:
            for c in t.children:
                if c.type == "text" and ":" in c.content:
                    c.content = re.sub(r":([a-z0-9_]+):", lambda m: EMOJI.get(m.group(1), m.group(0)), c.content)


def make_markdown() -> MarkdownIt:
    """A GitHub-like renderer: raw HTML, tables, strikethrough, autolinks, footnotes, task lists.

    Single newlines stay soft breaks, as on github.com for .md files.
    """
    md = MarkdownIt("commonmark", {"html": True, "linkify": True})
    md.enable(["table", "strikethrough", "linkify"])
    md.use(footnote_plugin).use(tasklists_plugin)
    md.add_render_rule("fence", _fence)
    md.core.ruler.push("site_extras", _site_extras)
    return md


# ------------------------------------------------------------------------- HTML post-passes


def _sub_balanced(s: str) -> bool:
    return s.count("<sub") == s.count("</sub>")


def mark_note_lines(body: str) -> str:
    """A paragraph that is one <sub>...</sub> ("Watch this part: ...") becomes a small note line."""
    def repl(m: re.Match) -> str:
        inner = m.group(1)
        return f'<p class="note">{inner}</p>' if _sub_balanced(inner) else m.group(0)
    return re.sub(r"<p><sub>((?:(?!</p>).)*)</sub></p>", repl, body, flags=re.DOTALL)


def mark_chapter_lists(body: str) -> str:
    """A list whose every item starts with a video timestamp link gets class="chapters"."""
    stamp = re.compile(r'<li><a href="https://youtu\.be/[^"]*[?&]t=\d+">\d+:\d\d')
    # Spanish sources put the timestamp and the title in one link: keep only the timestamp in the link
    body = re.sub(r'<li><a href="(https://youtu\.be/[^"]*[?&]t=\d+)">(\d+:\d\d) ([^<]+)</a>',
                  r'<li><a href="\1">\2</a> \3', body)

    def repl(m: re.Match) -> str:
        items = re.findall(r"<li>", m.group(1))
        if items and len(stamp.findall(m.group(1))) == len(items):
            return f'<ul class="chapters">{m.group(1)}</ul>'
        return m.group(0)
    return re.sub(r"<ul>((?:(?!<ul>).)*?)</ul>", repl, body, flags=re.DOTALL)


def badges_to_chips(body: str) -> str:
    """Remote images become text chips; live status badges are dropped; badge-only rows are marked."""
    body = re.sub(r"<source\b[^>]*\bsrcset=\"https?://[^\"]*\"[^>]*>\s*", "", body)
    status = r"<img\b[^>]*\bsrc=\"[^\"]*(?:" + STATUS_BADGE.pattern + r")[^\"]*\"[^>]*>"
    body = re.sub(r"<a\b[^>]*>\s*" + status + r"\s*</a>\s*", "", body)
    body = re.sub(status + r"\s*", "", body)

    def chip(m: re.Match) -> str:
        alt = re.search(r'\balt="([^"]*)"', m.group(0))
        text = alt.group(1) if alt and alt.group(1) else "image"
        return f'<span class="badge{" badge-wide" if len(text) > 26 else ""}">{text}</span>'
    body = re.sub(r"<img\b[^>]*?\bsrc=\"https?://[^\"]*\"[^>]*>", chip, body)

    def row(m: re.Match) -> str:
        rest = re.sub(r"<span class=\"badge[^\"]*\">[^<]*</span>|</?a\b[^>]*>|</?picture>|\s", "", m.group(2))
        return f'<p class="badges"{m.group(1)}>{m.group(2)}</p>' if not rest and "badge" in m.group(2) else m.group(0)
    return re.sub(r"<p((?: [^>]*)?)>((?:(?!</p>).)*)</p>", row, body, flags=re.DOTALL)


LINK_SEP = re.compile(r"\s+[·|]\s+")


def link_rows(body: str) -> str:
    """A paragraph that is only links separated by " · " or " | " (the README's link rows) becomes a row of pill
    chips: <p class="linkrow"><a>..</a><a>..</a></p>. A link that opens the row in bold is the primary one, and
    a short note after a link ("(12 minutes)") stays beside it. Prose paragraphs are left alone."""
    def row(m: re.Match) -> str:
        parts = [x.strip() for x in LINK_SEP.split(re.sub(r"\s+", " ", m.group(2)).strip())]
        pat = re.compile(r"(<a\b[^>]*>)((?:(?!</a>).)*)</a>(?: (\([^<>()]{1,24}\)))?", re.DOTALL)
        chips = []
        for x in parts:
            g = pat.fullmatch(x)
            if not g:
                return m.group(0)
            head, inner, note = g.groups()
            cls = ' class="primary"' if inner.startswith("<b>") else ""
            head = head[:-1] + cls + ">"
            chips.append(f'{head}{inner}{f" <small>{note}</small>" if note else ""}</a>')
        return f'<p class="linkrow"{m.group(1)}>{"".join(chips)}</p>' if len(chips) >= 2 else m.group(0)
    return re.sub(r"<p((?: [^>]*)?)>((?:(?!</p>).)*)</p>", row, body, flags=re.DOTALL)


def star_history_link(body: str, lang: str) -> str:
    """The star-history chart is a remote image that shows its alt text as a chip when it does not load:
    the site links to the chart instead."""
    text = "Star history chart on star-history.com" if lang == "en" else "Historial de estrellas en star-history.com"
    return re.sub(r'<a href="(https://star-history\.com[^"]*)">\s*<picture>.*?</picture>\s*</a>',
                  lambda m: f'<p><a href="{m.group(1)}">{text}</a></p>', body, flags=re.DOTALL)


def wrap_tables(body: str, hint: str = "") -> str:
    """Every table scrolls sideways inside its own box; site.js adds the swipe cue when it overflows."""
    body = re.sub(r"<table\b", f'<div class="table-wrap" data-hint="{html.escape(hint)}"><table', body)
    return body.replace("</table>", "</table></div>")


def mark_answers(body: str) -> str:
    """<details> whose summary mentions answers get class="answers" (printed on a new page)."""
    return re.sub(r"<details(?![^>]*\bclass=\"(?:answer|hint|deeper)\")([^>]*)>(\s*<summary[^>]*>(?:(?!</summary>).)*?(?:[Aa]nswer|[Rr]espuesta)"
                  r"(?:(?!</summary>).)*?</summary>)",
                  lambda m: f'<details class="answers"{m.group(1)}>{m.group(2)}', body, flags=re.DOTALL)


PLAIN_ICON = ('<svg class="plain-ico" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" '
              'stroke-linecap="round" stroke-linejoin="round" aria-hidden="true" focusable="false">'
              '<path d="M12 3a6 6 0 0 0-3.8 10.6c.9.7 1.3 1.5 1.3 2.4h5c0-.9.4-1.7 1.3-2.4A6 6 0 0 0 12 3z"/>'
              '<path d="M9.5 18.5h5M10.5 21h3"/></svg>')


def mark_plain_words(body: str) -> str:
    """A blockquote whose first paragraph starts <strong>In plain words.</strong> becomes blockquote.plain: a steel
    card with a lightbulb line icon (inline SVG, so it prints), for the same idea said without jargon. The label's full
    stop stays in the markdown (GitHub shows it) and in the HTML, in a span the stylesheet hides: an uppercase label
    reads better without it."""
    return re.sub(r"<blockquote>(\s*<p><strong>(?:In plain words|En palabras sencillas))\.(</strong>)",
                  lambda m: f'<blockquote class="plain">{PLAIN_ICON}{m.group(1)}<span class="plain-dot">.</span>{m.group(2)}', body)


def mark_notice(body: str) -> str:
    """<p><strong>What to notice:</strong> ...</p> (Spanish: Qué observar:) gets class="notice" (a gold rule on its left)."""
    return re.sub(r"<p>(<strong>(?:What to notice|Qué observar):</strong>)", r'<p class="notice">\1', body)


DEEPER_LEAD = re.compile(r"^\s*(?:going deeper|para profundizar)\b\s*[:.\u2013\u2014-]?\s*", re.IGNORECASE)


def mark_deeper(body: str, lang: str) -> str:
    """<details class="deeper"> (a "Going deeper" box for experienced readers) gets a summary of three parts: the label,
    the topic the author wrote (a leading "Going deeper:" is dropped, the label says it), and a small muted tag. A
    summary left empty is just the label. Closed on screen; site.js opens every <details> for print."""
    L = LABELS[lang]

    def repl(m: re.Match) -> str:
        topic = DEEPER_LEAD.sub("", m.group(3) or "").strip()
        t = f'<span class="deeper-t">{topic}</span>' if topic else ""
        return (f'<details class="deeper"{m.group(1)}><summary{m.group(2)}><span class="deeper-k">{L["deeper"]}</span>{t}'
                f'<span class="deeper-tag">{L["deeper_tag"]}</span></summary>')
    return re.sub(r'<details class="deeper"([^>]*)>\s*<summary([^>]*)>(.*?)</summary>', repl, body, flags=re.DOTALL)


NB_HEADS = {"en": ({"part", "step"}, "what it shows", "matches the video"),
            "es": ({"parte", "paso"}, "qué muestra", "coincide con el video")}
NB_TABLE = re.compile(r"<table>\s*<thead>\s*<tr>\s*(?:<th[^>]*>(?:(?!</th>).)*</th>\s*){3}</tr>\s*</thead>\s*<tbody>((?:(?!</tbody>).)*)</tbody>\s*</table>",
                      re.DOTALL)


def _chips(cell: str) -> list[str]:
    """The "Matches the video" values of a notebook part, split on " · ". A dot product also has " · " in it
    ("cat · mat = 1", "(W′W) · cat"): when a letter, or a closing bracket followed by a lowercase letter, sits on both
    sides of the dot, it is not a separator. "(1, 2), (3, 5) · N = 3" stays two chips."""
    parts = re.split(r" · ", cell.strip())
    out = [parts[0]]
    for nxt in parts[1:]:
        left = re.sub(r"<[^>]+>", "", out[-1]).rstrip()[-1:]
        right = re.sub(r"<[^>]+>", "", nxt).lstrip()[:1]
        join = (right.isascii() and right.isalpha()
                and (left.isalpha() or (left in "\u2032')" and right.islower())))
        if join:
            out[-1] += " · " + nxt            # one value: a dot product
        else:
            out.append(nxt)
    return [c for c in out if c.strip()]


def notebook_cards(body: str, lang: str) -> str:
    """The "Run the notebook" table (Part | What it shows | Matches the video, or its Spanish twin) becomes a row of
    numbered cards: the part number, what it shows, and each value it matches as a small chip. The markdown keeps the
    table, so GitHub shows it; every word and number is still on the page. Any other table is left alone."""
    first, what, match = NB_HEADS[lang]

    def repl(m: re.Match) -> str:
        heads = [re.sub(r"<[^>]+>", "", h).strip() for h in re.findall(r"<th[^>]*>(.*?)</th>", m.group(0), flags=re.DOTALL)]
        rows = [re.findall(r"<td[^>]*>(.*?)</td>", r, flags=re.DOTALL) for r in re.findall(r"<tr>(.*?)</tr>", m.group(1), flags=re.DOTALL)]
        if (len(heads) != 3 or heads[0].lower() not in first or heads[1].lower() != what or heads[2].lower() != match
                or not rows or any(len(r) != 3 for r in rows)):
            return m.group(0)
        cards = []
        for part, shows, vals in rows:
            chips = "".join(f"<li>{c}</li>" for c in _chips(vals))
            cards.append(
                f'<li class="nb-card"><div class="nb-part"><span class="nb-k">{heads[0]}</span> <span class="nb-n">{part.strip()}</span></div>'
                f'<div class="nb-what"><span class="nb-k">{heads[1]}</span> <span class="nb-t">{shows.strip()}</span></div>'
                f'<div class="nb-match"><span class="nb-k">{heads[2]}</span><ul class="nb-chips">{chips}</ul></div></li>')
        return f'<ol class="nb-cards">{"".join(cards)}</ol>'
    return NB_TABLE.sub(repl, body)


def add_heading_anchors(body: str, label: str) -> str:
    return re.sub(r"(<h[1-4] id=\"([^\"]+)\">)(.*?)(</h[1-4]>)",
                  lambda m: f'{m.group(1)}{m.group(3)}<a class="heading-anchor" href="#{m.group(2)}" '
                            f'aria-label="{label}">#</a>{m.group(4)}',
                  body, flags=re.DOTALL)


def mark_facts(body: str) -> str:
    """The "Length / Part / Math / Code" line of an episode page becomes a row of small stat blocks."""
    def repl(m: re.Match) -> str:
        line = m.group(1)
        if not line.startswith(tuple(f"<strong>{k}:</strong>" for k in ("Length", "Duración"))):
            return m.group(0)
        out = []
        for it in re.split(r" · (?=<strong>)", line):
            mm = re.match(r"<strong>([^<]+?):</strong>\s*(.*)$", it, re.DOTALL)
            if not mm:
                return m.group(0)
            out.append(f'<li><span class="k">{mm.group(1)}</span><span class="v">{mm.group(2).strip()}</span></li>')
        return f'<ul class="facts">{"".join(out)}</ul>'
    return re.sub(r"<p>(<strong>[^\n]*?)</p>", repl, body)


NUMERIC = re.compile(r"[+\-−]?\d[\d,]*(?:\.\d+)?(?:[eE][+\-−]?\d+)?\s*%?")


def mark_numeric_columns(body: str) -> str:
    """A table column whose body cells are all plain numbers gets class="num" (right-aligned, tabular figures)."""
    def table(m: re.Match) -> str:
        t = m.group(0)
        grid = [re.findall(r"<(t[hd])((?: [^>]*)?)>(.*?)</\1>", r, flags=re.DOTALL)
                for r in re.findall(r"<tr>(.*?)</tr>", t, flags=re.DOTALL)]
        body_rows = [r for r in grid if r and all(c[0] == "td" for c in r)]
        if len(body_rows) < 2 or len({len(r) for r in grid}) != 1 or any(
                "width=" in c[1] or "valign=" in c[1] for r in grid for c in r):
            return t
        ncol = len(grid[0])
        num = {c for c in range(ncol)
               if all(NUMERIC.fullmatch(re.sub(r"<[^>]+>|&[a-z]+;", "", r[c][2]).strip()) for r in body_rows)
               and not any("style=" in r[c][1] for r in grid)}
        if not num:
            return t
        count = itertools.count()

        def cell(mm: re.Match) -> str:
            return f'<{mm.group(1)} class="num"{mm.group(2)}>' if next(count) % ncol in num else mm.group(0)
        return re.sub(r"<(t[hd])((?: [^>]*)?)>", cell, t)
    return re.sub(r"<table\b.*?</table>", table, body, flags=re.DOTALL)


def mark_problems(body: str) -> str:
    """Worksheet problems ("1. Title.") are paragraphs that start with a bold number: give them a class for spacing."""
    return re.sub(r"<p>(<strong>\d+\. )", r'<p class="problem">\1', body)


SECTION_TAGS = re.compile(r"<(/?)(details|div|blockquote|table|ul|ol)\b[^>]*>|<h2\b")


def sectionize(body: str) -> str:
    """Wrap the text under each top-level <h2> in <section class="sec">, so the style sheet can draw it as a card.

    Whatever comes before the first <h2> stays as it is. A page whose tags do not balance is left alone.
    """
    depth, cuts = 0, []
    for m in SECTION_TAGS.finditer(body):
        if m.group(0).startswith("<h2"):
            if depth == 0:
                cuts.append(m.start())
        elif m.group(1):
            depth -= 1
        else:
            depth += 1
    if depth != 0 or not cuts:
        return body
    bounds = cuts + [len(body)]
    lead = re.sub(r"<hr\s*/?>\s*$", "", body[:cuts[0]])      # a rule right above the first card is only noise
    parts = [lead] + [f'<section class="sec">{body[a:b].rstrip()}</section>\n' for a, b in itertools.pairwise(bounds)]
    return "".join(parts)


# ---- figure hook ---------------------------------------------------------------------------------------------
# A framed figure with a caption (style: .fig in tools/site/style.css). A later step can add figures in two ways:
#   1. put  <!--figure: path/to/file.svg | Caption text | Alt text-->  on its own line in a markdown source;
#      the path is relative to that markdown file (like any other link) and the file is copied to the site;
#   2. override Site.insert_figures(page, body) to place figures by page and episode number.
FIGURE_MARK = re.compile(r"<!--\s*figure:\s*([^|>]+?)\s*\|\s*([^|>]*?)\s*(?:\|\s*([^>]*?)\s*)?-->")


def figure_html(src: str, caption: str, alt: str = "") -> str:
    """<figure class="fig"> with the image (src is a site URL) and an optional caption."""
    cap = f"<figcaption>{html.escape(caption)}</figcaption>" if caption else ""
    return (f'<figure class="fig"><img loading="lazy" decoding="async" src="{html.escape(src)}" '
            f'alt="{html.escape(alt or caption)}">{cap}</figure>')


SKIP_INTRO = ("back to", "volver", "practice", "práctica", "play with it", "juega", "length", "duración", "en español",
              "in english", "you need", "necesitas", "watch", "mira", "how this episode teaches", "what to notice",
              "video en", "qué observar")


def describe(body: str, lang: str) -> str:
    """Meta description: the intro paragraph (or "The idea to keep"), at most 200 characters.

    Skips the lines that open an episode page but say nothing about it (Length, Practice and review, Play with
    it, language links), quoted notes, paragraphs that are only an image or a badge, and the figures and procedure
    strip that insert_figures adds (their text is drawing labels, not prose).
    """
    body = re.sub(r"<(blockquote|details|table|figure|svg)\b.*?</\1>", "", body, flags=re.DOTALL)
    body = re.sub(r'<div class="proc">.*?</ol></div>', "", body, flags=re.DOTALL)   # the procedure strip of a summary page
    texts = []
    for p in re.findall(r"<p[^>]*>(.*?)</p>", body, re.DOTALL):
        t = re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", "", p))).strip().lstrip("▶ ")
        if len(t) >= 70 and not t.lower().startswith(SKIP_INTRO):
            texts.append(t)
    t = next((t for t in texts if not t.lower().startswith(("the idea to keep", "la idea para quedarte"))), None) \
        or next(iter(texts), None)
    if t is None:
        return LABELS[lang]["desc"]
    if len(t) <= 200:
        return t
    end = t[:200].rfind(". ")  # end on a whole sentence when one fits, else on a word
    return t[:end + 1] if end >= 100 else t[:198].rsplit(" ", 1)[0].rstrip(",;:.") + "…"


GIF_IMG = re.compile(r"<img\b([^>]*?)\bsrc=\"([^\"]+\.mp4)\"([^>]*)>")
YT_THUMB = re.compile(r'(?:<p>)?<a href="https://youtu\.be/([\w-]+)"><img ([^>]*)></a>(?:</p>)?')


def gifs_to_video(body: str) -> str:
    """An <img> whose file was converted from a GIF (now .mp4) becomes a silent looping <video>."""
    def repl(m: re.Match) -> str:
        attrs = m.group(1) + m.group(3)
        alt = re.search(r'\balt="([^"]*)"', attrs)
        width = re.search(r'\bwidth="([^"]*)"', attrs)
        mp4 = m.group(2)
        label = f' role="img" aria-label="{alt.group(1)}"' if alt else ""
        w = f' width="{width.group(1)}"' if width else ""
        return (f'<video class="clip" autoplay loop muted playsinline preload="metadata"{w}{label} '
                f'poster="{mp4[:-4]}.jpg"><source src="{mp4[:-4]}.webm" type="video/webm">'
                f'<source src="{mp4}" type="video/mp4"></video>')
    return GIF_IMG.sub(repl, body)


def youtube_facade(body: str, play: str, note: str) -> str:
    """The episode page's thumbnail link becomes a click-to-load player (youtube-nocookie, see site.js)."""
    def repl(m: re.Match) -> str:
        vid, img = m.group(1), re.sub(r'\s(?:width|height)="[^"]*"', "", m.group(2))
        return (f'<div class="yt-facade" data-yt="{vid}" data-note="{html.escape(note)}">'
                f'<a class="yt-link" href="https://youtu.be/{vid}"><img {img}>'
                f'<span class="yt-play" aria-hidden="true"></span><span class="yt-label">{html.escape(play)}</span></a></div>')
    return YT_THUMB.sub(repl, body, count=1)


PG_SHOT = re.compile(r'(?:<p>)?(<a href="[^"]*/playground\.html"><img [^>]*\bsrc="[^"]*/playground\.jpg"[^>]*></a>)(?:</p>)?')


def frame_playground_shot(body: str) -> str:
    """The playground screenshot on an episode page sits in the same bordered, centred frame as the figures."""
    return PG_SHOT.sub(lambda m: f'<figure class="fig fig-shot">{m.group(1)}</figure>', body, count=1)


# -------------------------------------------------------------------------------- the site


class Site:
    """Discovers the pages, renders them, writes _site/ and checks every internal link."""

    def __init__(self, base: str, site_url: str, out: Path):
        self.base = base
        self.site_url = site_url
        self.out = out
        self.pages: list[Page] = []
        self.url_map: dict[str, str] = {}     # repo path of a markdown source -> page url
        self.file_map: dict[str, str] = {}    # repo path of a copied file -> path in _site
        self.dir_map: dict[str, str] = {}     # repo path of a folder -> page url or folder in _site
        self.series: dict[str, dict[int, dict[str, Page]]] = {"en": {}, "es": {}}
        self.alternates: dict[str, tuple[str, str]] = {}   # page url -> (english url, spanish url)
        self.html_alternates: dict[str, tuple[str, str]] = {}   # copied hub page (path in _site) -> (english, spanish)
        self.errors: list[str] = []
        self.copied = 0
        self.has_interactive = False
        self.html_assets: list[tuple[str, int | None]] = []   # copied .html files to complete: (path in _site, episode)
        self.converted = {"png": 0, "gif": 0}
        self.fig_stats: Counter = Counter()      # handout figures placed, by "page kind:variant"
        self.ffmpeg = shutil.which("ffmpeg")

    # ---- discovery
    def add(self, page: Page) -> Page:
        self.pages.append(page)
        if page.src:
            self.url_map[page.src] = page.url
        return page

    def page_at(self, url: str) -> Page | None:
        return next((p for p in self.pages if p.url == url), None)

    def discover(self) -> None:
        if (ROOT / "README.md").exists():
            self.add(Page("README.md", "", "home"))
            self.dir_map[""] = ""
        if (ROOT / "course/README.md").exists():
            self.add(Page("course/README.md", "course/", "course"))
            self.dir_map["course"] = "course/"
        for md in sorted((ROOT / "docs").glob("*.md")):
            # review sheets use the worksheet format: hints and answers become separate reveals
            self.add(Page(md.relative_to(ROOT).as_posix(), f"{slugify(md.stem)}/", "doc", sub="worksheet" if md.stem.startswith("review-part-") else ""))
        if (ROOT / "docs/assets").is_dir():
            self.dir_map["docs/assets"] = "assets/"
            self.copy_tree(ROOT / "docs/assets", "assets")
        inter = ROOT / "docs/interactive"
        if inter.is_dir() and any(inter.iterdir()):
            self.has_interactive = True
            self.dir_map["docs/interactive"] = "interactive/"
            self.copy_tree(inter, "interactive")
        for d in sorted(ROOT.iterdir()):
            m = EPISODE_DIR.match(d.name)
            if d.is_dir() and m:
                self.discover_episode(d, int(m.group(1)), "en", f"episodes/{int(m.group(1)):02d}/")
        if (ROOT / "es").is_dir():
            self.discover_es(ROOT / "es")
        self.pair_languages()

    def discover_episode(self, folder: Path, ep: int, lang: str, url: str) -> None:
        r = folder.relative_to(ROOT).as_posix()
        self.dir_map[r] = url
        subs: dict[str, Page] = {}
        for name, sub in [("README", "")] + list(SUB_NAMES.items()):
            if (folder / f"{name}.md").exists():
                page = Page(f"{r}/{name}.md", url + (f"{sub}/" if sub else ""), "episode" if lang == "en" else "es",
                            lang, ep, sub)
                subs[sub] = self.add(page)
        if "" in subs:
            self.series[lang][ep] = subs
        for f in sorted(folder.rglob("*")):
            rf = f.relative_to(folder).as_posix()
            top = rf.split("/")[0]
            media = f.suffix.lower() in COPY_EXT and ("/" not in rf or top in ("transcript", "transcripcion"))
            if f.is_file() and (media or rf == "playground.html"):   # playground.html: the episode's playground
                self.copy_file(f, url + rf, ep if rf == "playground.html" and lang == "en" else None)

    @staticmethod
    def docs_pages(lang: str) -> dict[str, str]:
        """Translated docs pages: {repo path of the translation: repo path of the English page} (tools/i18n/<lang>.json)."""
        return {t: en for en, t in i18n.shared(lang).get("docs_pages", {}).items()}

    def discover_es(self, es: Path) -> None:
        """Spanish edition: es/README.md, es/*.md and one folder per translated episode. A translated docs page takes the
        role of its English page: the syllabus is kind "course" (sidebar), a review sheet is a worksheet with its kit."""
        for d in sorted(es.iterdir()):
            m = ES_EPISODE_DIR.match(d.name)
            if d.is_dir() and m:
                self.discover_episode(d, int(m.group(1)), "es", f"es/{int(m.group(1)):02d}/")
        of = self.docs_pages("es")
        for f in sorted(es.iterdir()):
            if f.is_file() and f.suffix == ".md" and not f.name.startswith((".", "_")):
                url = "es/" if f.name == "README.md" else f"es/{slugify(f.stem)}/"
                rel = f.relative_to(ROOT).as_posix()
                en = of.get(rel, "")
                review = Path(en).stem.startswith("review-part-")
                self.add(Page(rel, url, "course" if en == "course/README.md" else "es", "es",
                              sub="worksheet" if review else "", kit=Path(en).stem if review else ""))
        if self.page_at("es/"):
            self.dir_map["es"] = "es/"
        # translated hub pages (tools/i18n/es.json "hub_pages"): their folder is copied as it is, at the same path
        for d in sorted({posixpath.dirname(t) for t in self.hub_pages("es").values()}):
            if (ROOT / d).is_dir():
                self.dir_map[d] = d + "/"
                self.copy_tree(ROOT / d, d)

    @staticmethod
    def hub_pages(lang: str) -> dict[str, str]:
        """Translated playground hub pages: {repo path of the English page: repo path of the translation}."""
        return i18n.shared(lang).get("hub_pages", {})

    @staticmethod
    def asset_url(out_rel: str) -> str:
        """The address of a copied HTML file: its folder for an index.html, else the file itself."""
        return out_rel[:-len("index.html")] if out_rel.endswith("/index.html") else out_rel

    def hub_url(self, lang: str) -> str:
        """The playground hub in `lang`: the translated hub when it was copied, else the English one."""
        t = self.hub_pages(lang).get("docs/interactive/index.html") if lang != "en" else None
        return self.asset_url(self.file_map[t]) if t in self.file_map else "interactive/"

    def pair_languages(self) -> None:
        """English and Spanish versions of the same page link to each other (hreflang, language switch): the episode
        page and each of its worksheet, summary and brief that exists in both languages."""
        pairs = [("", "es/")]
        pairs += [(self.url_map[en], self.url_map[es]) for es, en in self.docs_pages("es").items()
                  if en in self.url_map and es in self.url_map]
        if self.has_practice("en") and self.has_practice("es"):
            pairs.append((LABELS["en"]["practice_url"], LABELS["es"]["practice_url"]))
        pairs += [(en[sub].url, self.series["es"][n][sub].url) for n, en in self.series["en"].items()
                  if n in self.series["es"] for sub in en if sub in self.series["es"][n]]
        practice = {LABELS[lang]["practice_url"] for lang in LABELS}
        for en, es in pairs:
            if {en, es} <= practice or (self.page_at(en) and self.page_at(es)):
                self.alternates[en] = self.alternates[es] = (en, es)
        for en, es in self.hub_pages("es").items():   # the hub pages: copied HTML, paired in complete_html_assets
            if en in self.file_map and es in self.file_map:
                pair = (self.file_map[en], self.file_map[es])
                self.html_alternates[pair[0]] = self.html_alternates[pair[1]] = pair

    def copy_file(self, src: Path, out_rel: str, ep: int | None = None) -> None:
        dest = self.out / out_rel
        dest.parent.mkdir(parents=True, exist_ok=True)
        suffix = src.suffix.lower()
        if suffix == ".png" and self.to_jpeg(src, dest.with_suffix(".jpg")):
            out_rel = out_rel[:-4] + ".jpg"
        elif suffix == ".gif" and self.to_video(src, dest.with_suffix("")):
            out_rel = out_rel[:-4] + ".mp4"
        else:
            shutil.copyfile(src, dest)
        if suffix == ".html":
            self.html_assets.append((out_rel, ep))
        self.file_map[src.relative_to(ROOT).as_posix()] = out_rel
        self.copied += 1

    # ---- lighter media for the site (the repository keeps the originals)
    @staticmethod
    def cached(src: Path, tag: str, make) -> Path | None:
        """Run make(path) once per (source bytes, tag); later builds reuse the result from the temp folder."""
        import hashlib
        import tempfile
        key = hashlib.sha1(src.read_bytes() + tag.encode()).hexdigest()[:20]
        folder = Path(tempfile.gettempdir()) / "how-llms-work-site-cache"
        folder.mkdir(exist_ok=True)
        out = folder / f"{key}{tag[tag.index('.'):]}" if "." in tag else folder / key
        if not out.exists():
            tmp = out.with_name("part-" + out.name)
            if not make(tmp) or not tmp.exists():
                tmp.unlink(missing_ok=True)
                return None
            tmp.replace(out)
        return out

    def to_jpeg(self, src: Path, dest: Path) -> bool:
        """PNG screenshots and thumbnails as JPEG, at most 1280 px wide; only when that is smaller."""
        if Image is None:
            return False

        def make(path: Path) -> bool:
            with Image.open(src) as im:
                if im.mode in ("RGBA", "LA", "P") and "transparency" in im.info or (
                        im.mode in ("RGBA", "LA") and im.getchannel("A").getextrema()[0] < 255):
                    return False        # real transparency: keep the PNG
                im = im.convert("RGB")
                if im.width > 1280:
                    im = im.resize((1280, round(im.height * 1280 / im.width)), Image.LANCZOS)
                im.save(path, "JPEG", quality=84, optimize=True, progressive=True)
            return path.stat().st_size < src.stat().st_size * 0.8
        out = self.cached(src, "jpeg-v1.jpg", make)
        if out is None:
            return False
        shutil.copyfile(out, dest)
        self.converted["png"] += 1
        return True

    def to_video(self, src: Path, stem: Path) -> bool:
        """A GIF as MP4 + WebM loops and a JPEG poster (same base name); False if ffmpeg cannot do it."""
        if not self.ffmpeg:
            return False
        base = [self.ffmpeg, "-y", "-v", "error", "-i", str(src), "-an", "-map_metadata", "-1", "-fflags", "+bitexact"]
        scale = "scale=trunc(iw/2)*2:trunc(ih/2)*2:flags=lanczos"

        def run(extra: list[str]):
            def make(path: Path) -> bool:
                return subprocess.run(base + extra + [str(path)], capture_output=True, check=False).returncode == 0
            return make
        parts = {
            ".mp4": ["-vf", scale, "-c:v", "libx264", "-preset", "slow", "-crf", "22", "-pix_fmt", "yuv420p",
                     "-movflags", "+faststart", "-flags:v", "+bitexact"],
            ".webm": ["-vf", scale, "-c:v", "libvpx-vp9", "-crf", "34", "-b:v", "0", "-pix_fmt", "yuv420p",
                      "-deadline", "good", "-cpu-used", "2"],
            ".jpg": ["-vf", scale, "-frames:v", "1", "-q:v", "3"],
        }
        made = {ext: self.cached(src, f"ffmpeg-v1{ext}", run(args)) for ext, args in parts.items()}
        if not all(made.values()):
            return False
        for ext, f in made.items():
            shutil.copyfile(f, stem.with_suffix(ext))
        self.converted["gif"] += 1
        return True

    def copy_tree(self, src: Path, out_rel: str) -> None:
        for f in sorted(src.rglob("*")):
            if f.is_file() and not f.name.startswith(".") and not SKIP_DIRS.intersection(f.relative_to(src).parts):
                self.copy_file(f, f"{out_rel}/{f.relative_to(src).as_posix()}")

    # ---- links
    def href(self, path: str) -> str:
        return self.base + quote(path, safe="/#?=&%:@,;+")

    def rewrite_link(self, href: str, page: Page, colab: set[str]) -> str:
        """Map a link found in a markdown page to its URL on the site (or on GitHub/Colab)."""
        href = html.unescape(href)
        for own in dict.fromkeys((self.site_url, SITE_URL)):
            if href.startswith(own):
                return html.escape(self.base + href[len(own):])
        if not href or href.startswith(("#", "//")) or SCHEME.match(href):
            return html.escape(href)
        parts = urlsplit(href)
        path = unquote(parts.path)
        if not path:
            return html.escape(href)
        frag = f"#{parts.fragment}" if parts.fragment else ""
        query = f"?{parts.query}" if parts.query else ""
        src_dir = posixpath.dirname(page.src or "")
        rel = path.lstrip("/") if path.startswith("/") else posixpath.normpath(posixpath.join(src_dir, path))
        rel = "" if rel.rstrip("/") == "." else rel.rstrip("/")
        if rel.startswith(".."):
            self.errors.append(f"{page.src}: link leaves the repository: {href}")
            return html.escape(href)
        for table, extra in ((self.url_map, frag), (self.file_map, query + frag), (self.dir_map, frag)):
            if rel in table:
                return html.escape(self.href(table[rel]) + extra)
        target = ROOT / rel
        if not target.exists():
            self.errors.append(f"{page.src}: link to a path that is not in the repository: {href}")
        if rel.endswith(".ipynb") and rel in colab:
            return html.escape(f"https://colab.research.google.com/github/{REPO}/blob/{BRANCH}/{quote(rel)}")
        kind = "tree" if target.is_dir() else "blob"
        return html.escape(f"{GITHUB}/{kind}/{BRANCH}/{quote(rel)}{query}{frag}")

    # ---- rendering
    def render_page(self, page: Page) -> None:
        text = (ROOT / page.src).read_text(encoding="utf-8")
        text = re.sub(r"\A---\n.*?\n---\n", "", text, flags=re.DOTALL)
        env: dict = {"lang": page.lang, "sub": page.sub}
        body = make_markdown().render(text, env)
        m = re.search(r"<h1[^>]*>(.*?)</h1>", body, re.DOTALL)
        page.title = html.unescape(re.sub(r"<[^>]+>", "", m.group(1))).strip() if m else COURSE
        if not m:       # the README opens with the banner image: give the page a heading for screen readers and search
            body = f'<h1 class="sr-only">{html.escape(COURSE_FULL if page.lang == "en" else LABELS["es"]["desc"].split(":")[0])}</h1>\n' + body
        page.noindex = page.src in NOINDEX_SRC
        if page.kind in ("episode", "es") and page.sub == "" and page.ep is not None:
            yt = re.search(r"https://youtu\.be/([\w-]+)", text)
            length = re.search(r"\*\*(?:Length|Duración):\*\*\s*(?:(\d+):)?(\d+):(\d\d)", text)
            page.yt = yt.group(1) if yt else ""
            if length:
                page.duration = int(length.group(1) or 0) * 3600 + int(length.group(2)) * 60 + int(length.group(3))
        colab = {unquote(x) for x in re.findall(
            r"colab\.research\.google\.com/github/" + re.escape(REPO) + r"/blob/[^/]+/([^\s)\"'#]+\.ipynb)", text)}
        body = re.sub(r"""\b(href|src)=("([^"]*)"|'([^']*)')""",
                      lambda mm: f'{mm.group(1)}="{self.rewrite_link(mm.group(3) if mm.group(3) is not None else mm.group(4), page, colab)}"',
                      body)
        body = badges_to_chips(star_history_link(body, page.lang))
        if page.kind == "home" or page.url == "es/":
            body = link_rows(body)
        body = re.sub(r"<img\b(?![^>]*\bloading=)", '<img loading="lazy" decoding="async"', body)
        body = gifs_to_video(body)
        L = LABELS[page.lang]
        if page.kind in ("episode", "es") and page.sub == "":
            body = notebook_cards(body, page.lang)
        body = wrap_tables(body, L["swipe"])
        for step in (mark_answers, mark_note_lines, mark_chapter_lists, mark_numeric_columns, mark_plain_words, mark_notice):
            body = step(body)
        body = mark_deeper(body, page.lang)
        if page.kind in ("episode", "es") and page.sub == "":
            body = mark_facts(body)
        if page.sub == "worksheet":
            body = mark_problems(body)
        if page.yt:
            body = youtube_facade(body, L["play"], L["play_note"])
        if page.kind in ("episode", "es") and page.sub == "":
            body = frame_playground_shot(body)
        body = self.insert_figures(page, body)
        if page.kind in ("episode", "es") and page.sub == "" and page.ep is not None:      # "Episode 5" gets the gradient
            body = re.sub(r"(<h1[^>]*>)((?:Episode|Episodio) \d+)\s(·)", r"\1<em>\2</em>&nbsp;\3", body, count=1)
        page.html = add_heading_anchors(body, LABELS[page.lang]["anchor"])
        if env.get("mermaid"):
            print(f"  note: {page.src}: {env['mermaid']} mermaid block(s) shown as source", file=sys.stderr)
        page.description = describe(body, page.lang)

    def insert_figures(self, page: Page, body: str) -> str:
        """Hook for figures. Replaces each <!--figure: file.svg | caption | alt--> comment of a markdown source with a
        <figure class="fig"> (see figure_html). Override or extend this to place figures by page and episode number
        (for example from tools/handout-kit/figures/epNN/svg/); the .fig style lives in tools/site/style.css."""
        def repl(m: re.Match) -> str:
            colab: set[str] = set()
            url = self.rewrite_link(m.group(1), page, colab)
            return figure_html(html.unescape(url), m.group(2), m.group(3) or "")
        body = FIGURE_MARK.sub(repl, body)
        # The handout figures (tools/site_figures.py): worksheets and review sheets, summaries and episode overviews.
        # A Spanish episode gets them when tools/i18n has its string table (the same drawings, with Spanish words).
        translated = (page.lang != "en" and page.kind == "es" and (page.ep is not None or page.kit != "")
                      and i18n.has_episode(site_figures.kit_key(page), page.lang))
        if page.src and ((page.lang == "en" and (page.kind == "episode" or (page.kind == "doc" and page.sub == "worksheet")))
                         or translated):
            md = make_markdown()
            body = site_figures.place_figures(site_figures.kit_key(page), page.sub, body, LABELS[page.lang],
                                              md.renderInline, self.fig_stats, self.errors, page.lang)
        return body

    def page_title(self, page: Page) -> str:
        if page.kind == "home" and page.lang == "en":
            return HOME_TITLE
        name = SITE_NAME[page.lang]
        t = page.title or name
        return t if t.startswith((COURSE, name)) else f"{t} | {name}"

    @staticmethod
    def ep_title(page: Page) -> str:
        t = re.sub(r"^(Episode|Episodio)\s+\d+\s*[·:\-–]\s*", "", page.title).strip()
        return t or page.title

    def home_of(self, lang: str) -> str:
        return "es/" if lang == "es" and self.page_at("es/") else ""

    def switch_target(self, page: Page) -> str:
        """The same page in the other language when it exists, else the other language's home."""
        if page.url in self.alternates:
            en, es = self.alternates[page.url]
            return es if page.lang == "en" else en
        return self.home_of("es") if page.lang == "en" else ""

    def nav_html(self, page: Page) -> str:
        L = LABELS[page.lang]
        in_handout = page.sub in HANDOUTS
        if page.lang == "en":
            items = [(L["Episodes"], "course/#episodes", page.kind in ("episode", "course"))]   # an episode's worksheet, summary and brief tabs stay under Episodes
            if self.page_at("start-where-you-are/"):
                items.append((L["Start"], "start-where-you-are/", page.url == "start-where-you-are/"))
            items.append((L["Glossary"], "glossary/", page.url == "glossary/"))
            if self.has_practice():
                items.append((L["Practice"], "practice/", page.url == "practice/" or (in_handout and page.kind != "episode")))   # the review sheets belong to Practice
        else:
            # the Spanish counterparts of the English items, when they exist (tools/i18n/es.json "docs_pages")
            course, start = self.translation("course/", page.lang), self.translation("start-where-you-are/", page.lang)
            first = f"{course}#episodios" if course else self.first_ep_url(page.lang)
            items = [(L["Episodes"], first, page.ep is not None or (bool(course) and page.url == course))] if first else []
            if start:
                items.append((L["Start"], start, page.url == start))
            if self.page_at("es/glosario/"):
                items.append((L["Glossary"], "es/glosario/", page.url == "es/glosario/"))
            if self.has_practice(page.lang):
                items.append((L["Practice"], L["practice_url"], page.url == L["practice_url"] or (in_handout and page.ep is None)))
        if self.has_interactive:
            items.append((L["Playgrounds"], self.hub_url(page.lang), False))
        if self.page_at("es/"):
            lang = "es" if page.lang == "en" else "en"
            items.append((L["switch"], self.switch_target(page), False, lang))
        out = []
        for item in items:
            name, url, cur = item[:3]
            attrs = ' aria-current="page"' if cur else ""
            if len(item) > 3:
                attrs += f' hreflang="{LANG_TAG[item[3]]}" lang="{LANG_TAG[item[3]]}"'
            out.append(f'<a href="{self.href(url)}"{attrs}>{html.escape(name)}</a>')
        out.append(f'<a href="{DISCUSSIONS}">{L["Discussions"]}</a>')
        out.append(f'<a href="{GITHUB}">GitHub</a>')
        return "".join(out)

    def translation(self, en_url: str, lang: str) -> str:
        """The url of the page in `lang` that translates the English page at en_url, or "" when there is none."""
        pair = self.alternates.get(en_url)
        return pair[1] if pair and pair[0] == en_url and lang == "es" else ""

    def first_ep_url(self, lang: str) -> str:
        eps = self.series[lang]
        return eps[min(eps)][""].url if eps else ""

    def has_practice(self, lang: str = "en") -> bool:
        return any(p.sub in HANDOUTS for p in self.pages if p.lang == lang)

    def eplist_html(self, page: Page) -> str:
        L = LABELS[page.lang]
        eps = self.series[page.lang]
        if not eps:
            return ""
        out = ['<div class="eplist">']
        last = None
        for n in sorted(eps):
            part = next((r for a, b, r in PARTS if a <= n <= b), "")
            if part != last:
                out.append(("</ul>" if last is not None else "") + f'<h2>{L["Part"]} {part}</h2><ul>')
                last = part
            pg = eps[n][""]
            cur = ' aria-current="page"' if page.ep == n else ""
            out.append(f'<li><a href="{self.href(pg.url)}"{cur}><span class="n">{n}</span>'
                       f'<span>{html.escape(self.ep_title(pg))}</span></a></li>')
        out.append("</ul></div>")
        return "".join(out)

    def pdf_url(self, page: Page) -> str | None:
        """Site path of the printable PDF next to a worksheet or summary, when it has been built."""
        return self.file_map.get(page.src[:-3] + ".pdf") if page.src else None

    def tabs_html(self, page: Page) -> str:
        """Overview / Worksheet / Summary / Research brief tabs, then the printable PDFs."""
        subs = self.series[page.lang].get(page.ep, {}) if page.ep is not None else {}
        if len(subs) < 2:
            return ""
        L = LABELS[page.lang]
        out = ['<nav aria-label="' + html.escape(page.title) + '"><ul class="tabs">']
        for key in ["", "worksheet", "summary", "brief"]:
            if key in subs:
                cur = ' aria-current="page"' if page.sub == key else ""
                out.append(f'<li><a href="{self.href(subs[key].url)}"{cur}>{html.escape(L[key] if key else L["Overview"])}</a></li>')
        out.append("</ul></nav>")
        pdfs = [(L[k], self.pdf_url(subs[k])) for k in HANDOUTS if k in subs and self.pdf_url(subs[k])]
        if pdfs and page.sub in ("",) + HANDOUTS:
            links = " ".join(f'<a href="{self.href(u)}">{html.escape(n)} ({L["pdf"]})</a>' for n, u in pdfs)
            out.append(f'<p class="handouts"><span class="lbl">{L["print"]}:</span> {links}</p>')
        return "".join(out)

    def prevnext_html(self, page: Page) -> str:
        eps = self.series[page.lang]
        if page.ep is None or page.sub != "" or page.ep not in eps:
            return ""
        order = sorted(eps)
        i = order.index(page.ep)
        L = LABELS[page.lang]
        bits = []
        if i > 0:
            p = eps[order[i - 1]][""]
            bits.append(f'<a class="prev" href="{self.href(p.url)}" rel="prev"><small>&larr; {L["prev"]}</small>{html.escape(p.title)}</a>')
        if i + 1 < len(order):
            p = eps[order[i + 1]][""]
            bits.append(f'<a class="next" href="{self.href(p.url)}" rel="next"><small>{L["next"]} &rarr;</small>{html.escape(p.title)}</a>')
        return f'<nav class="prevnext" aria-label="{L["Episodes"]}">{"".join(bits)}</nav>' if bits else ""

    def head_alternates(self, page: Page) -> str:
        if page.url not in self.alternates:
            return ""
        en, es = self.alternates[page.url]
        return (f'<link rel="alternate" hreflang="en" href="{self.site_url}{en}">\n'
                f'<link rel="alternate" hreflang="es-MX" href="{self.site_url}{es}">\n'
                f'<link rel="alternate" hreflang="x-default" href="{self.site_url}{en}">\n')

    def footer_links(self, page: Page) -> str:
        L = LABELS[page.lang]
        if not page.src:
            return f'<a href="{GITHUB}">GitHub</a>'
        return (f'<a href="{GITHUB}/blob/{BRANCH}/{quote(page.src)}">{L["view"]}</a> &middot; '
                f'<a href="{GITHUB}/edit/{BRANCH}/{quote(page.src)}">{L["edit"]}</a>')

    def wrap(self, page: Page) -> str:
        """Fill tools/site/template.html for one page."""
        tpl = (SITE_DIR / "template.html").read_text(encoding="utf-8")
        has_side = (page.ep is not None and page.ep in self.series[page.lang]) or page.kind == "course"
        eplist = self.eplist_html(page) if has_side else ""
        L = LABELS[page.lang]
        cls = [f"page-{page.kind}"] + (["page-home"] if page.url == "es/" else []) + (["has-sidebar"] if eplist else []) + ([f"page-{page.sub}"] if page.sub else [])
        cls += {"glossary/": ["page-glossary"], "es/glosario/": ["page-glossary"], "practice/": ["page-practice"],
                "es/practica/": ["page-practice"]}.get(page.url, [])
        canonical = self.site_url + page.url
        is404 = page.kind == "404"
        values = {
            "lang": LANG_TAG[page.lang], "title": html.escape(self.page_title(page)),
            "description": html.escape(page.description, quote=True),
            "canonical_link": "" if is404 else f'<link rel="canonical" href="{canonical}">\n',
            "og_url": "" if is404 else f'<meta property="og:url" content="{canonical}">\n',
            "og_image": self.og_image(page),
            "og_locale": OG_LOCALE[page.lang], "alternates": self.head_alternates(page),
            "robots": '<meta name="robots" content="noindex">\n' if is404 or page.noindex else "",
            "jsonld": self.jsonld_script(page),
            "base": self.base, "home_url": self.href(self.home_of(page.lang)), "nav": self.nav_html(page),
            "sidebar": f'<aside class="sidebar" aria-label="{L["Episodes"]}">{eplist}</aside>' if eplist else "",
            "mobile_eps": f'<details class="eps-mobile"><summary>{L["Episodes"]}</summary>{eplist}</details>' if eplist else "",
            "tabs": self.tabs_html(page),
            "content": page.html if page.kind in ("home", "404", "generated") or page.url == "es/" else sectionize(page.html), "prevnext": self.prevnext_html(page),
            "edit": self.footer_links(page), "site_name": html.escape(SITE_NAME[page.lang]),
            "brand_by": BRAND_BY[page.lang], "skip": L["skip"], "nav_label": L["nav_label"], "foot": L["foot"], "body_class": " ".join(cls),
        }
        return re.sub(r"\{\{(\w+)\}\}", lambda m: values[m.group(1)], tpl)

    def og_image(self, page: Page) -> str:
        """The episode's own thumbnail for an episode page, else the course's social preview."""
        if page.src and page.ep is not None and page.sub == "":
            thumb = self.file_map.get(posixpath.dirname(page.src) + "/thumbnail.png")
            if thumb:
                return self.site_url + thumb
        return self.site_url + self.file_map.get("docs/assets/social-preview.png", "assets/social-preview.png")

    # ---- structured data (schema.org JSON-LD)
    def org(self) -> dict:
        return {"@type": "Organization", "name": "Kinvecta", "url": KINVECTA}

    def course_ref(self) -> dict:
        return {"@type": "Course", "name": COURSE_FULL, "url": self.site_url}

    def total_seconds(self) -> int:
        return sum(subs[""].duration for subs in self.series["en"].values() if "" in subs)

    def jsonld(self, page: Page) -> dict | None:
        """Course on the home and syllabus pages; VideoObject on an episode page; None elsewhere."""
        author = {"@type": "Person", "name": "Mark D. Espinoza", "affiliation": self.org()}
        if page.kind in ("home", "course") and page.lang == "en":
            total = self.total_seconds()
            data = {
                "@context": "https://schema.org", "@type": "Course", "name": COURSE_FULL,
                "description": LABELS["en"]["desc"], "url": self.site_url + page.url,
                "provider": self.org(), "author": author, "inLanguage": "en", "isAccessibleForFree": True,
                "educationalLevel": "Beginner", "license": LICENSE_CONTENT, "image": self.og_image(page),
                "teaches": ["What a large language model computes", "Vectors, matrices, probability and calculus for machine learning",
                            "Loss, gradient descent, momentum and generalization"],
                "hasCourseInstance": {"@type": "CourseInstance", "courseMode": "online", "inLanguage": "en",
                                      **({"courseWorkload": f"PT{total // 3600}H{total % 3600 // 60}M"} if total else {})},
            }
            return data
        if page.yt and page.ep is not None and page.lang == "en":
            thumb = self.file_map.get(posixpath.dirname(page.src) + "/thumbnail.png")
            data = {
                "@context": "https://schema.org", "@type": "VideoObject", "name": f"Episode {page.ep}: {self.ep_title(page)}",
                "description": page.description, "embedUrl": f"https://www.youtube.com/embed/{page.yt}",
                "url": self.site_url + page.url, "inLanguage": "en", "isAccessibleForFree": True,
                "license": LICENSE_CONTENT, "author": author, "publisher": self.org(), "position": page.ep,
                "isPartOf": self.course_ref(),
            }
            if thumb:
                data["thumbnailUrl"] = [self.site_url + thumb]
            if page.duration:
                h, m, sec = page.duration // 3600, page.duration % 3600 // 60, page.duration % 60
                data["duration"] = "PT" + (f"{h}H" if h else "") + f"{m}M{sec}S"
            if page.ep in UPLOAD_DATES:
                data["uploadDate"] = UPLOAD_DATES[page.ep]
            return data
        return None

    @staticmethod
    def jsonld_tag(data: dict | None) -> str:
        if not data:
            return ""
        text = json.dumps(data, ensure_ascii=False, indent=1).replace("</", "<\\/")
        return f'<script type="application/ld+json">\n{text}\n</script>\n'

    def jsonld_script(self, page: Page) -> str:
        return self.jsonld_tag(self.jsonld(page))

    # ---- playground pages and the hub: the head tags they were built without
    def complete_html_assets(self) -> None:
        """Add canonical, favicon, Open Graph and Twitter tags (and JSON-LD) to the copied playground HTML.

        The files in the repository are left alone; only the copy in _site is changed. Redirect stubs
        (noindex) are skipped.
        """
        for out_rel, ep in self.html_assets:
            f = self.out / out_rel
            text = f.read_text(encoding="utf-8")
            head = text[:text.find("</head>")] if "</head>" in text else text[:4000]
            if 'name="robots" content="noindex"' in head or 'rel="canonical"' in head:
                continue
            title = html.unescape(re.sub(r"<[^>]+>", "", (re.search(r"<title>(.*?)</title>", head, re.DOTALL) or [None, COURSE])[1])).strip()
            lang = "es" if re.search(r'<html\b[^>]*\blang="es', head) else "en"   # a Spanish playground: es_MX, no JSON-LD
            desc = re.search(r'<meta name="description" content="([^"]*)"', head)
            desc = html.unescape(desc.group(1)) if desc else LABELS[lang]["desc"]
            url = self.site_url + self.asset_url(out_rel)
            folder = posixpath.dirname(out_rel)
            image = (f"{folder}/playground.jpg" if ep is not None and (self.out / folder / "playground.jpg").exists()
                     else self.file_map.get("docs/assets/social-preview.png", "assets/social-preview.png"))
            image = self.site_url + image
            q = lambda v: html.escape(v, quote=True)
            tags = [f'<link rel="canonical" href="{url}">', f'<link rel="icon" href="{FAVICON}">',
                    '<meta property="og:type" content="website">', f'<meta property="og:locale" content="{OG_LOCALE[lang]}">',
                    f'<meta property="og:site_name" content="{SITE_NAME[lang]}">', f'<meta property="og:title" content="{q(title)}">',
                    f'<meta property="og:description" content="{q(desc)}">', f'<meta property="og:url" content="{url}">',
                    f'<meta property="og:image" content="{image}">', '<meta name="twitter:card" content="summary_large_image">',
                    f'<meta name="twitter:title" content="{q(title)}">', f'<meta name="twitter:description" content="{q(desc)}">',
                    f'<meta name="twitter:image" content="{image}">']
            data = None
            if ep is not None and ep in self.series["en"] and lang == "en":
                data = {"@context": "https://schema.org", "@type": "LearningResource", "name": title.split(" | ")[0],
                        "description": desc, "url": url, "image": image, "inLanguage": "en", "isAccessibleForFree": True,
                        "learningResourceType": "interactive simulation", "interactivityType": "active",
                        "educationalLevel": "Beginner", "teaches": self.ep_title(self.series["en"][ep][""]),
                        "license": LICENSE_CONTENT, "provider": self.org(), "isPartOf": self.course_ref()}
            elif out_rel == "interactive/index.html":
                data = {"@context": "https://schema.org", "@type": "CollectionPage", "name": title.split(" | ")[0],
                        "description": desc, "url": url, "inLanguage": "en", "isPartOf": self.course_ref(), "publisher": self.org()}
            elif lang != "en" and self.asset_url(out_rel) == self.hub_url(lang):
                data = {"@context": "https://schema.org", "@type": "CollectionPage", "name": title.split(" | ")[0],
                        "description": desc, "url": url, "inLanguage": LANG_TAG[lang], "publisher": self.org(),
                        "isPartOf": {"@type": "Course", "name": COURSE_FULL_ES, "url": self.site_url + self.home_of(lang)}}
            block = "\n" + "\n".join(tags) + "\n" + self.jsonld_tag(data)
            text = text.replace("</title>", "</title>" + block.rstrip("\n"), 1)
            if out_rel in self.html_alternates:
                text = self.pair_html(text, out_rel, lang)
            f.write_text(text, encoding="utf-8")

    def pair_html(self, text: str, out_rel: str, lang: str) -> str:
        """A hub page and its translation link to each other: three <link rel="alternate"> lines after the canonical
        link, and a chip in the page header (.pg-links) that goes to the other language. A header written in the HTML
        gets the chip in place; a page whose header the playground kit builds (the Part I challenge) gets one line of
        script before </body> that adds it."""
        en, es = (self.asset_url(u) for u in self.html_alternates[out_rel])
        other = "es" if lang == "en" else "en"
        target = posixpath.relpath(es if lang == "en" else en, posixpath.dirname(out_rel))
        target += "/" if target != "." and (es if lang == "en" else en).endswith("/") else ""
        target = "./" if target == "." else target
        canon = re.search(r'<link rel="canonical" href="[^"]*">', text)
        links = (f'\n<link rel="alternate" hreflang="en" href="{self.site_url}{en}">'
                 f'\n<link rel="alternate" hreflang="es-MX" href="{self.site_url}{es}">'
                 f'\n<link rel="alternate" hreflang="x-default" href="{self.site_url}{en}">')
        text = text[:canon.end()] + links + text[canon.end():]
        chip = f'<a class="pg-chip" href="{html.escape(target)}" hreflang="{LANG_TAG[other]}" lang="{LANG_TAG[other]}">{LABELS[lang]["switch"]}</a>'
        nav = re.search(r'<nav class="pg-links"[^>]*>.*?(</nav>)', text, re.DOTALL)
        if nav:
            return text[:nav.start(1)] + chip + text[nav.start(1):]
        script = ("<script>(function () { var n = document.querySelector('.pg-links'); if (n) n.insertAdjacentHTML('beforeend', "
                  + json.dumps(chip).replace("</", "<\\/") + "); })();</script>\n")
        i = text.rindex("</body>")
        return text[:i] + script + text[i:]

    # ---- generated pages
    def practice_page(self, lang: str = "en") -> Page:
        L = LABELS[lang]
        has_pdf = any(self.pdf_url(p) for p in self.pages if p.sub in HANDOUTS and p.lang == lang)
        printing = L["practice_pdf"] if has_pdf else L["practice_print"]
        rows = [f"<h1>{L['Practice']}</h1>",
                f"<p>{L['practice_intro'].format(printing=printing)}</p>", '<ul class="cards">']
        for n in sorted(self.series[lang]):
            subs = self.series[lang][n]
            links = []
            for key, label in (("worksheet", L["worksheet"]), ("summary", L["summary"])):
                if key in subs:
                    pdf = self.pdf_url(subs[key])
                    extra = f' <a class="pdf" href="{self.href(pdf)}">PDF</a>' if pdf else ""
                    links.append(f'<span><a href="{self.href(subs[key].url)}">{label}</a>{extra}</span>')
            if links:
                rows.append(f'<li><span class="ep">{L["episode"]} {n}</span><strong><a href="{self.href(subs[""].url)}">'
                            f'{html.escape(self.ep_title(subs[""]))}</a></strong><span class="links">{" ".join(links)}</span></li>')
        rows.append("</ul>")
        p = Page(None, L["practice_url"], "generated", lang, title=L["Practice"], html="\n".join(rows))
        p.description = L["practice_desc"]
        return p

    def not_found_page(self) -> Page:
        es = (f'</p><p lang="es-MX">¿Buscas la edición en español? Ve a la <a href="{self.base}es/">página '
              'en español</a>.') if self.page_at("es/") else ""
        play = (f'the <a href="{self.base}interactive/">playgrounds</a>, ' if self.has_interactive else "")
        nf = Page(None, "404.html", "404", title="Page not found", html=(
            f'<div class="notfound"><p class="eyebrow">404</p><h1>Page not found</h1><p>That page is not here. Try the <a href="{self.base}">home page</a>, '
            f'the <a href="{self.base}course/">syllabus</a>, {play}'
            f'or the <a href="{self.base}glossary/">glossary</a>.{es}</p></div>'))
        nf.description = "Page not found."
        return nf

    def hub_dirs(self) -> tuple[str, ...]:
        """The folders in _site that hold hub pages: interactive/ and each translated hub's folder."""
        return ("interactive/",) + tuple(sorted({posixpath.dirname(v) + "/" for k, v in self.file_map.items()
                                                 if k in set(self.hub_pages("es").values())}))

    def interactive_urls(self) -> list[str]:
        dirs = self.hub_dirs()
        files = sorted(v for v in self.file_map.values()
                       if (v.startswith(dirs) and v.endswith(".html")) or v.endswith("/playground.html"))
        return [self.asset_url(f) if f.startswith(dirs) else f for f in files]

    def build(self) -> None:
        if self.out.exists():
            shutil.rmtree(self.out)
        self.out.mkdir(parents=True)
        self.discover()
        for page in [p for p in self.pages if p.src]:
            self.render_page(page)
        for lang in LABELS:
            if self.has_practice(lang):
                self.pages.append(self.practice_page(lang))
        self.complete_html_assets()
        static = self.out / "static"
        static.mkdir(exist_ok=True)
        shutil.copyfile(SITE_DIR / "style.css", static / "site.css")
        shutil.copyfile(SITE_DIR / "site.js", static / "site.js")
        for page in self.pages:
            dest = self.out / page.url / "index.html"
            dest.parent.mkdir(parents=True, exist_ok=True)
            dest.write_text(self.wrap(page), encoding="utf-8")
        (self.out / "404.html").write_text(self.wrap(self.not_found_page()), encoding="utf-8")
        self.write_sitemap()

    def write_sitemap(self) -> None:
        def indexable(rel: str) -> bool:    # redirect stubs say noindex in their head
            f = self.out / (rel + "index.html" if rel.endswith("/") else rel)
            return 'name="robots" content="noindex"' not in f.read_text(encoding="utf-8", errors="ignore")[:3000]
        urls = list(dict.fromkeys([self.site_url + p.url for p in self.pages if not p.noindex]
                                  + [self.site_url + u for u in self.interactive_urls() if indexable(u)]))
        body = "\n".join(f"  <url><loc>{html.escape(u)}</loc></url>" for u in urls)
        (self.out / "sitemap.xml").write_text(
            f'<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n{body}\n</urlset>\n',
            encoding="utf-8")
        (self.out / "robots.txt").write_text(f"User-agent: *\nAllow: /\nSitemap: {self.site_url}sitemap.xml\n", encoding="utf-8")

    # ---- link check
    def check(self) -> list[str]:
        """Every href/src in the generated pages must resolve to a file in _site (and #anchors to an id)."""
        parsed: dict[Path, _Collect] = {}

        def load(path: Path) -> _Collect:
            if path not in parsed:
                parsed[path] = _Collect()
                parsed[path].feed(path.read_text(encoding="utf-8", errors="ignore"))
            return parsed[path]

        errors = list(self.errors)
        errors += site_figures.check_answer_figures(
            {p.url: (self.out / p.url / "index.html").read_text(encoding="utf-8") for p in self.pages})
        for f in [self.out / p.url / "index.html" for p in self.pages] + [self.out / "404.html"]:
            where = f.relative_to(self.out).as_posix()
            for link in load(f).links:
                problem = self.check_link(link, f, load)
                if problem:
                    errors.append(f"{where}: {problem}")
        return errors

    def is_app_page(self, rel: str) -> bool:
        return rel.endswith("/playground.html") or (rel.startswith(self.hub_dirs()) and rel.endswith(".html"))

    def check_link(self, link: str, page_file: Path, load) -> str | None:
        if link.startswith(("data:", "//")) or SCHEME.match(link):
            return None
        if link.startswith("#"):
            ok = not link[1:] or unquote(link[1:]) in load(page_file).ids or page_file.name == "404.html"
            return None if ok else f"missing in-page anchor {link}"
        if not link.startswith(self.base):
            return f"link not rewritten: {link}"
        parts = urlsplit(link[len(self.base):])
        rel = unquote(parts.path)
        target = self.out / rel
        if rel == "" or rel.endswith("/"):
            target = target / "index.html"
        if not target.is_file():
            return f"broken link {link}"
        if parts.fragment and target.suffix == ".html" and self.is_app_page(rel):
            # a playground reads its #scene&m=N from the address bar: it is a route, not an HTML anchor
            scene = unquote(parts.fragment).split("&", 1)[0]
            if scene and not re.search(r"\bid:\s*['\"]" + re.escape(scene) + r"['\"]", target.read_text(encoding="utf-8", errors="ignore")):
                return f"unknown playground scene #{scene} in {rel}"
            return None
        if parts.fragment and target.suffix == ".html" and unquote(parts.fragment) not in load(target).ids:
            return f"missing anchor #{parts.fragment} in {rel}"
        return None


class _Collect(HTMLParser):
    """Collects href/src values and id/name anchors from one HTML file."""

    def __init__(self):
        super().__init__()
        self.links: list[str] = []
        self.ids: set[str] = set()

    def handle_starttag(self, tag, attrs):
        for k, v in attrs:
            if k in ("href", "src") and v:
                self.links.append(v)
            if k in ("id", "name") and v:
                self.ids.add(v)


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--base", default="/how-llms-work/",
                    help="URL path the site is served under (default /how-llms-work/; use / for a local server)")
    ap.add_argument("--site-url", default=SITE_URL, help="public URL used for canonical links, og: tags and sitemap")
    ap.add_argument("--out", default=str(ROOT / "_site"), help="output folder (deleted and rebuilt)")
    args = ap.parse_args()
    base = "/" + args.base.strip("/") + "/" if args.base.strip("/") else "/"
    site = Site(base, args.site_url.rstrip("/") + "/", Path(args.out))
    site.build()
    errors = site.check()
    by: dict[str, int] = {}
    for p in site.pages:
        by[p.kind] = by.get(p.kind, 0) + 1
    print(f"Built {len(site.pages) + 1} pages ({', '.join(f'{k} {v}' for k, v in sorted(by.items()))}, plus 404), "
          f"copied {site.copied} files, base {base}")
    if site.fig_stats:
        print("Handout figures placed: " + ", ".join(f"{k} {v}" for k, v in sorted(site.fig_stats.items()))
              + f" (total {sum(site.fig_stats.values())})")
    for e in errors:
        print(f"  ERROR: {e}")
    print(f"Internal link check: {'FAILED, ' + str(len(errors)) + ' problem(s)' if errors else 'ok'}")
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main())
