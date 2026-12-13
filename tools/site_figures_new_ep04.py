"""Site-only figures for Episode 4 (Probability, Entropy and Perplexity), drawn for the website's episode page.

tools/site_figures_new.py merges NEW_FIGURES and NEW_STACKED from this module (see its docstring for the rules). An
episode README places a figure with a marker comment on its own line:

    <!--fig new:ep04-NAME | Caption.-->

The kit's Episode 4 figures draw the worksheet's numbers (Model C = 0.5 / 0.25 / 0.25, the probabilities 1, 0.5, 0.25
and 0.1); these three draw the episode's own: the GPT-2 factors 0.22 and 0.45, Model A's 0.30 / 0.20 / 0.15 / 0.35,
Model B's 0.97 / 0.01, and the four perplexities of the README's last worked table. Every number is computed from
the episode's formulas and asserted against the README's text before it is drawn.

Each drawing function is fn(uid, stack=False). stack=True is the phone version: a narrower layout (and, for the
two-panel figure, the panels one above the other) so every label prints at 10px or more on a 390px phone.
"""
from __future__ import annotations

import math
import sys
from collections.abc import Callable
from pathlib import Path

KIT_FIGURES = Path(__file__).resolve().parent / "handout-kit" / "figures"
if str(KIT_FIGURES) not in sys.path:
    sys.path.insert(0, str(KIT_FIGURES))

from svgkit import (
    FLAME_INK,
    FLAME_T,
    GOLD_INK,
    GOLD_T,
    GREY,
    NAVY,
    RULE,
    STEEL_INK,
    STEEL_T,
    Svg,
    esc,
    fmt,
    num,
)

WHITE = "#ffffff"


def _halo(s: Svg, x, y, text, size=10.2, weight=400, fill=NAVY, anchor="start", halo=3):
    """A label with a white halo (the figure's own background), so it reads over a line without hiding it."""
    s.add(f'<text x="{fmt(x)}" y="{fmt(y)}" font-size="{size}" font-weight="{weight}" fill="{fill}" text-anchor="{anchor}"'
          f' stroke="{WHITE}" stroke-width="{halo}" stroke-linejoin="round" paint-order="stroke">{esc(text)}</text>')


# ---------------------------------------------------------------- the episode's numbers (README, Key ideas and Worked by hand)
def surprisal(p: float) -> float:
    return -math.log(p)                                # nats


MODEL_A = {"mat": 0.30, "floor": 0.20, "sofa": 0.15, "other": 0.35}   # the episode's toy model
MODEL_B = {"mat": 0.01, "floor": 0.01, "sofa": 0.97, "other": 0.01}   # the confident one
assert abs(sum(MODEL_A.values()) - 1) < 1e-12 and abs(sum(MODEL_B.values()) - 1) < 1e-12

TERMS_A = {w: p * surprisal(p) for w, p in MODEL_A.items()}           # p x (-ln p): one term of the entropy
H_A = sum(TERMS_A.values())
TERMS_U = [0.25 * surprisal(0.25)] * 4
H_U = sum(TERMS_U)
TERMS_B = {w: p * surprisal(p) for w, p in MODEL_B.items()}
H_B = sum(TERMS_B.values())
assert [round(t, 3) for t in TERMS_A.values()] == [0.361, 0.322, 0.285, 0.367] and round(H_A, 3) == 1.335
assert [round(t, 3) for t in TERMS_U] == [0.347] * 4 and round(H_U, 3) == 1.386 and round(H_U / math.log(2), 2) == 2.0
assert round(TERMS_B["sofa"], 3) == 0.030 and round(TERMS_B["mat"], 3) == 0.046 and round(H_B, 2) == 0.17
assert round(H_A / math.log(2), 2) == 1.93 and round(H_B / math.log(2), 2) == 0.24
assert [round(surprisal(p), 3) for p in MODEL_A.values()] == [1.204, 1.609, 1.897, 1.050]
assert round(surprisal(0.01), 3) == 4.605 and round(surprisal(0.97), 3) == 0.030

# the chain rule on GPT-2 small's two measured factors (README rounds them to 0.22 and 0.45), then all ten scored tokens
P_ON, P_THE = 0.22, 0.45
assert round(P_ON * P_THE, 3) == 0.099
assert (round(surprisal(P_ON), 2), round(surprisal(P_THE), 2)) == (1.51, 0.80)
AVG2 = (surprisal(P_ON) + surprisal(P_THE)) / 2
assert round(AVG2, 2) == 1.16 and round(math.exp(AVG2), 1) == 3.2 and abs(math.exp(AVG2) - 1 / math.sqrt(0.099)) < 0.01
GPT2 = {"cat": 0.000101484, "sat": 0.000703646, "on": 0.223966, "the": 0.453700, "mat": 0.00404395,
        "because": 0.00116167, "it": 0.217075, "was": 0.319922, "tired": 0.0226520, ".": 0.273240}   # notebook Setup cell
