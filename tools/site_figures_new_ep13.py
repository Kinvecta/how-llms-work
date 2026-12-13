"""Site-only figures for Episode 13 (Generalization), drawn for the episode page, not printed on the handouts.

The README places one with a marker comment on its own line:

    <!--fig new:ep13-NAME | Caption.-->

tools/site_figures_new.py merges NEW_FIGURES and NEW_STACKED (the same single-panel drawings) from this module; see its docstring for the rules.

Why new figures: the kit's Episode 13 figures (tools/handout-kit/figures/ep13/handout.py) draw the worksheet's numbers
(eight held-out sentences with model A and model B, the dots (1, 2), (2, 5), (3, 6), the worksheet's early-stopping log
that starts at p(mat) = 0.2), and their labels print under 10px on a phone. These four draw the episode's own: the twenty
held-out sentences (6, 4, 3, 7) with the learner and the memorizer; Episode 7's dots (1, 2), (2, 4), (3, 5) with the flat
line, line B, the curve and the new dot (4, 8); the early-stopping run that starts at p(mat) = 0.10 with eta = 0.5; and
(z - 2)^2 + lambda z^2 for lambda = 0, 1/4, 1, 9. Every number is computed from the episode's formulas and asserted
against the README's text (and again, from first principles, in /home/claude/rollout/ep13/numbers_check.py).

Size: every figure here is a single panel 306 units wide and every label is 10.2 units or more, so on a 390px phone
(306 CSS px for a figure in a section card) it prints at 10px or more. No stacked version is needed.
"""
from __future__ import annotations

import itertools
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
    GOLD,
    GOLD_INK,
    GREY,
    MINT_INK,
    NAVY,
    RULE,
    STEEL_INK,
    STEEL_T,
    VIOLET_INK,
    Svg,
    esc,
    fmt,
)

WHITE = "#ffffff"
SZ = 10.2          # the smallest label in this module


def halo_text(s: Svg, x, y, text, size=SZ, weight=400, fill=NAVY, anchor="start", italic=False, halo=3):
    """A label with a white halo (the figure's own background), so it reads over a line without hiding it.
    (Local copy: importing it from site_figures_new would be circular, that module imports this one.)"""
    style = ' font-style="italic"' if italic else ""
    s.add(f'<text x="{fmt(x)}" y="{fmt(y)}" font-size="{size}" font-weight="{weight}" fill="{fill}" text-anchor="{anchor}"'
          f'{style} stroke="{WHITE}" stroke-width="{halo}" stroke-linejoin="round" paint-order="stroke">{esc(text)}</text>')


def tri(s: Svg, x, y, r, fill, stroke, sw=1.4):
    s.path(f"M{fmt(x)},{fmt(y - r)} L{fmt(x + r)},{fmt(y + r * 0.8)} L{fmt(x - r)},{fmt(y + r * 0.8)} Z",
           stroke=stroke, w=sw, fill=fill)


def ln(p):
    return math.log(p)


# ---------------------------------------------------------------- the episode's numbers (README, Worked by hand)
WORDS = ["mat", "floor", "sofa", "other"]
LANG = [0.30, 0.20, 0.15, 0.35]                       # the learner: exactly the toy language (Episodes 1 and 4)
COUNTS = [6, 4, 3, 7]                                 # twenty held-out sentences in the language's mix
assert [round(20 * p) for p in LANG] == COUNTS and sum(COUNTS) == 20

# The learner's table: count x surprisal, surprisals as printed (three decimals)
LEARNER_SURP = [1.204, 1.609, 1.897, 1.050]
LEARNER_PROD = [7.224, 6.436, 5.691, 7.350]
assert all(abs(-ln(p) - s) < 5e-4 for p, s in zip(LANG, LEARNER_SURP))
assert all(abs(c * s - q) < 1e-9 for c, s, q in zip(COUNTS, LEARNER_SURP, LEARNER_PROD))
LEARNER_TOTAL = 26.701
assert abs(sum(LEARNER_PROD) - LEARNER_TOTAL) < 1e-9 and round(LEARNER_TOTAL / 20, 3) == 1.335

