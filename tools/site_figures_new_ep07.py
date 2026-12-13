"""Site-only figures for Episode 7 (The Loss, by Hand), drawn for the episode page, not printed on the handouts.

The README places one with a marker comment on its own line:

    <!--fig new:ep07-NAME | Caption.-->

tools/site_figures_new.py merges NEW_FIGURES and NEW_STACKED from this module (see its docstring for the rules).

Why new figures: the kit's Episode 7 figures (tools/handout-kit/figures/ep07/handout.py) draw the worksheet's numbers
(the dots (1, 1), (2, 2), (3, 6), lines W = 2, 2.5, the probabilities 0.50 / 0.20 / 0.20 / 0.10 and 0.25 / 0.64), and
the one that draws the episode's own (example-bars) is 470 units wide, which prints under 7px on a phone. These four draw
the episode's own numbers: the dots (1, 2), (2, 4), (3, 5) with lines A and B; Model A's 0.30 / 0.20 / 0.15 / 0.35 with
mat observed; the two terms 1.204 and 0.511 with their mean 0.857; and the bet's shares 0.9 / 0.5 / 0.1 / 0.01 with the
0.45 myth. Every number is computed from the episode's formulas and asserted against the README's text (and again, from
first principles, in /home/claude/rollout/ep07/numbers_check.py).

What each mark claims (each asserted below):
  squares      a square's side is the miss |y - yhat| in data units, drawn with the same pixels per unit on both axes
               and in both panels, so its area is the squared miss; line A has one square of area 1, line B three of
               area 1/36, 4/36 and 1/36 that add to 1/6; each divided by N = 3 gives 1/3 and 1/18.
  one-term     a bar's height is p, to scale (one pixel scale for the four); the term row is q x (-ln p): 1.204, 0, 0, 0, which add to -ln 0.30.
  mean-loss    a bar is a surprisal, to scale in nats from 0; the dashed line is the mean of the two, 0.857; the pill is
               e to that mean, 2.36.
  bet-bills    a bar is -ln(share), to scale in nats from 0: 0.105, 0.693, 2.303, 4.605; the fifth bar is -ln 0.45 = 0.799.

Size: the one-panel figures are 306 units wide with every label 10.2 units or more, so on a 390px phone (306 CSS px for
a figure in a section card) they print at 10.2px or more. The two-panel figure has a stacked phone version.
"""
from __future__ import annotations

import math
import sys
from collections.abc import Callable
from fractions import Fraction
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
    GREY_L,
    MINT_INK,
    NAVY,
    RULE,
    STEEL_INK,
    STEEL_T,
    Svg,
    fmt,
    num,
)

WHITE = "#ffffff"

# ---------------------------------------------------------------- the episode's numbers (README, Worked by hand)
DOTS = [(1, 2), (2, 4), (3, 5)]                       # (u, y), N = 3
N = len(DOTS)
LINE_A = (Fraction(2), Fraction(0))                   # W, beta
LINE_B = (Fraction(3, 2), Fraction(2, 3))             # the least-squares fit


def predictions(line):
    W, b = line
    return [W * u + b for u, _ in DOTS]


def misses(line):                                     # y - yhat, exact
    return [y - p for (_, y), p in zip(DOTS, predictions(line))]


MISS_A, MISS_B = misses(LINE_A), misses(LINE_B)
SQ_A, SQ_B = [m * m for m in MISS_A], [m * m for m in MISS_B]
assert predictions(LINE_A) == [2, 4, 6] and MISS_A == [0, 0, -1] and SQ_A == [0, 0, 1]
assert predictions(LINE_B) == [Fraction(13, 6), Fraction(11, 3), Fraction(31, 6)]
assert MISS_B == [Fraction(-1, 6), Fraction(1, 3), Fraction(-1, 6)]
assert SQ_B == [Fraction(1, 36), Fraction(4, 36), Fraction(1, 36)] and sum(SQ_B) == Fraction(1, 6)
assert sum(SQ_A) / N == Fraction(1, 3) and sum(SQ_B) / N == Fraction(1, 18)
assert sum(SQ_A) / N / (sum(SQ_B) / N) == 6          # "six times smaller"

MODEL_A = {"mat": 0.30, "floor": 0.20, "sofa": 0.15, "other": 0.35}      # Episode 4's toy four-word model
OBSERVED = "mat"
QT = {w: 1 if w == OBSERVED else 0 for w in MODEL_A}                       # the one-hot target
assert abs(sum(MODEL_A.values()) - 1) < 1e-12


