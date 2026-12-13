"""Episode 1 handout extras: the greedy strip, the chain of factors, the GPT-2 bars (answer 7 and the summary).

The toy tables print as tables in Before you start; a bar copy of them was dropped in QA (it repeated them).

Shape and rules: see figures/ep09/handout.py (the reference). Every number drawn here is computed from the
episode's own tables and asserted against worksheet.md, summary.md and the notebook's saved outputs.
"""
from __future__ import annotations

import json
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from handout_types import Dots, Fig, Lines, Place, Table, Template, Ticks
from svgkit import (
    FLAME_INK,
    FLAME_T,
    GOLD_INK,
    GOLD_T,
    GREY,
    GREY_L,
    NAVY,
    STEEL_INK,
    STEEL_T,
    Svg,
    fmt,
)

# ---------------------------------------------------------------- numbers from the episode
EP = Path(__file__).resolve().parents[4] / "Episode 01 - What an LLM Really Is"

TABLE1 = [("park", 0.35), ("door", 0.25), ("store", 0.15), ("beach", 0.10), ("vet", 0.05)]
OTHER1 = 0.10
TABLE2 = [("and", 0.50), (".", 0.30), ("with", 0.10)]
OTHER2 = 0.10
assert abs(sum(p for _, p in TABLE1) + OTHER1 - 1) < 1e-12 and abs(sum(p for _, p in TABLE2) + OTHER2 - 1) < 1e-12
assert [t for t, _ in TABLE1].index("beach") + 1 == 4                      # Problem 1c: rank 4
assert max(TABLE1, key=lambda x: x[1])[0] == "park" and max(TABLE2, key=lambda x: x[1])[0] == "and"  # Problem 2

CHAIN = [("dog", 0.10), ("ran", 0.40), ("to", 0.50), ("the", 0.50), ("park", 0.35)]
RUNNING = []
_p = 1.0
for _, f in CHAIN:
    _p *= f
    RUNNING.append(_p)
assert [round(r, 4) for r in RUNNING] == [0.10, 0.04, 0.02, 0.01, 0.0035]      # Problem 5 (answer, never drawn blank)
assert CHAIN[-1][1] == dict(TABLE1)["park"]                                    # the last factor is Table 1's park

# GPT-2 small after "The cat sat on the": read from the notebook's saved output
_out = "".join("".join(o.get("text", [])) for c in json.loads((EP / "notebook.ipynb").read_text())["cells"]
               if c["cell_type"] == "code" for o in c.get("outputs", []))
_top = re.search(r"p\( next \| 'The cat sat on the' \)\n((?:\s+'[^']+'\s+[\d.]+%\n)+)", _out)
GPT2 = [(m.group(1).strip(), float(m.group(2))) for m in re.finditer(r"'([^']+)'\s+([\d.]+)%", _top.group(1))][:5]
assert GPT2 == [("floor", 7.6), ("bed", 6.5), ("couch", 5.4), ("ground", 5.2), ("edge", 4.8)]
_mat = re.search(r"' mat' is rank (\d+), probability ([\d.]+)%", _out)
MAT = (int(_mat.group(1)), float(_mat.group(2)))
assert MAT == (31, 0.40) and MAT[0] - len(GPT2) - 1 == 25                      # "... 25 more ranks ..." (ranks 6 to 30)
assert round(sum(p for _, p in GPT2), 1) == 29.5                               # Problem 3 answer; not drawn on the worksheet
assert "sum to 1.0000" in _out and "|V| = 50,257" in _out


