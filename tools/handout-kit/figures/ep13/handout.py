"""Episode 13 handout extras: three dots and three models, the held-out sentences and what two models say about them,
the early-stopping logs, and the summary's central picture (training loss against loss on new sentences).
Same shape as figures/ep09/handout.py (read its header for the API and the rules).

Two runs live in this episode and are kept apart on purpose:
  WORKSHEET (Problem 6): mat starts at 0.2, floor/sofa/other at 0.4/0.2/0.2, learning rate 0.5, validated on the eight
      sentences of Problem 1 -> best step 4, validation 1.213.
  SUMMARY / video: mat starts at 0.30, ten steps of learning rate 5, twenty new sentences (6 mat, 4 floor, 3 sofa,
      7 other) -> training loss 1.204 -> 0.016, loss on the new sentences 1.335 -> 3.624 (its early-stopping run, step 3
      with validation 1.336, is not drawn here).
Every number is computed from the rules and asserted against the values the sources state.
"""
from __future__ import annotations

import math
import sys
from fractions import Fraction as Fr
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import itertools

from handout_types import Dots, Fig, Lines, Place, Row, Table, Template, Ticks
from svgkit import (
    FLAME_INK,
    FLAME_T,
    GOLD,
    GOLD_INK,
    GOLD_T,
    GREY,
    GREY_L,
    MINT_INK,
    MINT_T,
    NAVY,
    RULE,
    STEEL_INK,
    STEEL_T,
    VIOLET_INK,
    Svg,
    fmt,
    num,
)

WHITE = "#ffffff"


# ---------------------------------------------------------------- numbers from the episode
def sur(p):
    return -math.log(p)


# Problem 1 and 2: eight held-out sentences, endings in this order
ENDINGS = ["mat", "mat", "mat", "mat", "floor", "floor", "sofa", "other"]
WORDS = ["mat", "floor", "sofa", "other"]
COUNTS8 = [4, 2, 1, 1]
assert [ENDINGS.count(w) for w in WORDS] == COUNTS8
MODEL_A = [Fr(1, 2), Fr(1, 4), Fr(1, 8), Fr(1, 8)]
MODEL_B = [Fr(7, 8), Fr(1, 32), Fr(1, 32), Fr(1, 16)]
assert sum(MODEL_A) == 1 and sum(MODEL_B) == 1
assert [c / 8 for c in COUNTS8] == [float(p) for p in MODEL_A]          # A is exactly the mix: the yardstick
SURP = {"1/2": 0.693, "1/4": 1.386, "1/8": 2.079, "1/16": 2.773, "1/32": 3.466, "7/8": 0.134}   # the Problem 1 table
for k, v in SURP.items():
    a, b = k.split("/")
    assert abs(sur(int(a) / int(b)) - v) < 6e-4, k


def heldout_rounded(model):
    return sum(c * SURP[str(p)] for c, p in zip(COUNTS8, model)) / 8


assert round(heldout_rounded(MODEL_A), 3) == 1.213 and round(heldout_rounded(MODEL_B), 3) == 1.713   # answers 1 and 2

# Problem 3, 4: three dots and three models
DOTS = [(1, 2), (2, 5), (3, 6)]
FLAT = Fr(13, 3)
LINE = lambda u: 2 * u + Fr(1, 3)
CURVE = lambda u: -u * u + 6 * u - 3
assert FLAT == Fr(sum(y for _, y in DOTS), 3)
mse = lambda f: sum((y - f(u)) ** 2 for u, y in DOTS) / 3
assert (mse(lambda u: FLAT), mse(LINE), mse(CURVE)) == (Fr(26, 9), Fr(2, 9), 0)
assert [CURVE(u) for u in (1, 2, 3)] == [2, 5, 6]
CURVE_NEW = (4, 8)      # drawn on the worksheet figure as given in Problem 4; its misses stay off the worksheet
assert (LINE(4), CURVE(4), FLAT) == (Fr(25, 3), 5, Fr(13, 3))
assert [(8 - f) ** 2 for f in (FLAT, LINE(4), CURVE(4))] == [Fr(121, 9), Fr(1, 9), 9]
assert abs(float(CURVE(0.55))) < 0.01 and abs(float(CURVE(5.45))) < 0.01          # the curve is drawn between its zeros
assert abs(float(LINE(Fr(13, 3) * 0 + (9 - Fr(1, 3)) / 2)) - 9) < 1e-12              # line reaches y = 9 at u = 13/3