# The memorizer's table, rounded as in the video: surprisals to two decimals, products to one
MEMO_P = [0.984, 0.0046, 0.0034, 0.008]
MEMO_SURP = [0.016, 5.39, 5.68, 4.83]
MEMO_PROD = [0.1, 21.6, 17.0, 33.8]
_z, _r = ln(0.30 / 0.70), 1.0                         # the cold open: ten steps, learning rate 5, only mat's score moves
for _ in range(10):
    _p = math.exp(_z) / (1 + math.exp(_z))
    _z += 5 * (1 - _p)
_pm = math.exp(_z) / (1 + math.exp(_z))
_exact = [_pm] + [(1 - _pm) * q for q in (0.20 / 0.70, 0.15 / 0.70, 0.35 / 0.70)]
assert round(_pm, 3) == 0.984 and [round(p, 4) for p in _exact[1:3]] == [0.0046, 0.0034] and round(_exact[3], 3) == 0.008
assert all(abs(-ln(p) - s) < 0.0051 for p, s in zip(_exact, MEMO_SURP))      # the video's surprisals, from the unrounded p
assert all(abs(-ln(p) - s) < 0.01 for p, s in zip(MEMO_P, MEMO_SURP))
assert [round(c * s, 1) for c, s in zip(COUNTS, MEMO_SURP)] == MEMO_PROD
MEMO_TOTAL = 72.5
assert abs(sum(MEMO_PROD) - MEMO_TOTAL) < 1e-9 and MEMO_TOTAL / 20 == 3.625

# Episode 7's three dots, the new dot, and the three models
DOTS = [(1, 2), (2, 4), (3, 5)]
NEW = (4, 8)
FLAT_H = (2 + 4 + 5) / 3
LINE_B = lambda u: 1.5 * u + 2 / 3                    # W = 1.5, beta = 2/3
CURVE = lambda u: -0.5 * u * u + 3.5 * u - 1          # a parabola: three knobs
assert abs(FLAT_H - 11 / 3) < 1e-12
assert [CURVE(u) for u, _ in DOTS] == [y for _, y in DOTS]
PRED4 = {"flat": FLAT_H, "B": LINE_B(4), "curve": CURVE(4)}
assert abs(PRED4["flat"] - 11 / 3) < 1e-12 and abs(PRED4["B"] - 20 / 3) < 1e-12 and PRED4["curve"] == 5
MISS = {k: NEW[1] - v for k, v in PRED4.items()}
assert abs(MISS["flat"] - 13 / 3) < 1e-12 and abs(MISS["B"] - 4 / 3) < 1e-12 and MISS["curve"] == 3

# The early-stopping run: mat starts at 0.10, eta = 0.5, the others keep the language's ratio, the twenty sentences
# are the validation set
ETA = 0.5
OTHERS = [0.20 / 0.70, 0.15 / 0.70, 0.35 / 0.70]


def es_run(steps=8):
    z, rows = ln(0.10 / 0.90), []                     # mat's score relative to the others' fixed weight: odds = e^z
    for k in range(steps + 1):
        p = math.exp(z) / (1 + math.exp(z))
        rest = [(1 - p) * q for q in OTHERS]
        train = -ln(p)
        val = (6 * -ln(p) + 4 * -ln(rest[0]) + 3 * -ln(rest[1]) + 7 * -ln(rest[2])) / 20
        rows.append((k, p, train, val))
        z += ETA * (1 - p)                            # the slope of -ln p(mat) is -(1 - p(mat))
    return rows


ES = es_run()
ES_P = [round(r[1], 3) for r in ES]
ES_TRAIN = [round(r[2], 3) for r in ES]
ES_VAL = [round(r[3], 3) for r in ES]
assert ES_P == [0.100, 0.148, 0.211, 0.284, 0.362, 0.438, 0.508, 0.569, 0.621]
assert ES_TRAIN == [2.303, 1.908, 1.558, 1.260, 1.017, 0.826, 0.677, 0.564, 0.477]
assert ES_VAL == [1.489, 1.409, 1.357, 1.336, 1.344, 1.375, 1.424, 1.483, 1.546]
assert ES_VAL.index(min(ES_VAL)) == 3 and all(a > b for a, b in itertools.pairwise(ES_TRAIN))