# ---------------------------------------------------------------- figure 2: the greedy strip (Problem 2)
def greedy_strip(uid: str) -> str:
    """Prints at 6.4in (614px) for 640 units (k = 0.959): labels of 9.8 units or more print at 7.1pt."""
    s = Svg(640, 150, uid, "The loop predict, pick, append, repeat, and a strip of tokens The dog ran to the followed "
                           "by two empty boxes to fill: the pick from Table 1, then the pick from Table 2")
    # the loop, small, on top (the worksheet version only)
    names = ["predict", "pick", "append", "repeat"]
    for i, n in enumerate(names):
        x = 4 + i * 92
        s.rect(x, 4, 70, 22, fill="#ffffff", stroke=NAVY, sw=1.1, rx=11)
        s.text(x + 35, 19, n, size=10.5, weight=600, anchor="middle")
        if i < 3:
            s.line(x + 72, 15, x + 90, 15, stroke=NAVY, w=1.2, arrow=True)
    s.path("M287,27 Q287,40 190,40 Q39,40 39,29", stroke=GREY, w=1.1, arrow=True)
    s.text(300, 36, "the loop from the video", size=9.8, fill=GREY, italic=True)
    # the strip
    toks = ["The", "dog", "ran", "to", "the", "", ""]
    bw, gap, y0, bh = 74, 19.0, 62, 36
    xs = [i * (bw + gap) for i in range(7)]
    for i, (x, t) in enumerate(zip(xs, toks)):
        if t:
            s.rect(x, y0, bw, bh, fill=STEEL_T, stroke=STEEL_INK, sw=1, rx=4)
            s.text(x + bw / 2, y0 + 23, t, size=13, weight=600, anchor="middle")
        else:
            s.rect(x, y0, bw, bh, fill="#ffffff", stroke=GOLD_INK, sw=1.8, rx=4, dash="5 3")
        if i < 6:
            s.line(x + bw + 2, y0 + bh / 2, x + bw + gap - 2, y0 + bh / 2, stroke=GREY, w=1.2, arrow=True)
    # prefix brace under the five given tokens
    s.path(f"M{fmt(xs[0])},{y0 + bh + 6} L{fmt(xs[0])},{y0 + bh + 11} L{fmt(xs[4] + bw)},{y0 + bh + 11} "
           f"L{fmt(xs[4] + bw)},{y0 + bh + 6}", stroke=GREY, w=1)
    s.text((xs[0] + xs[4] + bw) / 2, y0 + bh + 24, "the prefix we start from", size=10, fill=GREY, anchor="middle")
    for k, x in enumerate(xs[5:]):
        s.text(x + bw / 2, y0 + bh + 17, f"Table {k + 1}:", size=10.5, weight=700, fill=GOLD_INK, anchor="middle")
        s.text(x + bw / 2, y0 + bh + 30, "pick the top", size=10, fill=GOLD_INK, anchor="middle")
    return s.render()


# ---------------------------------------------------------------- figure 3: the chain of five factors (Problem 5)
def chain(uid: str, answer: bool = False) -> str:
    """Prints at 6.4in (614px) for 640 units (k = 0.959): labels of 9.8 units or more print at 7.1pt."""
    s = Svg(640, 158, uid, "Five token boxes dog, ran, to, the, park joined by multiplication signs, with the factors "
                           "0.10, 0.40, 0.50, 0.50, 0.35 given, and a row of running-product boxes below: the first is "
                           "0.10, the other four are empty to fill in")
    bw, gap = 96, 40.0
    xs = [i * (bw + gap) for i in range(5)]
    s.text(0, 11, "the five factors (given)", size=10, fill=GREY, italic=True)
    for i, ((tok, f), x) in enumerate(zip(CHAIN, xs)):
        s.rect(x, 18, bw, 46, fill=STEEL_T, stroke=STEEL_INK, sw=1, rx=4)
        s.text(x + bw / 2, 37, tok, size=12.5, weight=700, anchor="middle")
        s.text(x + bw / 2, 56, f"{f:.2f}", size=12, weight=600, anchor="middle")
        if i < 4:
            cx = x + bw + gap / 2
            s.circle(cx, 41, 11, fill="#ffffff", stroke=NAVY, sw=1.2)
            s.text(cx, 46, "×", size=14, weight=600, anchor="middle")
    s.text(0, 90, "running product after each token (multiply the last box by the next factor)", size=10, fill=GREY,
           italic=True)
    for i, ((tok, f), x) in enumerate(zip(CHAIN, xs)):
        last = i == 4
        if i == 0:
            s.rect(x, 98, bw, 34, fill="#f1f4f8", stroke=GREY_L, sw=1, rx=4)
            s.text(x + bw / 2, 120, f"{RUNNING[0]:.2f}", size=12, weight=600, fill=GREY, anchor="middle")
        else:
            s.rect(x, 98, bw, 34, fill=GOLD_T if (answer and last) else "#ffffff", stroke=GOLD_INK if last else NAVY,
                   sw=2 if last else 1.2, rx=4)
            if answer:
                s.text(x + bw / 2, 120, f"{RUNNING[i]:.4f}".rstrip("0").rstrip("."), size=12, weight=700, anchor="middle")
        if i < 4:
            s.line(x + bw + 3, 115, x + bw + gap - 3, 115, stroke=GREY, w=1.2, arrow=True)
    s.text(xs[4] + bw, 148, "this box is P(dog ran to the park | The)", size=10, weight=700, fill=GOLD_INK, anchor="end")
    return s.render()


