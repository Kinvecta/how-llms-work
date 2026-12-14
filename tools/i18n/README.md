# Translated editions: how the tooling finds the words

The Spanish (es-MX) edition reuses every English tool: the site build, the figures, the handout PDFs, the playground
kit and the checks. Nothing is forked. The words live here, as data.

| File | What it holds | Who reads it |
|---|---|---|
| `es.json` | Shared Spanish: the translated docs pages (`docs_pages`, below), handout labels (`handout`, `handout_levels`), the markdown keywords the handout builder parses (`handout_markdown`), the site's section ids (`site_sections`), the playground kit's buttons and messages (`playground_kit`), words a figure may keep (`keep`: ln, MSE, nats) | `tools/handout_render.py`, `tools/site_figures.py`, `tools/sync_playground_kit.py` |
| `review-part-N_es.json` | One review sheet: the strings of its figures (`tools/handout-kit/figures/review-part-N/`), as for an episode | `tools/site_figures.py`, `tools/handout_render.py` |
| `epNN_es.json` | One episode: `"strings"`, every English string its figures print (kit figures, site-only figures, kit captions, procedure, work areas) mapped to Spanish; optional `"figures"`, per-figure overrides (below) | `tools/site_figures.py` (site), `tools/handout_render.py` (PDFs), `tools/sync_playground_kit.py` (hero figure) |
| `__init__.py` | `Translator`: draws the English figure, then swaps each text run, aria-label and title through the table. Geometry and numbers never change | the three tools above |
| `extract.py` | Lists an episode's strings, with "" for each missing one | you |

A string that needs a translation and has none fails the build by name, so an English label can never slip onto a
Spanish page, and a changed English label shows up as a missing string.

## One English string, two translations: per-figure overrides

The flat `"strings"` table gives each English string one translation for the whole episode. When one figure needs a
different one (Episode 1: the toy figures say "El perro corrió hacia el", while the real GPT-2 figure
`ep01-chain-of-factors` keeps "The cat sat on the"), add a `"figures"` block next to `"strings"`:

```json
"figures": {
  "greedy-strip": {"The": "El", "the": "el"},
  "ep01-chain-of-factors": {"The": "The", "the": "the"}
}
```

- The key is the figure's name: the kit's `FIGURES` key (`greedy-strip`, `chain-answer`; an answer variant is its own
  figure) or the site figure's name (`ep01-chain-of-factors`; its phone drawing uses the same name).
- While that figure is drawn and translated (`Translator.fn(fn, name)`, `Translator.svg(svg, name)`), its block is
  looked up first, then the flat table. `label_len` sees the same answer.
- To keep an English string in one figure, map it to itself in that figure's block.
- `extract.py --missing` still reports a string with no entry in either place. English output never reads the block.

## Add an episode: checklist (example: Episode 8)

Read first: the canon (titles, glossary, "1 de 2" arc titles), and `es/Episodio 07 - La pérdida, a mano/` as the model.

**Files.** Folder `es/Episodio 08 - Máxima verosimilitud/` (canon title). Keep the English file names: `README.md`,
`worksheet.md`, `summary.md`, `research-brief.md`, `notebook.ipynb`, `playground.html`, `playground.jpg`,
`transcripcion/Episodio 08 - transcripcion.txt`. The build maps them to `es/08/`, `es/08/worksheet/` and so on.

**README.**
- [ ] Badges as in Ep 7: YouTube (en inglés), Colab, Kaggle, download (all three to the Spanish notebook), hoja de
  ejercicios, resumen, playground, informe de investigación, diapositivas (PDF en inglés), transcripción traducida, Short.
- [ ] Video line, word for word: `**Video en español:** próximamente. Mientras tanto, puedes ver la [versión en inglés](URL) · [Página del episodio en inglés](../../Episode .../)`.
  When the Spanish video exists, it replaces this line and the English chapter times.
- [ ] The `> **Un aviso sobre el inglés.** ...` block under it (what is still English; the toy words and their translations; same numbers).
- [ ] Facts line `**Duración:** M:SS (video en inglés) · **Parte II:** ... · **Matemáticas:** ... · **Código:** ...`.
- [ ] Chapters: keep the English times, say they are the English video's, link **Pruébalo** to `.../es/08/playground.html#scene&m=N`.
- [ ] Headings the tools look for: `## Ideas clave`, `## Resuelto a mano`, `## Términos clave`; the try-it section is
  `## Inténtalo` (Ep 1-6 convention; "Pruébalo" is only the mission link text). Labels: `> **En palabras sencillas.**`,
  `**Qué observar:**`, `<summary>Para profundizar: ...</summary>`, notebook table header `Parte | Qué muestra | Coincide con el video`.
