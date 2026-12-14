"""Unit checks for the episode-page features (inline figures, the leak check, plain words, deeper, notice, notebook cards,
the phone versions of the two-panel figures) and the pairing of translated docs pages and hub pages (hreflang, language switch, nav). Needs only what tools/build_site.py needs (requirements-site.txt) and runs in
well under a second; it reads no README and writes nothing. Run: python3 tools/test_site_features.py
Not part of CI."""
import re
import sys
from collections import Counter
from pathlib import Path

REPO = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(REPO / "tools"))
import build_site as B
import site_figures as SF

FAILS = []


def ok(cond, what):
    print(("PASS  " if cond else "FAIL  ") + what)
    if not cond:
        FAILS.append(what)


L = B.LABELS["en"]
md = B.make_markdown()


def place(key, sub, body):
    """inline markers only (what a marker does by itself); the hero tests below use place_figures"""
    st, errs = Counter(), []
    out, _ = SF.inline_figures(key, body, L, md.renderInline, st, errs)
    return out, st, errs


# ---------------------------------------------------------------- 1. inline markers (unit)
out, st, errs = place("ep06", "", "<p>x</p>\n<!--fig ep06:contour-map | The bowl, drawn. -->\n<p>y</p>")
ok(not errs and 'data-fig="contour-map"' in out and "<figcaption>The bowl, drawn.</figcaption>" in out and 'class="fig dark"' in out
   and 'data-variant="inline"' in out and "<!--fig" not in out, "marker renders a .fig.dark card with caption")
ok(re.search(r'id="i1-contourmap-', out) is not None, "fresh uid prefix (i1-...) used for the marker's ids")
out2, _, e2 = place("ep06", "", "<!--fig ep06:contour-map | A.-->\n<!--fig ep06:step-downhill | B.-->")
ids = re.findall(r'\bid="([^"]+)"', out2)
ok(not e2 and len(ids) == len(set(ids)) and len(ids) > 0, f"ids unique across two figures on a page ({len(ids)} ids)")
ok("#0a1a2f" not in out.lower() and "#ffffff" not in out.lower(), "recoloured: no paper navy / white left in the figure")
_, _, e = place("ep06", "", "<!--fig ep06:nope | Cap.-->")
ok(len(e) == 1 and "unknown figure 'nope'" in e[0] and "contour-map" in e[0], "unknown kit figure fails with the available names: " + (e[0][:110] if e else ""))
_, _, e = place("ep06", "", "<!--fig ep99:x | Cap.-->")
ok(len(e) == 1 and "no figure kit 'ep99'" in e[0], "unknown kit fails: " + (e[0][:80] if e else ""))
_, _, e = place("ep06", "", "<!--fig new:ep06-nothing | Cap.-->")
ok(len(e) == 1 and "unknown site figure 'ep06-nothing'" in e[0], "unknown new: figure fails: " + (e[0][:90] if e else ""))
_, _, e = place("ep06", "", "<!--fig ep06:contour-map-->")
ok(len(e) == 1 and "needs a caption" in e[0], "marker without caption fails")
_, _, e = place("ep06", "", "<!--fig ep06:contour-map:answer | Cap.-->")
ok(len(e) == 1 and "unknown answer variant" in e[0], "':answer' on a figure with no answer variant fails (a worksheet figure is not passed off as one)")
_, _, e = place("ep06", "", "<!--fig ep06:contour-map | A.-->\n<!--fig ep06:contour-map | B.-->")
ok(len(e) == 1 and "placed twice" in e[0], "the same figure twice on a page fails")
oa, sa, ea = place("ep06", "", "<!--fig ep06:eta:answer | Answer.-->")
ok(not ea and 'data-fig="eta-answer"' in oa and 'data-inline="answer"' in oa, "ep06:eta:answer resolves to eta-answer and is marked data-inline=answer")
ob, _, eb = place("ep06", "", "<!--fig ep06:eta | Blank.-->")
ok(not eb and 'data-fig="eta-blank"' in ob and 'data-inline="kit"' in ob, "ep06:eta resolves to the worksheet variant eta-blank")
oc, _, ec = place("ep06", "", "<!--fig ep06:eta-answer | A.-->")
ok(not ec and 'data-inline="answer"' in oc, "an answer-named figure without :answer is still treated as an answer")
# the marker inside <p> (markdown may wrap it)
od, _, ed = place("ep06", "", "<p><!--fig ep06:contour-map | In a p.--></p>")
ok(not ed and "<p><" not in od.split("<figure")[0][-6:] and od.count("<figure") == 1, "a marker wrapped in <p> is unwrapped")

