"""Episode 8 handout extras: Maximum Likelihood, by Hand. Same shape as figures/ep09/handout.py (read its header for the API).

Figures: W1 two roads to one number (the worked example filled in; Problem 1's template with Model 1 in grey and
Model 2 empty), W2 same area / same loss (Answers page only), W3 where the square hides (bare for the worksheet,
with the key points on the Answers page), S1 the four moves with the worked example under them. Every number drawn
is computed here from the episode's rules and asserted against the values worksheet.md and summary.md state.
"""
from __future__ import annotations

import math
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import itertools

from handout_types import Dots, Fig, Lines, Place, Table, Template, Ticks
from svgkit import (
    FLAME_INK,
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

nll = lambda p: -math.log(p)
R3 = lambda v: round(v, 3)


# ---------------------------------------------------------------- numbers from the episode
def two_roads(p1: float, p2: float) -> dict:
    """Road 1: multiply, -ln, divide by N = 2. Road 2: -ln each, then the mean. Both give the loss."""
    lik = p1 * p2
    r1 = (lik, nll(lik), nll(lik) / 2)
    s1, s2 = nll(p1), nll(p2)
    r2 = (s1, s2, (s1 + s2) / 2)
    assert abs(r1[2] - r2[2]) < 1e-12                      # the four moves: the two roads are the same number
    return {"lik": lik, "r1": r1, "r2": r2, "loss": r1[2]}


W0 = two_roads(0.30, 0.60)                                 # Problem 0 and the summary
assert (R3(W0["lik"]), R3(W0["r1"][1]), R3(W0["loss"]), R3(W0["r2"][0]), R3(W0["r2"][1])) == (0.18, 1.715, 0.857, 1.204, 0.511)
M1, M2 = two_roads(0.50, 0.50), two_roads(0.80, 0.50)      # Problem 1
assert (R3(M1["lik"]), R3(M1["r1"][1]), R3(M1["loss"])) == (0.25, 1.386, 0.693)
assert (R3(M2["lik"]), R3(M2["r1"][1]), R3(M2["loss"]), R3(nll(0.80)), R3(nll(0.50))) == (0.4, 0.916, 0.458, 0.223, 0.693)
assert M2["lik"] > M1["lik"] and M2["loss"] < M1["loss"]    # answer 1: higher likelihood, lower loss
# Problem 2: 0.50, 0.25, 0.50
assert 0.5 * 0.25 * 0.5 == 0.0625 and R3(math.log(0.5) + math.log(0.25) + math.log(0.5)) == -2.773   # printed -2.772 by 3 x rounded logs
assert R3(-(math.log(0.5) * 2 + math.log(0.25)) / 3) == 0.924
# Problem 3: P (0.40, 0.50) and Q (0.25, 0.80) have the same likelihood, so the same loss
P_, Q_ = (0.40, 0.50), (0.25, 0.80)
assert abs(P_[0] * P_[1] - 0.20) < 1e-12 and abs(Q_[0] * Q_[1] - 0.20) < 1e-12
assert R3(nll(0.2) / 2) == 0.805 and abs(nll(P_[0] * P_[1]) - (nll(P_[0]) + nll(P_[1]))) < 1e-12
# Problems 4, 5, 8
assert 4 * 0.5 == 2.0 and R3(0.8) == 0.8 and R3(100 * math.log(0.5)) == -69.315 and R3(nll(0.5)) == 0.693 and R3(nll(0.10)) == 2.303
# Problem 6: Gaussian, tau = 1 and 2, three dots, lines A and B
DOTS = [(1, 1), (2, 2), (3, 6)]
LINES = {"A": (2.0, -1.0), "B": (2.5, -2.0)}
CONST = {1: 0.5 * math.log(2 * math.pi), 2: 0.5 * math.log(2 * math.pi * 4)}
assert R3(CONST[1]) == 0.919 and R3(CONST[2]) == 1.612 and abs(CONST[2] - CONST[1] - math.log(2)) < 1e-12


def nlp(miss: float, tau: int) -> float:
    return CONST[tau] + miss * miss / (2 * tau * tau)


def line_total(name: str, tau: int):
    W, b = LINES[name]
    misses = [y - (W * u + b) for u, y in DOTS]
    return misses, [nlp(m, tau) for m in misses]


MA, NA = line_total("A", 1)
MB, NB = line_total("B", 1)
assert MA == [0, -1, 1] and MB == [0.5, -1, 0.5]
assert [R3(v) for v in NA] == [0.919, 1.419, 1.419] and [R3(v) for v in NB] == [1.044, 1.419, 1.044]
assert (R3(sum(NA)), R3(sum(NB))) == (3.757, 3.507)         # answer 6c: line B wins
_, NA2 = line_total("A", 2)
_, NB2 = line_total("B", 2)
assert (R3(nlp(2, 2)), R3(sum(NA2)), R3(sum(NB2))) == (2.112, 5.086, 5.024)   # answer 7: line B still wins
XS = [-3, -2, -1, 0, 1, 2, 3]
T1 = [nlp(x, 1) for x in XS]
T2 = [nlp(x, 2) for x in XS]
assert [R3(v) for v in T1[3:]] == [0.919, 1.419, 2.919, 5.419] and [R3(v) for v in T2[3:]] == [1.612, 1.737, 2.112, 2.737]
# Problem 9 (Episode 7 numbers): dots (1,2), (2,3), (3,7), line yhat = 2u
E9 = [y - 2 * u for u, y in [(1, 2), (2, 3), (3, 7)]]
assert E9 == [0, -1, 1] and sum(E9) == 0 and R3(sum(e * e for e in E9) / 3) == 0.667
# Problem 10
assert 2000 * -3.0 == -6000 and math.ceil(745 / 3.0) == 249
# summary ladder
assert (R3(math.log(0.18)), R3(math.log(0.18) / 2)) == (-1.715, -0.857)
# the summary's "Numbers from the episode": Episode 7 dots (1,2), (2,4), (3,5): line A 3.257, line B 2.840
_d = [(1, 2), (2, 4), (3, 5)]
_tot = lambda W, b: sum(CONST[1] + (y - (W * u + b)) ** 2 / 2 for u, y in _d)
assert (R3(_tot(2, 0)), R3(_tot(1.5, 2 / 3))) == (3.257, 2.840)


# ---------------------------------------------------------------- small drawing helpers
def box(s: Svg, x, y, w, h, label, value="", ink=GOLD_INK, tint="#ffffff", blank=False, size=9.8, vsize=11.5,
        value_fill=NAVY, dash=None):
    s.rect(x, y, w, h, fill=tint, stroke=ink, sw=1.3, rx=5, dash=dash)
    s.text(x + 6, y + 12.5, label, size=size, weight=600, fill=ink)
    if blank:
        s.line(x + 8, y + h - 7, x + w - 8, y + h - 7, stroke=GREY_L, w=0.9)
    elif value:
        s.text(x + w - 7, y + h - 7, value, size=vsize, weight=700, fill=value_fill, anchor="end")


def arrow(s: Svg, x1, y1, x2, y2, color=NAVY):
    s.line(x1, y1, x2, y2, stroke=color, w=1.5, arrow=True)


# ---------------------------------------------------------------- W1a: Problem 0, drawn
def roads_worked(uid: str) -> str:
    """Prints in the worked example's 2.9in column: 278px for 290 units (k = 0.96), labels of 9.8 units print at 7.1pt."""
    s = Svg(290, 258, uid, "Two roads from the probabilities 0.30 and 0.60 to one number. Road 1: multiply to 0.18, "
                           "take minus ln to get 1.715, divide by 2 to get 0.857. Road 2: the surprisals 1.204 and 0.511, "
                           "then their mean 0.857. Both land on the loss 0.857 nats")
    base = 56
    s.line(96, base, 194, base, stroke=GREY_L, w=1)
    for i, p in enumerate((0.30, 0.60)):
        x = 106 + i * 54
        s.rect(x, base - p * 44, 26, p * 44, fill=STEEL_T, stroke=STEEL_INK, sw=1.1, rx=2)
        s.text(x + 13, base + 13, f"p = {p:.2f}", size=9.8, weight=600, anchor="middle")
    s.text(90, 36, "two", size=9.8, fill=GREY, anchor="end")
    s.text(90, 48, "words", size=9.8, fill=GREY, anchor="end")
    for cx in (73, 217):
        arrow(s, 145, 74, cx, 96, GREY)
    L1, L2, bw, bh = 8, 156, 126, 30
    s.text(L1 + bw / 2, 106, "Road 1: multiply first", size=9.8, weight=700, fill=GOLD_INK, anchor="middle")
    s.text(L2 + bw / 2, 106, "Road 2: −ln each first", size=9.8, weight=700, fill=MINT_INK, anchor="middle")
    ys = [112, 152, 192]
    r1, r2 = W0["r1"], W0["r2"]
    for y, lab, v in zip(ys, ("× multiply", "−ln of it", "÷ N = 2"), (r1[0], r1[1], r1[2])):
        box(s, L1, y, bw, bh, lab, num(v, 3), GOLD_INK, GOLD_T)
    for y0, y1 in itertools.pairwise(ys):
        arrow(s, L1 + bw / 2, y0 + bh, L1 + bw / 2, y1 - 1, GOLD_INK)
    box(s, L2, ys[0], bw, bh, "−ln each", f"{num(r2[0], 3)}, {num(r2[1], 3)}", MINT_INK, MINT_T)
    box(s, L2, ys[2], bw, bh, "mean", num(r2[2], 3), MINT_INK, MINT_T)
    arrow(s, L2 + bw / 2, ys[0] + bh, L2 + bw / 2, ys[2] - 1, MINT_INK)
    py = 236
    s.rect(60, py, 170, 22, fill=STEEL_T, stroke=STEEL_INK, sw=1.4, rx=11)
    s.text(145, py + 15, f"loss L = {num(W0['loss'], 3)} nats", size=11, weight=700, anchor="middle")
    arrow(s, L1 + bw / 2, ys[2] + bh, 105, py - 1, GOLD_INK)
    arrow(s, L2 + bw / 2, ys[2] + bh, 185, py - 1, MINT_INK)
    return s.render()


# ---------------------------------------------------------------- W1b: Problem 1's template
def roads_template(uid: str) -> str:
    """Model 1 is done (grey), Model 2 is empty. Prints at the full card width (about 640px) for 640 units, k about 1."""
    s = Svg(640, 268, uid, "Fill-in diagram with two roads for each of two models. Model 1, probabilities 0.50 and 0.50, "
                           "is filled in grey. Model 2, probabilities 0.80 and 0.50, has empty boxes for the product, "
                           "minus ln, divide by 2, the two surprisals, their mean and the loss")
    bw, bh = 118, 40
    xs = [112, 250, 388]
    for k, (name, (p1, p2), data) in enumerate((("Model 1: done for you", (0.50, 0.50), M1),
                                               ("Model 2: your turn", (0.80, 0.50), M2))):
        y0 = k * 136
        done = k == 0
        s.text(0, y0 + 11, name, size=10.4, weight=700, fill=GREY if done else NAVY)
        ya, yb = y0 + 18, y0 + 66          # lane tops
        ymid = (ya + yb + bh) / 2
        for j, p in enumerate((p1, p2)):
            cy = ymid - 24 + j * 30
            s.rect(0, cy - 12, 92, 24, fill=STEEL_T, stroke=STEEL_INK, sw=1.1, rx=5)
            s.text(46, cy + 4, f"word {j + 1}: p = {p:.2f}", size=9.8, weight=600, anchor="middle")
        arrow(s, 94, ymid - 10, xs[0] - 2, ya + bh / 2, GREY)
        arrow(s, 94, ymid + 10, xs[0] - 2, yb + bh / 2, GREY)
        g = (lambda v: num(v, 3)) if done else (lambda v: "")
        # road 1 (gold)
        labs1 = ("road 1: p₁ × p₂", "−ln of it", "÷ N = ÷ 2")
        for x, lab, v in zip(xs, labs1, data["r1"]):
            box(s, x, ya, bw, bh, lab, g(v), GOLD_INK, GOLD_T if done else "#ffffff", blank=not done, value_fill=GREY)
        for x in xs[:2]:
            arrow(s, x + bw, ya + bh / 2, x + bw + 18, ya + bh / 2, GOLD_INK)
        # road 2 (mint)
        labs2 = ("road 2: −ln word 1", "−ln word 2", "mean of the two")
        vals2 = (data["r2"][0], data["r2"][1], data["r2"][2])
        for x, lab, v in zip(xs, labs2, vals2):
            box(s, x, yb, bw, bh, lab, g(v), MINT_INK, MINT_T if done else "#ffffff", blank=not done, value_fill=GREY)
        s.text(xs[0] + bw + 9, yb + bh / 2 + 5, "+", size=13, weight=700, fill=MINT_INK, anchor="middle")
        arrow(s, xs[1] + bw, yb + bh / 2, xs[2] - 2, yb + bh / 2, MINT_INK)
        # the loss
        px = 526
        s.rect(px, ymid - 24, 114, 48, fill=STEEL_T if done else "#ffffff", stroke=STEEL_INK, sw=1.5, rx=10)
        s.text(px + 8, ymid - 9, "loss L, nats", size=9.8, weight=700, fill=STEEL_INK)
        if done:
            s.text(px + 106, ymid + 15, num(data["loss"], 3), size=11.5, weight=700, fill=GREY, anchor="end")
        else:
            s.line(px + 10, ymid + 15, px + 104, ymid + 15, stroke=GREY_L, w=0.9)
        arrow(s, xs[2] + bw, ya + bh / 2, px - 2, ymid - 8, GOLD_INK)
        arrow(s, xs[2] + bw, yb + bh / 2, px - 2, ymid + 8, MINT_INK)
    return s.render()


# ---------------------------------------------------------------- W2: same area, same loss (answer 3)
def same_area(uid: str) -> str:
    """Beside answer 3 (3.3in column, 317px) for 320 units, k = 0.99, labels of 9.8 units print at 7.3pt."""
    s = Svg(320, 198, uid, "Two rectangles on the same scale: P is 0.40 wide and 0.50 tall, Q is 0.25 wide and 0.80 tall. "
                           "Both areas are 0.20, so both models have the same likelihood")
    U = 112.0
    for ox, name, (a, b) in ((30, "Model P", P_), (186, "Model Q", Q_)):
        oy = 24
        s.text(ox, 14, f"{name}: {a:.2f} × {b:.2f}", size=10.2, weight=700)
        s.rect(ox, oy, U, U, fill="none", stroke=GREY_L, sw=1.2, dash="4 3")
        s.rect(ox, oy + U - b * U, a * U, b * U, fill=MINT_T, stroke=MINT_INK, sw=1.6)
        s.text(ox - 4, oy + U - b * U / 2 + 3.5, f"{b:.2f}", size=9.8, weight=700, anchor="end")
        s.text(ox + a * U / 2, oy + U + 13, f"{a:.2f}", size=9.8, weight=700, anchor="middle")
        s.text(ox + U / 2, oy + U + 28, f"area = likelihood {a * b:.2f}", size=9.8, weight=700, fill=MINT_INK,
               anchor="middle")
        s.text(ox + U + 3, oy + 8, "1", size=9.8, fill=GREY)
    s.text(160, 192, "dashed box: the unit square, 1 × 1", size=9.8, fill=GREY, anchor="middle", italic=True)
    return s.render()


# ---------------------------------------------------------------- W3: where the square hides
def _bell_axes(s: Svg, L, R, T, B, ymax=6.0):
    X = lambda x: L + (x + 3) / 6 * (R - L)
    Y = lambda v: B - v / ymax * (B - T)
    for t in range(-3, 4):
        s.line(X(t), T, X(t), B, stroke=RULE, w=0.7)
    for t in range(1, 7):
        s.line(L, Y(t), R, Y(t), stroke=RULE, w=0.7)
    s.line(L, B, R + 4, B, stroke=NAVY, w=1.2)
    s.line(X(0), B, X(0), T - 4, stroke=NAVY, w=1.2)
    for t in range(-3, 4):
        s.text(X(t), B + 13, num(t, 0), size=9.8, fill=GREY, anchor="middle")
    for t in range(7):                # at the left edge: by the middle axis they sat under the curves' lowest points
        s.text(L - 8, Y(t) + 3.4, str(t), size=9.8, fill=GREY, anchor="end")
    return X, Y


def bell_bare(uid: str) -> str:
    """Beside Problem 6 in a 3.0in column (288px) for 300 units, k = 0.96, labels of 9.8 units print at 7.1pt."""
    s = Svg(300, 214, uid, "Two parabolas of the negative log likelihood against the miss y minus y-hat from minus 3 to 3: "
                           "tau = 1 (solid) and tau = 2 (dashed). Each has a constant, the height of its lowest point, "
                           "and a square part that rises from it")
    X, Y = _bell_axes(s, 28, 292, 18, 170)
    s.curve(lambda x: nlp(x, 1), X, Y, -3, 3, n=90, stroke=STEEL_INK, w=2.0)
    s.path(s.polyline_points([(X(-3 + 6 * i / 90), Y(nlp(-3 + 6 * i / 90, 2))) for i in range(91)]),
           stroke=VIOLET_INK, w=2.0, dash="6 4")
    for tau, ink in ((1, STEEL_INK), (2, VIOLET_INK)):
        s.circle(X(0), Y(CONST[tau]), 3.8, fill="#ffffff", stroke=ink, sw=1.8)
    s.text(X(-2.9), Y(5.75), "τ = 1", size=10.2, weight=700, fill=STEEL_INK)
    s.text(X(3) - 4, Y(nlp(3, 2)) - 6, "τ = 2", size=10.2, weight=700, fill=VIOLET_INK, anchor="end")
    # "constant": the gap from the axis up to the lowest point of tau = 1
    cx = X(-0.45)
    s.line(cx, Y(0), cx, Y(CONST[1]), stroke=NAVY, w=1.3)
    s.line(cx - 3, Y(0), cx + 3, Y(0), stroke=NAVY, w=1.3)
    s.line(cx - 3, Y(CONST[1]), cx + 3, Y(CONST[1]), stroke=NAVY, w=1.3)
    s.text(cx - 6, Y(CONST[1] / 2) + 3.5, "constant", size=9.8, weight=700, anchor="end")
    # "square part": the rise from the lowest point of tau = 1
    s.line(X(0), Y(CONST[1]), X(1.7), Y(CONST[1]), stroke=GREY, w=1, dash="3 3")
    sx = X(1.6)
    s.line(sx, Y(CONST[1]), sx, Y(nlp(1.6, 1)) + 2, stroke=FLAME_INK, w=1.8, arrow=True)
    s.text(sx + 7, Y(1.55) + 3.5, "square part", size=9.8, weight=700, fill=FLAME_INK)
    s.text((28 + 292) / 2, 196, "miss  y − ŷ", size=10.2, weight=600, anchor="middle")
    s.add(f'<text transform="translate(9 {fmt((18 + 170) / 2)}) rotate(-90)" font-size="10.2" font-weight="600" '
          f'fill="{NAVY}" text-anchor="middle">−ln p(y), nats</text>')
    return s.render()


def bell_answer(uid: str) -> str:
    """Under answer 6 (full, 645px) for 640 units, k = 1.0, labels of 9.8 units print at 7.4pt."""
    s = Svg(640, 232, uid, "The same two parabolas with their values at each miss from minus 3 to 3. Tau = 1: 5.419, "
                           "2.919, 1.419, 0.919, 1.419, 2.919, 5.419. Tau = 2: 2.737, 2.112, 1.737, 1.612, 1.737, 2.112, 2.737")
    L, R, T, B = 150, 600, 12, 126
    X, Y = _bell_axes(s, L, R, T, B)
    s.curve(lambda x: nlp(x, 1), X, Y, -3, 3, n=90, stroke=STEEL_INK, w=2.0)
    s.path(s.polyline_points([(X(-3 + 6 * i / 90), Y(nlp(-3 + 6 * i / 90, 2))) for i in range(91)]),
           stroke=VIOLET_INK, w=2.0, dash="6 4")
    for x, a, b in zip(XS, T1, T2):
        s.circle(X(x), Y(a), 3.6, fill=STEEL_INK)
        s.rect(X(x) - 3.2, Y(b) - 3.2, 6.4, 6.4, fill="#ffffff", stroke=VIOLET_INK, sw=1.6)
    s.text(R + 6, B - 4, "miss", size=9.8, fill=GREY, italic=True)
    # value rows aligned under the ticks
    rows = [("miss y − ŷ", [num(x, 0) for x in XS], NAVY), ("τ = 1: −ln p", [num(v, 3) for v in T1], STEEL_INK),
            ("τ = 2: −ln p", [num(v, 3) for v in T2], VIOLET_INK)]
    for i, (lab, vals, ink) in enumerate(rows):
        y = 162 + i * 21
        s.rect(L - 20, y - 13, R - L + 40, 18, fill="#F3F6FA" if i % 2 == 0 else "#ffffff", stroke="none")
        s.text(L - 26, y + 1, lab, size=10.2, weight=700, fill=ink, anchor="end")
        for x, v in zip(XS, vals):
            s.text(X(x), y + 1, v, size=10.2, weight=700 if i else 600, fill=ink, anchor="middle")
    s.text(L - 26, 16, "● τ = 1 (solid)", size=9.8, weight=700, fill=STEEL_INK, anchor="end")
    s.text(L - 26, 30, "□ τ = 2 (dashed)", size=9.8, weight=700, fill=VIOLET_INK, anchor="end")
    return s.render()


# ---------------------------------------------------------------- S1: the four moves, with the worked example under them
def four_moves(uid: str) -> str:
    """Prints at 432px for 470 units in the summary's figure slot, k = 0.919: labels of 10.4 units print at 7.2pt."""
    s = Svg(470, 140, uid, "The four moves on the worked example: likelihood 0.18, take ln to get minus 1.715, divide by N = 2 "
                           "to get minus 0.857, flip the sign to get the loss 0.857. A second lane, the mean of the "
                           "surprisals 1.204 and 0.511, gives the same 0.857")
    lik = W0["lik"]
    steps = [("Lik", num(lik, 2), STEEL_T, STEEL_INK), ("ln", num(math.log(lik), 3), STEEL_T, STEEL_INK),
             ("÷ N = 2", num(math.log(lik) / 2, 3), STEEL_T, STEEL_INK), ("flip the sign", num(W0["loss"], 3) + " = loss L", GOLD_T, GOLD_INK)]
    s.text(0, 11, "the four moves", size=10.4, weight=700, fill=GREY)
    bw, gap, y = 100, 23.3, 18
    for i, (lab, val, tint, ink) in enumerate(steps):
        x = i * (bw + gap)
        s.rect(x, y, bw, 44, fill=tint, stroke=ink, sw=1.3, rx=6)
        s.text(x + 8, y + 15, lab, size=10.4, weight=600, fill=ink)
        s.text(x + bw / 2, y + 36, val, size=11.4 if i < 3 else 10.8, weight=700, anchor="middle")
        if i < 3:
            arrow(s, x + bw + 2, y + 22, x + bw + gap - 2, y + 22)
    # second lane and the bracket back to the loss
    x4 = 3 * (bw + gap) + bw / 2
    s.rect(123.3, 96, 346, 32, fill=MINT_T, stroke=MINT_INK, sw=1.3, rx=6)
    s.text(135, 116, f"mean of surprisals {num(W0['r2'][0], 3)} and {num(W0['r2'][1], 3)} → {num(W0['loss'], 3)}",
           size=10.8, weight=700, fill=MINT_INK)
    s.text(0, 116, "second road", size=10.4, weight=700, fill=MINT_INK)
    s.path(f"M{fmt(x4)},{fmt(63)} L{fmt(x4)},{fmt(94)}", stroke=GOLD_INK, w=2.4, arrow=True)
    s.text(x4 - 8, 82, "same number", size=10.4, weight=700, fill=GOLD_INK, anchor="end")
    return s.render()


FIGURES = {"roads-worked": roads_worked, "roads-template": roads_template, "same-area": same_area,
           "bell-bare": bell_bare, "bell-answer": bell_answer, "four-moves": four_moves}

WORKSHEET = [
    Place("roads-worked", "problem:0", "Problem 0 drawn: two roads, one number."),
    Place("bell-bare", "problem:6", "Where the square hides: each curve is a constant plus a square part.", width="3.0in"),
    Place("same-area", "answer:3", "Same area, same likelihood, same loss.", width="3.3in"),
    Place("bell-answer", "answer:6", "Problems 6 and 7 with the numbers: both curves at every miss.", width="full"),
]
SUMMARY = [
    Place("four-moves", "figure", "The four moves change the number, not which θ is best."),
]
PROCEDURE = [("Multiply the p’s", "= the likelihood"), ("Take ln", "product becomes a sum"),
             ("Divide by N", "per word"), ("Flip the sign", "= the loss L")]


def fit_rows() -> Table:
    """Lines A and B in one table (two stacked 3-row blocks, each with its own sum row)."""
    rows = []
    for name in ("A", "B"):
        rows += [[name, str(u), "", "", ""] for u, _ in DOTS] + [[name, "sum", "—", "—", ""]]
    return Table(["line", "dot", "prediction ŷ", "miss y − ŷ", "−ln p(y)"], rows, full=True)


WORKSPACE = {
    1: [Fig("roads-template", width="100%"),
        Lines(2, "(c) Do the roads agree? Which model has the higher likelihood, and which the lower loss?")],
    2: [Template("(a) likelihood = 0.50 × 0.25 × 0.50 = __"),
        Template("(b) ln 0.50 + ln 0.25 + ln 0.50 = __ + __ + __ = __"),
        Template("(c) loss = −(__) ÷ 3 = __ nats"), Dots("XS")],
    3: [Ticks("My prediction: the lower loss is", ["model P", "model Q", "a tie"]),
        Table(["", "model P", "model Q"],
              [["p₁", "0.40", "0.25"], ["p₂", "0.50", "0.80"], ["−ln p₁", "", ""], ["−ln p₂", "", ""],
               ["sum", "", ""], ["sum ÷ 2 = loss", "", ""]], wide=True), Dots("XS")],
    4: [Template("(a) sum loss = __ nats · mean loss = __ ÷ 4 = __ nats"),
        Template("(b) gradient of the sum = __ × 0.5 = __"),
        Template("(c) the sum’s gradient is __ times bigger"), Dots("XS")],
    5: [Template("(a) log likelihood = 100 × ln 0.50 = 100 × (__) = __"),
        Template("(b) loss = __ ÷ 100 = __ nats · does it depend on the length?  yes / no"), Dots("XS")],
    6: [Template("(a) ½ ln 2π = ½ × __ = __ (the constant)"),
        fit_rows(),
        Template("(c) line A total = __ · line B total = __ · higher likelihood: line __")],
    7: [Template("(a) new constant = ½ ln 2π + ln 2 = __ + __ = __"),
        Template("(b) a miss of 2 pays: __ + 2² ÷ 8 = __"),
        Table(["", "line A", "line B"], [["3 constants", "", ""], ["squared misses ÷ 8", "", ""], ["total", "", ""]], wide=True),
        Ticks("Does the winner change?", ["yes", "no"])],
    8: [Lines(4)],
    9: [Table(["u", "y", "prediction ŷ = 2u", "error y − ŷ", "square"],
              [["1", "2", "", "", ""], ["2", "3", "", "", ""], ["3", "7", "", "", ""]], full=True, wide=True),
        Template("(b) MSE = __ ÷ 3 = __"), Lines(2, "(c) the three raw errors add to __. Why is the MSE not zero?")],
    10: [Template("(a) log likelihood = 2,000 × (__) = __ · (b) the program stores __"),
         Lines(1, "(c) the plain product first rounds to 0 at __ tokens")],
}