- [ ] Arc titles: "Qué significa aprender, 1 de 2: ..." / "2 de 2: ...", lowercase after the colon; never "parte" for an
  episode ("Primera parte" only for the parts inside one episode).
- [ ] Next/previous: a Spanish page when it exists, else the English page with "(en inglés)".

**Worksheet and summary.** Headings: `## Antes de empezar`, `## Problema 0: ...`, `**Paso N: ...**`, `## Problemas`,
`### Básicos: ... (unos N minutos)`, `### Reto: ... (unos N minutos más)`, `### De episodios anteriores`,
`### Para profesionales (opcional)`, `## Respuestas`, `> **Pista.**`, `Compruébalo en vivo:` / `En código:`; summary:
`## La gran idea`, `## Las reglas`, `## El ejemplo resuelto`, `## El error que debes evitar`, `## Términos clave` (with
`Definiciones:`), `## A dónde ir después`. Write "MSE" in formulas and work lines, as on the web pages.

**Figures.**
- [ ] Copy the English markers (`<!--fig new:ep08-NAME | ...-->`, `<!--fig ep08:NAME | ...-->`) and translate only the caption.
- [ ] `python3 tools/i18n/extract.py ep08 es > /tmp/ep08.json`, save its `"strings"` as `tools/i18n/ep08_es.json`, fill every
  value, repeat with `--missing` until it says 0.
- [ ] One entry per English string: the same English string gets the same Spanish everywhere in the episode. If one
  English word needs two translations in two places (gender, context), choose wording that works in both; if none does
  and the two places are different figures, use a per-figure override (above); inside one figure, stop and ask.
- [ ] Labels must fit: the build checks size on a phone, not width. Look at every figure at 390 px and in the PDFs, and
  shorten the Spanish where a label runs out of its box or touches another.

**Playground.**
- [ ] Copy the English page; `<html lang="es-MX">`; translate visible strings only (keep ids, scene ids, `#scene&m=N`,
  numbers and layout constants); `page: BASE + 'es/08/'`, `notebook:` the Spanish Colab link, `episodeLabel: 'Episodio 8'`.
