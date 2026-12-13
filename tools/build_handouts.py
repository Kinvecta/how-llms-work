"""Render each episode's worksheet.md and summary.md to a printable PDF, next to the source file.

The designed layout (header band, problem cards, writing space, figures; see tools/handout_render.py
and tools/handout-kit/, one figures/epNN/handout.py per episode) is the default:
    python3 tools/build_handouts.py                          # every worksheet, summary and review sheet
    python3 tools/build_handouts.py 3 5                      # only Episodes 3 and 5
    python3 tools/build_handouts.py review                   # only the two review sheets
    python3 tools/build_handouts.py --out /tmp/proto 9       # Episode 9, into another folder
    python3 tools/build_handouts.py --lang es 7              # only the Spanish edition of Episode 7 (--lang en: only English)
    python3 tools/build_handouts.py --classic 3              # the old layout (the site's print CSS)
    python3 tools/build_handouts.py --help                   # this text; builds nothing

Output: worksheet.pdf and summary.pdf in the same folder as worksheet.md and summary.md
(English episode folders and, when present, the Spanish ones under es/). A Spanish sheet uses the same layout, with the
interface words, the markdown keywords and the figures' words from tools/i18n/ (see tools/i18n/README.md). Run tools/build_site.py
afterwards: the site copies the PDFs and links them from the episode pages and the Practice page.

The PDFs use the site's own print stylesheet (tools/site/style.css): US Letter, no navigation,
every <details> expanded, the answers on a new page, and a footer with the episode title,
"How Large Language Models Work" and the page number, and the Kinvecta logo at the top right. A summary must fit on one page:
the script says so and exits with 1 if one does not (tune the print CSS, not the content).

The files are reproducible: Chromium runs in UTC and the creation and modification dates written
into each PDF are set to a fixed value, so the same sources give the same bytes on the same
Chromium version, and an unchanged handout does not show up as a change in git.

Requirements (run locally by the maintainer, not in CI): the packages in requirements-site.txt and
Playwright for Python with Chromium:
    pip install -r requirements-site.txt playwright && playwright install chromium
"""
from __future__ import annotations

import functools
import html
import os
import re
import sys
import tempfile
import threading
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import build_site  # after the sys.path line above

ROOT = build_site.ROOT
FOOTER_RIGHT = "How Large Language Models Work"
# The Kinvecta logo for the page header, recoloured for white paper (the site's logo has white letters).
LOGO_PRINT = (Path(__file__).resolve().parent / "playground-kit" / "logo.svg").read_text().replace('fill="white"', 'fill="#0A1A2F"')
MARGINS = {"top": "15mm", "bottom": "17mm", "left": "16mm", "right": "16mm"}
FIXED_DATE = b"D:20000101000000"   # replaces Chromium's build time in /CreationDate and /ModDate


class Quiet(SimpleHTTPRequestHandler):
    """Static file server that does not log every request."""

    def log_message(self, *args):
        pass


def header() -> str:
    """Chromium header template: the real Kinvecta logo, top right of every page."""
    logo = LOGO_PRINT.replace("<svg ", '<svg style="height:17px;width:auto;display:block" ', 1)
    return f'<div style="box-sizing:border-box;width:100%;padding:0 16mm;display:flex;justify-content:flex-end;">{logo}</div>'


def footer(left: str) -> str:
    """Chromium footer template: episode title on the left, course name and page number on the right."""
    return (
        '<div style="box-sizing:border-box;width:100%;padding:0 16mm;font-family:system-ui,Arial,sans-serif;font-size:8.5px;color:#555;'
        'display:flex;justify-content:space-between;gap:12px;">'
        f"<span>{html.escape(left)}</span>"
        f'<span>{html.escape(FOOTER_RIGHT)} · <span class="pageNumber"></span>/<span class="totalPages"></span></span></div>'
    )


def make_reproducible(pdf: Path) -> int:
    """Overwrite the build timestamps (same length, so the xref table stays valid); return the page count."""
    data = pdf.read_bytes()
    data = re.sub(rb"(/(?:CreationDate|ModDate) \()D:\d{14}", lambda m: m.group(1) + FIXED_DATE, data)
    pdf.write_bytes(data)
    return len(re.findall(rb"/Type\s*/Page(?![s\w])", data))


def render(browser, port: int, site: build_site.Site, page: build_site.Page,
           out_dir: Path | None = None) -> tuple[Path, int]:
    """Print one worksheet or summary page of the temporary site to PDF; return (path, pages)."""
    src = ROOT / page.src
    if out_dir:
        key = f"ep{page.ep:02d}-" if page.ep is not None else ""
        out = out_dir / f"{key}{src.stem}.pdf"
    else:
        out = src.with_suffix(".pdf")
    tab = browser.new_page()
    tab.goto(f"http://127.0.0.1:{port}/{page.url}", wait_until="networkidle")
    tab.emulate_media(media="print")
    tab.evaluate("document.querySelectorAll('details').forEach(d => { d.open = true; })")
    # links in the PDF go to the public site, not to this temporary server
    tab.evaluate("""site => document.querySelectorAll('a[href]').forEach(a => {
        const local = location.origin + '/';
        if (a.href.startsWith(local)) a.href = site + a.href.slice(local.length);
    })""", build_site.SITE_URL)
    tab.evaluate("Promise.all([...document.images].map(i => i.complete ? 0 : "
                 "new Promise(r => { i.onload = i.onerror = r; })))")
    overview = site.series[page.lang].get(page.ep, {}).get("")
    tab.pdf(path=str(out), format="Letter", print_background=True, display_header_footer=True,
            header_template=header(), footer_template=footer(overview.title if overview else page.title),
            margin=MARGINS)
    tab.close()
    return out, make_reproducible(out)