# Problem 6: the worksheet's early-stopping run (a logit model with only mat's score moving)
ETA_W = 0.5


def ws_run():
    r = 0.8                                    # weight of floor + sofa + other (0.4 + 0.2 + 0.2), fixed
    s = math.log(0.2)
    rows = []
    for k in range(9):
        p = math.exp(s) / (math.exp(s) + r)
        flo, sof, oth = (1 - p) * 0.5, (1 - p) * 0.25, (1 - p) * 0.25
        train = sur(p)
        val = (4 * sur(p) + 2 * sur(flo) + sur(sof) + sur(oth)) / 8
        rows.append((k, p, train, val))
        s += ETA_W * (1 - p)
    return rows


WS = ws_run()
assert [round(r[1], 3) for r in WS] == [0.200, 0.272, 0.349, 0.426, 0.498, 0.560, 0.613, 0.658, 0.695]
TRAIN = [round(r[2], 3) for r in WS]
VAL = [round(r[3], 3) for r in WS]
assert TRAIN == [1.609, 1.303, 1.052, 0.852, 0.698, 0.580, 0.489, 0.418, 0.363]
assert VAL == [1.436, 1.330, 1.261, 1.224, 1.213, 1.220, 1.239, 1.266, 1.296]
assert VAL.index(min(VAL)) == 4 and all(a > b for a, b in itertools.pairwise(VAL[:5])) and all(a < b for a, b in itertools.pairwise(VAL[4:]))  # falls to step 4, then rises
PMAT = [round(r[1], 3) for r in WS]
assert [VAL[k] for k in (0, 3, 6)] == [1.436, 1.224, 1.239]           # answer 6d: step 3's copy is handed back

# Summary / video run: p(mat) 0.30, ten steps of learning rate 5, twenty new sentences
LANG = [0.30, 0.20, 0.15, 0.35]
COUNTS20 = [6, 4, 3, 7]


def video_run(steps=10, eta=5.0):
    r = 0.70
    s = math.log(0.30)
    for _ in range(steps):
        p = math.exp(s) / (math.exp(s) + r)
        s += eta * (1 - p)
    return math.exp(s) / (math.exp(s) + r)


P_AFTER = video_run()
SHARES = [0.20 / 0.70, 0.15 / 0.70, 0.35 / 0.70]
MEMO = [P_AFTER] + [(1 - P_AFTER) * q for q in SHARES]
loss20 = lambda m: sum(c * sur(p) for c, p in zip(COUNTS20, m)) / 20
TRAIN_BEFORE, TRAIN_AFTER = sur(0.30), sur(P_AFTER)
HELD_BEFORE, HELD_AFTER = loss20(LANG), loss20(MEMO)
assert round(P_AFTER, 3) == 0.984
assert (round(TRAIN_BEFORE, 3), round(TRAIN_AFTER, 3)) == (1.204, 0.016)
assert (round(HELD_BEFORE, 3), round(HELD_AFTER, 3)) == (1.335, 3.624)


# ---------------------------------------------------------------- drawing helpers
class Frame:
    def __init__(self, x0, x1, y0, y1, px0, px1, pyb, pyt):
        self.x0, self.x1, self.y0, self.y1 = x0, x1, y0, y1
        self.px0, self.px1, self.pyb, self.pyt = px0, px1, pyb, pyt

    def X(self, v):
        return self.px0 + (v - self.x0) / (self.x1 - self.x0) * (self.px1 - self.px0)

    def Y(self, v):
        return self.pyb - (v - self.y0) / (self.y1 - self.y0) * (self.pyb - self.pyt)


