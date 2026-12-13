"""Episode 10 handout extras: Gradient Descent, Part 2 (mean vs sum, mini-batches). Same shape as
figures/ep09/handout.py (read its header for the API).

Figures: W1 two dots and a first line (worksheet) with the two step lines added on the Answers page, W2 four slopes on
a number line (worksheet) with the mean and the distances on the Answers page, W3 every pair (a blank 4 x 4 grid and a
blank histogram; filled on the Answers page), S1 the summary's two panels. Every number drawn is computed here from the
episode's rules and asserted against the values worksheet.md and summary.md state.
"""
from __future__ import annotations

import math
import sys
from collections import Counter
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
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


# ---------------------------------------------------------------- numbers from the episode
def grads(dots, W, b):
    """Per-dot error, W slope (-2 u error) and beta slope (-2 error)."""
    out = []
    for u, y in dots:
        e = y - (W * u + b)
        out.append((e, -2 * u * e, -2 * e))
    return out


def loss(dots, W, b):
    return sum((y - (W * u + b)) ** 2 for u, y in dots) / len(dots)


def step(dots, W, b, eta, use_sum: bool):
    g = grads(dots, W, b)
    gw, gb = sum(x[1] for x in g), sum(x[2] for x in g)
    if not use_sum:
        gw, gb = gw / len(dots), gb / len(dots)
    return W - eta * gw, b - eta * gb


# Problem 1: dot (2, 5), line W = 1, beta = 1
e1, sw1, sb1 = grads([(2, 5)], 1, 1)[0]
assert (1 * 2 + 1, e1, sw1, sb1) == (3, 2, -8, -4)
# Problems 2 to 4: dots (1, 2), (3, 4); start W = 1, beta = 0
D2 = [(1, 2), (3, 4)]
G2 = grads(D2, 1, 0)
assert [g[0] for g in G2] == [1, 1] and loss(D2, 1, 0) == 1
assert [g[1] for g in G2] == [-2, -6] and [g[2] for g in G2] == [-2, -2]
MEAN2 = (sum(g[1] for g in G2) / 2, sum(g[2] for g in G2) / 2)
SUM2 = (sum(g[1] for g in G2), sum(g[2] for g in G2))
assert MEAN2 == (-4, -2) and SUM2 == (-8, -4)
MW, MB = step(D2, 1, 0, 0.1, False)
SW, SB = step(D2, 1, 0, 0.1, True)
assert (round(MW, 6), round(MB, 6)) == (1.4, 0.2) and (round(SW, 6), round(SB, 6)) == (1.8, 0.4)
assert round(loss(D2, MW, MB), 6) == 0.16 and round(loss(D2, SW, SB), 6) == 1.64
assert [round(g[0], 6) for g in grads(D2, MW, MB)] == [0.4, -0.4] and [round(g[0], 6) for g in grads(D2, SW, SB)] == [-0.2, -1.8]
assert tuple(round(v, 6) for v in step(D2, 1, 0, 0.2, False)) == (1.8, 0.4)           # eta 0.2 on the mean = eta 0.1 on the sum
# Problems 5 to 7: slopes 1, 3, 5, 7
SLOPES = [1, 3, 5, 7]
MEAN_S = sum(SLOPES) / 4
VAR1 = sum((s - MEAN_S) ** 2 for s in SLOPES) / 4
assert MEAN_S == 4 and [abs(s - MEAN_S) for s in SLOPES] == [3, 1, 1, 3] and VAR1 == 5 and round(math.sqrt(VAR1), 2) == 2.24
assert VAR1 / 4 == 1.25 and round(math.sqrt(1.25), 2) == 1.12
PAIRS = {(a, b): (a + b) / 2 for a in SLOPES for b in SLOPES}                        # draws put back: 16 pairs
CNT = Counter(PAIRS.values())
assert len(PAIRS) == 16 and [CNT[v] for v in range(1, 8)] == [1, 2, 3, 4, 3, 2, 1] and sum(CNT.values()) == 16
assert sum(v * c for v, c in CNT.items()) / 16 == 4 and sum(c * (v - 4) ** 2 for v, c in CNT.items()) / 16 == 2.5 == VAR1 / 2
GRID = [[(a + b) / 2 for a in SLOPES] for b in SLOPES]                              # rows: second draw, columns: first draw
assert GRID == [[1, 2, 3, 4], [2, 3, 4, 5], [3, 4, 5, 6], [4, 5, 6, 7]]
# Problem 8: tutorial 10 z^2 (kappa 10), Tess sums five copies: 50 z^2 (kappa 50), eta = 0.05
assert (1 - 2 * 0.05 * 10, round(1 - 2 * 0.05 * 50, 6)) == (0, -4) and 5 * 10 == 50
assert [(-4) ** k for k in (1, 2, 3)] == [-4, 16, -64]
# Problem 9: z^2, eta 0.3, start 2
assert round(1 - 2 * 0.3, 6) == 0.4 and [round(2 * 0.4 ** k, 3) for k in (1, 2, 3)] == [0.8, 0.32, 0.128]
# Problem 10
assert 32 * 1000 == 32000 and 0.001 / 32000 == 3.125e-08 and round(32000 * 0.001, 6) == 32
# the summary: dots (1,2), (2,4), (3,5), line A (W = 2, beta = 0), eta = 0.1
D0 = [(1, 2), (2, 4), (3, 5)]
G0 = grads(D0, 2, 0)
MEAN0 = (sum(g[1] for g in G0) / 3, sum(g[2] for g in G0) / 3)
SUM0 = (sum(g[1] for g in G0), sum(g[2] for g in G0))
assert MEAN0 == (2, 2 / 3) and SUM0 == (6, 2)
L0 = loss(D0, 2, 0)
LM = loss(D0, *step(D0, 2, 0, 0.1, False))
LS = loss(D0, *step(D0, 2, 0, 0.1, True))
assert (round(L0, 3), round(LM, 3), round(LS, 3)) == (0.333, 0.133, 1.2)
assert tuple(round(v, 3) for v in step(D0, 2, 0, 0.1, False)) == (1.8, -0.067) and tuple(round(v, 3) for v in step(D0, 2, 0, 0.1, True)) == (1.4, -0.2)