def surprisal(p: float) -> float:
    return -math.log(p)


SURPRISAL = {w: surprisal(p) for w, p in MODEL_A.items()}
assert [round(v, 3) for v in SURPRISAL.values()] == [1.204, 1.609, 1.897, 1.050]
TERMS = {w: QT[w] * SURPRISAL[w] for w in MODEL_A}                         # q x (-ln p), the four cross-entropy terms
assert [round(v, 3) for v in TERMS.values()] == [1.204, 0, 0, 0]
assert abs(sum(TERMS.values()) - surprisal(0.30)) < 1e-12 and round(sum(TERMS.values()), 3) == 1.204
assert abs(math.log(3) - math.log(10) + surprisal(0.30)) < 1e-12           # the by-hand route: -(ln 3 - ln 10)

S1, S2 = surprisal(0.30), surprisal(0.60)                                  # the two terms of the two-word loss
LOSS = (S1 + S2) / 2
PERP = math.exp(LOSS)
assert (round(S1, 3), round(S2, 3), round(LOSS, 3), round(PERP, 2)) == (1.204, 0.511, 0.857, 2.36)
assert round((1.204 + 0.511) / 2, 3) == 0.857 and round(math.exp(0.857), 2) == 2.36   # the README's rounded values

BET = [(0.9, 0.105), (0.5, 0.693), (0.1, 2.303), (0.01, 4.605)]            # share on the true word, the bill
assert [round(surprisal(s), 3) for s, _ in BET] == [v for _, v in BET]
MYTH_P, MYTH_PAY = 0.45, 0.799
assert round(surprisal(MYTH_P), 3) == MYTH_PAY and MYTH_P < 0.5 and MYTH_P > max(0.20, 0.15, 0.35)   # a top choice