def axes_box(s: Svg, f: Frame, xticks, yticks, xlabel, ylabel, tick=9.8, yfmt=num, xfmt=num, xlabel_dy=28):
    for t in xticks:
        s.line(f.X(t), f.pyt, f.X(t), f.pyb, stroke=RULE, w=0.7)
    for t in yticks:
        s.line(f.px0, f.Y(t), f.px1, f.Y(t), stroke=RULE, w=0.7)
    s.line(f.px0, f.pyb, f.px1 + 5, f.pyb, stroke=NAVY, w=1.2, arrow=True)
    s.line(f.px0, f.pyb, f.px0, f.pyt - 5, stroke=NAVY, w=1.2, arrow=True)
    for t in xticks:
        s.line(f.X(t), f.pyb - 2.5, f.X(t), f.pyb + 2.5, stroke=NAVY, w=1)
        s.text(f.X(t), f.pyb + 13, xfmt(t), size=tick, fill=GREY, anchor="middle")
    for t in yticks:
        s.line(f.px0 - 2.5, f.Y(t), f.px0 + 2.5, f.Y(t), stroke=NAVY, w=1)
        s.text(f.px0 - 6, f.Y(t) + 3.5, yfmt(t), size=tick, fill=GREY, anchor="end")
    s.text((f.px0 + f.px1) / 2, f.pyb + xlabel_dy, xlabel, size=10.2, weight=600, anchor="middle")
    s.add(f'<text transform="translate(10 {fmt((f.pyt + f.pyb) / 2)}) rotate(-90)" font-size="10.2" font-weight="600" '
          f'fill="{NAVY}" text-anchor="middle">{ylabel}</text>')


def halo(s: Svg, x, y, text, size=10, weight=700, fill=NAVY, anchor="start"):
    s.add(f'<text x="{fmt(x)}" y="{fmt(y)}" font-size="{size}" font-weight="{weight}" fill="{fill}" '
          f'text-anchor="{anchor}" stroke="#ffffff" stroke-width="3.2" stroke-linejoin="round" paint-order="stroke">'
          f'{text}</text>')


def marker(s: Svg, x, y, kind, color, r=3.6, fill=WHITE):
    if kind == "s":
        s.rect(x - r, y - r, 2 * r, 2 * r, fill=fill, stroke=color, sw=1.6)
    elif kind == "^":
        s.path(f"M{fmt(x)},{fmt(y - r - 1)} L{fmt(x + r + 1)},{fmt(y + r)} L{fmt(x - r - 1)},{fmt(y + r)} z", stroke=color,
               w=1.5, fill=fill)
    else:
        s.circle(x, y, r, fill=fill, stroke=color, sw=1.6)


def hatch(s: Svg, name: str, ink: str, tint: str) -> str:
    pid = f"{s.uid}-{name}"
    s.defs.append(f'<pattern id="{pid}" width="5" height="5" patternUnits="userSpaceOnUse" patternTransform="rotate(45)">'
                  f'<rect width="5" height="5" fill="{tint}"/><line x1="0" y1="0" x2="0" y2="5" stroke="{ink}" '
                  f'stroke-width="1.5"/></pattern>')
    return f"url(#{pid})"


# ---------------------------------------------------------------- figure 1: three dots, three models, one new dot
DW, DH = 317, 270
DF = Frame(0, 5, 0, 9, 34, 164, 238, 18)          # 26 px per unit on both axes: equal scale