# ---------------------------------------------------------------- 1b. hero vs inline
ov = '<h1>x</h1><ul class="facts"><li>a</li></ul><h2 id="worked-by-hand">W</h2><p>b</p>'
def place_full(key, sub, body):
    st, errs = Counter(), []
    out = SF.place_figures(key, sub, body, L, md.renderInline, st, errs)
    return out, st, errs


o1, s1, e1 = place_full("ep06", "", ov)
ok('data-variant="summary"' in o1 and 'class="fig dark hero"' in o1, "no marker: the overview hero is placed (as before)")
o2, s2, e2 = place_full("ep06", "", ov + "<!--fig ep06:step-downhill | Inline.-->")
ok(o2.count('data-fig="step-downhill"') == 1 and 'hero' not in o2.split('<ul class="facts">')[1].split("</ul>")[1][:80] and s2["inline"] == 1,
   "hero skipped when the same figure is inline: one copy on the page")
ok('class="proc"' in o2, "the procedure strip stays when the hero is skipped")
o3, s3, e3 = place_full("ep06", "", ov + "<!--fig ep06:contour-map | Other.-->")
ok(o3.count('data-fig="step-downhill"') == 1 and o3.count('data-fig="contour-map"') == 1, "hero kept when a different figure is inline")

# ---------------------------------------------------------------- 1c. answer safety
chk_bad = ('<h2 id="check-your-understanding">Check</h2><ol><li>q</li></ol>'
           '<figure class="fig dark" style="--fw:1px" data-fig="eta-answer" data-variant="inline" data-inline="answer"><svg></svg></figure>'
           '<details><summary>Answers</summary><p>a</p></details>')
chk_good = ('<h2 id="check-your-understanding">Check</h2><ol><li>q</li></ol>'
            '<details><summary>Answers</summary><figure class="fig dark" style="--fw:1px" data-fig="eta-answer" data-variant="inline" data-inline="answer"><svg></svg></figure></details>')
other = ('<h2 id="worked-by-hand">W</h2>'
         '<figure class="fig dark" style="--fw:1px" data-fig="eta-answer" data-variant="inline" data-inline="answer"><svg></svg></figure>')
r = SF.check_answer_figures({"bad": chk_bad})
ok(len(r) == 1 and "outside a <details>" in r[0], "answer marker in the Check section outside its <details> fails: " + (r[0][:90] if r else ""))
ok(SF.check_answer_figures({"good": chk_good}) == [], "answer marker inside the Check section's <details> passes")
r = SF.check_answer_figures({"other": other})
ok(len(r) == 1 and "outside a <details>" in r[0], "answer marker in another section (Worked by hand), outside a <details>, fails: " + (r[0][:90] if r else ""))
other_ok = other.replace("<figure", "<details><summary>Answer</summary><figure").replace("</figure>", "</figure></details>")
ok(SF.check_answer_figures({"other_ok": other_ok}) == [], "answer marker inside a <details> in another section passes")
r = SF.check_answer_figures({"bad": chk_bad.replace("check-your-understanding", "check-your-understanding-1")})
ok(len(r) == 1, "a duplicate-slug heading (check-your-understanding-1) is still guarded")
r = SF.check_answer_figures({"nohead": '<p>x</p><figure class="fig dark" data-fig="eta-answer" data-variant="inline" data-inline="answer"><svg></svg></figure>'})
ok(len(r) == 1, "an answer marker before any heading is flagged")

