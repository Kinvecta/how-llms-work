"""Episode 7 handout extras: The Loss, by Hand. Same shape as figures/ep09/handout.py (read its header for the API).

Figures: W1 squares on the misses (lines A and B, line C dashed), W2 one-hot collapse bars, W3 the shape of -ln p
(bare curve for the worksheet, arrows on the Answers page), S1 the summary's worked example (two surprisals, their
mean, the perplexity). Every number drawn is computed here from the episode's rules and asserted against the values
worksheet.md and summary.md state.
"""
from __future__ import annotations

import math
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from handout_types import Dots, Lines, Place, Row, Table, Template, Ticks
from svgkit import (
    FLAME_INK,
    FLAME_T,
    GOLD,
    GOLD_INK,
    GREY,
    GREY_L,
    MINT_INK,
    NAVY,
    RULE,
    STEEL_INK,
    STEEL_T,
    VIOLET_INK,
    Svg,
    fmt,
    num,
)

# ---------------------------------------------------------------- numbers from the episode
DOTS = [(1, 1), (2, 2), (3, 6)]                       # Problems 2 to 4: (u, y), N = 3


def line_fit(W: float, b: float):
    """Predictions, misses (y - yhat) and the MSE of the line yhat = W u + b on the three dots."""
    pred = [W * u + b for u, _ in DOTS]
    miss = [y - p for (_, y), p in zip(DOTS, pred)]
    return pred, miss, sum(m * m for m in miss) / len(DOTS)


A, B, C = (2.0, -1.0), (2.5, -2.0), (2.5, -1.5)
PA, MA, MSE_A = line_fit(*A)
PB, MB, MSE_B = line_fit(*B)
PC, MC, MSE_C = line_fit(*C)
assert PA == [1, 3, 5] and MA == [0, -1, 1] and abs(MSE_A - 2 / 3) < 1e-12        # answer 2: MSE = 2/3
assert PB == [0.5, 3, 5.5] and MB == [0.5, -1, 0.5] and MSE_B == 0.5              # answer 3: MSE = 0.5
assert PC == [1, 3.5, 6] and MC == [0, -1.5, 0] and MSE_C == 0.75                 # answer 4: MSE = 0.75
assert sum(m * m for m in MA) == 2 and sum(m * m for m in MB) == 1.5 and sum(m * m for m in MC) == 2.25

# lines drawn from their own rule: where each crosses y = 0 and y = 7
def u_at(W: float, b: float, y: float) -> float:
    return (y - b) / W
assert (u_at(*A, 0), u_at(*A, 7)) == (0.5, 4.0)
assert (round(u_at(*B, 0), 6), round(u_at(*B, 7), 6)) == (0.8, 3.6)
assert (round(u_at(*C, 0), 6), round(u_at(*C, 7), 6)) == (0.6, 3.4)

nll = lambda p: -math.log(p)                          # surprisal in nats
R3 = lambda v: round(v, 3)
# Problem 5: blue .50, red .20, green .20, other .10; the observed word is red
WORDS = [("blue", 0.50), ("red", 0.20), ("green", 0.20), ("other", 0.10)]
assert abs(sum(p for _, p in WORDS) - 1) < 1e-12 and R3(nll(0.20)) == 1.609        # answer 5b: 1.609 nats
# the table on the page ("Before you start"): -ln p for 0.25, 0.50, 0.64
assert [R3(nll(p)) for p in (0.25, 0.50, 0.64)] == [1.386, 0.693, 0.446]
# Problems 6 and 7
assert R3((nll(0.25) + nll(0.64)) / 2) == 0.916 and round(math.exp(0.916), 2) == 2.5 and round(1 / math.sqrt(0.25 * 0.64), 2) == 2.5
assert R3((nll(0.5) + nll(0.5)) / 2) == 0.693                                       # answer 7: 0.693, down
FALL, RISE = nll(0.25) - nll(0.50), nll(0.50) - nll(0.64)
assert (R3(FALL), R3(RISE)) == (0.693, 0.247)
# Problem 8 and the summary: mat 0.30, next word 0.60
S_MAT, S_NEXT = nll(0.30), nll(0.60)
S_LOSS = (S_MAT + S_NEXT) / 2
assert (R3(S_MAT), R3(S_NEXT), R3(S_LOSS), round(math.exp(0.857), 2)) == (1.204, 0.511, 0.857, 2.36)
assert round(1 / math.sqrt(0.30 * 0.60), 2) == 2.36 and R3(nll(0.45)) == 0.799


