"""Part I review handout extras: the stretched bowl (Problem 9), secant against slope (Problem 5), the episode map.

Shape and rules: see figures/ep09/handout.py (the reference). Every number drawn is computed here and asserted
against docs/review-part-1.md.
"""
from __future__ import annotations

import math
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from handout_types import Chain, Dots, Lines, Matrix, Place, Row, Table, Template
from svgkit import (
    FLAME_INK,
    GOLD,
    GOLD_INK,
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

# ---------------------------------------------------------------- numbers from the review
# Problem 1
U1, V1 = (3, 0, 4), (0, 0, 2)
_dot = sum(a * b for a, b in zip(U1, V1))
assert _dot == 8 and math.hypot(*U1) == 5 and math.hypot(*V1) == 2
assert _dot / 10 == 0.8 and round(math.degrees(math.acos(0.8)), 1) == 36.9
# Problem 3
mm = lambda A, B: [[sum(A[i][k] * B[k][j] for k in range(len(B))) for j in range(len(B[0]))] for i in range(len(A))]
A3, B3 = [[1, 2], [0, 1]], [[2, 0], [1, 3]]
assert mm(A3, B3) == [[4, 6], [1, 3]] and mm(B3, A3) == [[2, 4], [1, 5]]
# Problem 4, 6, 7, 8
assert abs(0.2 * 0.5 * 0.5 * 0.1 * 0.4 - 0.002) < 1e-15
_e = [math.exp(h) for h in (0, 1, 1)]
assert [round(x / sum(_e), 3) for x in _e] == [0.155, 0.422, 0.422] and round(sum(_e), 3) == 6.437 or round(sum(_e), 3) == 6.436
assert (6 * 1, 2 * 2) == (6, 4) and round(math.hypot(6, 4), 2) == 7.21
assert round(3 * 0.4 ** 2 + 1.6 ** 2, 2) == 3.04
assert 3 * (1 ** 2 + 2) ** 2 * 2 * 1 == 54
# Problem 5: secant against slope, f = z^3 at z = 2, step 0.1
f = lambda z: z ** 3
SAMPLES = [(z, f(z)) for z in (1.8, 1.9, 2.0, 2.1, 2.2, 2.3)]
assert [round(y, 3) for _, y in SAMPLES] == [5.832, 6.859, 8.0, 9.261, 10.648, 12.167]
SECANT = (f(2.1) - f(2.0)) / 0.1
TANGENT = 3 * 2 ** 2
assert round(SECANT, 2) == 12.61 and TANGENT == 12 and SECANT > TANGENT
assert round(8 + 12 * (1.8 - 2), 1) == 5.6 and round(8 + 12 * (2.3 - 2), 1) == 11.6
# Problem 9: f = z1^2 + 9 z2^2 at (1, 1)
P9 = (1.0, 1.0)
GRAD = (2 * P9[0], 18 * P9[1])
DOWN = (-GRAD[0], -GRAD[1])
TO_BOTTOM = (-1.0, -1.0)
assert GRAD == (2, 18) and P9[0] ** 2 + 9 * P9[1] ** 2 == 10
_cos = (DOWN[0] * TO_BOTTOM[0] + DOWN[1] * TO_BOTTOM[1]) / (math.hypot(*DOWN) * math.hypot(*TO_BOTTOM))
ANGLE = math.degrees(math.acos(_cos))
assert round(_cos, 3) == 0.781 and round(ANGLE, 1) == 38.7 and round(math.hypot(*DOWN), 2) == 18.11
UNIT_DOWN = (DOWN[0] / math.hypot(*DOWN), DOWN[1] / math.hypot(*DOWN))
assert [round(v, 3) for v in UNIT_DOWN] == [-0.110, -0.994]
assert [round(P9[i] + UNIT_DOWN[i], 3) for i in (0, 1)] == [0.890, 0.006]


# ---------------------------------------------------------------- figure 1: does the gradient point at the bottom?
def halo(s: Svg, x, y, text, size=9.8, weight=700, fill=NAVY, anchor="start"):
    """Text with a white outline behind it, so a label stays legible where it crosses a contour line."""
    s.add(f'<text x="{fmt(x)}" y="{fmt(y)}" font-size="{size}" font-weight="{weight}" fill="{fill}" text-anchor="{anchor}" '
          f'stroke="#ffffff" stroke-width="3.2" paint-order="stroke" stroke-linejoin="round">{text}</text>')


def bowl(uid: str, answer: bool = False) -> str:
    """Prints beside Problem 9 at 3.6in (346px) for 346 units (k = 1.0): labels of 9.4 units or more print at 7.1pt.
    Plan view of f = z1^2 + 9 z2^2 at equal scale. Worksheet: stand-here dot, the bottom, the direction to the bottom;
    the gradient arrow is left to draw. Answer: the downhill arrow and the 38.7 degree angle."""
    s = Svg(346, 152, uid, "Contour ellipses of f = z1 squared plus 9 z2 squared at equal scale, for f = 1, 4 and 10. A "
                           "gold dot at (1, 1) says stand here; a gold star at (0, 0) is the bottom; a navy arrow points from "
                           "(1, 1) toward the bottom" + ("; the answer adds the steepest-downhill arrow, 38.7 degrees "
                                                         "away from it" if answer else ""))
    u, ox, oy = 48.0, 173.0, 72.0

    def X(z1):
        return ox + z1 * u

    def Y(z2):
        return oy - z2 * u
    s.line(X(-3.4), Y(0), X(3.4), Y(0), stroke=RULE, w=0.8)
    s.line(X(0), Y(-1.2), X(0), Y(1.2), stroke=RULE, w=0.8)
    for t in range(-3, 4):
        if t:
            s.line(X(t), Y(0) - 2.5, X(t), Y(0) + 2.5, stroke=GREY_L, w=1)
    for t in (-3, -2, 2, 3):                                # haloed: the f = 4 and f = 10 contours cross here
        halo(s, X(t), Y(0) + 12, num(t), size=9.6, weight=400, fill=GREY, anchor="middle")
    for t in (-1, 1):
        s.line(X(0) - 2.5, Y(t), X(0) + 2.5, Y(t), stroke=GREY_L, w=1)
    s.text(X(0) - 5, Y(1) + 4, "1", size=9.6, fill=GREY, anchor="end")
    s.text(X(3.4) - 2, Y(0) - 5, "z₁", size=10, fill=GREY, italic=True, anchor="end")
    s.text(X(0) + 5, Y(1.2) + 4, "z₂", size=10, fill=GREY, italic=True)
    for c in (1, 4, 10):
        a, b = math.sqrt(c), math.sqrt(c) / 3
        pts = [(X(a * math.cos(t / 60 * 2 * math.pi)), Y(b * math.sin(t / 60 * 2 * math.pi))) for t in range(61)]
        s.path(s.polyline_points(pts), stroke=STEEL_INK, w=1.2)
        if c > 1:                                           # label each outer contour where it is clear, lower left
            xl = -2.2 if c == 10 else -1.35
            zl = -b * math.sqrt(1 - (xl / a) ** 2)
            halo(s, X(xl), Y(zl) + 12, f"f = {c}", fill=STEEL_INK, anchor="middle")
    # the bottom: a star
    sx, sy = X(0), Y(0)
    star = " ".join(f"{fmt(sx + (6 if i % 2 == 0 else 2.6) * math.sin(i * math.pi / 5))},"
                    f"{fmt(sy - (6 if i % 2 == 0 else 2.6) * math.cos(i * math.pi / 5))}" for i in range(10))
    s.add(f'<polygon points="{star}" fill="{GOLD}" stroke="{GOLD_INK}" stroke-width="1"/>')
    halo(s, sx - 8, sy + 22, "the bottom", fill=GOLD_INK, anchor="end")
    # stand here
    px, py = X(P9[0]), Y(P9[1])
    s.circle(px, py, 4.4, fill=GOLD, stroke=GOLD_INK, sw=1.4)
    halo(s, px + 9, py - 5, "stand here (1, 1)", fill=GOLD_INK)
    # navy arrow toward the bottom
    s.line(px, py, X(0.3), Y(0.3), stroke=NAVY, w=1.8, arrow=True)
    halo(s, X(0.55) - 4, Y(0.7), "to the bottom (−1, −1)", anchor="end")
    if answer:
        ex, ey = X(P9[0] + UNIT_DOWN[0]), Y(P9[1] + UNIT_DOWN[1])
        s.line(px, py, ex, ey, stroke=FLAME_INK, w=2.2, arrow=True)
        halo(s, ex + 9, ey + 16, "−∇f: steepest downhill", fill=FLAME_INK)
        r = 26
        a1, a2 = math.radians(225), math.radians(225 + ANGLE)
        s.path(f"M{fmt(px + r * math.cos(a1))},{fmt(py - r * math.sin(a1))} A{r},{r} 0 0 0 "
               f"{fmt(px + r * math.cos(a2))},{fmt(py - r * math.sin(a2))}", stroke=NAVY, w=1.4)
        halo(s, px - 14, py + 44, f"{ANGLE:.1f}°", size=10.5, anchor="end")
    return s.render()


def bowl_answer(uid: str) -> str:
    return bowl(uid, answer=True)


# ---------------------------------------------------------------- figure 2: secant against slope (Problem 5)
def secant(uid: str, answer: bool = False) -> str:
    """Prints beside Problem 5 at 2.8in (269px) for 280 units (k = 0.96): labels of 9.8 units or more print at 7.1pt.
    Zoomed window on y = z cubed. Worksheet: curve, two dots, the secant through them. Answer adds the tangent."""
    s = Svg(280, 214, uid, "A zoomed window on y = z cubed from z = 1.8 to 2.3. The curve bends upward. Dots at z = 2 "
                           "and z = 2.1 are joined by a secant line" + ("; the answer adds the tangent at z = 2, which "
                                                                       "is less steep than the secant" if answer else
                                                                       ". The tangent at z = 2 is left to draw"))
    L, R, T, B = 34, 272, 8, 180

    def X(z):
        return L + (z - 1.8) / 0.5 * (R - L)

    def Y(y):
        return B - (y - 5) / 8 * (B - T)
    for k in range(6):
        z = 1.8 + 0.1 * k
        s.line(X(z), T, X(z), B, stroke=RULE, w=0.6)
        s.text(X(z), B + 12, f"{z:.1f}", size=9.8, fill=GREY, anchor="middle")
    for y in range(5, 14):
        s.line(L, Y(y), R, Y(y), stroke=RULE, w=0.6)
        s.text(L - 4, Y(y) + 3.5, str(y), size=9.8, fill=GREY, anchor="end")
    s.line(L, B, R, B, stroke=NAVY, w=1.2)
    s.line(L, B, L, T, stroke=NAVY, w=1.2)
    s.text((L + R) / 2, B + 27, "z", size=10, fill=GREY, italic=True, anchor="middle")
    s.text(L + 4, T + 8, "y = z³", size=10.5, weight=700)
    # the secant through z = 2 and z = 2.1, extended across the window
    sl = SECANT
    za, zb = 1.8, 2.3
    ya, yb = f(2.0) + sl * (za - 2.0), f(2.0) + sl * (zb - 2.0)
    s.line(X(za), Y(ya), X(zb), Y(yb), stroke=GOLD_INK, w=1.8)
    if not answer:                                      # the answer names both lines in its key instead
        s.text(X(2.1) - 8, Y(f(2.1)) - 26, "secant", size=9.8, weight=700, fill=GOLD_INK, anchor="end")
    if answer:
        ta, tb = f(2.0) + TANGENT * (1.8 - 2.0), f(2.0) + TANGENT * (2.3 - 2.0)
        assert (round(ta, 1), round(tb, 1)) == (5.6, 11.6)
        s.line(X(1.8), Y(ta), X(2.3), Y(tb), stroke=MINT_INK, w=1.8, dash="6 3")
    pts = [(X(1.8 + 0.5 * i / 60), Y(f(1.8 + 0.5 * i / 60))) for i in range(61)]
    s.path(s.polyline_points(pts), stroke=NAVY, w=2)
    for z in (2.0, 2.1):
        s.circle(X(z), Y(f(z)), 4, fill="#ffffff", stroke=NAVY, sw=1.8)
    s.text(X(2.0) + 7, Y(f(2.0)) + 14, "z = 2", size=9.8, weight=700)
    s.text(X(2.1) + 7, Y(f(2.1)) + 14, "z = 2.1", size=9.8, weight=700)
    if answer:
        s.line(L + 6, T + 19, L + 24, T + 19, stroke=GOLD_INK, w=1.8)
        s.text(L + 29, T + 22, f"secant: slope {SECANT:.2f}", size=9.8, weight=700, fill=GOLD_INK)
        s.line(L + 6, T + 32, L + 24, T + 32, stroke=MINT_INK, w=1.8, dash="6 3")
        s.text(L + 29, T + 35, f"tangent: slope {TANGENT}", size=9.8, weight=700, fill=MINT_INK)
        s.text(L + 6, T + 51, "the curve bends up,", size=9.8, fill=GREY, italic=True)
        s.text(L + 6, T + 63, "so the secant is steeper", size=9.8, fill=GREY, italic=True)
    return s.render()


def secant_answer(uid: str) -> str:
    return secant(uid, answer=True)


# ---------------------------------------------------------------- figure 3: the episode map (answers page)
def episode_map(uid: str) -> str:
    """Prints under the last answer (answer 9, below its bowl figure) at 645px for 640 units (k = 1.0): labels of 9.4
    units or more print at 7.1pt. Moved there from answer 1 in QA: a "go back to" map belongs after the answers."""
    s = Svg(640, 118, uid, "Where to go back: problem 1 cosine, Episode 2; 2 surprisal and perplexity, Episode 4; "
                           "3 matrices, Episode 3; 4 chain rule of probability, Episodes 1 and 4; 5 slope, Episode 5; "
                           "6 softmax, Episode 4; 7 gradient, Episode 6; 8 chain rule, Episode 5; 9 stretched bowl, Episode 6")
    items = [("1", "cosine", "Ep 2"), ("2", "surprisal, perplexity", "Ep 4"), ("3", "matrices", "Ep 3"),
             ("4", "chain rule of probability", "Ep 1, Ep 4"), ("5", "slope", "Ep 5"), ("6", "softmax", "Ep 4"),
             ("7", "gradient", "Ep 6"), ("8", "chain rule", "Ep 5"), ("9", "stretched bowl", "Ep 6")]
    s.text(0, 11, "Go back to:", size=10.5, weight=700)
    cw, ch = 206, 28
    for i, (n, skill, ep) in enumerate(items):
        x, y = (i % 3) * (cw + 11), 20 + (i // 3) * (ch + 7)
        s.rect(x, y, cw, ch, fill=STEEL_T, stroke=STEEL_INK, sw=1, rx=14)
        s.circle(x + 14, y + ch / 2, 9, fill=NAVY)
        s.text(x + 14, y + ch / 2 + 3.6, n, size=10, weight=700, fill="#ffffff", anchor="middle")
        s.text(x + 29, y + ch / 2 + 3.6, skill, size=10, weight=600)
        s.text(x + cw - 10, y + ch / 2 + 3.6, ep, size=10, weight=700, fill=STEEL_INK, anchor="end")
    return s.render()


FIGURES = {"bowl": bowl, "bowl-answer": bowl_answer, "secant": secant, "secant-answer": secant_answer,
           "episode-map": episode_map}

WORKSHEET = [
    Place("secant", "problem:5", "The curve y = z³ near z = 2. Draw the tangent at z = 2.", width="2.8in"),
    Place("bowl", "problem:9", "Contours of the stretched bowl. Draw −∇f at (1, 1).", width="3.6in"),
    Place("secant-answer", "answer:5", "Problem 5: secant against tangent.", width="2.8in"),
    Place("bowl-answer", "answer:9", "Problem 9: the two directions.", width="3.6in"),
    Place("episode-map", "answer:9", "", width="full"),
]
WORKSPACE = {
    1: [Template("u · v = __ ;  ‖u‖ = __ ;  ‖v‖ = __\ncos φ = __ ÷ (__ × __) = __ ;  φ = __°\n"
                 "with 10v: dot product = __ ;  ‖10v‖ = __ ;  cos φ = __"), Lines(2, "What happens to the cosine?")],
    2: [Table(["token", "probability p", "surprisal −ln p"], [["1", "1/2", ""], ["2", "1/4", ""], ["3", "1/8", ""]],
              full=True),
        Template("mean surprisal = (__ + __ + __) ÷ 3 = __\nperplexity = e^__ = __\n"
                 "check: product of the p’s = __ ;  its cube root = __ ;  1 ÷ __ = __"), Dots("XS")],
    3: [Row(Matrix("AB =", 2, 2), Matrix("BA =", 2, 2)),
        Template("(4×3)(3×2) gives a __ × __ matrix ;  BA exists?  yes / no, because __")],
    4: [Template("probability = __ × __ × __ × __ × __ = __"), Lines(2, "Why do we add logs instead?")],
    5: [Template("f(2.1) = __\nsecant slope = (__ − __) ÷ 0.1 = __\npower-rule slope = __"),
        Lines(1, "Which is bigger, and why?")],
    6: [Table(["before: h", "0", "1", "1", "sum"], [["e^h", "", "", "", ""], ["probability", "", "", "", ""]], full=True),
        Table(["after: h + 5", "5", "6", "6", "sum"], [["e^(h+5)", "", "", "", ""], ["probability", "", "", "", ""]],
              full=True),
        Lines(2, "What changes?")],
    7: [Template("gradient ∇f = (__, __) ;  length = √__ ≈ __\nslope along (0, 1) = ∇f · (0, 1) = __\n"
                 "step: (1, 2) − 0.1 × (__, __) = (__, __)\nnew height f = 3·__² + __² = __"), Dots("XS")],
    8: [Template("inner value at z = 1:  u = z² + 2 = __"),
        Chain(["outer slope", "inner slope", "slope of y"], ops=["×", "="])],
    9: [Template("∇f = (__, __) ;  −∇f = (__, __)\n−∇f · (−1, −1) = __\n"
                 "‖−∇f‖ = √__ ≈ __ ;  ‖(−1, −1)‖ = √__ ≈ __\ncos φ = __ ÷ __ = __ ;  φ ≈ __°"),
        Lines(1, "Does the gradient point at the bottom?")],
}