# ---------------------------------------------------------------- W1: two dots and a first line
def _w1(uid: str, answer: bool) -> str:
    """Prints at 2.7in (259px) for 262 units (worksheet) or in a 3.3in column (317px) for 262 (answer): k about 1,
    labels of 9.8 units print at 7.3pt (worksheet) and 8.9pt (answer)."""
    s = Svg(262, 236, uid, ("Two dots (1, 2) and (3, 4), the start line W = 1, beta = 0, and two new lines after one step "
                            "with eta = 0.1: the mean step W = 1.4, beta = 0.2 and the sum step W = 1.8, beta = 0.4"
                            if answer else
                            "Grid for sketching lines: two dots (1, 2) and (3, 4), the start line W = 1, beta = 0 from "
                            "(0, 0) to (4, 4), and the two gaps between the dots and the line"))
    UX, UY, L, T = 36.0, 26.0, 36.0, 16.0
    B = T + 7 * UY
    X = lambda u: L + u * UX
    Y = lambda y: B - y * UY
    for t in range(5):
        s.line(X(t), T, X(t), B, stroke=RULE, w=0.7)
    for t in range(8):
        s.line(L, Y(t), X(4), Y(t), stroke=RULE, w=0.7)
    s.line(L, B, X(4) + 5, B, stroke=NAVY, w=1.2, arrow=True)
    s.line(L, B, L, T - 6, stroke=NAVY, w=1.2, arrow=True)
    for t in range(1, 5):
        s.text(X(t), B + 13, str(t), size=9.8, fill=GREY, anchor="middle")
    for t in range(1, 8):
        s.text(L - 5, Y(t) + 3.4, str(t), size=9.8, fill=GREY, anchor="end")
    s.text(X(4) + 10, B + 4, "u", size=9.8, fill=GREY, italic=True)
    s.text(L + 6, T - 1, "y", size=9.8, fill=GREY, italic=True)
    # start line W = 1, beta = 0 (solid violet) and its two gaps (thin flame, unlabelled)
    for (u, y) in D2:
        s.line(X(u), Y(y), X(u), Y(u), stroke=FLAME_INK, w=1.6, cap="butt")
    s.line(X(0), Y(0), X(4), Y(4), stroke=VIOLET_INK, w=2.0)
    s.text(X(4) + 6, Y(4) - 2, "W = 1,", size=9.8, weight=700, fill=VIOLET_INK)
    s.text(X(4) + 6, Y(4) + 10, "β = 0", size=9.8, weight=700, fill=VIOLET_INK)
    if answer:
        s.line(X(0), Y(MB), X(4), Y(MW * 4 + MB), stroke=MINT_INK, w=2.2)
        t_end = (7 - SB) / SW
        s.line(X(0), Y(SB), X(t_end), Y(7), stroke=FLAME_INK, w=2.2, dash="6 3")
        s.text(X(4) + 6, Y(MW * 4 + MB) + 14, "mean step", size=9.8, weight=700, fill=MINT_INK)
        s.text(X(4) + 6, Y(MW * 4 + MB) + 26, f"W {num(MW, 1)}, β {num(MB, 1)}", size=9.8, weight=700, fill=MINT_INK)
        s.text(X(t_end) + 6, T + 8, "sum step", size=9.8, weight=700, fill=FLAME_INK)
        s.text(X(t_end) + 6, T + 20, f"W {num(SW, 1)}, β {num(SB, 1)}", size=9.8, weight=700, fill=FLAME_INK)
    for (u, y) in D2:
        s.circle(X(u), Y(y), 4.2, fill=NAVY)
    return s.render()