# ---------------------------------------------------------------- 2-5. build_site passes
pl = B.mark_plain_words("<blockquote>\n<p><strong>In plain words.</strong> It is a slope.</p>\n</blockquote><blockquote>\n<p>Other</p>\n</blockquote>")
ok('<strong>In plain words<span class="plain-dot">.</span></strong> It is a slope.' in pl, "plain words: the label's full stop is in a span the stylesheet hides")
ok(pl.count('class="plain"') == 1 and "plain-ico" in pl and "<blockquote>\n<p>Other" in pl, "plain words: only the In-plain-words blockquote gets class plain + icon")
dp = B.mark_deeper('<details class="deeper">\n<summary>Going deeper: why the dot product</summary>\n<p>x</p></details>', "en")
ok('<span class="deeper-k">Going deeper</span><span class="deeper-t">why the dot product</span><span class="deeper-tag">for experienced readers</span>' in dp,
   "deeper: label + topic + tag; the leading 'Going deeper:' is not repeated")
dp2 = B.mark_deeper('<details class="deeper"><summary>Going deeper</summary><p>x</p></details>', "en")
ok('deeper-t"' not in dp2 and 'deeper-k' in dp2, "deeper: summary with only the label has no empty topic")
ok('class="answers"' not in B.mark_answers('<details class="deeper"><summary>The answer, for experts</summary></details>'), "a deeper box whose summary says 'answer' is not turned into an answers box")
nt = B.mark_notice("<p><strong>What to notice:</strong> the arrow.</p><p><strong>Note:</strong> x</p>")
ok(nt.count('class="notice"') == 1, "notice: only What-to-notice paragraphs get class notice")
sample = ('<table>\n<thead>\n<tr>\n<th style="text-align:center">Step</th>\n<th>What it shows</th>\n<th>Matches the video</th>\n</tr>\n</thead>\n<tbody>\n'
          '<tr>\n<td style="text-align:center">1</td>\n<td>Dot <code>x</code></td>\n<td>cat · mat = 1, cat · tired = 0 · 3 · (2, 4) · √20</td>\n</tr>\n</tbody>\n</table>')
cd = B.notebook_cards(sample, "en")
chips = re.findall(r"<li>(.*?)</li>", cd.split('nb-chips">')[1])
ok('class="nb-cards"' in cd and chips == ["cat · mat = 1, cat · tired = 0", "3", "(2, 4)", "√20"], f"cards: chips split on ' · ', a dot product stays whole: {chips}")
other_tbl = "<table>\n<thead>\n<tr>\n<th>A</th>\n<th>B</th>\n<th>C</th>\n</tr>\n</thead>\n<tbody>\n<tr>\n<td>1</td>\n<td>2</td>\n<td>3</td>\n</tr>\n</tbody>\n</table>"
def chips_of(cell):
    return B._chips(cell)
ok(chips_of("(1, 2), (2, 4), (3, 5) · N = 3") == ["(1, 2), (2, 4), (3, 5)", "N = 3"], "chips: a closing bracket before an uppercase letter is a separator (Ep 7)")
ok(chips_of("W′(W cat) = 3 = (W′W) · cat") == ["W′(W cat) = 3 = (W′W) · cat"], "chips: (W′W) · cat stays whole")
ok(chips_of("cat · mat = 1 · 3") == ["cat · mat = 1", "3"], "chips: letter · letter stays whole, a number after it splits")
ok(B.notebook_cards(other_tbl, "en") == other_tbl, "cards: any other 3-column table is left alone")
es = sample.replace("Step", "Paso").replace("What it shows", "Qué muestra").replace("Matches the video", "Coincide con el video")
ok("nb-cards" in B.notebook_cards(es, "es") and "nb-cards" not in B.notebook_cards(es, "en"), "cards: Spanish header recognised on Spanish pages only")
ok(B.describe("<p>What to notice: " + "x" * 90 + "</p><p>" + "Real intro. " * 10 + "</p>", "en").startswith("Real intro"), "describe() skips a What-to-notice paragraph")

# ---------------------------------------------------------------- 6. phone versions of the two-panel figures
import site_figures_new as NF