# ---------------------------------------------------------------- W1: squares on the misses
def _lines(uid: str, answer: bool) -> str:
    """Prints at 3.5in (336px) beside Problem 2 and 3.4in (326px) beside answer 3, for 330 units, so k = 0.99 to 1.02
    and labels of 9.6 units print at 7.1pt or more. One unit is 30 units on both axes in both panels, so a square of
    side 1 is drawn square. The worksheet version has no squares: their sizes are the answers to Problems 2 and 3."""
    s = Svg(330, 270, uid, "Two panels on the same scale: three dots (1, 1), (2, 2), (3, 6). " + (
        "Line A has two misses, drawn as squares; line B has three smaller squares; line C is drawn dashed with no squares"
        if answer else "Line A in the left panel; line B, with line C dashed, in the right panel"))
    U, top, bottom = 30.0, 32.0, 32.0 + 7 * 30.0
    panels = [("Line A: W = 2, β = −1", A, 0, VIOLET_INK, [(2, MA[1]), (3, MA[2])]),
              ("Line B: W = 2.5, β = −2", B, 170, MINT_INK, [(1, MB[0]), (2, MB[1]), (3, MB[2])])]
    for title, (W, b), ox, ink, _ in panels:
        L = ox + 26

        def X(u, L=L):
            return L + u * U

        def Y(y):
            return bottom - y * U
        s.text(ox + 2, 11, title, size=9.8, weight=700, fill=ink)
        for t in range(1, 5):
            s.line(X(t), top, X(t), bottom, stroke=RULE, w=0.7)
        for t in range(1, 8):
            s.line(L, Y(t), X(4), Y(t), stroke=RULE, w=0.7)
        s.line(L, bottom, X(4) + 4, bottom, stroke=NAVY, w=1.2)
        s.line(L, bottom, L, top - 4, stroke=NAVY, w=1.2)
        for t in (1, 2, 3):
            s.text(X(t), bottom + 13, str(t), size=9.6, fill=GREY, anchor="middle")
        for t in range(1, 8):
            s.text(L - 5, Y(t) + 3.4, str(t), size=9.6, fill=GREY, anchor="end")
        s.text(X(4) + 3, bottom + 13, "u", size=9.8, fill=GREY, italic=True)
        s.text(L + 5, top + 2, "y", size=9.8, fill=GREY, italic=True)
        # line
        s.line(X(u_at(W, b, 0)), Y(0), X(u_at(W, b, 7)), Y(7), stroke=ink, w=2.0)
    # squares: a vertical miss segment at the dot, a square of the same side to its right
    for (title, (W, b), ox, ink, sq) in (panels if answer else []):
        L = ox + 26
        for (u, m) in sq:
            y = dict(DOTS)[u]
            yhat = W * u + b
            lo, hi, side = min(y, yhat), max(y, yhat), abs(m)
            s.rect(L + u * U, bottom - hi * U, side * U, side * U, fill="rgba(255,77,61,0.25)", stroke=FLAME_INK, sw=1.1)
            s.line(L + u * U, bottom - lo * U, L + u * U, bottom - hi * U, stroke=FLAME_INK, w=2.2, cap="butt")
    # line C, panel B only: thin gold dashed, no squares
    L = 170 + 26
    s.line(L + 0.6 * U, bottom, L + 3.4 * U, bottom - 7 * U, stroke=GOLD_INK, w=1.5, dash="5 3")
    s.text(L + 3.4 * U - 6, top + 4, "line C", size=9.8, weight=700, fill=GOLD_INK, anchor="end")
    for ox in (0, 170):
        for (u, y) in DOTS:
            s.circle(ox + 26 + u * U, bottom - y * U, 4.0, fill=NAVY)
    return s.render()


