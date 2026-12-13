"""Part II review sheet handout extras (docs/review-part-2.md): Episodes 7 to 13, mixed. Same shape as
figures/ep09/handout.py (read its header for the API).

Figures: R1 the charge pulls the bottom (Problem 8: the two curves on the worksheet, the total, the dot and the arrow
on the Answers page), R2 judge a learning rate by its factors (Problem 9: the two printed heights on the worksheet, the
rest on the Answers page), R3 the saddle on a log scale (Problem 7, Answers page). Every number drawn is computed
here and asserted against the values docs/review-part-2.md states.
"""
from __future__ import annotations

import math
import sys
from fractions import Fraction
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from handout_types import (
    Dots,
    Fig,
    Lines,
    Place,
    Row,
    Table,
    Template,
    Ticks,
)
from svgkit import (
    FLAME,
    FLAME_INK,
    GOLD,
    GOLD_INK,
    GREY,
    GREY_L,
    MINT_INK,
    NAVY,
    RULE,
    STEEL_INK,
    VIOLET_INK,
    Svg,
    fmt,
    num,
)

# ---------------------------------------------------------------- numbers from the review sheet
# 1. f = 3 z^2 (kappa 3), eta 0.2, start 1
F1 = 1 - 2 * 0.2 * 3
assert round(F1, 6) == -0.2 and [round(F1 ** k, 6) for k in (1, 2, 3)] == [-0.2, 0.04, -0.008]
ETA1 = 0.2
assert 0 < ETA1 < 1 / 3   # eta 0.2 is inside the settle range for kappa 3
# 2. 1000 sentences, test 100, then 80/20 of 900
assert (1000 - 100, 900 * 8 // 10, 900 * 2 // 10) == (900, 720, 180)
# 3. dots (1,1), (2,3), (3,4), line W = 1.5, beta = 0
E3 = [y - 1.5 * u for u, y in [(1, 1), (2, 3), (3, 4)]]
assert E3 == [-0.5, 0, -0.5] and round(sum(e * e for e in E3) / 3, 3) == 0.167
# 4. the ball, push 1, gamma 3/4, exact fractions
V = [Fraction(0)]
for _ in range(3):
    V.append(Fraction(3, 4) * V[-1] + 1)
assert V[1:] == [Fraction(1), Fraction(7, 4), Fraction(37, 16)] and Fraction(1) / (1 - Fraction(3, 4)) == 4
# 5. mean over N = 4, eta 0.05
assert round(4 * 0.05, 6) == 0.2 and round(0.05 / 4, 6) == 0.0125
# 6. two roads: 0.5 and 0.2
L6 = -math.log(0.5 * 0.2) / 2
assert round(0.5 * 0.2, 6) == 0.1 and round(L6, 3) == 1.151 and round((-math.log(0.5) - math.log(0.2)) / 2, 3) == 1.151
assert round(math.exp(L6), 2) == 3.16 and round(1 / math.sqrt(0.1), 2) == 3.16
# 7. saddle z1^2 - 3 z2^2, eta 0.1, start (1, 0.01)
assert (round(1 - 2 * 0.1, 6), round(1 + 6 * 0.1, 6)) == (0.8, 1.6)
Z2 = [0.01 * 1.6 ** k for k in range(11)]
assert round(4.605 / 0.470, 1) == 9.8 and next(k for k, z in enumerate(Z2) if z > 1) == 10
assert (round(Z2[1], 4), round(Z2[2], 4), round(Z2[9], 3), round(Z2[10], 3)) == (0.016, 0.0256, 0.687, 1.1)
# 8. data (z - 4)^2 and charge lam z^2 with lam = 3
LAM = 3
tot = lambda z: (z - 4) ** 2 + LAM * z * z
assert [tot(z) for z in (-1, 0, 1, 2, 3)] == [28, 16, 12, 16, 28] and 4 / (1 + LAM) == 1
assert all(tot(z) == 4 * z * z - 8 * z + 16 for z in range(-3, 8))
# 9. bowl z1^2 + 4 z2^2, start (1, 0.1), eta 0.3
Z1S = [1.0]
Z2S = [0.1]
for _ in range(6):
    Z1S.append(Z1S[-1] * (1 - 2 * 0.3))
    Z2S.append(Z2S[-1] * (1 - 8 * 0.3))
H9 = [a * a + 4 * b * b for a, b in zip(Z1S, Z2S)]
assert [round(h, 4) for h in H9[:5]] == [1.04, 0.2384, 0.1793, 0.3053, 0.591]
assert (round(H9[5], 3), round(H9[6], 3)) == (1.157, 2.268)
assert (round(Z1S[1], 3), round(Z2S[1], 3)) == (0.4, -0.14) and round(1 - 8 * 0.3, 6) == -1.4 and 0.3 > 1 / 4


# ---------------------------------------------------------------- R1: the charge pulls the bottom
def _r1(uid: str, answer: bool) -> str:
    """Prints at 3.0in (288px) beside the problem, or a 3.3in column (317px) beside the answer, for 300 units:
    k is 0.96 to 1.06, labels of 9.8 units print at 7.1pt or more."""
    s = Svg(300, 222, uid, ("The data loss (z minus 4) squared with its bottom at 4, the charge 3 z squared with its "
                            "bottom at 0, and their total 4 z squared minus 8 z plus 16 with its bottom at (1, 12): the "
                            "bottom moves from 4 to 1" if answer else
                            "The data loss (z minus 4) squared, bottom at (4, 0), and the charge 3 z squared, bottom at "
                            "(0, 0), drawn from z = -1 to 6 against loss 0 to 30"))
    L, R, T, B = 38.0, 292.0, 12.0, 176.0
    X = lambda z: L + (z + 1) / 7 * (R - L)
    Y = lambda v: B - v / 30 * (B - T)
    for t in range(-1, 7):
        s.line(X(t), T, X(t), B, stroke=RULE, w=0.7)
        s.text(X(t), B + 13, num(t, 0), size=9.8, fill=GREY, anchor="middle")
    for t in range(0, 31, 5):
        s.line(L, Y(t), R, Y(t), stroke=RULE if t else NAVY, w=0.7 if t else 1.2)
        s.text(L - 5, Y(t) + 3.4, str(t), size=9.8, fill=GREY, anchor="end")
    s.line(L, B, L, T - 4, stroke=NAVY, w=1.2)
    s.text((L + R) / 2, B + 27, "z", size=10.4, weight=600, anchor="middle", italic=True)
    s.add(f'<text transform="translate(10 {fmt((T + B) / 2)}) rotate(-90)" font-size="10.2" font-weight="600" '
          f'fill="{NAVY}" text-anchor="middle">loss</text>')
    z_hi = math.sqrt(30 / LAM)                                    # the charge leaves the frame here, about 3.16
    assert 3.1 < z_hi < 3.2
    s.curve(lambda z: (z - 4) ** 2, X, Y, -1, 6, n=90, stroke=STEEL_INK, w=2.0)
    s.curve(lambda z: LAM * z * z, X, Y, -0.99, z_hi, n=70, stroke=VIOLET_INK, w=1.2)
    s.text(X(6), Y(18) if answer else Y(15), "data loss (z − 4)²", size=9.8, weight=700, fill=STEEL_INK, anchor="end")
    s.text(X(2.1), Y(22.5), "charge 3z²", size=9.8, weight=700, fill=VIOLET_INK, anchor="end")
    s.circle(X(4), Y(0), 3.6, fill="#ffffff", stroke=STEEL_INK, sw=1.8)
    s.circle(X(0), Y(0), 3.6, fill="#ffffff", stroke=VIOLET_INK, sw=1.8)
    if answer:
        z_top = (8 + math.sqrt(64 + 4 * 4 * 14)) / 8              # where the total reaches 30
        s.curve(tot, X, Y, -1, z_top, n=70, stroke=MINT_INK, w=2.6)
        for z in (-1, 0, 2, 3):
            s.circle(X(z), Y(tot(z)), 3.0, fill=MINT_INK)
        s.text(X(-1) + 8, Y(28) + 3.5, "(−1, 28)", size=9.8, weight=600, fill=MINT_INK)
        s.text(X(0) + 7, Y(16) - 4, "(0, 16)", size=9.8, weight=600, fill=MINT_INK)
        s.text(X(2) + 7, Y(16) + 3, "(2, 16)", size=9.8, weight=600, fill=MINT_INK)
        s.text(X(3) - 7, Y(28) + 3.5, "(3, 28)", size=9.8, weight=600, fill=MINT_INK, anchor="end")
        s.circle(X(1), Y(12), 5.0, fill=GOLD, stroke=GOLD_INK, sw=1.6)
        s.text(X(1), Y(12) - 9, "(1, 12)", size=9.8, weight=700, fill=GOLD_INK, anchor="middle")
        s.text(X(6), Y(23.5), "total 4z² − 8z + 16", size=9.8, weight=700, fill=MINT_INK, anchor="end")
        ya = Y(6.2)
        s.line(X(4), ya, X(1), ya, stroke=GOLD_INK, w=2.2, arrow=True)
        s.text(X(6), Y(11.5), "bottom moves 4 → 1", size=9.8, weight=700, fill=GOLD_INK, anchor="end")
        s.text(X(6), Y(8.6), "(= 4 ÷ (1 + λ))", size=9.8, weight=700, fill=GOLD_INK, anchor="end")
    return s.render()


def charge_bare(uid: str) -> str:
    return _r1(uid, False)


def charge_answer(uid: str) -> str:
    return _r1(uid, True)


# ---------------------------------------------------------------- R2: judge a learning rate by its factors
def _r2(uid: str, answer: bool) -> str:
    """Prints at 3.0in (288px) beside the table, or a 3.3in column beside the answer, for 300 units: k about 1,
    labels of 9.8 units print at 7.1pt or more."""
    xmax = 6 if answer else 4
    s = Svg(300, 214, uid, ("Height against step for Sam's walk: 1.04, 0.2384, 0.1793, 0.3053, 0.591, then 1.157 and "
                            "2.268 climbing off the top; the factors are 0.4 for z1 and minus 1.4 for z2" if answer else
                            "Height against step, steps 0 to 4 and height 0 to 1.2, with the two heights the problem "
                            "prints, 1.04 at step 0 and 0.2384 at step 1, joined; steps 2 to 4 are left open"))
    L, R, T, B = 40.0, 290.0, 12.0, 168.0
    X = lambda k: L + k / xmax * (R - L)
    Y = lambda h: B - h / 1.2 * (B - T)
    for k in range(xmax + 1):
        s.line(X(k), T, X(k), B, stroke=RULE, w=0.7)
        s.text(X(k), B + 13, str(k), size=9.8, fill=GREY, anchor="middle")
    for h in (0, 0.2, 0.4, 0.6, 0.8, 1.0, 1.2):
        s.line(L, Y(h), R, Y(h), stroke=RULE if h else NAVY, w=0.7 if h else 1.2)
        s.text(L - 5, Y(h) + 3.4, num(h, 1), size=9.8, fill=GREY, anchor="end")
    s.line(L, B, L, T - 4, stroke=NAVY, w=1.2)
    s.text((L + R) / 2, B + 29, "step", size=10.4, weight=600, anchor="middle")
    s.add(f'<text transform="translate(10 {fmt((T + B) / 2)}) rotate(-90)" font-size="10.2" font-weight="600" '
          f'fill="{NAVY}" text-anchor="middle">height</text>')
    given = [(0, H9[0]), (1, H9[1])]
    if answer:
        s.line(X(1), Y(H9[1]), X(2), Y(H9[2]), stroke=FLAME_INK, w=1.8)
        s.line(X(2), Y(H9[2]), X(3), Y(H9[3]), stroke=FLAME_INK, w=1.8)
        s.line(X(3), Y(H9[3]), X(4), Y(H9[4]), stroke=FLAME_INK, w=1.8)
        s.line(X(4), Y(H9[4]), X(5), Y(H9[5]), stroke=GREY_L, w=1.6, dash="4 3")
        s.line(X(5), Y(H9[5]), X(5) + (X(6) - X(5)) * (1.2 - H9[5]) / (H9[6] - H9[5]), Y(1.2), stroke=GREY_L, w=1.6,
               dash="4 3", arrow=True)
        s.circle(X(5), Y(H9[5]), 3.2, fill="#ffffff", stroke=GREY, sw=1.4)
        s.text(X(5) + 6, Y(H9[5]) + 26, "1.157", size=9.8, fill=GREY)
        s.text(X(5.55) + 5, Y(1.2) + 12, "2.27", size=9.8, fill=GREY)
        for k in (2, 3, 4):
            s.rect(X(k) - 3.4, Y(H9[k]) - 3.4, 6.8, 6.8, fill=FLAME, stroke=FLAME_INK, sw=1.4)
            if k == 4:
                s.text(X(k) - 7, Y(H9[k]) - 5, num(H9[k], 4), size=9.8, weight=700, fill=FLAME_INK, anchor="end")
            else:
                s.text(X(k) + (4 if k == 2 else 0), Y(H9[k]) + 15, num(H9[k], 4), size=9.8, weight=700, fill=FLAME_INK,
                       anchor="start" if k == 2 else "middle")
        s.text(X(1.35), T + 14, "factors: 0.4 for z₁, −1.4 for z₂", size=9.8, weight=700)
        s.text(X(1.35), T + 27, "limit 1/κ = 1/4, but η = 0.3", size=9.8, weight=700, fill=FLAME_INK)
    s.line(X(0), Y(H9[0]), X(1), Y(H9[1]), stroke=NAVY, w=1.8)
    for k, h in given:
        s.circle(X(k), Y(h), 4.2, fill=NAVY)
        s.text(X(k) + 6, Y(h) + (4 if k == 0 else -6), num(h, 4), size=9.8, weight=700)
    return s.render()


def heights_bare(uid: str) -> str:
    return _r2(uid, False)


def heights_answer(uid: str) -> str:
    return _r2(uid, True)


# ---------------------------------------------------------------- R3: the saddle on a log scale (Answers page)
def saddle_log(uid: str) -> str:
    """Beside answer 7, 3.3in (317px) for 300 units: k = 1.06, labels of 9.8 units print at 7.8pt."""
    s = Svg(300, 196, uid, "z2 on a log scale for steps 0 to 10, 0.01 times 1.6 to the k, a straight line climbing from 0.01 to "
                           "1.100; the line z2 = 1 is crossed at step 10")
    L, R, T, B = 44.0, 290.0, 14.0, 160.0
    X = lambda k: L + k / 10 * (R - L)
    Y = lambda v: B - (math.log10(v) + 2) / 2.2 * (B - T)         # 0.01 at the floor, 10^0.2 at the top
    for k in range(11):
        s.line(X(k), T, X(k), B, stroke=RULE, w=0.7)
        s.text(X(k), B + 13, str(k), size=9.8, fill=GREY, anchor="middle")
    for v, lab in ((0.01, "0.01"), (0.1, "0.1"), (1, "1")):
        s.line(L, Y(v), R, Y(v), stroke=RULE if v != 0.01 else NAVY, w=0.7 if v != 0.01 else 1.2)
        s.text(L - 5, Y(v) + 3.4, lab, size=9.8, fill=GREY, anchor="end")
    s.line(L, B, L, T - 4, stroke=NAVY, w=1.2)
    s.text((L + R) / 2, B + 28, "step k", size=10.4, weight=600, anchor="middle")
    s.add(f'<text transform="translate(10 {fmt((T + B) / 2)}) rotate(-90)" font-size="10.2" font-weight="600" '
          f'fill="{NAVY}" text-anchor="middle">z₂ (log scale)</text>')
    s.line(L, Y(1), R, Y(1), stroke=FLAME_INK, w=1.6, dash="6 4")
    s.text(L + 6, Y(1) - 5, "z₂ = 1", size=9.8, weight=700, fill=FLAME_INK)
    pts = [(X(k), Y(z)) for k, z in enumerate(Z2)]
    s.path(s.polyline_points(pts), stroke=STEEL_INK, w=1.8)
    for k, (x, y) in enumerate(pts):
        if k < 10:
            s.circle(x, y, 3.0, fill="#ffffff", stroke=STEEL_INK, sw=1.4)
    s.circle(*pts[10], 5.2, fill=GOLD, stroke=GOLD_INK, sw=1.6)
    s.text(pts[10][0] - 10, Y(1) - 6, "first step above 1: k = 10 (1.100)", size=9.8, weight=700, fill=GOLD_INK, anchor="end")
    s.text(pts[9][0] + 3, pts[9][1] + 15, "0.687", size=9.8, weight=600)
    s.text(R - 4, B - 10, "× 1.6 each step: a straight line", size=9.8, weight=700, fill=STEEL_INK, anchor="end")
    return s.render()


FIGURES = {"charge-bare": charge_bare, "charge-answer": charge_answer, "heights-bare": heights_bare,
           "heights-answer": heights_answer, "saddle-log": saddle_log}

WORKSHEET = [
    Place("charge-bare", "problem:8", "The data loss and the charge, for λ = 3.", width="3.0in"),
    Place("saddle-log", "answer:7", "z₂ on a log scale: 1.6 times more each step, a straight line.", width="3.3in"),
    Place("charge-answer", "answer:8", "The charge pulls the bottom from 4 to 1.", width="3.3in"),
    Place("heights-answer", "answer:9", "Down, down, then up: the height only looks fine for two steps.", width="3.3in"),
]
SUMMARY: list = []
EPISODE_MAP = [(1, "factor", "Ep 9"), (2, "three sets", "Ep 13"), (3, "MSE", "Ep 7"), (4, "the ball", "Ep 12"),
               (5, "mean vs sum", "Ep 10"), (6, "two roads", "Ep 7 and 8"), (7, "saddle", "Ep 11"),
               (8, "the charge", "Ep 13"), (9, "factors, spot the mistake", "Ep 9 and 11")]

CHIP = ('<span style="display:inline-block;border:1px solid #A9B4C2;border-radius:9px;padding:0 8px;font-size:7.8pt;'
        'font-weight:600;color:#5B6878;background:#F3F6FA">use: ln 100 = 4.605 · ln 1.6 = 0.470</span>')

WORKSPACE = {
    1: [Template("factor = 1 − 2 × __ × __ = __"),
        Table(["z after step 1", "z after step 2", "z after step 3"], [["", "", ""]], full=True, wide=True),
        Template("does it settle?  yes / no · rule: 0 < η < 1/κ = __")],
    2: [Table(["test", "training", "validation"], [["", "", ""]], full=True, wide=True),
        Template("the set that picks the learning rate: __ · the set read only once: __")],
    3: [Table(["u", "y", "prediction ŷ", "error y − ŷ", "square"],
              [["1", "1", "", "", ""], ["2", "3", "", "", ""], ["3", "4", "", "", ""]], full=True, wide=True),
        Template("MSE = __ ÷ 3 = __")],
    4: [Table(["v after step 1", "v after step 2", "v after step 3"], [["", "", ""]], full=True, wide=True),
        Template("top speed = push ÷ (1 − γ) = __ ÷ __ = __")],
    5: [Template("keeping η = 0.05 on the sum acts like __ × 0.05 = __ on the mean"),
        Template("η on the sum that matches the original = 0.05 ÷ __ = __")],
    6: [Template("likelihood = __ × __ = __"), Template("road 1: −ln __ = __ · ÷ N = ÷ 2 = __"),
        Template("road 2: (__ + __) ÷ 2 = __"), Template("perplexity = e to the power __ = __")],
    7: [Template("factor for z₁ = 1 − 2 × __ = __ · factor for z₂ = 1 + 6 × __ = __"),
        Template(CHIP),
        Row(Table(["k", "z₂ = 0.01 × 1.6<sup>k</sup>"], [["0", "0.01"], ["1", ""], ["2", ""], ["3", ""], ["4", ""], ["5", ""]]),
            Dots("XS")),
        Template("log working: k × ln 1.6 > ln 100, so k > __ ÷ __ = __"),
        Template("the first step at which z₂ passes 1: k = __")],
    8: [Template("slope of the total: 2(z − 4) + __ × z = 0"), Template("the bottom: z = __"),
        Ticks("As λ grows the model is more likely to", ["overfit", "underfit"]), Dots("XS")],
    9: [Template("factor for z₁ = 1 − 2 × __ = __ · factor for z₂ = 1 − 8 × __ = __"),
        Row(Table(["step", "z₁", "z₂", "height"],                     # step 1's z values would give the factors away
                  [["0", "1", "0.1", "1.04"], ["1", "", "", "0.2384"], ["2", "", "", ""], ["3", "", "", ""]]),
            Fig("heights-bare", width="3.0in")),
        Dots("S"), Lines(3, "What went wrong?", grow=False)],
}
