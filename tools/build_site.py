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
    es/Episodio NN - .../README.md -> es/NN/                 (with hreflang links to episodes/NN/)
    docs/assets/                   -> assets/
    docs/interactive/              -> interactive/           (the playground hub and redirects from old links)
    plus practice/ (an index of worksheets and summaries), sitemap.xml, robots.txt, 404.html.

Links between markdown files are rewritten to the generated URLs, and links to the public site itself
(https://kinvecta.github.io/how-llms-work/...) become site-relative so they are checked too. A link to a
notebook goes to Colab when the page itself has a Colab link for that notebook, otherwise to the file
on GitHub; any other file that is not part of the site (LICENSE, docs/releases/, .github/) goes to GitHub.
Remote images (README badges) become text chips, so the site makes no requests to other hosts.
Mermaid blocks are kept as readable source inside a collapsed <details>: the site loads no scripts
except tools/site/site.js, which only opens <details> for printing.

The output is deterministic: the same checkout gives byte-identical files (no build timestamps).
Exit code: 1 if any internal link is broken (missing file, missing #anchor, or a markdown link to a
path that does not exist in the repository).
"""
from __future__ import annotations

import argparse
import html
import posixpath
import re
import shutil
import sys
import unicodedata
from dataclasses import dataclass
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import quote, unquote, urlsplit

from markdown_it import MarkdownIt
from markdown_it.common.utils import escapeHtml
from markdown_it.token import Token
from mdit_py_plugins.footnote import footnote_plugin
from mdit_py_plugins.tasklists import tasklists_plugin

ROOT = Path(__file__).resolve().parent.parent
SITE_DIR = Path(__file__).resolve().parent / "site"
REPO = "Kinvecta/how-llms-work"
BRANCH = "main"
GITHUB = f"https://github.com/{REPO}"
SITE_URL = "https://kinvecta.github.io/how-llms-work/"
COURSE = "How Large Language Models Work"
SKIP_DIRS = {".git", ".github", "_site", "__pycache__", "node_modules", ".venv"}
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
           "mermaid": "Diagram source (Mermaid). GitHub draws this diagram; this site loads no scripts, "
                      "so it is shown as text.",
           "desc": f"{COURSE}: a free video course that builds a large language model up from the math, "
                   "one idea at a time."},
    "es": {"Episodes": "Episodios", "Glossary": "Glosario", "Practice": "Práctica", "Playgrounds": "Laboratorios",
           "Start": "Empieza aquí", "switch": "English", "Overview": "Episodio",
           "worksheet": "Hoja de trabajo", "summary": "Resumen", "brief": "Informe de investigación", "Part": "Parte",
           "prev": "Anterior", "next": "Siguiente", "view": "Ver esta página en GitHub", "edit": "Editar",
           "skip": "Ir al contenido", "nav_label": "Sitio", "anchor": "Enlace a esta sección", "print": "Imprimir",
           "pdf": "PDF", "foot": "Curso gratuito. Código MIT, contenido CC BY 4.0.",
           "mermaid": "Código del diagrama (Mermaid). GitHub dibuja este diagrama; este sitio no carga scripts, "
                      "así que se muestra como texto.",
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


def _fence(self, tokens, idx, options, env):
    """Code blocks; Mermaid diagrams are shown as source in a collapsed <details>."""
    tok = tokens[idx]
    lang = tok.info.strip().split()[0] if tok.info.strip() else ""
    code = escapeHtml(tok.content)
    if lang == "mermaid":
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


def _site_extras(state) -> None:
    """Core rule: heading ids, GitHub alerts and :emoji: shortcodes."""
    toks = state.tokens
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
        return f'<span class="badge">{alt.group(1) if alt and alt.group(1) else "image"}</span>'
    body = re.sub(r"<img\b[^>]*?\bsrc=\"https?://[^\"]*\"[^>]*>", chip, body)

    def row(m: re.Match) -> str:
        rest = re.sub(r"<span class=\"badge\">[^<]*</span>|</?a\b[^>]*>|</?picture>|\s", "", m.group(2))
        return f'<p class="badges"{m.group(1)}>{m.group(2)}</p>' if not rest and "badge" in m.group(2) else m.group(0)
    return re.sub(r"<p((?: [^>]*)?)>((?:(?!</p>).)*)</p>", row, body, flags=re.DOTALL)


def wrap_tables(body: str) -> str:
    body = re.sub(r"<table\b", '<div class="table-wrap"><table', body)
    return body.replace("</table>", "</table></div>")


def mark_answers(body: str) -> str:
    """<details> whose summary mentions answers get class="answers" (printed on a new page)."""
    return re.sub(r"<details([^>]*)>(\s*<summary[^>]*>(?:(?!</summary>).)*?(?:[Aa]nswer|[Rr]espuesta)"
                  r"(?:(?!</summary>).)*?</summary>)",
                  lambda m: f'<details class="answers"{m.group(1)}>{m.group(2)}', body, flags=re.DOTALL)


def add_heading_anchors(body: str, label: str) -> str:
    return re.sub(r"(<h[1-4] id=\"([^\"]+)\">)(.*?)(</h[1-4]>)",
                  lambda m: f'{m.group(1)}{m.group(3)}<a class="heading-anchor" href="#{m.group(2)}" '
                            f'aria-label="{label}">#</a>{m.group(4)}',
                  body, flags=re.DOTALL)


def describe(body: str, lang: str) -> str:
    """Meta description: the first real paragraph, at most 200 characters."""
    for p in re.findall(r"<p[^>]*>(.*?)</p>", body, re.DOTALL):
        t = re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", "", p))).strip()
        if len(t) >= 70 and not t.lower().startswith(("back to", "volver")):
            return t if len(t) <= 200 else t[:197].rsplit(" ", 1)[0] + "..."
    return LABELS[lang]["desc"]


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
        self.errors: list[str] = []
        self.copied = 0
        self.has_interactive = False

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
            self.add(Page(md.relative_to(ROOT).as_posix(), f"{slugify(md.stem)}/", "doc"))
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
            if f.is_file() and (media or rf == "playground.html"):   # playground.html: the episode's playground, as is
                self.copy_file(f, url + rf)

    def discover_es(self, es: Path) -> None:
        """Spanish edition: es/README.md, es/*.md and one folder per translated episode."""
        for d in sorted(es.iterdir()):
            m = ES_EPISODE_DIR.match(d.name)
            if d.is_dir() and m:
                self.discover_episode(d, int(m.group(1)), "es", f"es/{int(m.group(1)):02d}/")
        for f in sorted(es.iterdir()):
            if f.is_file() and f.suffix == ".md" and not f.name.startswith((".", "_")):
                url = "es/" if f.name == "README.md" else f"es/{slugify(f.stem)}/"
                self.add(Page(f.relative_to(ROOT).as_posix(), url, "es", "es"))
        if self.page_at("es/"):
            self.dir_map["es"] = "es/"

    def pair_languages(self) -> None:
        """English and Spanish versions of the same page link to each other (hreflang, language switch)."""
        pairs = [("", "es/"), ("glossary/", "es/glosario/")]
        pairs += [(en[""].url, self.series["es"][n][""].url) for n, en in self.series["en"].items()
                  if n in self.series["es"]]
        for en, es in pairs:
            if self.page_at(en) and self.page_at(es):
                self.alternates[en] = self.alternates[es] = (en, es)

    def copy_file(self, src: Path, out_rel: str) -> None:
        dest = self.out / out_rel
        dest.parent.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(src, dest)
        self.file_map[src.relative_to(ROOT).as_posix()] = out_rel
        self.copied += 1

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
        env: dict = {"lang": page.lang}
        body = make_markdown().render(text, env)
        m = re.search(r"<h1[^>]*>(.*?)</h1>", body, re.DOTALL)
        page.title = html.unescape(re.sub(r"<[^>]+>", "", m.group(1))).strip() if m else COURSE
        colab = {unquote(x) for x in re.findall(
            r"colab\.research\.google\.com/github/" + re.escape(REPO) + r"/blob/[^/]+/([^\s)\"'#]+\.ipynb)", text)}
        body = re.sub(r"""\b(href|src)=("([^"]*)"|'([^']*)')""",
                      lambda mm: f'{mm.group(1)}="{self.rewrite_link(mm.group(3) if mm.group(3) is not None else mm.group(4), page, colab)}"',
                      body)
        body = badges_to_chips(body)
        body = re.sub(r"<img\b(?![^>]*\bloading=)", '<img loading="lazy" decoding="async"', body)
        for step in (wrap_tables, mark_answers, mark_note_lines, mark_chapter_lists):
            body = step(body)
        page.html = add_heading_anchors(body, LABELS[page.lang]["anchor"])
        if env.get("mermaid"):
            print(f"  note: {page.src}: {env['mermaid']} mermaid block(s) shown as source", file=sys.stderr)
        page.description = describe(body, page.lang)

    def page_title(self, page: Page) -> str:
        t = page.title or COURSE
        return t if t.startswith(COURSE) else f"{t} | {COURSE}"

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
            items = [(L["Episodes"], "course/#episodes", page.kind in ("episode", "course") and not in_handout)]
            if self.page_at("start-where-you-are/"):
                items.append((L["Start"], "start-where-you-are/", page.url == "start-where-you-are/"))
            items.append((L["Glossary"], "glossary/", page.url == "glossary/"))
            if self.has_practice():
                items.append((L["Practice"], "practice/", page.url == "practice/" or in_handout))
        else:
            first = self.first_ep_url("es")
            items = [(L["Episodes"], first, page.ep is not None)] if first else []
            if self.page_at("es/glosario/"):
                items.append((L["Glossary"], "es/glosario/", page.url == "es/glosario/"))
        if self.has_interactive:
            items.append((L["Playgrounds"], "interactive/", False))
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
        out.append(f'<a href="{GITHUB}">GitHub</a>')
        return "".join(out)

    def first_ep_url(self, lang: str) -> str:
        eps = self.series[lang]
        return eps[min(eps)][""].url if eps else ""

    def has_practice(self) -> bool:
        return any(p.sub in HANDOUTS for p in self.pages if p.lang == "en")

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
            links = " &middot; ".join(f'<a href="{self.href(u)}">{html.escape(n)} ({L["pdf"]})</a>' for n, u in pdfs)
            out.append(f'<p class="handouts">{L["print"]}: {links}</p>')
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
        cls = [f"page-{page.kind}"] + (["has-sidebar"] if eplist else []) + ([f"page-{page.sub}"] if page.sub else [])
        cls += {"glossary/": ["page-glossary"], "es/glosario/": ["page-glossary"], "practice/": ["page-practice"]}.get(page.url, [])
        values = {
            "lang": LANG_TAG[page.lang], "title": html.escape(self.page_title(page)),
            "description": html.escape(page.description, quote=True),
            "canonical": self.site_url + page.url, "og_image": self.site_url + "assets/social-preview.png",
            "og_locale": OG_LOCALE[page.lang], "alternates": self.head_alternates(page),
            "robots": '<meta name="robots" content="noindex">\n' if page.kind == "404" else "",
            "base": self.base, "home_url": self.href(self.home_of(page.lang)), "nav": self.nav_html(page),
            "sidebar": f'<aside class="sidebar" aria-label="{L["Episodes"]}">{eplist}</aside>' if eplist else "",
            "mobile_eps": f'<details class="eps-mobile"><summary>{L["Episodes"]}</summary>{eplist}</details>' if eplist else "",
            "tabs": self.tabs_html(page), "content": page.html, "prevnext": self.prevnext_html(page),
            "edit": self.footer_links(page), "skip": L["skip"], "nav_label": L["nav_label"], "foot": L["foot"], "body_class": " ".join(cls),
        }
        return re.sub(r"\{\{(\w+)\}\}", lambda m: values[m.group(1)], tpl)

    # ---- generated pages
    def practice_page(self) -> Page:
        has_pdf = any(self.pdf_url(p) for p in self.pages if p.sub in HANDOUTS)
        printing = ("the PDFs are ready to print on US Letter, with the answers on a separate page" if has_pdf else
                    "the pages have a print layout with the answers on a separate page")
        rows = ["<h1>Practice</h1>",
                ("<p>Every episode comes with a worksheet to work by hand and a one-page summary. "
                 f"Open one here, or print it: {printing}.</p>"), '<ul class="cards">']
        for n in sorted(self.series["en"]):
            subs = self.series["en"][n]
            links = []
            for key, label in (("worksheet", "Worksheet"), ("summary", "Summary")):
                if key in subs:
                    pdf = self.pdf_url(subs[key])
                    extra = f' <a class="pdf" href="{self.href(pdf)}">PDF</a>' if pdf else ""
                    links.append(f'<span><a href="{self.href(subs[key].url)}">{label}</a>{extra}</span>')
            if links:
                rows.append(f'<li><strong><a href="{self.href(subs[""].url)}">Episode {n}: '
                            f'{html.escape(self.ep_title(subs[""]))}</a></strong>{" ".join(links)}</li>')
        rows.append("</ul>")
        p = Page(None, "practice/", "generated", title="Practice", html="\n".join(rows))
        p.description = "Worksheets and one-page summaries for every episode, to work on screen or print."
        return p

    def not_found_page(self) -> Page:
        es = (f'</p><p lang="es-MX">¿Buscas la edición en español? Ve a la <a href="{self.base}es/">página '
              'en español</a>.') if self.page_at("es/") else ""
        nf = Page(None, "404.html", "404", title="Page not found", html=(
            f'<h1>Page not found</h1><p>That page is not here. Try the <a href="{self.base}">home page</a>, '
            f'the <a href="{self.base}course/">syllabus</a> or the <a href="{self.base}glossary/">glossary</a>.{es}</p>'))
        nf.description = "Page not found."
        return nf

    def interactive_urls(self) -> list[str]:
        files = sorted(v for v in self.file_map.values()
                       if (v.startswith("interactive/") and v.endswith(".html")) or v.endswith("/playground.html"))
        return [("interactive/" if f == "interactive/index.html" else f) for f in files]

    def build(self) -> None:
        if self.out.exists():
            shutil.rmtree(self.out)
        self.out.mkdir(parents=True)
        self.discover()
        for page in [p for p in self.pages if p.src]:
            self.render_page(page)
        if self.has_practice():
            self.pages.append(self.practice_page())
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
        urls = list(dict.fromkeys([self.site_url + p.url for p in self.pages]
                                  + [self.site_url + u for u in self.interactive_urls()]))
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
        for f in [self.out / p.url / "index.html" for p in self.pages] + [self.out / "404.html"]:
            where = f.relative_to(self.out).as_posix()
            for link in load(f).links:
                problem = self.check_link(link, f, load)
                if problem:
                    errors.append(f"{where}: {problem}")
        return errors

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
    for e in errors:
        print(f"  ERROR: {e}")
    print(f"Internal link check: {'FAILED, ' + str(len(errors)) + ' problem(s)' if errors else 'ok'}")
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main())