def two_dots(uid: str) -> str:
    return _w1(uid, False)


def two_dots_answer(uid: str) -> str:
    return _w1(uid, True)


# ---------------------------------------------------------------- W2: four slopes on a line
def _w2(uid: str, answer: bool) -> str:
    """Prints at 3.4in (326px) for 330 units: k = 0.99, labels of 9.8 units print at 7.3pt."""
    s = Svg(330, 118 if answer else 78, uid,
            ("Four slopes 1, 3, 5, 7 on a number line, their mean 4 marked by a triangle, and the distances 3, 1, 1, 3 "
             "from each slope to the mean" if answer else
             "A number line from 0 to 8 for the W slope of one dot, with four dots at 1, 3, 5 and 7"))
    L, R, y0 = 14.0, 316.0, 40.0
    X = lambda v: L + v / 8 * (R - L)
    s.line(L, y0, R + 4, y0, stroke=NAVY, w=1.2, arrow=True)
    for t in range(9):
        s.line(X(t), y0 - 3, X(t), y0 + 3, stroke=NAVY, w=1)
        s.text(X(t), y0 + 15, str(t), size=9.8, fill=GREY, anchor="middle")
    s.text(L, y0 - 28, "W slope of one dot", size=9.8, weight=600)
    for i, v in enumerate(SLOPES):
        s.circle(X(v), y0, 5, fill=NAVY)
        s.text(X(v), y0 - 11, f"dot {i + 1}", size=9.8, weight=600, fill=STEEL_INK, anchor="middle")
    if answer:
        m = MEAN_S
        s.path(f"M{fmt(X(m))},{fmt(y0 + 4)} L{fmt(X(m) + 6)},{fmt(y0 + 17)} L{fmt(X(m) - 6)},{fmt(y0 + 17)} z",
               stroke=GOLD_INK, w=1.5, fill=GOLD)
        s.text(X(m), y0 + 30, "mean 4", size=9.8, weight=700, fill=GOLD_INK, anchor="middle")
        rows = {1: 84, 3: 100, 5: 100, 7: 84}
        for v, yy in rows.items():
            d = abs(v - m)
            a, b = sorted((X(v), X(m)))
            s.line(a, yy, b, yy, stroke=FLAME_INK, w=1.6)
            s.line(a, yy - 4, a, yy + 4, stroke=FLAME_INK, w=1.6)
            s.line(b, yy - 4, b, yy + 4, stroke=FLAME_INK, w=1.6)
            s.text((a + b) / 2, yy + 14, num(d, 0), size=10.8, weight=700, fill=FLAME_INK, anchor="middle")
    return s.render()


def slopes_bare(uid: str) -> str:
    return _w2(uid, False)


def slopes_answer(uid: str) -> str:
    return _w2(uid, True)