- [ ] `python3 tools/sync_playground_kit.py` (adds the kit's Spanish words), then `--check`.
- [ ] Open every scene at 1440 and 390 and check the canvas labels (drawn on canvas, so no tool checks them); shorten
  colliding ones. Run each mission, open its hints and "Muéstrame la respuesta", and look for English.
- [ ] `playground.jpg`: 1280 × 720 JPEG (quality 85) of the built page `es/08/playground.html`, first scene, with the
  how-it-works strip dismissed (localStorage `kinvecta.pg.v2` = `{v:2, eps:{}, seen:{how:1, drag:1}, migrated:{}}`).

**Notebook.** Translate markdown, comments and printed strings; leave code, variable names and checks alone; then
`python3 tools/check_notebooks.py --write "es/Episodio 08 - .../notebook.ipynb"`.

**Transcript.** Header lines: title with "episodio N: ..."; "Traducción al español de la transcripción del video en
inglés. No son subtítulos de un video en español: ..."; "Narrado por Mark (clon de IA de su propia voz), en inglés.";
"Video (en inglés): URL"; the English transcript note, translated; English timestamps.

**Brief.** Translate everything; the sources table stays verbatim under `## Fuentes (en inglés)`; source IDs unchanged.
English quotes stay in English with a Spanish gloss: `"..." (es decir, ...)`.

**PDFs.** `python3 tools/build_handouts.py --lang es 8`. A summary must fit on one page: shorten the Spanish, not the CSS.

**Index pages.**
- [ ] `es/README.md`: move the episode from "por ahora solo en inglés" into "Los videos en español" (duration with
  "(video en inglés)" until the Spanish video exists), renumber that heading ("Los episodios 9 al 13 ..."), update the NOTE.
- [ ] The previous Spanish episode's `**Siguiente:**` line: point it at the new Spanish page.

**Checks.** `build_site.py --base / --out /tmp/x`, `check_links.py`, `check_sources.py`, `check_worksheets.py` (compares
the Spanish sheets' numbers with the English), `check_notebooks.py`, `test_site_features.py`, `sync_playground_kit.py --check`,
`ruff check tools/`.

## Rebuilding Episodes 1 to 6 in this format

They already have Spanish videos. Keep their Spanish video links, their chapters with Spanish timestamps, and their
existing Spanish transcripts (`transcripcion/`); drop the "Video en español: próximamente" line and the "(video en inglés)"
notes. Everything else (badges, worksheet, summary, brief, notebook, playground, figures) follows the checklist above.

## Translated docs pages (syllabus, start page, review sheets, sources, community)

`es.json` `"docs_pages"` maps each English page to its Spanish file: `course/README.md` → `es/curso.md`,
`docs/start-where-you-are.md` → `es/empieza-donde-estas.md`, `docs/review-part-N.md` → `es/repaso-parte-N.md`,
`docs/sources.md` → `es/fuentes.md`, `docs/community.md` → `es/comunidad.md`, `docs/glossary.md` → `es/glosario.md`.
The build maps `es/<name>.md` to `es/<name>/` as before; the table only adds:

- **Pairing.** The two pages link to each other (`hreflang`, and the English/Español switch goes to the same page).
  On an English page this adds the three `<link rel="alternate">` lines and changes the switch's target; nothing else.
- **Role.** The Spanish syllabus is a syllabus (kind `course`: episode sidebar). A Spanish review sheet is a worksheet:
  hints and answers become reveals, and it draws the English sheet's figures (`Page.kit`, e.g. `review-part-1`) with the
  words of `review-part-N_es.json` (`python3 tools/i18n/extract.py review-part-1 es --missing` must say 0). Its PDF:
  `python3 tools/build_handouts.py --lang es review` writes `es/repaso-parte-N.pdf` (title line `# Repaso de la parte I: ...`,
  "unos N minutos" in the lead, `> **Pista.**`, `## Problemas`, `## Respuestas`).
- **Nav.** On Spanish pages, "Episodios" goes to `es/curso/#episodios` (the syllabus' `## Episodios` heading), "Empieza aquí"
  to the Spanish start page and "Práctica" to `es/practica/`, a generated index of the Spanish worksheets and summaries
  (the Spanish twin of `practice/`, paired with it). Each item appears only when its Spanish page exists.
- **Checks.** `check_sources.py` reads `es/fuentes.md` as a copy of the registry: same IDs in the same order, the same
  source and link cells byte for byte, the same retired IDs; only prose, headings and the "Kind and note" and "Cited in"
  columns are translated. `check_worksheets.py` checks the Spanish review sheets like the episode sheets (every stated value,
  and exactly the English numbers).

To add a page: write the Spanish file under `es/`, add the pair to `"docs_pages"`, and link to it from the Spanish pages
in place of the English one (drop the "(en inglés)"). Not translated, on purpose: `docs/community-threads.md` (opening
posts for GitHub Discussions) and `docs/releases/` (release notes); Spanish pages link them with "(en inglés)".

## Translated playground hub (hub, review, Part I challenge, completion page)

`es.json` `"hub_pages"` maps each English hub page to its Spanish file: `docs/interactive/index.html` → `es/interactivo/index.html`,
`review.html` → `repaso.html`, `part-1-challenge.html` → `reto-parte-1.html`, `certificate.html` → `certificado.html`.
The Spanish pages are copies of the English ones with every visible string in Spanish; ids, scene ids, `#roundN&m=K` hashes,
numbers and the localStorage store (`kinvecta.pg.v2`, shared by both languages) are unchanged. They link the Spanish
playgrounds (`../NN/playground.html`), and the Spanish playgrounds' `hub:` points at `es/interactivo/`.

- **Build.** `tools/build_site.py` copies `es/interactivo/` to the same path on the site, adds the pages to the sitemap,
  and pairs each page with its English page: three `<link rel="alternate">` lines after the canonical link, and an
  English/Español chip at the end of the page's own header (`.pg-links`); the challenge, whose header the kit builds,
  gets the chip from one line of script before `</body>`. On the English pages nothing else changes. The Spanish nav's
  "Playgrounds" goes to `es/interactivo/`. The Spanish hub gets a Spanish `CollectionPage` JSON-LD.
- **Kit.** `tools/sync_playground_kit.py` syncs the Spanish hub pages like the playgrounds (kit, `window.PG_I18N`) and draws
  the Spanish hub's card covers with the episode's Spanish words (`epNN_es.json`; a missing string stops the sync).
- **Changing an English hub page.** Make the same change in the Spanish page, then `python3 tools/sync_playground_kit.py`.
- **Math panel.** The challenge shows a rule as a sentence when it has three plain words in a row, else as a formula. A
  Spanish formula label that would read as a sentence ("regla de la potencia: ...") has a no-break space between "de" and
  "la", so it keeps the formula style of the English line.
- **Review cards** keep the words of the page that saved them: a mission answered in English shows an English card on the
  Spanish review page, and the other way round.

A new language: add `<lang>.json` with the same keys as `es.json`. The site build knows one translated folder today (`es/`, `LABELS["es"]` in `tools/build_site.py`); a second one needs those two added.