# ---------------------------------------------------------------- figure 4: GPT-2 after "The cat sat on the" (answer 7)
def gpt2_bars(uid: str, W: int = 640) -> str:
    """ANSWER overlay for Problem 7. Printed under the answer at 645px for 640 units (k = 1.0): labels 9.8+ units."""
    s = Svg(W, 186, uid, "GPT-2 small after The cat sat on the: floor 7.6 percent, bed 6.5, couch 5.4, ground 5.2, "
                         "edge 4.8, then 25 more ranks, then mat at rank 31 with 0.40 percent, which a lookup "
                         "would have put at rank 1")
    lab_x, bar_x, per, top, step, hh = 92, 100, 40.0, 6, 21, 15     # 10 percent spans 400 units

    def bar(y, rank, name, p, fill, ink):
        s.text(lab_x, y + 12, f"#{rank} {name}", size=10.5, anchor="end", weight=600)
        s.rect(bar_x, y, p * per, hh, fill=fill, stroke=ink, sw=0.9, rx=1.5)
        s.text(bar_x + p * per + 5, y + 12, f"{p:.1f}%" if p >= 1 else f"{p:.2f}%", size=10.5, weight=700, fill=ink)
    for i, (name, p) in enumerate(GPT2):
        bar(top + i * step, i + 1, name, p, STEEL_T, STEEL_INK)
    yb = top + 5 * step                                            # the break row
    s.text(lab_x, yb + 11, "…", size=12, anchor="end", fill=GREY, weight=700)
    s.text(bar_x + 4, yb + 11, f"{MAT[0] - len(GPT2) - 1} more ranks", size=10.2, fill=GREY, italic=True)
    ym = yb + step
    bar(ym, MAT[0], "mat", MAT[1], FLAME_T, FLAME_INK)
    s.text(bar_x + MAT[1] * per + 52, ym + 12, "a lookup would have put it at #1", size=10.5, weight=700, fill=FLAME_INK)
    base = ym + step + 2
    s.line(bar_x, top, bar_x, base, stroke=NAVY, w=1.2)
    s.line(bar_x, base, bar_x + 10 * per, base, stroke=NAVY, w=1.2)
    for t in (0, 2, 4, 6, 8, 10):
        s.line(bar_x + t * per, base, bar_x + t * per, base + 4, stroke=NAVY, w=1)
        s.text(bar_x + t * per, base + 15, f"{t}%", size=10.2, fill=GREY, anchor="middle")
    s.text(bar_x + 5 * per, base + 29, "probability of the next token (GPT-2 small, measured)", size=10.2, fill=GREY,
           anchor="middle", italic=True)
    return s.render()


