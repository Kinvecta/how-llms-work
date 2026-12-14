"""List every English string an episode's figures print, with its translation from tools/i18n/epNN_<lang>.json.

    python3 tools/i18n/extract.py ep07 es            # the table as JSON, "" where a translation is missing
    python3 tools/i18n/extract.py ep07 es --missing  # only the missing strings (exit 1 if there are any)

It draws every figure of the episode's handout kit (tools/handout-kit/figures/epNN/handout.py) and every site-only figure
named epNN-... (tools/site_figures_new*.py, both the wide and the phone drawing), and reads the kit's captions,
procedure and work areas: the same strings the site and the handouts look up. It also reads the caption of the
episode's playground hero figure (FIGS in tools/sync_playground_kit.py), which sync translates on a translated page.
Paste the output into tools/i18n/epNN_<lang>.json as its "strings" and fill in the empty values. Words in the language's "keep" list
(tools/i18n/<lang>.json) need no entry.
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

TOOLS = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(TOOLS))
import site_figures
import sync_playground_kit

import i18n


class Recorder(i18n.Translator):
    """Records every string that needs a translation, in the order the figures print them."""

    def __init__(self, key, lang):
        super().__init__(key, lang)
        self.seen: list[str] = []

    def __call__(self, s):
        if self.needs(s) and s not in self.seen:
            self.seen.append(s)
        return super().__call__(s)


def strings(key: str, lang: str) -> Recorder:
    rec = Recorder(key, lang)
    kit = rec.kit(site_figures.load_kit(key))
    if kit is not None:
        for name, fn in kit.FIGURES.items():
            fn(name)
    new = site_figures.new_figures()
    stacked = site_figures.new_stacked()
    for name in sorted(n for n in new if n.startswith(key + "-")):
        rec.svg(new[name](name), name)
        if name in stacked:
            rec.svg(stacked[name](name + "m"), name)
    figs = sync_playground_kit.FIGS.get(int(key[2:])) if key[2:].isdigit() else None
    if figs and figs["hero"]:   # the playground hero's caption: sync_playground_kit.hero_template translates it
        rec(figs["caption"])
    return rec


def main(argv: list[str]) -> int:
    if len(argv) < 2:
        print(__doc__)
        return 2
    key, lang = argv[0], argv[1]
    rec = strings(key, lang)
    if "--missing" in argv:
        for s in rec.missing:
            print(json.dumps(s, ensure_ascii=False))
        print(f"{len(rec.missing)} missing of {len(rec.seen)}", file=sys.stderr)
        return 1 if rec.missing else 0
    table = {s: rec.table.get(s, "") for s in rec.seen}
    out = {"strings": table, **({"figures": rec.figures} if rec.figures else {})}
    print(json.dumps(out, ensure_ascii=False, indent=1))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