ok(set(NF.NEW_STACKED) == set(NF.NEW_FIGURES), "every site figure has a phone version")
for name, fn in NF.NEW_STACKED.items():
    w, smallest = SF.svg_facts(fn("t"))
    ok(smallest * SF.PHONE_W["inline"] / w >= SF.PHONE_STACK_TEXT, f"{name}: phone version prints its smallest label at {smallest * 306 / w:.1f}px (>= 10) on a 390px phone")
st, errs = Counter(), []
out, _ = SF.inline_figures("ep06", "<!--fig new:ep06-directional-slopes | Cap.-->", L, md.renderInline, st, errs)
ok(not errs and out.count("<svg") == 2 and 'class="fig-scroll fig-wide"' in out and 'class="fig-scroll fig-stack"' in out, "a site figure with a phone version puts both drawings in the page")
ids = re.findall(r'\bid="([^"]+)"', out)
ok(len(ids) == len(set(ids)), "ids stay unique across the wide and the phone drawing")
ok(out.count("aria-label=") == 1 and out.count('aria-hidden="true"') == 1 and " scrolls" not in out, "one accessible name (the wide drawing); the phone copy is hidden from readers and never scrolls")

# ---------------------------------------------------------------- 7. translated editions (tools/i18n)
import i18n

pl_es = B.mark_plain_words("<blockquote>\n<p><strong>En palabras sencillas.</strong> Es una pendiente.</p>\n</blockquote>")
ok('class="plain"' in pl_es and 'plain-dot' in pl_es, "plain words: the Spanish label (En palabras sencillas.) gets the same card")
ok(B.mark_notice("<p><strong>Qué observar:</strong> x</p>").count('class="notice"') == 1, "notice: the Spanish label (Qué observar:) gets class notice")
dpe = B.mark_deeper('<details class="deeper"><summary>Para profundizar: el tema</summary><p>x</p></details>', "es")
ok('<span class="deeper-k">Para profundizar</span><span class="deeper-t">el tema</span>' in dpe, "deeper: a Spanish summary's leading 'Para profundizar:' is not repeated")
tr = i18n.Translator("ep99", "es")
svg = '<svg aria-label="Line A"><title>Line A</title><text x="1">Line A</text><text x="2">MSE = 1/3</text><text>e<tspan>0.857</tspan></text></svg>'
out_t = tr.svg(svg)
ok(tr.missing == ["Line A"] and len(tr.errors()) == 1 and "ep99_es.json" in tr.errors()[0],
   "translator: a missing string is reported once, by name; MSE and numbers need no entry")
tr.table["Line A"] = "Recta A"
ok(tr.svg(svg).count("Recta A") == 3 and "MSE = 1/3" in tr.svg(svg), "translator: aria-label, <title> and <text> are all translated; formulas stay")
tr2 = i18n.Translator("ep99", "es")
tr2.table["The"] = "The"
tr2.figures = {"toy-a": {"The": "El"}, "toy-b": {"The": "La gata"}}
lens = []
def fig_the(uid):
    lens.append(i18n.label_len("The"))
    return '<svg aria-label="The"><title>The</title><text x="1">The</text></svg>'
a_t, b_t, c_t = tr2.fn(fig_the, "toy-a")("u"), tr2.fn(fig_the, "toy-b")("u"), tr2.fn(fig_the, "real")("u")
ok(a_t.count(">El<") == 2 and b_t.count(">La gata<") == 2 and c_t.count(">The<") == 2 and not tr2.missing
   and tr2("The") == "The" and tr2.svg(c_t, "toy-a").count(">El<") == 2 and lens == [3, 7, 3],
   "translator: the same English string gets its own translation in two figures (\"figures\" block), the flat one elsewhere; label_len sees it")
ok(i18n.section("es", "before-you-start") == "antes-de-empezar" and i18n.section("en", "before-you-start") == "before-you-start",
   "section ids: the Spanish page's heading id, the English one unchanged")