def dots_models(uid: str) -> str:
    """Worksheet, beside Problem 3 (3.3in = 317px, k = 1). No errors, predictions at u = 4 or MSE values drawn."""
    s = Svg(DW, DH, uid, "Three training dots (1, 2), (2, 5), (3, 6) and three models: a flat line at height 13/3, the "
                         "straight line y = 2u + 1/3 and the curve y = minus u squared plus 6u minus 3, which passes "
                         "through all three dots. A hollow gold dot at (4, 8) is a new dot, never trained on")
    f = DF
    axes_box(s, f, [1, 2, 3, 4, 5], [1, 2, 3, 4, 5, 6, 7, 8, 9], "input u", "label y", tick=9.8)
    X, Y = f.X, f.Y
    s.line(X(0), Y(float(FLAT)), X(5), Y(float(FLAT)), stroke=STEEL_INK, w=2, dash="6 4")
    s.line(X(0), Y(float(LINE(0))), X(float(Fr(13, 3))), Y(9), stroke=MINT_INK, w=2)
    cu = [0.55 + (5.45 - 0.55) * i / 60 for i in range(61)]
    s.path(s.polyline_points([(X(u), Y(float(CURVE(u)))) for u in cu]), stroke=VIOLET_INK, w=2, dash="1.5 3")
    for u, y in DOTS:
        s.circle(X(u), Y(y), 4.4, fill=NAVY)
    nx, ny = CURVE_NEW
    s.circle(X(nx), Y(ny), 5, fill=WHITE, stroke=GOLD_INK, sw=2.2)
    # legend column
    lx = 180
    s.text(lx, 28, "the models", size=10, weight=700, fill=GREY)
    for i, (name, knobs, col, dash, w) in enumerate((("flat line", "1 knob", STEEL_INK, "6 4", 2),
                                                     ("straight line", "2 knobs", MINT_INK, None, 2),
                                                     ("curve", "3 knobs", VIOLET_INK, "1.5 3", 2))):
        y = 46 + i * 30
        s.line(lx, y - 4, lx + 20, y - 4, stroke=col, w=w, dash=dash)
        s.text(lx + 26, y, name, size=10, weight=700, fill=col)
        s.text(lx + 26, y + 12, knobs, size=10, fill=GREY)
    s.circle(lx + 10, 142, 4.4, fill=NAVY)
    s.text(lx + 26, 146, "training dot", size=10, weight=700)
    s.circle(lx + 10, 172, 5, fill=WHITE, stroke=GOLD_INK, sw=2.2)
    s.text(lx + 26, 170, "new dot,", size=10, weight=700, fill=GOLD_INK)
    s.text(lx + 26, 182, "never trained on", size=10, weight=700, fill=GOLD_INK)
    s.line(X(nx) + 6, Y(ny), lx - 2, 172, stroke=GOLD_INK, w=1, dash="2 2")
    return s.render()


# ---------------------------------------------------------------- figure 2: the eight sentences and two models
SW, SH = 640, 190


def sentences(uid: str) -> str:
    """Worksheet, above Problem 1, full width (about 645px: k = 1). Probabilities only; no surprisals, no verdict."""
    s = Svg(SW, SH, uid, "Eight held-out sentences that start The cat sat on the: four end in mat, two in floor, one in "
                         "sofa, one in other. Grouped bars give two models' probabilities for mat, floor, sofa and other: "
                         "model A 1/2, 1/4, 1/8, 1/8 and model B 7/8, 1/32, 1/32, 1/16")
    s.text(2, 11, "8 held-out sentences, each “The cat sat on the …”:", size=10, weight=700)
    tw = 74
    for i, e in enumerate(ENDINGS):
        x = 2 + i * (tw + 6)
        s.rect(x, 17, tw, 26, fill=GOLD_T if e == "mat" else WHITE, stroke=GOLD_INK if e == "mat" else GREY_L, sw=1, rx=4)
        s.text(x + tw / 2, 34, e, size=11, weight=700, anchor="middle")
    f = Frame(0, 4, 0, 1, 112, 560, 152, 56)
    for t in (0, 0.25, 0.5, 0.75, 1):
        s.line(f.px0, f.Y(t), f.px1, f.Y(t), stroke=RULE, w=0.7)
        s.line(f.px0 - 2.5, f.Y(t), f.px0 + 2.5, f.Y(t), stroke=NAVY, w=1)
        s.text(f.px0 - 6, f.Y(t) + 3.5, {0: "0", 0.25: "1/4", 0.5: "1/2", 0.75: "3/4", 1: "1"}[t], size=9.8, fill=GREY,
               anchor="end")
    s.line(f.px0, f.pyb, f.px1 + 5, f.pyb, stroke=NAVY, w=1.2, arrow=True)
    s.line(f.px0, f.pyb, f.px0, f.pyt - 5, stroke=NAVY, w=1.2, arrow=True)
    s.add(f'<text transform="translate(66 {fmt((f.pyt + f.pyb) / 2)}) rotate(-90)" font-size="10.2" font-weight="600" '
          f'fill="{NAVY}" text-anchor="middle">probability</text>')
    hb = hatch(s, "hb", FLAME_INK, FLAME_T)
    bw = 46
    for g, w in enumerate(WORDS):
        cx = f.X(g + 0.5)
        for j, (pr, fillc, ink, letter) in enumerate(((MODEL_A[g], STEEL_T, STEEL_INK, "A"), (MODEL_B[g], hb, FLAME_INK, "B"))):
            x = cx - bw - 2 if j == 0 else cx + 2
            h = f.Y(0) - f.Y(float(pr))
            s.rect(x, f.Y(float(pr)), bw, h, fill=fillc, stroke=ink, sw=1.1)
            s.text(x + bw / 2, f.Y(float(pr)) - 4, str(pr), size=10, weight=700, anchor="middle", fill=ink)
            s.text(x + bw / 2, f.pyb + 12, letter, size=10, weight=700, anchor="middle", fill=ink)
        s.text(cx, f.pyb + 26, w, size=10.5, weight=700, anchor="middle")
    s.rect(582, 64, 12, 12, fill=STEEL_T, stroke=STEEL_INK, sw=1.1)
    s.text(600, 74, "model A", size=10, weight=700, fill=STEEL_INK)
    s.rect(582, 86, 12, 12, fill=hb, stroke=FLAME_INK, sw=1.1)
    s.text(600, 96, "model B", size=10, weight=700, fill=FLAME_INK)
    return s.render()