# ---------------------------------------------------------------- W2: one-hot collapse
def one_hot(uid: str) -> str:
    """Prints at 3.0in (288px) for 300 units, k = 0.96, labels of 9.8 units print at 7.1pt."""
    s = Svg(300, 206, uid, "Bars for the four word probabilities, blue 0.50, red 0.20, green 0.20, other 0.10, and the "
                           "one-hot target row 0, 1, 0, 0 with the observed word red marked")
    L, base, H = 46, 128.0, 100.0
    Y = lambda p: base - p / 0.6 * H
    for t in (0, 0.2, 0.4, 0.6):
        s.line(L, Y(t), 292, Y(t), stroke=RULE if t else NAVY, w=0.7 if t else 1.2)
        s.text(L - 5, Y(t) + 3.4, num(t, 1), size=9.8, fill=GREY, anchor="end")
    s.line(L, base, L, Y(0.6) - 4, stroke=NAVY, w=1.2)
    s.add(f'<text transform="translate(11 {fmt((Y(0.6) + base) / 2)}) rotate(-90)" font-size="9.8" font-weight="600" '
          f'fill="{NAVY}" text-anchor="middle">probability p</text>')
    bw, gap = 40, 62
    for i, (w, p) in enumerate(WORDS):
        x = L + 14 + i * gap
        s.rect(x, Y(p), bw, base - Y(p), fill=STEEL_T, stroke=STEEL_INK, sw=1.1, rx=2)
        s.text(x + bw / 2, Y(p) - 5, f"{p:.2f}", size=9.8, weight=700, anchor="middle")
        s.text(x + bw / 2, base + 13, w, size=9.8, fill=GREY, anchor="middle")
    # gold ring round the observed word (red), and the one-hot chips
    xr = L + 14 + 1 * gap
    s.rect(xr - 4, Y(0.20) - 17, bw + 8, base - Y(0.20) + 21, fill="none", stroke=GOLD_INK, sw=2.2, rx=6, dash="5 3")
    s.text(L - 5, 165, "target q", size=9.8, weight=700, anchor="end")
    for i, (w, p) in enumerate(WORDS):
        x = L + 14 + i * gap
        hot = w == "red"
        s.rect(x, 150, bw, 22, fill=GOLD if hot else "#ffffff", stroke=GOLD_INK if hot else GREY_L, sw=1.6 if hot else 1, rx=4)
        s.text(x + bw / 2, 166, "1" if hot else "0", size=11, weight=800 if hot else 500, anchor="middle")
    s.text(xr + bw / 2, 190, "1 = the observed word", size=9.8, weight=700, fill=GOLD_INK, anchor="middle")
    return s.render()


# ---------------------------------------------------------------- W3: the shape of -ln p
def _w3(uid: str, answer: bool) -> str:
    """Prints at 3.2in (307px) in Problem 6's work area and about 317px beside an answer, for 310 units: k about 1,
    labels of 9.8 units print at 7.3pt."""
    s = Svg(310, 196, uid, ("The curve y = minus ln p from p = 0.045 to 1, steep at small p and flat near 1, with arrows "
                            "from 0.25 to 0.50 (a long fall of 0.693) and from 0.64 to 0.50 (a short rise of 0.247)"
                            if answer else
                            "The curve y = minus ln p from p = 0.045 to 1, steep at small p and flat near 1, with "
                            "the three table points p = 0.25, 0.50 and 0.64 marked"))
    L, R, T, Bm = 46, 300, 18, 152
    X = lambda p: L + p * (R - L)
    Y = lambda v: Bm - v / 3.2 * (Bm - T)
    for t in (1, 2, 3):
        s.line(L, Y(t), R, Y(t), stroke=RULE, w=0.7)
        s.text(L - 5, Y(t) + 3.4, str(t), size=9.8, fill=GREY, anchor="end")
    for t in (0.25, 0.5, 0.75, 1):
        s.line(X(t), T, X(t), Bm, stroke=RULE, w=0.7)
    s.line(L, Bm, R + 4, Bm, stroke=NAVY, w=1.2)
    s.line(L, Bm, L, T - 4, stroke=NAVY, w=1.2)
    s.text(L - 5, Bm + 3.4, "0", size=9.8, fill=GREY, anchor="end")
    for t, lab in ((0, "0"), (0.25, "0.25"), (0.5, "0.5"), (0.75, "0.75"), (1, "1")):
        s.line(X(t), Bm - 2.5, X(t), Bm + 2.5, stroke=NAVY, w=1)
        s.text(X(t), Bm + 13, lab, size=9.8, fill=GREY, anchor="middle")
    s.text((L + R) / 2, Bm + 27, "p  (probability of the observed word)", size=9.8, weight=600, anchor="middle")
    s.add(f'<text transform="translate(11 {fmt((T + Bm) / 2)}) rotate(-90)" font-size="9.8" font-weight="600" '
          f'fill="{NAVY}" text-anchor="middle">surprisal −ln p, nats</text>')
    p0 = 0.045
    s.curve(nll, X, Y, p0, 1.0, n=120, stroke=NAVY, w=1.8)
    for p in (0.25, 0.50, 0.64):
        s.line(X(p), Y(nll(p)), X(p), Bm, stroke=GREY_L, w=0.9, dash="2 2")
    if not answer:
        for p, dx, dy, anchor in ((0.25, 6, -6, "start"), (0.50, 6, -7, "start"), (0.64, 8, -8, "start")):
            s.circle(X(p), Y(nll(p)), 3.8, fill=NAVY)
            s.text(X(p) + dx, Y(nll(p)) + dy, num(p, 2), size=9.8, weight=700, anchor=anchor)
    else:
        def ride(p1, p2, color, dash, w):
            n = 24
            pts = [(X(p1 + (p2 - p1) * i / n), Y(nll(p1 + (p2 - p1) * i / n))) for i in range(n + 1)]
            s.path(s.polyline_points(pts), stroke=color, w=w, dash=dash, arrow=True)
        ride(0.25, 0.50, MINT_INK, None, 3.4)
        ride(0.64, 0.50, FLAME_INK, "5 3", 3.0)
        for p in (0.25, 0.50, 0.64):
            s.circle(X(p), Y(nll(p)), 3.8, fill=NAVY)
            s.text(X(p) + 6, Y(nll(p)) + (-8 if p == 0.25 else -9), num(p, 2), size=9.8, weight=700)
        s.line(118, 34, 140, 34, stroke=MINT_INK, w=3.4)
        s.text(146, 37.5, f"0.25 → 0.50: falls {num(FALL, 3)}", size=9.8, weight=700, fill=MINT_INK)
        s.line(118, 52, 140, 52, stroke=FLAME_INK, w=3.0, dash="5 3")
        s.text(146, 55.5, f"0.64 → 0.50: rises {num(RISE, 3)}", size=9.8, weight=700, fill=FLAME_INK)
    return s.render()