# ---------------------------------------------------------------- 1. squares on the misses
def squares(uid: str, stack: bool = False) -> str:
    """Worked by hand, lines A and B: each miss drawn as a real square on one shared scale.
    stack=True is the phone version: the two panels one above the other, each wider, so the labels print at 10px or more."""
    alt = ("The three dots (1, 2), (2, 4) and (3, 5) with two lines, both panels on the same scale. Line A, W = 2 and "
           "beta = 0, hits the first two dots and misses the third by 1; the miss is drawn as one square of side 1 and "
           "area 1, so its mean squared error is 1 divided by 3, one third. Line B, W = 1.5 and beta = 2/3, misses all "
           "three dots; its misses of 1/6, 1/3 and 1/6 are drawn as three much smaller squares of areas 1/36, 4/36 and "
           "1/36, which add to 1/6, so its mean squared error is 1/6 divided by 3, 1/18")
    k = 37.0 if stack else 32.0                       # pixels per unit of u and of y: the same on both axes, both panels
    U0, U1, Y0, Y1 = 0.4, 4.2, 1.2, 6.4               # the plotted window
    Wp, Hp = (U1 - U0) * k, (Y1 - Y0) * k
    width = 262 if stack else 340
    top = 26.0
    size = 10.4 if stack else 10.2
    s = Svg(width, 0, uid, alt)                        # height is set below, once the layout is known
    panel_h = Hp + 98                                  # the plot, its axis labels and the text under it

    def panel(x0, y0, title, sub, line, miss, sq_text, mse_text):
        W, b = float(line[0]), float(line[1])

        def X(u):
            return x0 + (u - U0) * k

        def Y(y):
            return y0 + top + (Y1 - y) * k
        s.text(x0 - 4, y0 + 12, title, size=size + 0.2, weight=700)
        s.text(x0 + 52, y0 + 12, sub, size=size, fill=GREY)
        for t in (2, 3, 4, 5, 6):
            s.line(x0, Y(t), x0 + Wp, Y(t), stroke=RULE, w=0.6)
            s.text(x0 - 5, Y(t) + 3.6, str(t), size=10.2, fill=GREY, anchor="end")
        for t in (1, 2, 3, 4):
            s.line(X(t), y0 + top, X(t), y0 + top + Hp, stroke=RULE, w=0.6)
            s.text(X(t), y0 + top + Hp + 13, str(t), size=10.2, fill=GREY, anchor="middle")
        s.line(x0, y0 + top + Hp, x0 + Wp, y0 + top + Hp, stroke=NAVY, w=1.2)
        s.line(x0, y0 + top, x0, y0 + top + Hp, stroke=NAVY, w=1.2)
        s.text(x0 + Wp + 2, y0 + top + Hp + 13, "u", size=10.2, weight=700, fill=GREY, italic=True)
        s.text(x0 + 5, y0 + top + 10, "y", size=10.2, weight=700, fill=GREY, italic=True)
        # the line, clipped to the window
        ua, ub = max(U0, (Y0 - b) / W), min(U1, (Y1 - b) / W)
        s.line(X(ua), Y(W * ua + b), X(ub), Y(W * ub + b), stroke=STEEL_INK if line == LINE_A else MINT_INK, w=2.0)
        # the dots first, so a square is never hidden under one (smaller in panel B, where the squares are small)
        dr = 3.9 if line == LINE_A else 2.6
        for u, y in DOTS:
            s.circle(X(u), Y(y), dr, fill=NAVY)
        # the misses: a vertical segment from the dot to the line and a real square of the same side beside it, on the
        # side the line is not: left of the segment when the dot is above the line, right of it when below
        sw = 1.1
        for (u, y), m in zip(DOTS, miss):
            m = float(m)
            if m == 0:
                continue
            yhat = y - m
            lo, hi, side = min(y, yhat), max(y, yhat), abs(m)
            ul, ur = (u - side, u) if m > 0 else (u, u + side)
            # the claim: the square's pixel side is |miss| x k on both axes, so its pixel area is the squared miss x k^2
            assert abs(side * k - abs(Y(hi) - Y(lo))) < 1e-9 and abs(side * k - (X(ur) - X(ul))) < 1e-9
            # the line never crosses the square: below the square's bottom to the left, above its top to the right
            for uu in (ul, ur):
                assert (W * uu + b <= lo + 1e-9) if m > 0 else (W * uu + b >= hi - 1e-9)
            # drawn inside its true box (stroke inset by half its width), so the fill is exactly side x side
            s.rect(X(ul) + sw / 2, Y(hi) + sw / 2, side * k - sw, side * k - sw, fill=FLAME_T, stroke=FLAME_INK, sw=sw)
            s.line(X(u), Y(lo), X(u), Y(hi), stroke=FLAME_INK, w=2.2, cap="butt")
        ty = y0 + top + Hp + 30
        for j, t in enumerate(sq_text):
            s.text(x0 - 4, ty + 13 * j, t, size=size, weight=600 if j == 0 else 400)
        s.text(x0 - 4, ty + 13 * len(sq_text), mse_text, size=size, weight=700)

    xa, xb = (36.0, 36.0) if stack else (34.0, 196.0)
    ya, yb = (0.0, panel_h + 2) if stack else (0.0, 0.0)
    panel(xa, ya, "Line A", "W = 2, β = 0", LINE_A, MISS_A,
          ["one square, area 1"], "MSE = 1 ÷ 3 = 1/3")
    panel(xb, yb, "Line B", "W = 1.5, β = 2/3", LINE_B, MISS_B,
          ["three squares, areas", "1/36 + 4/36 + 1/36 = 1/6"], "MSE = 1/6 ÷ 3 = 1/18")
    # the legend: what a square is
    ly = yb + top + Hp + 30 + 13 * 3 + 14                # under the taller text block of panel B
    s.rect(xa - 4, ly - 9, 11, 11, fill=FLAME_T, stroke=FLAME_INK, sw=1.1)
    s.text(xa + 12, ly, "a miss, drawn as a square (side = the miss)", size=size, weight=600)
    s.h = ly + 10
    s.w = width
    return s.render()