# ---------------------------------------------------------------- figure 3: training and validation loss
TW, TH = 640, 170
TF = Frame(0, 8, 0, 1.8, 66, 622, 106, 20)


def _loss_base(s: Svg, with_pmat: bool = True):
    for g in (0.25, 0.75, 1.25, 1.75):                       # grid every 0.25, labels every 0.5 (room)
        s.line(TF.px0, TF.Y(g), TF.px1, TF.Y(g), stroke=RULE, w=0.5)
    axes_box(s, TF, list(range(9)), [0, 0.5, 1, 1.5], "step", "loss", tick=9.8, xlabel_dy=28)
    # p(mat) row under the step numbers (the answer only: on the worksheet the log table sits right above the figure)
    if with_pmat:
        s.text(TF.px0 - 26, TF.pyb + 42, "p(mat)", size=10, weight=700, anchor="end", fill=GREY)
        for k, p in enumerate(PMAT):
            s.text(TF.X(k), TF.pyb + 42, f"{p:.3f}", size=9.8, fill=GREY, anchor="middle")
    for k, ser, kind, col, dash in ((0, TRAIN, "o", STEEL_INK, None), (1, VAL, "s", VIOLET_INK, "5 3")):
        xy = [(TF.X(i), TF.Y(v)) for i, v in enumerate(ser)]
        s.path(s.polyline_points(xy), stroke=col, w=1.8, dash=dash)
        for x, y in xy:
            marker(s, x, y, kind, col, r=3.3)


def _legend(s: Svg):
    x = TF.px0 + 150
    for name, col, kind, dash in (("training loss", STEEL_INK, "o", None), ("validation loss", VIOLET_INK, "s", "5 3")):
        s.line(x, 8.5, x + 26, 8.5, stroke=col, w=1.8, dash=dash)
        marker(s, x + 13, 8.5, kind, col, r=3.2)
        s.text(x + 32, 12, name, size=10, weight=700, fill=col)
        x += 160


def loss_curves(uid: str) -> str:
    """Worksheet, Problem 6, full width under the data table (k = 1). The minimum is NOT marked."""
    s = Svg(TW, TH - 30, uid, "Training loss (circles) and validation loss (squares) against step, 0 to 8, drawn from the "
                              "log table above")
    _loss_base(s, with_pmat=False)
    _legend(s)
    return s.render()


def loss_curves_answer(uid: str) -> str:
    """ANSWER overlay for Problem 6: the lowest validation loss, step 4, 1.213, where p(mat) = 0.498 is about 4 of 8."""
    s = Svg(TW, TH, uid, "Answer: the validation loss is lowest at step 4, 1.213, where p(mat) is 0.498, about 4 of 8; "
                         "training loss keeps falling")
    _loss_base(s)
    _legend(s)
    x, y = TF.X(4), TF.Y(VAL[4])
    s.circle(x, y, 9, fill="none", stroke=GOLD_INK, sw=2.6)
    s.circle(x, y, 9, fill="none", stroke=GOLD, sw=1.2)
    s.line(x, y - 11, x, TF.Y(1.5), stroke=GOLD_INK, w=1.2)
    halo(s, x, TF.Y(1.5) - 5, "lowest validation loss: step 4, 1.213", fill=GOLD_INK, anchor="middle")
    halo(s, x + 14, TF.Y(0.2) , "p(mat) = 0.498 ≈ 4 of 8", fill=GOLD_INK)
    s.line(x + 10, TF.Y(0.2) - 4, x + 2, TF.pyb + 6, stroke=GOLD_INK, w=1, dash="2 2")
    return s.render()