# ---------------------------------------------------------------- W3: every pair
def _w3(uid: str, answer: bool) -> str:
    """Prints at the full width (about 640px) for 640 units: k about 1, labels of 9.8 units print at 7.4pt."""
    s = Svg(640, 226 if answer else 258, uid, ("The 4 by 4 grid of pair averages and the histogram of the 16 pairs: counts 1, 2, 3, 4, 3, 2, 1 at "
                            "pair averages 1 to 7, with the mean 4 marked" if answer else
                            "An empty 4 by 4 grid, columns the first draw 1, 3, 5, 7 and rows the second draw 1, 3, 5, 7, "
                            "for the pair averages, and an empty histogram frame, pair average 1 to 7 against number of pairs 0 to 4"))
    gx, gy, c = 58.0, 44.0, 40.0 if answer else 48.0
    s.text(gx + 2 * c, 12, "first draw", size=10.2, weight=700, anchor="middle")
    s.add(f'<text transform="translate(10 {fmt(gy + 2 * c)}) rotate(-90)" font-size="10.2" font-weight="700" '
          f'fill="{NAVY}" text-anchor="middle">second draw</text>')
    for j, v in enumerate(SLOPES):
        s.text(gx + (j + 0.5) * c, 34, str(v), size=10.4, weight=700, fill=STEEL_INK, anchor="middle")
        s.text(gx - 8, gy + (j + 0.5) * c + 4, str(v), size=10.4, weight=700, fill=STEEL_INK, anchor="end")
    for i in range(4):
        for j in range(4):
            s.rect(gx + j * c, gy + i * c, c, c, fill=GOLD_T if answer and GRID[i][j] == 4 else "#ffffff", stroke=GREY_L, sw=1.2)
            if answer:
                s.text(gx + (j + 0.5) * c, gy + (i + 0.5) * c + 5, num(GRID[i][j], 0), size=12, weight=700, anchor="middle")
    if not answer:
        s.text(gx + 2 * c, gy + 4 * c + 16, "write each pair’s average in its cell", size=9.8, fill=GREY, anchor="middle", italic=True)
    # histogram
    L, R, T, B = 330.0, 628.0, 24.0, gy + 4 * c - 24
    X = lambda v: L + (v - 0.5) / 7 * (R - L)
    Y = lambda n: B - n / 4 * (B - T)
    for n in range(5):
        s.line(L, Y(n), R, Y(n), stroke=RULE if n else NAVY, w=0.8 if n else 1.2)
        s.text(L - 6, Y(n) + 3.4, str(n), size=9.8, fill=GREY, anchor="end")
    s.line(L, B, L, T - 4, stroke=NAVY, w=1.2)
    for v in range(1, 8):
        s.line(X(v), B, X(v), B + 4, stroke=NAVY, w=1)
        s.text(X(v), B + 16, str(v), size=9.8, fill=GREY, anchor="middle")
    s.text((L + R) / 2, B + 32, "pair average", size=10.2, weight=600, anchor="middle")
    s.add(f'<text transform="translate({fmt(L - 28)} {fmt((T + B) / 2)}) rotate(-90)" font-size="10.2" font-weight="600" '
          f'fill="{NAVY}" text-anchor="middle">number of pairs</text>')
    if answer:
        bw = (R - L) / 7 * 0.7
        for v in range(1, 8):
            n = CNT[v]
            s.rect(X(v) - bw / 2, Y(n), bw, B - Y(n), fill=STEEL_T, stroke=STEEL_INK, sw=1.2)
            s.text(X(v), Y(n) - 4, str(n), size=10.4, weight=700, anchor="middle")
        s.line(X(4), T + 3, X(4), B, stroke=GOLD_INK, w=2.0, dash="6 4")
        s.text(X(4) + bw / 2 + 4, T + 12, "mean 4", size=9.8, weight=700, fill=GOLD_INK)
    return s.render()


def pairs_blank(uid: str) -> str:
    return _w3(uid, False)


def pairs_answer(uid: str) -> str:
    return _w3(uid, True)