# ---------------------------------------------------------------- 2. one term survives
def one_term(uid: str, stack: bool = False) -> str:
    """Worked by hand, the loss for words: Model A's four probabilities, the one-hot target, and the
    four terms q x (-ln p) of the cross-entropy, of which only mat's is not zero. One panel, 306 wide, labels 10.2 or more."""
    s = Svg(306, 194, uid,
            "After The cat sat on the, Model A gives mat 0.30, floor 0.20, sofa 0.15 and other 0.35, and mat is the "
            "observed word. The one-hot target is 1 for mat and 0 for the other three, so the four terms, target times "
            "minus the natural log of the probability, are 1.204, 0, 0 and 0, and they add to 1.204, which is minus ln 0.30")
    words = list(MODEL_A)
    LX = 4.0                                           # row labels
    C0, DX = 98.0, 58.0                                # first column centre, column spacing
    cx = [C0 + i * DX for i in range(4)]
    base, scale = 80.0, 58.0                          # bars: baseline, pixels for probability 1
    s.text(LX, 13, "Model A, the observed word is mat", size=10.4, weight=700)
    # row 1: probability bars, to scale from 0 to 1
    s.text(LX, 52, "p", size=10.4, weight=700, italic=True)
    s.text(LX, 65, "(bar = p)", size=10.2, fill=GREY)
    s.line(C0 - 30, base, cx[-1] + 30, base, stroke=NAVY, w=1.2)
    for w, x in zip(words, cx):
        p = MODEL_A[w]
        s.rect(x - 14, base - p * scale, 28, p * scale, fill=STEEL_T, stroke=STEEL_INK, sw=1.2)
        s.text(x, base - p * scale - 4, f"{p:.2f}", size=10.2, weight=700, anchor="middle")
        s.text(x, base + 14, w, size=10.2, weight=700, anchor="middle")
    # row 2: the one-hot target
    y3 = 122.0
    s.line(LX, 100, 302, 100, stroke=RULE, w=0.7)
    s.text(LX, y3 + 4, "target q", size=10.4, weight=700)
    for w, x in zip(words, cx):
        if QT[w]:
            s.circle(x, y3, 9, fill=GOLD_T, stroke=GOLD_INK, sw=1.5)
            s.text(x, y3 + 3.8, "1", size=10.4, weight=700, anchor="middle", fill=GOLD_INK)
        else:
            s.text(x, y3 + 3.8, "0", size=10.2, anchor="middle", fill=GREY)
    # row 3: the terms, q x (-ln p)
    y4 = 156.0
    s.line(LX, y4 - 16, 302, y4 - 16, stroke=RULE, w=0.7)
    s.text(LX, y4 - 3, "term", size=10.4, weight=700)
    s.text(LX, y4 + 9, "q × (−ln p)", size=10.2, fill=GREY)
    for w, x in zip(words, cx):
        if QT[w]:
            s.rect(x - 22, y4 - 12, 44, 20, fill=FLAME_T, stroke=FLAME_INK, sw=1.4, rx=3)
            s.text(x, y4 + 3, f"{TERMS[w]:.3f}", size=10.4, weight=700, anchor="middle", fill=FLAME_INK)
        else:
            s.text(x, y4 + 3, "0", size=10.4, weight=700, anchor="middle", fill=GREY)
    s.text(LX, 186, "the four terms add to 1.204 = −ln 0.30", size=10.4, weight=700)
    return s.render()


# ---------------------------------------------------------------- 3. the mean of two terms, and its perplexity
def mean_loss(uid: str, stack: bool = False) -> str:
    """Worked by hand, the loss for words: two surprisals, their mean, and e to the mean. One panel, 306 wide."""
    s = Svg(306, 262, uid,
            "Two surprisal bars on a scale in nats starting at zero: mat at 1.204, from probability 0.30, and the next "
            "word at 0.511, from probability 0.60. A dashed line between them marks their mean, the loss L = 0.857 "
            "nats. Below, the perplexity is e raised to 0.857, about 2.36")
    L, base, k = 40.0, 172.0, 96.0                     # axis x, baseline, pixels per nat
    top = base - 1.4 * k
    Y = lambda v: base - v * k
    for t in (0.5, 1.0):
        s.line(L, Y(t), 224, Y(t), stroke=RULE, w=0.6)
        s.text(L - 5, Y(t) + 3.6, num(t, 1), size=10.2, fill=GREY, anchor="end")
    s.text(L - 5, base + 3.6, "0", size=10.2, fill=GREY, anchor="end")
    s.line(L, base, 224, base, stroke=NAVY, w=1.2)
    s.line(L, base, L, top - 2, stroke=NAVY, w=1.2)
    s.text(L - 5, top - 6, "nats", size=10.2, fill=GREY, anchor="end", italic=True)
    bars = [("mat", "p = 0.30", S1, L + 22), ("next word", "p = 0.60", S2, L + 112)]
    for name, ptxt, v, x in bars:
        s.rect(x, Y(v), 56, base - Y(v), fill=FLAME_T, stroke=FLAME_INK, sw=1.2, rx=2)
        s.text(x + 28, Y(v) - 5, num(v, 3), size=10.4, weight=700, fill=FLAME_INK, anchor="middle")
        s.text(x + 28, base + 14, name, size=10.2, weight=700, anchor="middle")
        s.text(x + 28, base + 27, ptxt, size=10.2, fill=GREY, anchor="middle")
    assert abs(Y(LOSS) - (Y(S1) + Y(S2)) / 2) < 1e-9     # the dashed line sits exactly half way between the two tops
    s.line(L, Y(LOSS), 232, Y(LOSS), stroke=GOLD_INK, w=2.0, dash="6 4")
    s.text(238, Y(LOSS) - 3, "loss L", size=10.4, weight=700, fill=GOLD_INK)
    s.text(238, Y(LOSS) + 10, "= mean", size=10.2, weight=600, fill=GOLD_INK)
    s.text(238, Y(LOSS) + 23, "= 0.857", size=10.4, weight=700, fill=GOLD_INK)
    # perplexity
    py = 232.0
    s.rect(L - 36, py - 17, 296, 30, fill=STEEL_T, stroke=STEEL_INK, sw=1.3, rx=15)
    s.add(f'<text x="153" y="{fmt(py + 3)}" font-size="10.8" font-weight="700" fill="{NAVY}" text-anchor="middle">'
          f'perplexity = e<tspan dy="-4.5" font-size="10.2">0.857</tspan><tspan dy="4.5"> ≈ 2.36</tspan></text>')
    return s.render()