# ---------------------------------------------------------------- figure 5 (summary, Rules card): GPT-2's real next-token table
def gpt2_mini(uid: str) -> str:
    """Prints at the foot of the summary's Rules card (about 3.25in = 312px): drawn at 312 units, 1 unit = 1px, labels
    9.6 units or more (7.2pt). Rule 1 made concrete: one probability per next token (top five and "mat" shown), and the
    mistake to avoid: a lookup would put "mat" first; the model put it at rank 31."""
    s = Svg(312, 158, uid, "GPT-2 small after The cat sat on the: floor 7.6 percent, bed 6.5, couch 5.4, ground 5.2, "
                           f"edge 4.8, then {MAT[0] - len(GPT2) - 1} more ranks, then mat at rank {MAT[0]} with "
                           f"{MAT[1]:.2f} percent, where a lookup would have put it first")
    s.text(0, 11, "GPT-2 small, after “The cat sat on the”", size=10, weight=700)
    lab_x, bar_x, per, top, step, hh = 70, 76, 22.0, 20, 17, 12          # 1 percent spans 22 units
    def bar(y, rank, name, p, fill, ink):
        s.text(lab_x, y + 10, f"#{rank} {name}", size=9.8, anchor="end", weight=600, fill=ink if ink == FLAME_INK else NAVY)
        s.rect(bar_x, y, max(p * per, 2), hh, fill=fill, stroke=ink, sw=0.9, rx=1.5)
        s.text(bar_x + max(p * per, 2) + 4, y + 10, f"{p:.1f}%" if p >= 1 else f"{p:.2f}%", size=9.8, weight=700, fill=ink)
    for i, (name, p) in enumerate(GPT2):
        bar(top + i * step, i + 1, name, p, STEEL_T, STEEL_INK)
    yb = top + 5 * step
    s.text(lab_x, yb + 10, "…", size=11, anchor="end", fill=GREY, weight=700)
    s.text(bar_x + 4, yb + 10, f"{MAT[0] - len(GPT2) - 1} more ranks, then", size=9.6, fill=GREY, italic=True)
    ym = yb + step
    bar(ym, MAT[0], "mat", MAT[1], FLAME_T, FLAME_INK)
    s.text(bar_x + 44, ym + 10, "· a lookup would put it at #1", size=9.8, weight=700, fill=FLAME_INK)
    s.line(bar_x, top - 3, bar_x, ym + hh + 3, stroke=NAVY, w=1.1)
    s.text(0, 150, f"all {50257:,} tokens get a probability; together they add to 1", size=9.6, fill=GREY, italic=True)
    return s.render()


def chain_answer(uid: str) -> str:
    return chain(uid, answer=True)


FIGURES = {"greedy-strip": greedy_strip, "chain": chain, "gpt2-bars": gpt2_bars,
           "gpt2-mini": gpt2_mini, "chain-answer": chain_answer}

WORKSHEET = [
    Place("chain-answer", "answer:5", "Problem 5: the running product, one factor at a time.", width="full"),
    Place("gpt2-bars", "answer:7", "Problem 7: where “mat” landed.", width="full"),
]
SUMMARY = [
    Place("gpt2-mini", "rules", ""),
]
PROCEDURE = [("Start with a prefix", "the text so far"), ("Score each token", "a probability each"),
             ("Pick one", "greedy: top · sample"), ("Append it", "add it to the text"),
             ("Repeat", "back to the prefix")]
WORKSPACE = {
    1: [Template("(a) 0.35 + 0.25 + 0.15 = 0.75;  0.75 + __ + __ + __ = __   (should be __)\n"
                 "(b) top three: __ + __ + __ = __\n(c) “beach” is rank __"), Dots("XS")],
    2: [Fig("greedy-strip", width="6.4in"), Lines(1, "The text you end with:")],
    3: [Ticks("(a) Guess first: the top five hold",
              ["more than half", "less than half"]),
        Template("(b) 7.6 + 6.5 + 5.4 + 5.2 + 4.8 = __ %\n100 − __ = __ % is left for the other 50,252 tokens"),
        Dots("XS")],
    4: [Template("(a) out of 100 draws:  door ≈ __   park ≈ __   vet ≈ __"),
        Lines(2, "(b) Can greedy decoding ever return “door”? Why or why not?")],
    5: [Fig("chain", width="6.4in"), Lines(2, "(b) Why is the product so much smaller than any factor?")],
    6: [Template("124,000,000 × 2 = __ bytes = __ MB"), Dots("XS")],
    7: [Template("rank of “mat”: __   probability: __ %   a lookup would give rank: __"),
        Lines(4, "Why the student is wrong:")],
    8: [Lines(2, "(a) Where does the model’s knowledge live? Which numbers show it?"),
        Lines(6, "(b) Othello and taxi: what did each study find, and why do the two together matter?")],
    9: [Table(["", "bytes per parameter", "weights in GB", "fits in 80 GB? (yes / no)", "GB left"],
              [["(a)", "2", "", "", ""], ["(b)", "1", "", "", ""], ["(c)", "0.5", "", "", ""]], full=True),
        Lines(2, "(d) What else must the left-over space hold?")],
}