# The charge
LAMS = [0, 0.25, 1, 9]
BOTTOM = {lam: 2 / (1 + lam) for lam in LAMS}
assert [round(v, 3) for v in BOTTOM.values()] == [2, 1.6, 1, 0.2]
total = lambda z, lam: (z - 2) ** 2 + lam * z * z
for lam, z0 in BOTTOM.items():                        # the bottom really is the lowest point of the curve
    assert all(total(z0, lam) <= total(z0 + d, lam) + 1e-12 for d in (-0.05, -0.001, 0.001, 0.05))
    assert abs((total(z0 + 1e-6, lam) - total(z0 - 1e-6, lam)) / 2e-6) < 1e-6          # slope 0 there


# ---------------------------------------------------------------- 1. the twenty held-out sentences, learner and memorizer
def held_out_costs(uid: str, stack: bool = False) -> str:
    """Worked by hand, Part 1: count x surprisal for each ending, learner against memorizer, and the two totals."""
    W, H = 306, 248
    s = Svg(W, H, uid,
            "For the twenty held-out sentences, the cost of each ending is its count times its surprisal. The learner pays "
            "7.224 for mat, 6.436 for floor, 5.691 for sofa and 7.350 for other, 26.701 in all, which divided by 20 is "
            "1.335. The memorizer pays about 0.1 for mat, 21.6 for floor, 17.0 for sofa and 33.8 for other, 72.5 in all, "
            "which divided by 20 is 3.625. Mat got cheaper; floor, sofa and other got far more expensive")
    x0, sc = 62.0, 5.4                                 # bars start here; 5.4 units of figure per unit of cost
    s.text(8, 14, "count × surprisal, for each ending", size=10.4, weight=700)
    # legend
    s.rect(8, 22, 14, 11, fill=STEEL_T, stroke=STEEL_INK, sw=1.2)
    s.text(27, 31, "learner", size=SZ, weight=700, fill=STEEL_INK)
    s.rect(92, 22, 14, 11, fill=FLAME_T, stroke=FLAME_INK, sw=1.4, dash="3 2")
    s.text(111, 31, "memorizer (rounded as on screen)", size=SZ, weight=700, fill=FLAME_INK)
    top, row = 46.0, 40.0
    s.line(x0, top - 4, x0, top + 4 * row - 6, stroke=NAVY, w=1.2)
    for i, w in enumerate(WORDS):
        y = top + i * row
        s.text(8, y + 19, w, size=10.4, weight=700)
        s.text(8, y + 31, f"× {COUNTS[i]}", size=SZ, fill=GREY)
        a, b = LEARNER_PROD[i], MEMO_PROD[i]
        s.rect(x0, y, a * sc, 13, fill=STEEL_T, stroke=STEEL_INK, sw=1.2)
        s.text(x0 + a * sc + 5, y + 10.5, f"{a:.3f}", size=SZ, weight=700, fill=STEEL_INK)
        if b * sc < 2:                                  # 0.1 is under a pixel wide: a tick, not a bar
            s.line(x0 + 0.5, y + 16, x0 + 0.5, y + 29, stroke=FLAME_INK, w=2)
        else:
            s.rect(x0, y + 16, b * sc, 13, fill=FLAME_T, stroke=FLAME_INK, sw=1.4, dash="3 2")
        s.text(x0 + max(b * sc, 2) + 5, y + 26.5, f"{b:.1f}", size=SZ, weight=700, fill=FLAME_INK)
    ty = top + 4 * row + 8
    s.line(8, ty - 6, W - 8, ty - 6, stroke=RULE, w=0.8)
    s.text(8, ty + 8, f"learner: total {LEARNER_TOTAL:.3f}, ÷ 20 = {LEARNER_TOTAL / 20:.3f}", size=SZ, weight=700, fill=STEEL_INK)
    s.text(8, ty + 24, f"memorizer: total {MEMO_TOTAL}, ÷ 20 = {MEMO_TOTAL / 20:.3f}", size=SZ, weight=700, fill=FLAME_INK)
    return s.render()