def curve_bare(uid: str) -> str:
    return _w3(uid, False)


def curve_answer(uid: str) -> str:
    return _w3(uid, True)


# ---------------------------------------------------------------- S1: the summary's worked example
def example_bars(uid: str) -> str:
    """Prints at 432px for 470 units in the summary's figure slot, k = 0.919: labels of 10.3 units or more print at 7.1pt."""
    s = Svg(470, 146, uid, "Two surprisal bars, mat at 1.204 nats and the next word at 0.511 nats, a dashed line at their "
                           "mean, the loss 0.857 nats, and an arrow to the perplexity e to the 0.857, 2.36")
    L, base, H = 64, 112.0, 92.0
    Y = lambda v: base - v / 1.4 * H
    for t in (0.5, 1.0):
        s.line(L, Y(t), 318, Y(t), stroke=RULE, w=0.7)
        s.text(L - 6, Y(t) + 3.5, num(t, 1), size=10.4, fill=GREY, anchor="end")
    s.text(L - 6, Y(0) + 3.5, "0", size=10.4, fill=GREY, anchor="end")
    s.line(L, base, 318, base, stroke=NAVY, w=1.2)
    s.line(L, base, L, Y(1.4) - 2, stroke=NAVY, w=1.2)
    s.text(L - 6, Y(1.4) - 6, "nats", size=10.4, fill=GREY, anchor="end", italic=True)
    bars = [("mat", "p = 0.30", S_MAT, L + 22), ("next word", "p = 0.60", S_NEXT, L + 112)]
    for name, ptxt, v, x in bars:
        s.rect(x, Y(v), 62, base - Y(v), fill=FLAME_T, stroke=FLAME_INK, sw=1.2, rx=2)
        s.text(x + 31, Y(v) - 5, num(v, 3), size=10.8, weight=700, fill=FLAME_INK, anchor="middle")
        s.text(x + 31, base + 14, name, size=10.4, weight=600, anchor="middle")
        s.text(x + 31, base + 27, ptxt, size=10.4, fill=GREY, anchor="middle")
    s.line(L, Y(S_LOSS), 318, Y(S_LOSS), stroke=GOLD_INK, w=2.0, dash="6 4")
    s.text(318, Y(S_LOSS) - 6, "loss L = 0.857 nats (the mean)", size=10.8, weight=700, fill=GOLD_INK, anchor="end")
    # arrow to the perplexity pill
    s.line(326, Y(S_LOSS), 346, Y(S_LOSS), stroke=NAVY, w=1.6, arrow=True)
    s.rect(350, Y(S_LOSS) - 27, 114, 54, fill=STEEL_T, stroke=STEEL_INK, sw=1.3, rx=27)
    s.text(407, Y(S_LOSS) - 6, "perplexity", size=10.4, fill=GREY, anchor="middle")
    s.add(f'<text x="407" y="{fmt(Y(S_LOSS) + 13)}" font-size="11.5" font-weight="700" fill="{NAVY}" '
          f'text-anchor="middle">e<tspan dy="-4.5" font-size="10.4">0.857</tspan><tspan dy="4.5"> = 2.36</tspan></text>')
    return s.render()