P_SENT = math.prod(GPT2.values())
LN_SENT = sum(surprisal(p) for p in GPT2.values())
AVG10 = LN_SENT / len(GPT2)
assert len(GPT2) == 10 and round(P_SENT * 1e17, 1) == 1.5 and round(LN_SENT, 1) == 38.8
assert round(AVG10, 2) == 3.88 and round(math.exp(AVG10)) == 48
# the eight factors from "on" to ".": what is left of the bar after "The cat sat" (the first two factors, "cat" and "sat", come before it)
P_EIGHT = math.prod(v for k, v in GPT2.items() if k not in ("cat", "sat"))
assert len(GPT2) - 2 == 8 and round(P_EIGHT * 1e10, 1) == 2.1 and abs(P_EIGHT * GPT2["cat"] * GPT2["sat"] - P_SENT) < 1e-30

# the four perplexities of the README's table: (what, average surprisal in nats, perplexity as the README prints it)
PP_ROWS = [
    ("One token, “mat” under Model A", surprisal(0.30), "3.33"),
    ("Two tokens, GPT-2: “on”, “the”", AVG2, "≈ 3.2"),
    ("Whole sentence, GPT-2, 10 tokens", 3.88, "≈ 48"),
    ("“mat” under Model B (0.01)", surprisal(0.01), "100"),
]
assert round(PP_ROWS[0][1], 3) == 1.204 and round(math.exp(PP_ROWS[0][1]), 2) == 3.33 and abs(math.exp(PP_ROWS[0][1]) - 1 / 0.30) < 1e-9
assert round(PP_ROWS[1][1], 2) == 1.16 and round(math.exp(PP_ROWS[1][1]), 1) == 3.2
assert round(PP_ROWS[2][1], 2) == 3.88 and round(math.exp(PP_ROWS[2][1])) == 48
assert round(PP_ROWS[3][1], 3) == 4.605 and round(math.exp(PP_ROWS[3][1])) == 100


# ---------------------------------------------------------------- 1. the chain rule as shrinking slices
def chain_slices(uid: str, stack: bool = False) -> str:
    """Key ideas: each factor takes a fraction of what is left, so the product only shrinks. The bars are drawn to scale.
    stack=True is the phone version: a narrower drawing, so the labels print at 10px or more on a 390px phone."""
    W, H = (290, 262) if stack else (340, 262)
    size = 10.4
    s = Svg(W, H, uid,
            "The chain rule as shrinking slices of probability, drawn to scale. All the probability after the words The cat "
            "sat is a bar of width 1. The factor 0.22, the probability of the word on, keeps a slice of width 0.22. The "
            "factor 0.45, the probability of the word the, keeps 0.45 of that slice, width 0.099. All "
            "eight factors, on to the full stop, together leave about 2 times 10 to the minus 10 of the bar, far too thin to "
            "draw; all ten factors, cat to the full stop, give 1.5 times 10 to the minus 17. In logs the two factors add: "
            "1.51 plus 0.80 is 2.31, and the ten surprisals add to 38.8 nats")
    L, BW = 10.0, W - 20.0                                    # left edge, and the width that stands for probability 1
    rows = [
        ("after “The cat sat”: all the probability", 1.0, "1", STEEL_T, STEEL_INK),
        ("× p(on | The cat sat) = 0.22", P_ON, "0.22", STEEL_T, STEEL_INK),
        ("× p(the | The cat sat on) = 0.45", P_ON * P_THE, "0.099", GOLD_T, GOLD_INK),
    ]
    y = 8.0
    for label, w, tag, fill, ink in rows:
        s.text(L, y + 9, label, size=size, weight=700)
        s.rect(L, y + 15, w * BW, 20, fill=fill, stroke=ink, sw=1.4, rx=2)
        inside = w * BW > 60
        s.text(L + (w * BW) / 2 if inside else L + w * BW + 6, y + 29.5, tag, size=size, weight=700,
               anchor="middle" if inside else "start", fill=NAVY if inside else ink)
        y += 48
    # the eight-factor slice: a hairline, because 2e-10 of the bar is far less than a pixel
    s.text(L, y + 9, "… after all eight factors, “on” to “.”", size=size, weight=700)
    s.line(L, y + 14, L, y + 36, stroke=FLAME_INK, w=2.2)
    s.text(L + 8, y + 29.5, "≈ 2 × 10⁻¹⁰", size=size, weight=700, fill=FLAME_INK)
    s.text(L + 8 + 78, y + 29.5, "(too thin to draw)", size=size, fill=GREY)
    # the same story in logs: the factors add
    ly = y + 56
    s.line(L, ly - 12, W - L, ly - 12, stroke=RULE, w=0.8)
    s.text(L, ly + 3, "as logs, the factors add:", size=size, weight=700)
    s.text(L, ly + 18, "(−ln 0.22) + (−ln 0.45) = 1.51 + 0.80 = 2.31", size=size)
    s.text(L, ly + 33, "all ten factors, “cat” to “.”: 1.5 × 10⁻¹⁷", size=size)
    s.text(L, ly + 48, "their ten surprisals add to 38.8 nats", size=size)
    return s.render()