# ---------------------------------------------------------------- 2. Episode 7's dots, three models, one new dot
def dots_new_dot(uid: str, stack: bool = False) -> str:
    """Worked by hand, Part 2: the three dots, the flat line, line B and the curve, and each model's miss on (4, 8)."""
    W, H = 306, 296
    s = Svg(W, H, uid,
            "Episode 7's three dots (1, 2), (2, 4) and (3, 5) with three models drawn over them: the flat line at height "
            "11/3, line B, y = 1.5 u + 2/3, and the curve y = minus a half u squared plus three and a half u minus 1, "
            "which passes through all three dots. A hollow dot at (4, 8) is the new dot. At input 4 the flat line "
            "predicts 11/3 and misses by 13/3, line B predicts 20/3 and misses by 4/3, and the curve predicts 5 and "
            "misses by 3")
    px, py, T = 52.0, 17.0, 20.0                       # px per unit of u and of y; top of the plot
    ox, oy = 34.0, T + 9 * py                          # origin

    def X(u):
        return ox + u * px

    def Y(v):
        return oy - v * py
    for v in (0, 2, 4, 6, 8):
        s.line(ox, Y(v), X(4.7), Y(v), stroke=RULE, w=0.6)
        s.text(ox - 6, Y(v) + 3.6, str(v), size=SZ, fill=GREY, anchor="end")
    for u in range(5):
        s.line(X(u), oy, X(u), oy + 3, stroke=NAVY, w=1)
        s.text(X(u), oy + 15, str(u), size=SZ, fill=GREY, anchor="middle")
    s.line(ox, oy, X(4.8), oy, stroke=NAVY, w=1.2)
    s.line(ox, oy, ox, T - 4, stroke=NAVY, w=1.2)
    s.text(X(4.7), oy + 28, "input u", size=10.4, weight=700, anchor="end", italic=True)
    s.text(ox - 6, T - 1, "label", size=10.4, weight=700, anchor="end", italic=True)
    ue = 4.6
    s.line(X(0), Y(FLAT_H), X(ue), Y(FLAT_H), stroke=STEEL_INK, w=2, dash="6 4")
    s.line(X(0), Y(LINE_B(0)), X(ue), Y(LINE_B(ue)), stroke=MINT_INK, w=2)
    s.curve(CURVE, X, Y, 0.31, ue, n=60, stroke=VIOLET_INK, w=2.2, dash="1.5 3.2")
    # the new dot's column: from the lowest prediction up to the new dot
    s.line(X(4), Y(PRED4["flat"]), X(4), Y(NEW[1]), stroke=GREY, w=1, dash="3 3")
    s.rect(X(4) - 4, Y(PRED4["flat"]) - 4, 8, 8, fill=WHITE, stroke=STEEL_INK, sw=1.8)
    s.circle(X(4), Y(PRED4["B"]), 4.4, fill=WHITE, stroke=MINT_INK, sw=1.8)
    tri(s, X(4), Y(PRED4["curve"]), 5, WHITE, VIOLET_INK, 1.8)
    for u, y in DOTS:
        s.circle(X(u), Y(y), 4.6, fill=NAVY)
    s.circle(X(4), Y(NEW[1]), 5.4, fill=WHITE, stroke=GOLD_INK, sw=2.4)
    halo_text(s, X(4) - 10, Y(NEW[1]) + 3.6, "new dot (4, 8)", size=SZ, weight=700, fill=GOLD_INK, anchor="end")
    # the key: one row per model, with what it predicts at input 4 and by how much it misses
    ky = oy + 46
    s.text(ox + 148, ky, "predicts", size=SZ, weight=700, fill=GREY, anchor="end")
    s.text(ox + 240, ky, "misses by", size=SZ, weight=700, fill=GREY, anchor="end")
    s.text(ox - 22, ky, "at input 4:", size=SZ, weight=700, fill=GREY)
    rows = (("flat line · 1 knob", STEEL_INK, "6 4", "sq", "11/3", "13/3"),
            ("line B · 2 knobs", MINT_INK, None, "ci", "20/3", "4/3"),
            ("curve · 3 knobs", VIOLET_INK, "1.5 3.2", "tr", "5", "3"))
    for i, (name, col, dash, shape, pred, miss) in enumerate(rows):
        y = ky + 17 + i * 16
        s.line(ox - 22, y - 4, ox - 2, y - 4, stroke=col, w=2, dash=dash)
        mx = ox - 12
        if shape == "sq":
            s.rect(mx - 3.5, y - 7.5, 7, 7, fill=WHITE, stroke=col, sw=1.6)
        elif shape == "ci":
            s.circle(mx, y - 4, 3.8, fill=WHITE, stroke=col, sw=1.6)
        else:
            tri(s, mx, y - 4.5, 4.4, WHITE, col, 1.6)
        s.text(ox + 4, y, name, size=SZ, weight=700, fill=col)
        s.text(ox + 148, y, pred, size=SZ, weight=700, anchor="end")
        s.text(ox + 240, y, miss, size=SZ, weight=700, anchor="end")
    y = ky + 17 + 3 * 16
    s.circle(ox - 12, y - 4, 4.4, fill=NAVY)
    s.text(ox + 4, y, "training dots (1, 2), (2, 4), (3, 5)", size=SZ, weight=700)
    return s.render()