# ---------------------------------------------------------------- summary figure: low training loss proves little
UW, UH = 278, 124


def summary_bars(uid: str) -> str:
    """Summary "figure" slot, beside the numbers it draws, capped at 1.5in tall (prints about 300px wide for 278 units,
    k >= 1), so labels of 9.8 units print at 7.4pt or more."""
    s = Svg(UW, UH, uid, "Two pairs of bars, loss in nats. Training loss on the one sentence: 1.204 before, 0.016 after ten "
                         "steps. Loss on twenty new sentences: 1.335 before, 3.624 after ten steps, taller than before")
    f = Frame(0, 4, 0, 4, 28, 272, 70, 12)
    for t in (0, 2, 4):
        s.line(f.px0, f.Y(t), f.px1, f.Y(t), stroke=RULE, w=0.7)
        s.line(f.px0 - 2.5, f.Y(t), f.px0 + 2.5, f.Y(t), stroke=NAVY, w=1)
        s.text(f.px0 - 5, f.Y(t) + 3.5, str(t), size=9.8, fill=GREY, anchor="end")
    s.line(f.px0, f.pyb, f.px1, f.pyb, stroke=NAVY, w=1.2)
    s.line(f.px0, f.pyb, f.px0, f.pyt - 4, stroke=NAVY, w=1.2, arrow=True)
    s.text(f.px0 + 8, f.pyt + 6, "loss, nats", size=9.8, weight=600, fill=GREY)
    hf = hatch(s, "hf", FLAME_INK, FLAME_T)
    bw = 36
    groups = (("training loss,", "the one sentence", (TRAIN_BEFORE, TRAIN_AFTER), (STEEL_T, MINT_T), (STEEL_INK, MINT_INK)),
              ("loss on 20", "new sentences", (HELD_BEFORE, HELD_AFTER), (STEEL_T, hf), (STEEL_INK, FLAME_INK)))
    for g, (t1, t2, vals, fills, inks) in enumerate(groups):
        cx = 28 + (g * 2 + 1) * (272 - 28) / 4
        for j, (v, fl, ink, lab) in enumerate(zip(vals, fills, inks, ("before", "after 10"))):
            x = cx - bw - 2 if j == 0 else cx + 2
            s.rect(x, f.Y(v), bw, f.Y(0) - f.Y(v), fill=fl, stroke=ink, sw=1.1)
            s.text(x + bw / 2, f.Y(v) - 3, f"{v:.3f}", size=9.8, weight=700, anchor="middle", fill=ink)
            s.text(x + bw / 2, f.pyb + 11, lab, size=9.8, fill=GREY, anchor="middle")
        s.text(cx, f.pyb + 24, t1, size=9.8, weight=700, anchor="middle")
        s.text(cx, f.pyb + 35, t2, size=9.8, weight=700, anchor="middle")
    return s.render()


FIGURES = {"dots-models": dots_models, "sentences": sentences, "loss-curves": loss_curves,
           "loss-curves-answer": loss_curves_answer, "summary-bars": summary_bars}

WORKSHEET = [
    Place("dots-models", "problem:3", "Training dots, three models, and a new dot the models never saw.", width="3.3in"),
    Place("loss-curves-answer", "answer:6", "Problem 6: the lowest validation loss is at step 4.", width="full"),
]
SUMMARY = [Place("summary-bars", "figure", "", height="1.5in")]
PROCEDURE = [("Split the data", "train / validation / test"), ("Train", "watch validation"),
             ("Choose on validation", "stop step, λ, model"), ("Report once on test", "read it once")]