# ---------------------------------------------------------------- 2. entropy: the surprisal curve, and its terms
def entropy_terms(uid: str, stack: bool = False) -> str:
    """Worked by hand, block 2: left, -ln p with Model A's four words and Model B's two values marked; right, the terms
    p x (-ln p) laid end to end, so each model's bar is as long as its entropy. stack=True: the panels one above the other."""
    alt = ("Two panels. Left: the surprisal curve, minus ln p in nats against the probability p. Model A's four words sit on "
           "it, labelled sofa 0.15, floor 0.20, mat 0.30 and other 0.35, the rarer the higher; for Model B, "
           "p = 0.01 gives 4.605 and p = 0.97 gives 0.030. Right: the terms p times minus ln p laid end to end. Four equal "
           "outcomes: four terms of 0.347, total 1.386 nats. Model A: 0.361, 0.322, 0.285 and 0.367, total 1.335. Model B: "
           "0.030 and three of 0.046, total about 0.17")
    W, H = (290, 534) if stack else (420, 262)
    size = 10.4
    s = Svg(W, H, uid, alt)

    # ---- left panel: the surprisal curve
    if stack:
        ox, oy, pw, ph = 40.0, 36.0, 232.0, 158.0           # origin x, top y, plot width, plot height
    else:
        ox, oy, pw, ph = 34.0, 36.0, 120.0, 158.0
    ymax = 5.0
    X = lambda p: ox + p * pw
    Y = lambda v: oy + ph - v / ymax * ph
    s.text(ox - 30, 13, "surprisal −ln p (nats)", size=size, weight=700)
    for v in range(6):
        s.line(ox, Y(v), ox + pw, Y(v), stroke=RULE, w=0.6)
        s.text(ox - 6, Y(v) + 3.6, str(v), size=10, fill=GREY, anchor="end")
    s.line(ox, Y(0), ox + pw + 2, Y(0), stroke=NAVY, w=1.2)
    s.line(ox, Y(0), ox, oy - 4, stroke=NAVY, w=1.2)
    for p in (0, 1):                                         # only the ends: no tick at 0.5, 0.25 or 0.1 to read values off
        s.line(X(p), Y(0), X(p), Y(0) + 3, stroke=NAVY, w=1)
        s.text(X(p), Y(0) + 15, str(p), size=10, fill=GREY, anchor="middle")
    s.text(ox + pw / 2, Y(0) + 29, "probability p", size=size, weight=700, anchor="middle", italic=True)
    s.curve(surprisal, X, Y, 0.01, 1.0, n=120, stroke=NAVY, w=1.8)
    # Model A's four words: dots on the curve, each joined by a leader to its own label in the empty upper right
    order = sorted(MODEL_A, key=lambda w: MODEL_A[w])         # sofa, floor, mat, other: left to right along the curve
    lx = ox + (0.40 if not stack else 0.42) * pw
    lys = [oy + 40 + i * 15.5 for i in range(4)]
    for w, ly in zip(order, lys):
        p = MODEL_A[w]
        px, py = X(p), Y(surprisal(p))
        s.line(px, py, lx - 4, ly - 3.6, stroke=STEEL_INK, w=0.9)
        s.circle(px, py, 3.4, fill=STEEL_T, stroke=STEEL_INK, sw=1.5)
        s.text(lx, ly, f"{w} {p:.2f}", size=size, weight=700, fill=STEEL_INK)
    # Model B's two values: squares, so they differ from Model A's circles by shape, not only by colour
    for p, dx, dy, anc in ((0.01, 9, 4, "start"), (0.97, 6, -27, "end")):
        px, py = X(p), Y(surprisal(p))
        if p > 0.5:                                          # a short leader, so the label cannot read as the curve's
            s.line(px, py - 5, px, py - 21, stroke=FLAME_INK, w=0.9)
        s.rect(px - 3.5, py - 3.5, 7, 7, fill=FLAME_T, stroke=FLAME_INK, sw=1.5)
        _halo(s, px + dx, py + dy, f"B: {surprisal(p):.3f}", size=size, weight=700, fill=FLAME_INK, anchor=anc)
    ky = Y(0) + 44
    s.circle(ox + 4, ky - 4, 3.4, fill=STEEL_T, stroke=STEEL_INK, sw=1.5)
    s.text(ox + 12, ky, "Model A", size=size, weight=600, fill=STEEL_INK)
    s.rect(ox + 70, ky - 7.5, 7, 7, fill=FLAME_T, stroke=FLAME_INK, sw=1.5)
    s.text(ox + 82, ky, "Model B", size=size, weight=600, fill=FLAME_INK)

    # ---- right panel: the terms, end to end
    if stack:
        rx, ry, rw = 16.0, 304.0, 258.0                      # left edge of the bars, top, width for 1.5 nats
        title_x = 6.0
    else:
        rx, ry, rw = 214.0, 36.0, 196.0
        title_x = 214.0
    k = rw / 1.5                                             # units per nat
    s.text(title_x, ry - 23, "terms p × (−ln p), end to end", size=size, weight=700)
    bars = [("four equal outcomes", list(TERMS_U), H_U, "H = 1.386"),
            ("Model A", list(TERMS_A.values()), H_A, "H = 1.335"),
            ("Model B", [TERMS_B["sofa"]] + [TERMS_B["mat"]] * 3, H_B, "H ≈ 0.17")]
    y = ry
    for bi, (name, terms, total, hlabel) in enumerate(bars):
        s.text(rx, y + 3, name, size=size, weight=700, fill=FLAME_INK if bi == 2 else NAVY)
        s.text(rx + rw, y + 3, hlabel, size=size, weight=700, anchor="end", fill=FLAME_INK if bi == 2 else NAVY)
        x = rx
        for ti, t in enumerate(terms):
            w = t * k
            fill = STEEL_T if ti % 2 == 0 else WHITE
            ink = FLAME_INK if bi == 2 else STEEL_INK
            s.rect(x, y + 10, w, 22, fill=FLAME_T if bi == 2 and ti % 2 == 0 else fill, stroke=ink, sw=1.2)
            if bi < 2:
                s.text(x + w / 2, y + 25, f"{t:.3f}", size=10, weight=600, anchor="middle")
            x += w
        assert abs((x - rx) / k - total) < 1e-9
        if bi == 1:                                          # the four words under Model A's four segments
            x = rx
            for w_name, t in TERMS_A.items():
                s.text(x + t * k / 2, y + 45, w_name, size=10, fill=GREY, anchor="middle")
                x += t * k
        if bi == 2:
            s.text(rx + total * k + 6, y + 25, "0.030 + 3 × 0.046", size=10, weight=600, fill=FLAME_INK)
        y += 64
    # nats axis under the three bars
    ay = y - 6
    s.line(rx, ay, rx + rw, ay, stroke=NAVY, w=1.2)
    for v in (0, 0.5, 1, 1.5):
        s.line(rx + v * k, ay, rx + v * k, ay + 3, stroke=NAVY, w=1)
        s.text(rx + v * k, ay + 15, num(v, 1) if v % 1 else str(int(v)), size=10, fill=GREY, anchor="middle")
    s.text(rx + rw / 2, ay + 29, "nats", size=size, weight=700, anchor="middle", italic=True)
    return s.render()