# ---------------------------------------------------------------- S1: the summary's worked example
def summary_panels(uid: str) -> str:
    """Prints at about 432px for 470 units in the summary's figure slot, k = 0.919: labels of 10.4 units print at 7.2pt."""
    s = Svg(470, 138, uid, "Left: from (0, 0) the mean gradient (2, 2/3) and the sum gradient (6, 2) point the same way, the sum "
                           "3 times longer. Right: with eta = 0.1 one step on the mean takes the loss from 0.333 to 0.133, "
                           "one step on the sum takes it up to 1.2")
    # (a) the (W, beta) plane
    s.text(0, 11, "same direction, N times longer", size=10.4, weight=700)
    ox, oy, kx, ky = 24.0, 104.0, 30.0, 32.0
    s.line(ox, oy, ox + 6.6 * kx, oy, stroke=NAVY, w=1.2, arrow=True)
    s.line(ox, oy, ox, oy - 2.4 * ky, stroke=NAVY, w=1.2, arrow=True)
    s.text(ox + 4 * kx, oy + 14, "W slope", size=10.4, fill=GREY, anchor="middle")
    s.text(ox + 5, oy - 2.4 * ky + 2, "β slope", size=10.4, fill=GREY)
    for tx in (2, 6):
        s.line(ox + tx * kx, oy - 3, ox + tx * kx, oy + 3, stroke=NAVY, w=1)
        s.text(ox + tx * kx, oy + 14, str(tx), size=10.4, fill=GREY, anchor="middle")
    s.line(ox, oy, ox + SUM0[0] * kx, oy - SUM0[1] * ky, stroke=FLAME_INK, w=2.4, arrow=True)
    s.line(ox, oy, ox + MEAN0[0] * kx, oy - MEAN0[1] * ky, stroke=STEEL_INK, w=2.4, arrow=True)
    s.text(ox + MEAN0[0] * kx + 4, oy - MEAN0[1] * ky + 13, "mean (2, 2/3)", size=10.4, weight=700, fill=STEEL_INK)
    s.text(ox + SUM0[0] * kx - 8, oy - SUM0[1] * ky - 8, "sum (6, 2): 3 × longer", size=10.4, weight=700,
           fill=FLAME_INK, anchor="end")
    # (b) loss bars
    bx = 246.0
    s.text(bx, 11, "same η = 0.1, one step", size=10.4, weight=700)
    base, H = 104.0, 70.0
    Y = lambda v: base - v / 1.4 * H
    for t in (0.5, 1.0):
        s.line(bx + 22, Y(t), 468, Y(t), stroke=RULE, w=0.7)
        s.text(bx + 18, Y(t) + 3.5, num(t, 1), size=10.4, fill=GREY, anchor="end")
    s.line(bx + 22, base, 468, base, stroke=NAVY, w=1.2)
    s.text(bx + 18, base + 3.5, "0", size=10.4, fill=GREY, anchor="end")
    bars = [("before", L0, "#E8ECF1", GREY), ("on the mean", LM, MINT_T, MINT_INK), ("on the sum", LS, FLAME_T, FLAME_INK)]
    for i, (name, v, tint, ink) in enumerate(bars):
        x = bx + 32 + i * 72
        s.rect(x, Y(v), 42, base - Y(v), fill=tint, stroke=ink, sw=1.3, rx=2)
        s.text(x + 21, Y(v) - 5, num(v, 3), size=10.8, weight=700, fill=ink if i else NAVY, anchor="middle")
        s.text(x + 21, base + 14, name, size=10.4, fill=GREY, anchor="middle")
    s.text(bx + 110, base + 28, "loss (mean of squared errors)", size=10.4, fill=GREY, anchor="middle", italic=True)
    return s.render()


FIGURES = {"two-dots": two_dots, "two-dots-answer": two_dots_answer, "slopes-bare": slopes_bare,
           "slopes-answer": slopes_answer, "pairs-blank": pairs_blank, "pairs-answer": pairs_answer,
           "summary-panels": summary_panels}