if i18n.has_episode("ep07", "es"):
    import subprocess
    r = subprocess.run([sys.executable, str(REPO / "tools/i18n/extract.py"), "ep07", "es", "--missing"], capture_output=True, text=True, check=False)
    ok(r.returncode == 0, "ep07 (es): every figure string has a translation (" + r.stderr.strip() + ")")

# ---------------------------------------------------------------- translated docs pages (tools/i18n/es.json "docs_pages")
docs = B.Site.docs_pages("es")
ok(docs.get("es/empieza-donde-estas.md") == "docs/start-where-you-are.md" and docs.get("es/curso.md") == "course/README.md"
   and docs.get("es/glosario.md") == "docs/glossary.md", "docs pages: the Spanish files name the English pages they translate")
S = B.Site("/", "https://example.org/", REPO / "_never_written")
S.add(B.Page("README.md", "", "home"))
S.add(B.Page("es/README.md", "es/", "es", "es"))
for es_src, en_src in docs.items():
    en_url = "course/" if en_src == "course/README.md" else f"{B.slugify(Path(en_src).stem)}/"
    S.add(B.Page(en_src, en_url, "course" if en_url == "course/" else "doc"))
    review = Path(en_src).stem.startswith("review-part-")     # as discover_es does
    S.add(B.Page(es_src, f"es/{B.slugify(Path(es_src).stem)}/", "course" if en_url == "course/" else "es", "es",
                 sub="worksheet" if review else "", kit=Path(en_src).stem if review else ""))
for lang, url in (("en", "episodes/01/"), ("es", "es/01/")):
    ov = S.add(B.Page(f"{lang}/01/README.md", url, "episode" if lang == "en" else "es", lang, 1, "", title="Episode 1 · Toy"))
    ws = S.add(B.Page(f"{lang}/01/worksheet.md", url + "worksheet/", ov.kind, lang, 1, "worksheet"))
    S.series[lang][1] = {"": ov, "worksheet": ws}
S.pair_languages()
pairs = [("course/", "es/curso/"), ("start-where-you-are/", "es/empieza-donde-estas/"), ("review-part-1/", "es/repaso-parte-1/"),
         ("sources/", "es/fuentes/"), ("community/", "es/comunidad/"), ("glossary/", "es/glosario/"), ("practice/", "es/practica/")]
ok(all(S.alternates.get(en) == (en, es) == S.alternates.get(es) for en, es in pairs),
   "docs pages: each Spanish docs page and the Practice index are paired with their English page (hreflang)")
start_es = S.page_at("es/empieza-donde-estas/")
ok(S.switch_target(start_es) == "start-where-you-are/" and S.switch_target(S.page_at("start-where-you-are/")) == "es/empieza-donde-estas/",
   "docs pages: the language switch goes to the same page in the other language")
nav_es = S.nav_html(start_es)
ok('href="/es/curso/#episodios">Episodios' in nav_es and 'href="/es/empieza-donde-estas/" aria-current="page">Empieza aquí' in nav_es
   and 'href="/es/practica/">Práctica' in nav_es and 'href="/start-where-you-are/" hreflang="en"' in nav_es,
   "docs pages: the Spanish nav goes to the Spanish syllabus, start page and practice index")
nav_en = S.nav_html(S.page_at("start-where-you-are/"))
ok('href="/course/#episodes">Episodes' in nav_en and 'href="/practice/">Practice' in nav_en and "/es/curso/" not in nav_en
   and 'href="/es/empieza-donde-estas/" hreflang="es-MX"' in nav_en, "docs pages: the English nav is unchanged but for the language switch")
rev = S.page_at("es/repaso-parte-1/")
ok('href="/es/practica/" aria-current="page"' in S.nav_html(rev) and SF.kit_key(rev) == "review-part-1",
   "docs pages: a Spanish review sheet sits under Práctica and draws the English sheet's figure kit")
pr = S.practice_page("es")
ok(pr.url == "es/practica/" and pr.lang == "es" and "<h1>Práctica</h1>" in pr.html and "Hoja de ejercicios" in pr.html
   and "Episodio 1" in pr.html and "Worksheet" not in pr.html, "practice: the Spanish index lists the Spanish worksheets, in Spanish")