# ---------------------------------------------------------------- 3. early stopping: both curves, and the step to keep
def early_stop(uid: str, stack: bool = False) -> str:
    """Worked by hand, Part 3: the new run's training and validation loss, steps 0 to 8, with step 3 marked."""
    W, H = 306, 244
    s = Svg(W, H, uid,
            "A new run, steps 0 to 8. The training loss falls at every step, from 2.303 to 0.477. The validation loss falls "
            "from 1.489 to its lowest, 1.336 at step 3, where p(mat) is 0.284, then climbs again to 1.546 at step 8")
    ox, oy, kx, ky = 38.0, 204.0, 31.5, 56.0           # origin; px per step; px per unit of loss

    def X(k):
        return ox + k * kx

    def Y(v):
        return oy - v * ky
    for v in (0, 0.5, 1, 1.5, 2, 2.5):
        s.line(ox, Y(v), X(8) + 6, Y(v), stroke=RULE, w=0.6)
        s.text(ox - 6, Y(v) + 3.6, f"{v:g}", size=SZ, fill=GREY, anchor="end")
    for k in range(9):
        s.line(X(k), oy, X(k), oy + 3, stroke=NAVY, w=1)
        s.text(X(k), oy + 15, str(k), size=SZ, fill=GREY, anchor="middle")
    s.line(ox, oy, X(8) + 8, oy, stroke=NAVY, w=1.2)
    s.line(ox, oy, ox, Y(2.5) - 6, stroke=NAVY, w=1.2)
    s.text(X(8) + 6, oy + 30, "step", size=10.4, weight=700, anchor="end", italic=True)
    s.text(ox - 6, Y(2.5) - 10, "loss", size=10.4, weight=700, anchor="end", italic=True)
    tr = [(X(k), Y(ES_TRAIN[k])) for k in range(9)]
    va = [(X(k), Y(ES_VAL[k])) for k in range(9)]
    s.path(s.polyline_points(tr), stroke=STEEL_INK, w=2)
    s.path(s.polyline_points(va), stroke=VIOLET_INK, w=2, dash="5 3")
    for k, (x, y) in enumerate(va):
        s.rect(x - 3.4, y - 3.4, 6.8, 6.8, fill=GOLD if k == 3 else WHITE, stroke=VIOLET_INK, sw=1.8)
    for x, y in tr:
        s.circle(x, y, 3.6, fill=WHITE, stroke=STEEL_INK, sw=1.8)
    halo_text(s, X(4.3), Y(0.2), "training loss", size=SZ, weight=700, fill=STEEL_INK)
    halo_text(s, X(8) + 3, Y(ES_VAL[8]) - 12, "validation loss", size=SZ, weight=700, fill=VIOLET_INK, anchor="end")
    # step 3: the lowest validation loss
    x3, y3 = X(3), Y(ES_VAL[3])
    s.line(x3, y3 - 4.6, x3, Y(2.12), stroke=GOLD_INK, w=1.2)
    s.text(x3, Y(2.12) - 30, "lowest validation loss:", size=SZ, weight=700, fill=GOLD_INK, anchor="middle")
    s.text(x3, Y(2.12) - 17, f"step 3, {ES_VAL[3]:.3f}", size=SZ, weight=700, fill=GOLD_INK, anchor="middle")
    s.text(x3, Y(2.12) - 4, f"p(mat) = {ES_P[3]:.3f} there", size=SZ, weight=700, fill=GOLD_INK, anchor="middle")
    return s.render()