# ---------------------------------------------------------------- 3. perplexity is e to the average surprisal
def perplexity_rows(uid: str, stack: bool = False) -> str:
    """Worked by hand, block 3: the curve PP = e^x (x the average surprisal in nats) with the four rows of the perplexity
    table marked on it, so a small rise in average surprisal is seen to multiply the perplexity. stack=True is the phone
    version: a narrower drawing, so labels print at 10px or more."""
    W, H = (290, 286) if stack else (350, 270)
    size = 10.4
    s = Svg(W, H, uid,
            "The curve perplexity equals e to the x, where x is the average surprisal in nats, with the four rows of the "
            "table marked on it. One token, mat under Model A: 1.204 nats, perplexity 3.33. Two GPT-2 tokens, on and the: "
            "1.16 nats, about 3.2. The whole ten-token sentence on GPT-2: 3.88 nats, about 48. Mat under Model B, which "
            "gave it 0.01: 4.605 nats, 100. The curve climbs ever more steeply: from 3.88 to 4.605 nats the perplexity "
            "roughly doubles")
    ox, oy = 40.0, 40.0
    pw, ph = (240.0 if stack else 296.0), (188.0 if stack else 176.0)
    xmax, ymax = 4.8, 124.0
    X = lambda v: ox + v / xmax * pw
    Y = lambda v: oy + ph - v / ymax * ph
    s.text(ox - 30, 14, "perplexity e^x", size=size, weight=700)
    for v in (0, 40, 80, 120):
        s.line(ox, Y(v), ox + pw, Y(v), stroke=RULE, w=0.6)
        s.text(ox - 6, Y(v) + 3.6, str(v), size=10, fill=GREY, anchor="end")
    s.line(ox, Y(0), ox + pw + 2, Y(0), stroke=NAVY, w=1.2)
    s.line(ox, Y(0), ox, oy - 4, stroke=NAVY, w=1.2)
    for v in range(5):
        s.line(X(v), Y(0), X(v), Y(0) + 3, stroke=NAVY, w=1)
        s.text(X(v), Y(0) + 15, str(v), size=10, fill=GREY, anchor="middle")
    s.text(ox + pw / 2, Y(0) + 29, "average surprisal x (nats)", size=size, weight=700, anchor="middle", italic=True)
    s.curve(math.exp, X, Y, 0.0, xmax, n=120, stroke=NAVY, w=1.8)
    pts = [(avg, math.exp(avg), pp) for _, avg, pp in PP_ROWS]
    for i, (avg, val, pp) in enumerate(pts):                  # the exact points, asserted against the table's printed values
        assert abs(val - {0: 1 / 0.30, 1: 1 / math.sqrt(0.099), 2: 48.42, 3: 100.0}[i]) < 0.02
    names = ["“mat”, Model A", "GPT-2, “on the”", "GPT-2, 10 tokens", "“mat”, Model B"]
    shown = [f"{pts[0][0]:.3f} → {PP_ROWS[0][2]}", f"{pts[1][0]:.2f} → {PP_ROWS[1][2]}",
             f"{pts[2][0]:.2f} → {PP_ROWS[2][2]}", f"{pts[3][0]:.3f} → {PP_ROWS[3][2]}"]
    inks = [STEEL_INK, STEEL_INK, GOLD_INK, FLAME_INK]
    fills = [STEEL_T, STEEL_T, GOLD_T, FLAME_T]
    # labels: the two low points are 0.04 nats apart, so they share one block and one leader, in the empty upper left
    lx, ly = ox + 10, oy + (66 if stack else 30)
    px, py = X(pts[0][0]), Y(pts[0][1])
    s.line(px, py, lx + 14, ly + 18, stroke=STEEL_INK, w=0.9)
    _halo(s, lx, ly, f"{names[0]}: {shown[0]}", size=size, weight=700, fill=STEEL_INK)
    _halo(s, lx, ly + 14, f"{names[1]}: {shown[1]}", size=size, weight=700, fill=STEEL_INK)
    px, py = X(pts[2][0]), Y(pts[2][1])
    _halo(s, px - 9, py - 17, names[2], size=size, weight=600, fill=inks[2], anchor="end")
    _halo(s, px - 9, py - 4, shown[2], size=size, weight=700, fill=inks[2], anchor="end")
    px, py = X(pts[3][0]), Y(pts[3][1])
    _halo(s, px - 9, py + 4, names[3], size=size, weight=600, fill=inks[3], anchor="end")
    _halo(s, px - 9, py + 17, shown[3], size=size, weight=700, fill=inks[3], anchor="end")
    for i, (avg, val, _pp) in enumerate(pts):
        px, py = X(avg), Y(val)
        if i == 3:
            s.rect(px - 3.5, py - 3.5, 7, 7, fill=fills[i], stroke=inks[i], sw=1.5)
        else:
            s.circle(px, py, 3.4, fill=fills[i], stroke=inks[i], sw=1.5)
    return s.render()


NEW_FIGURES: dict[str, Callable[..., str]] = {
    "ep04-chain-slices": chain_slices,
    "ep04-entropy-terms": entropy_terms,
    "ep04-perplexity-rows": perplexity_rows,
}
# The phone versions: the same drawings, narrower (and the two-panel one with its panels stacked), so that every label
# prints at 10px or more on a 390px phone. site_figures.figure() puts both in the page and CSS shows one.
NEW_STACKED: dict[str, Callable[[str], str]] = {name: (lambda uid, fn=fn: fn(uid, True)) for name, fn in NEW_FIGURES.items()}