WORKSHEET = [
    Place("two-dots", "problem:2-4", "Dots (1, 2) and (3, 4) and the start line W = 1, β = 0. In problems 3 and 4, "
          "draw your new lines on it.", width="2.7in"),
    Place("two-dots-answer", "answer:4", "Problems 3 and 4: the mean step (W 1.4, β 0.2, loss 0.16) is calm; the sum step "
          "(W 1.8, β 0.4, loss 1.64) flies over.", width="2.7in"),
    Place("slopes-bare", "problem:5", "The four dots’ W slopes.", width="3.4in"),
    Place("slopes-answer", "answer:5", "The mean is 4; the distances are 3, 1, 1, 3.", width="3.4in"),
    Place("pairs-answer", "answer:7", "All 16 pair averages, and how many pairs give each.", width="full"),
]
SUMMARY = [
    Place("summary-panels", "figure", "The sum’s gradient is N times longer."),
]
PROCEDURE = [("Slope per dot", "−2·u·error, −2·error"), ("Combine", "mean (÷N) or sum"),
             ("Step", "η × gradient"), ("Mini-batch", "variance ~ 1/batch")]

GREY_SPAN = '<span style="color:#5B6878;font-weight:600">{}</span>'
STEP_TABLE = Table(["dot", "new line says", "new error"], [["1", "", ""], ["2", "", ""]], wide=True)

WORKSPACE = {
    1: [Template(f"(a) {GREY_SPAN.format('Done for you: line height = 1 × 2 + 1 = 3')}"),
        Template("(b) error = 5 − __ = __"),
        Template("(c) slope for W = −2 × 2 × __ = __ · slope for β = −2 × __ = __")],
    2: [Table(["dot", "input u", "y", "line says", "error", "error²", "W slope", "β slope"],
              [["1", "1", "2", "", "", "", "", ""], ["2", "3", "4", "", "", "", "", ""]], full=True, wide=True),
        Template("loss = (__ + __) ÷ 2 = __"),
        Table(["", "W", "β"], [["mean gradient", "", ""], ["sum gradient", "", ""]], wide=True),
        Lines(2, "How do the sum and the mean compare?", grow=False), Dots("S")],
    3: [Template("new W = 1 − 0.1 × (__) = __ · new β = 0 − 0.1 × (__) = __"),
        STEP_TABLE, Template("new loss = (__ + __) ÷ 2 = __")],
    4: [Template("sum step: new W = 1 − 0.1 × (__) = __ · new β = 0 − 0.1 × (__) = __"),
        STEP_TABLE, Template("new loss = __ (up or down from 1?)"),
        Template("Second try, mean step with η = 0.2: new W = __ · new β = __"),
        Lines(2, "What do you notice?")],
    5: [Template("(a) full gradient = __ ÷ 4 = __"),
        Row(Table(["dot", "W slope", "distance to the average", "squared"],
                  [["1", "1", "", ""], ["2", "3", "", ""], ["3", "5", "", ""], ["4", "7", "", ""]]), Dots("XS")),
        Template("(b) variance = __ ÷ 4 = __"), Template("(c) typical miss = √__ ≈ __")],
    6: [Ticks("My guess: the typical miss is", ["the same", "half", "a quarter", "a tenth"]),
        Template("variance for a batch of 4 = __ ÷ __ = __ · typical miss = √__ ≈ __"),
        Lines(2, "Was your guess right?")],
    7: [Fig("pairs-blank", width="100%"),
        Lines(3, "(b) the mean of the pair averages · (c) the variance of the pair average, and the rule from problem 6")],
    8: [Lines(1, "Tess’s valley: add five copies of 10z²."),
        Table(["", "tutorial valley: f = __ z²", "Tess’s valley: f = __ z²"],
              [["κ", "", ""], ["factor 1 − 2ηκ", "", ""], ["z at step 0", "1", "1"], ["z at step 1", "", ""],
               ["z at step 2", "", ""], ["z at step 3", "", ""]], wide=True),
        Dots("S"), Lines(2, "What went wrong?")],
    9: [Template("(a) factor = 1 − 2 × __ × __ = __ · (c) settles?  yes / no, since 1/κ = __"),
        Row(Table(["step", "z"], [["0", "2"], ["1", ""], ["2", ""], ["3", ""]]), Dots("XS"))],
    10: [Template("(a) terms = __ × __ = __"), Template("(b) η on the sum = __ ÷ __ = __"),
         Template("(c) η = __ on the sum acts like __ × __ = __ on the mean")],
}