pr_en = S.practice_page("en")
ok(pr_en.url == "practice/" and "<h1>Practice</h1>" in pr_en.html and ">Worksheet</a>" in pr_en.html, "practice: the English index is unchanged")

# ---------------------------------------------------------------- translated hub pages (tools/i18n/es.json "hub_pages")
import sync_playground_kit as SK

hub = B.Site.hub_pages("es")
ok(hub.get("docs/interactive/index.html") == "es/interactivo/index.html" and len(hub) == 4
   and all((REPO / en).exists() and (REPO / t).exists() for en, t in hub.items()), "hub pages: the four Spanish hub pages exist and name their English page")
H = B.Site("/", "https://example.org/", REPO / "_never_written")
H.add(B.Page("README.md", "", "home"))
H.add(B.Page("es/README.md", "es/", "es", "es"))
H.has_interactive = True
for en, t in hub.items():          # as discover() and discover_es() copy them
    H.file_map[en], H.file_map[t] = "interactive/" + Path(en).name, t
H.pair_languages()
ok(H.html_alternates.get("es/interactivo/repaso.html") == ("interactive/review.html", "es/interactivo/repaso.html")
   and H.html_alternates.get("interactive/index.html") == ("interactive/index.html", "es/interactivo/index.html"), "hub pages: each Spanish hub page is paired with its English page")
ok(H.hub_url("es") == "es/interactivo/" and H.hub_url("en") == "interactive/"
   and 'href="/es/interactivo/">Playgrounds' in H.nav_html(H.page_at("es/")) and 'href="/interactive/">Playgrounds' in H.nav_html(H.page_at("")),
   "hub pages: the Spanish nav's Playgrounds goes to the Spanish hub, the English one is unchanged")
head = '<html lang="{}"><head><title>x</title>\n<link rel="canonical" href="https://example.org/{}">\n</head><body>{}</body></html>'
en_hub = H.pair_html(head.format("en", "interactive/", '<nav class="pg-links" aria-label="Links"><a class="pg-chip" href="../">Home</a></nav>'), "interactive/index.html", "en")
ok(en_hub.count('rel="alternate"') == 3 and '<link rel="alternate" hreflang="es-MX" href="https://example.org/es/interactivo/">' in en_hub
   and '<a class="pg-chip" href="../">Home</a><a class="pg-chip" href="../es/interactivo/" hreflang="es-MX" lang="es-MX">Español</a></nav>' in en_hub
   and "<script>" not in en_hub, "hub pages: an English hub page gets three hreflang lines and an Español chip in its own header")
es_ch = H.pair_html(head.format("es-MX", "es/interactivo/reto-parte-1.html", "<script>PG.start()</script>"), "es/interactivo/reto-parte-1.html", "es")
ok('hreflang="en" href="https://example.org/interactive/part-1-challenge.html"' in es_ch and "insertAdjacentHTML" in es_ch
   and "../../interactive/part-1-challenge.html" in es_ch and ">English<" in es_ch and es_ch.index("insertAdjacentHTML") > es_ch.index("PG.start()"),
   "hub pages: a page whose header the kit builds (the challenge) gets the English chip from a script after the page's own")
ok({"es/interactivo/", "es/interactivo/repaso.html", "interactive/", "interactive/review.html"} <= set(H.interactive_urls())
   and H.is_app_page("es/interactivo/reto-parte-1.html"), "hub pages: the Spanish hub pages are in the sitemap and checked as playground routes")
ok(SK.is_hub_index(REPO / "es/interactivo/index.html") and SK.is_hub_index(REPO / "docs/interactive/index.html")
   and not SK.is_hub_index(REPO / "es/interactivo/repaso.html") and REPO / "es/interactivo/certificado.html" in SK.pages(REPO, []),
   "hub pages: the kit sync covers the Spanish hub pages and draws the covers on the Spanish hub")

print("\nunit checks done:", "ALL PASS" if not FAILS else f"{len(FAILS)} FAILED")
sys.exit(1 if FAILS else 0)