# ---------------------------------------------------------------- 4. what the bet pays
def bet_bills(uid: str, stack: bool = False) -> str:
    """Worked by hand, the bet and the myth: -ln(share) for shares 0.9, 0.5, 0.1 and 0.01, and -ln 0.45 for a top choice."""
    s = Svg(306, 252, uid,
            "Five bars on a scale in nats starting at zero. The bet: you pay minus the natural log of the share you put "
            "on the true word, so shares 0.9, 0.5, 0.1 and 0.01 pay 0.105, 0.693, 2.303 and 4.605 nats. The last bar is "
            "the myth: a true word that is the model's top choice at 0.45 still pays 0.799 nats")
    L, base, k = 38.0, 186.0, 30.0                     # axis x, baseline, pixels per nat
    top = base - 5 * k
    Y = lambda v: base - v * k
    for t in (1, 2, 3, 4, 5):
        s.line(L, Y(t), 298, Y(t), stroke=RULE, w=0.6)
        s.text(L - 5, Y(t) + 3.6, str(t), size=10.2, fill=GREY, anchor="end")
    s.text(L - 5, base + 3.6, "0", size=10.2, fill=GREY, anchor="end")
    s.line(L, base, 298, base, stroke=NAVY, w=1.2)
    s.line(L, base, L, top - 2, stroke=NAVY, w=1.2)
    s.text(L - 5, top - 8, "nats paid", size=10.2, fill=GREY, anchor="start")
    xs = [L + 14 + i * 46 for i in range(4)]
    for (share, pay), x in zip(BET, xs):
        s.rect(x, Y(pay), 30, base - Y(pay), fill=FLAME_T, stroke=FLAME_INK, sw=1.2, rx=2)
        s.text(x + 15, Y(pay) - 5, num(pay, 3), size=10.2, weight=700, fill=FLAME_INK, anchor="middle")
        s.text(x + 15, base + 14, f"{share:g}", size=10.2, weight=700, anchor="middle")
    s.text(xs[0] + 15 + 69, base + 28, "the bet: share on the true word", size=10.2, fill=GREY, anchor="middle")
    xm = 258.0
    s.line(xm - 20, base - 1, xm - 20, base + 30, stroke=GREY_L, w=1.0, dash="3 3")
    s.rect(xm - 8, Y(MYTH_PAY), 30, base - Y(MYTH_PAY), fill=GOLD_T, stroke=GOLD_INK, sw=1.4, rx=2)
    s.text(xm + 7, Y(MYTH_PAY) - 5, num(MYTH_PAY, 3), size=10.2, weight=700, fill=GOLD_INK, anchor="middle")
    s.text(xm + 7, base + 14, f"{MYTH_P:g}", size=10.2, weight=700, anchor="middle")
    s.text(xm + 7, base + 28, "the myth:", size=10.2, fill=GREY, anchor="middle")
    s.text(xm + 7, base + 41, "top choice,", size=10.2, fill=GREY, anchor="middle")
    s.text(xm + 7, base + 54, "and right", size=10.2, fill=GREY, anchor="middle")
    return s.render()


NEW_FIGURES: dict[str, Callable[..., str]] = {
    "ep07-squares": squares,
    "ep07-one-term": one_term,
    "ep07-mean-loss": mean_loss,
    "ep07-bet-bills": bet_bills,
}
# Phone versions: the two-panel figure puts its panels one above the other, drawn larger. The other three are one panel,
# 306 units wide with every label 10.2 or more, so their phone version is the same drawing (it prints at 10.2px).
NEW_STACKED: dict[str, Callable[[str], str]] = {name: (lambda uid, fn=fn: fn(uid, True)) for name, fn in NEW_FIGURES.items()}