# ---------------------------------------------------------------- 4. the charge: where each bottom lands
def charge_bottoms(uid: str, stack: bool = False) -> str:
    """Worked by hand, Part 3: (z - 2)^2 + lambda z^2 for lambda = 0, 1/4, 1, 9, with the bottom of each marked."""
    W, H = 306, 240
    s = Svg(W, H, uid,
            "The loss (z minus 2) squared plus lambda z squared drawn for lambda 0, 1/4, 1 and 9, each with its lowest "
            "point marked and dropped to the z axis. The bottoms land at z = 2, 1.6, 1 and 0.2, which is 2 divided by "
            "1 plus lambda. The more the charge, the nearer zero the bottom sits")
    ox, oy, kx, ky = 36.0, 176.0, 90.0, 22.0           # origin; px per unit of z; px per unit of loss
    ymax = 6.0

    def X(z):
        return ox + z * kx

    def Y(v):
        return oy - v * ky
    s.text(8, 14, "(z − 2)² + λz²", size=10.4, weight=700)
    for v in (0, 2, 4, 6):
        s.line(ox, Y(v), X(2.45), Y(v), stroke=RULE, w=0.6)
        s.text(ox - 6, Y(v) + 3.6, str(v), size=SZ, fill=GREY, anchor="end")
    s.line(ox, oy, X(2.42), oy, stroke=NAVY, w=1.2)
    s.line(ox, oy, ox, Y(ymax) - 6, stroke=NAVY, w=1.2)
    s.text(X(2.42), oy + 15, "z", size=10.4, weight=700, italic=True, anchor="end")
    s.text(ox, oy + 15, "0", size=SZ, fill=GREY, anchor="middle")
    s.text(ox - 6, Y(ymax) - 10, "loss", size=10.4, weight=700, anchor="end", italic=True)
    style = {0: (STEEL_INK, None, 2), 0.25: (MINT_INK, "6 3", 2), 1: (VIOLET_INK, "1.5 3.2", 2.4), 9: (FLAME_INK, "9 2.5 2 2.5", 2)}
    for lam in LAMS:
        col, dash, w = style[lam]
        zs = [i * 2.4 / 160 for i in range(161)]
        pts = [(X(z), Y(total(z, lam))) for z in zs if total(z, lam) <= ymax]
        s.path(s.polyline_points(pts), stroke=col, w=w, dash=dash)
    # bottoms: a gold dot on each curve, dropped to the axis, its z written under the axis
    for lam in LAMS:
        z0 = BOTTOM[lam]
        s.line(X(z0), Y(total(z0, lam)), X(z0), oy, stroke=GOLD_INK, w=1, dash="2 3")
        s.line(X(z0), oy, X(z0), oy + 3, stroke=NAVY, w=1)
    for lam in LAMS:
        z0 = BOTTOM[lam]
        s.circle(X(z0), Y(total(z0, lam)), 4.4, fill=GOLD, stroke=GOLD_INK, sw=1.6)
        s.text(X(z0), oy + 27, f"{z0:g}", size=SZ, weight=700, fill=GOLD_INK, anchor="middle")
    s.text(ox + 4, oy + 42, "z at each bottom (dot)", size=SZ, fill=GREY)
    # curve labels at the right end of each curve (the λ = 9 curve leaves the chart early, so it is labelled at its top)
    ze = 2.4
    for lam, text in ((0, "λ = 0"), (0.25, "λ = ¼"), (1, "λ = 1")):
        col = style[lam][0]
        v = total(ze, lam)
        halo_text(s, X(ze) + 5, Y(min(v, ymax)) + 3.6 + (-8 if lam == 0 else 0), text, size=SZ, weight=700, fill=col)
    z9 = (4 + math.sqrt(16 + 4 * 10 * 2)) / 20         # where the λ = 9 curve leaves the top of the chart
    assert abs(total(z9, 9) - 6) < 1e-9
    halo_text(s, X(z9) + 6, Y(ymax) + 4, "λ = 9", size=SZ, weight=700, fill=FLAME_INK)
    halo_text(s, X(z9) + 6, Y(ymax) + 17, "(underfits)", size=SZ, weight=700, fill=FLAME_INK)
    return s.render()


NEW_FIGURES: dict[str, Callable[..., str]] = {
    "ep13-held-out-costs": held_out_costs,
    "ep13-dots-new-dot": dots_new_dot,
    "ep13-early-stop": early_stop,
    "ep13-charge-bottoms": charge_bottoms,
}
# The phone versions. Every figure here is one panel, 306 units wide with labels of 10.2 or more, so the "stacked" drawing
# is the same drawing (the functions ignore `stack`); the site's test requires every site figure to have an entry.
NEW_STACKED: dict[str, Callable[[str], str]] = {name: (lambda uid, fn=fn: fn(uid, True)) for name, fn in NEW_FIGURES.items()}