WORKSPACE = {
    1: [Fig("sentences", width="100%"),
        Table(["ending", "count", "cost −ln p", "count × cost"],
              [["mat", "4", "0.693", "2.772"], ["floor", "2", "1.386", "2.772"], ["sofa", "1", "", ""],
               ["other", "1", "", ""]], wide=True),
        Template("total = __ + __ + __ + __ = __ · ÷ 8 = __"),
        Lines(1, "Why can no model score lower on these eight sentences?")],
    2: [Ticks("Guess first: model B’s held-out loss will be", ["lower", "about the same", "higher"]),
        Table(["ending", "B’s p", "count", "cost −ln p", "count × cost"],
              [["mat", "7/8", "4", "", ""], ["floor", "1/32", "2", "", ""], ["sofa", "1/32", "1", "", ""],
               ["other", "1/16", "1", "", ""]], wide=True),
        Template("total = __ · ÷ 8 = __ · sentences that got cheaper: __ · sentences that got dearer: __"),
        Dots("XS")],
    3: [Row(Table(["u", "y", "ŷ", "error", "square"], [["1", "2", "", "", ""], ["2", "5", "", "", ""], ["3", "6", "", "", ""]],
                  lead="(a) flat line: best height = mean of the labels = __", full=True),
            Table(["u", "y", "ŷ", "error", "square"], [["1", "2", "", "", ""], ["2", "5", "", "", ""], ["3", "6", "", "", ""]],
                  lead="(b) line ŷ = 2u + 1/3", full=True)),
        Row(Table(["u", "y", "ŷ", "error", "square"], [["1", "2", "", "", ""], ["2", "5", "", "", ""], ["3", "6", "", "", ""]],
                  lead="(c) curve ŷ = −u² + 6u − 3", full=True),
            Template("training loss, flat line: __ ÷ 3 = __\ntraining loss, line: __ ÷ 3 = __\ntraining loss, curve: __\n"
                     "rank, lowest first: __ , __ , __"))],
    4: [Table(["model", "prediction at input 4", "miss 8 − ŷ", "square"],
              [["flat line", "", "", ""], ["straight line", "", "", ""], ["curve", "", "", ""]], wide=True, full=True),
        Template("(b) halfway label = (__ + __) ÷ 2 = __\nlabel 9: line misses __ , curve misses __ · "
                 "label 6: line misses __ , curve misses __"),
        Dots("XS")],
    5: [Template("after the test set: 1,000 − 200 = __ · training __ · validation __"),
        Table(["job", "training", "validation", "test"],
              [["a) turning the knobs", "", "", ""], ["b) line or curve", "", "", ""], ["c) choosing λ", "", "", ""],
               ["d) when to stop", "", "", ""], ["e) the one final score", "", "", ""]], full=True)],
    6: [Fig("loss-curves", width="100%"),
        Lines(1, "a) What the training loss does, and what the validation loss does:"),
        Lines(1, "b) Step I keep, and p(mat) there compared with mat’s 4 of 8:"),
        Lines(1, "c) Is that step’s validation loss a fair final score? yes / no, because:"),
        Lines(1, "d) Checking only steps 0, 3 and 6, early stopping hands back step:")],
    7: [Template("a) data’s slope: __ · charge’s slope: __ · b) λ = 1/2: __ + __ = __ = 0 → z = __"),
        Template("c) in general: 2z − 12 + 2λz = 0 → z = __ ÷ (1 + λ)"),
        Table(["λ", "0", "2", "5", "11"], [["bottom z", "", "", "", ""]], full=True),
        Lines(1, "d) Which λ would worry me, and which set chooses λ:")],
    8: [Template("Riley should keep λ = __ (validation loss __) · test score for that model: __"),
        Lines(2, "What went wrong, and what should Riley do with the test set?")],
    9: [Template("a) loss = (__ + __) ÷ 2 = __\nb) perplexity = e to the power __ = __ · check: 1 ÷ √(0.4 × 0.1) = __"), Dots("XS")],
    10: [Template("a) the knob keeps 1 − 2 × __ × __ = __ of z each step\nb) z after 10 steps = __ × 1 = __\n"
                  "c) settles where z = __ z − 0.1 × (2z − 12) → __ z = __ → z = __"), Dots("XS")],
}