def main_design(argv: list[str]) -> int:
    """Designed handouts (tools/handout_render.py). Same targets and checks as the classic build."""
    import handout_render
    out_dir = None
    if "--out" in argv:
        i = argv.index("--out")
        out_dir = Path(argv[i + 1]).resolve()
        argv = argv[:i] + argv[i + 2:]
        out_dir.mkdir(parents=True, exist_ok=True)
    keep_html = "--html" in argv
    langs = None
    if "--lang" in argv:
        i = argv.index("--lang")
        langs = {argv[i + 1]}
        argv = argv[:i] + argv[i + 2:]
    only = {int(a) for a in argv if a.isdigit()}
    reviews = "review" in argv
    from playwright.sync_api import sync_playwright
    with tempfile.TemporaryDirectory(prefix="handouts-") as tmp:
        site = build_site.Site(build_site.SITE_URL, build_site.SITE_URL, Path(tmp))
        site.discover()
        targets = [p for p in site.pages if p.sub in build_site.HANDOUTS and p.src and (p.lang in langs if langs else True)
                   and ((p.ep is not None and (not only or p.ep in only) and (only or not reviews))
                        or (p.ep is None and (reviews or not only)))]
        problems = []
        with sync_playwright() as pw:
            browser = pw.chromium.launch(env={**os.environ, "TZ": "UTC", **handout_render.font_env()})
            for page in targets:
                src = ROOT / page.src
                if out_dir:
                    key = f"ep{page.ep:02d}-" if page.ep is not None else ""
                    out = out_dir / f"{key}{src.stem}.pdf"
                else:
                    out = src.with_suffix(".pdf")
                res = handout_render.render(browser, site, page, out, out.with_suffix(".html") if keep_html else None)
                pages = make_reproducible(out)
                shown = out.relative_to(ROOT) if out.is_relative_to(ROOT) else out
                print(f"  wrote {shown}  ({pages} page{'s' if pages != 1 else ''}, {out.stat().st_size // 1024} KB)")
                problems += [f"{shown}: {e}" for e in res["errors"]]
                if page.sub == "summary" and pages != 1:
                    problems.append(f"{shown} has {pages} pages; a summary must fit on one")
            browser.close()
    for p in problems:
        print(f"  ERROR: {p}")
    print(f"Handouts (designed): {len(targets)} PDF(s) written" + (f", {len(problems)} problem(s)" if problems else ""))
    return 1 if problems else 0


KNOWN_OPTIONS = {"--design", "--classic", "--out", "--html", "--lang", "-h", "--help"}


def usage() -> str:
    """The usage lines at the top of this file's docstring."""
    doc = __doc__.split("\n\nOutput:")[0]
    return doc + "\n\nOptions: --classic (the old layout), --out DIR (write the PDFs there), " \
                 "--html (keep the laid-out HTML), --lang en|es (one language only), -h/--help (this text; builds nothing). " \
                 "--design is the default."


def main(argv: list[str]) -> int:
    if "-h" in argv or "--help" in argv:
        print(usage())
        return 0
    unknown = [a for a in argv if a.startswith("-") and a not in KNOWN_OPTIONS]
    if unknown:
        print(f"Unknown option(s): {' '.join(unknown)}\n\n{usage()}", file=sys.stderr)
        return 2
    if "--classic" not in argv:
        return main_design([a for a in argv if a != "--design"])
    argv = [a for a in argv if a != "--classic"]
    out_dir = None
    if "--out" in argv:
        i = argv.index("--out")
        if i + 1 >= len(argv):
            print("--out needs a folder", file=sys.stderr)
            return 2
        out_dir = Path(argv[i + 1]).resolve()
        argv = argv[:i] + argv[i + 2:]
        out_dir.mkdir(parents=True, exist_ok=True)
    argv = [a for a in argv if a != "--html"]
    only = {int(a) for a in argv if a.isdigit()}
    try:
        from playwright.sync_api import sync_playwright
    except ImportError:
        print("Playwright is not installed: pip install playwright && playwright install chromium")
        return 1
    problems = []
    with tempfile.TemporaryDirectory(prefix="handouts-") as tmp:
        site = build_site.Site("/", build_site.SITE_URL, Path(tmp))
        site.build()
        targets = [p for p in site.pages if p.sub in build_site.HANDOUTS and p.src and (not only or p.ep in only)]
        if not targets:
            print("No worksheet.md or summary.md found: nothing to do.")
            return 0
        server = ThreadingHTTPServer(("127.0.0.1", 0), functools.partial(Quiet, directory=tmp))
        threading.Thread(target=server.serve_forever, daemon=True).start()
        try:
            with sync_playwright() as pw:
                browser = pw.chromium.launch(env={**os.environ, "TZ": "UTC"})
                for page in targets:
                    out, pages = render(browser, server.server_address[1], site, page, out_dir)
                    shown = out.relative_to(ROOT) if out.is_relative_to(ROOT) else out
                    print(f"  wrote {shown}  ({pages} page{'s' if pages != 1 else ''}, "
                          f"{out.stat().st_size // 1024} KB)")
                    if page.sub == "summary" and pages != 1:
                        problems.append(f"{shown} has {pages} pages; a summary must fit on one")
                browser.close()
        finally:
            server.shutdown()
    for p in problems:
        print(f"  ERROR: {p}")
    print(f"Handouts: {len(targets)} PDF(s) written" + (f", {len(problems)} problem(s)" if problems else ""))
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