def lines_abc(uid: str) -> str:
    return _lines(uid, False)


def squares(uid: str) -> str:
    return _lines(uid, True)


FIGURES = {"lines-abc": lines_abc, "squares": squares, "one-hot": one_hot, "curve-bare": curve_bare, "curve-answer": curve_answer,
           "example-bars": example_bars}

WORKSHEET = [
    Place("lines-abc", "problem:2", "Lines A and B through the three dots, same scale in both panels. Line C (dashed) "
          "is for Problem 4.", width="3.5in"),
    Place("squares", "answer:3", "Problems 2 and 3: each miss drawn as a real square. Line A's two squares add to 2, "
          "line B's three to 1.5.", width="3.4in"),
    Place("curve-bare", "problem:6", "The shape of −ln p, with the table's three points.", width="3.3in"),
    Place("one-hot", "problem:5", "The model’s four probabilities, and the one-hot target.", width="3.0in"),
    Place("curve-answer", "answer:7", "Problem 7 on the curve: the first word’s gain is a long drop, the second "
          "word’s loss a short rise.", width="3.3in"),
]
SUMMARY = [
    Place("example-bars", "figure", "The worked example: two penalties, their mean, and the perplexity."),
]
PROCEDURE = [("Predict", "ŷ = Wu + β, or p"), ("One penalty each", "(y − ŷ)² or −ln p"),
             ("Mean over N", "this is the loss L"), ("Words only", "perplexity = e<sup>L</sup>")]

GREY_SPAN = '<span style="color:#5B6878;font-weight:600">{}</span>'


def fit_table() -> Table:
    """One template for Problems 2, 3 and 4: identical geometry, so the three read as repeats."""
    return Table(["u", "y", "prediction ŷ", "error y − ŷ", "square"],
                 [[str(u), str(y), "", "", ""] for u, y in DOTS], full=True, wide=True)


WORKSPACE = {
    1: [Template(f"(a) {GREY_SPAN.format('Done for you: W × u = 2 × 4 = 8')} · now add β: ŷ = 8 + (__) = __"),
        Ticks("(b) This is", ["training", "inference"]),
        Ticks("Did W or β change?", ["yes", "no"])],
    2: [fit_table(), Template("sum of the squares = __ · ÷ N = __ ÷ 3 = __ (the MSE)"), Dots("XS")],
    3: [fit_table(), Template("sum of the squares = __ · ÷ N = __ ÷ 3 = __ (the MSE)"),
        Lines(2, "Which line is better, A or B? How many dots does each line hit exactly?")],
    4: [fit_table(), Template("sum of the squares = __ · ÷ N = __ (the MSE) · does line C beat line B?  yes / no")],
    5: [Template("(a) −( __ · ln __ + __ · ln __\n+ __ · ln __ + __ · ln __ )"),
        Template("(b) the value = __ nats"), Dots("XS")],
    6: [Row(Table(["word", "p", "−ln p"], [["1", "0.25", ""], ["2", "0.64", ""]]),
            Template("(b) loss = (__ + __) ÷ 2 = __ nats\n(c) check: 1 ÷ √(0.25 × 0.64)\n= 1 ÷ __ = __ (perplexity)"))],
    7: [Ticks("My prediction: the loss goes", ["down", "stays the same", "up"]), Lines(2)],
    8: [Lines(4)],
    9: [Table(["token", "p", "−ln p"], [["1", "0.20", ""], ["2", "0.05", ""]]),
        Lines(3, "(a) the average · (b) the perplexity and the check · (c) the name")],
    10: [Lines(5, "(a) the probability and the loss · (b) the perplexity · (c) your 2.10 nats")],
}
