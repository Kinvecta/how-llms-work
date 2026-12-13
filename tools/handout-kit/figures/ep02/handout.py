"""Episode 2 handout extras: the angle fan, three arrows, the plane of a and b, the rogue coordinate, cat and mat.

Shape and rules: see figures/ep09/handout.py (the reference). Every number drawn is computed from the episode's
vectors and asserted against worksheet.md, summary.md and the notebook's rules (dot, norm, cosine, angle).
"""
from __future__ import annotations

import math
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from handout_types import Dots, Lines, Place, Row, Table, Template, Ticks
from svgkit import (
    FLAME_INK,
    GOLD_INK,
    GREY,
    GREY_L,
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
def dot(a, b):
    return sum(x * y for x, y in zip(a, b))


def norm(a):
    return math.sqrt(dot(a, a))


def cos(a, b):
    return dot(a, b) / (norm(a) * norm(b))


def deg(a, b):
    return math.degrees(math.acos(round(cos(a, b), 12)))


# Problem 0 and the summary: cat, mat, tired
CAT, MAT, TIRED, CAT3 = (1, 1, 0), (1, 0, 0), (0, 0, 1), (3, 3, 0)
assert dot(CAT, MAT) == 1 and dot(CAT, TIRED) == 0 and dot(CAT3, MAT) == 3
assert abs(norm(CAT) - 2 ** 0.5) < 1e-12 and norm(MAT) == norm(TIRED) == 1
assert round(cos(CAT, MAT), 2) == 0.71 == round(cos(CAT3, MAT), 2) and round(deg(CAT, MAT)) == 45
assert cos(CAT, TIRED) == 0 and round(deg(CAT, TIRED)) == 90
# the "useful angles" list
FAN = [(0, 1.0), (45, 0.71), (60, 0.5), (90, 0.0), (180, -1.0)]
assert all(round(math.cos(math.radians(t)), 2) == c for t, c in FAN)
# Problem 2
P, Q, R = (1, 2), (-2, 1), (-1, -2)
assert dot(P, Q) == 0 and dot(P, R) == -5 and R == tuple(-x for x in P)
# Problem 4 and 5
A, B, A4 = (1, 1, 0), (0, 1, 1), (4, 4, 0)
assert dot(A, B) == 1 and abs(norm(A) - 2 ** 0.5) < 1e-12 and abs(norm(B) - 2 ** 0.5) < 1e-12
assert abs(cos(A, B) - 0.5) < 1e-12 and round(deg(A, B)) == 60 and 3 * 4 * 0.5 == 6
assert dot(A4, B) == 4 and abs(cos(A4, B) - 0.5) < 1e-12 and abs(norm(A4) - 4 * 2 ** 0.5) < 1e-12
# the plane of a and b: a along +x, b at 60 degrees, both of length sqrt 2
LEN = 2 ** 0.5
B_TIP = (LEN * math.cos(math.radians(60)), LEN * math.sin(math.radians(60)))
assert abs(B_TIP[0] - 0.707) < 1e-3 and abs(B_TIP[1] - 1.225) < 1e-3
# Problem 7
X, Y = (100, 1, -1), (100, -1, 1)
assert dot(X, Y) == 9998 and round(cos(X, Y), 4) == 0.9996 and round(cos((1, -1), (-1, 1)), 12) == -1
# Problem 3
assert [norm(v) for v in ((3, 4, 0), (2, 2, 1), (1, 1, 1, 1))] == [5, 3, 2]
# Problem 6
QU, C1, C2 = (1, 1, 0), (1, 1, 0), (6, 0, 6)
assert (dot(QU, C1), dot(QU, C2)) == (2, 6) and round(cos(QU, C1), 4) == 1 and round(cos(QU, C2), 4) == 0.5


# ---------------------------------------------------------------- figure 1: the angle fan (Before you start)
def angle_fan(uid: str) -> str:
    """Prints in Before you start: 633px for 660 units (k = 0.959), labels of 9.8 units or more print at 7.1pt.
    Five unit arrows at the useful angles; the shadow of each on the x-axis is its cosine."""
    s = Svg(660, 172, uid, "Five arrows of the same length at 0, 45, 60, 90 and 180 degrees from the x axis. The "
                           "dotted shadow of each on the x axis is its cosine: 1, 0.71, 0.5, 0 and minus 1")
    cx, cy, r = 330.0, 150.0, 120.0
    s.line(cx - r - 40, cy, cx + r + 40, cy, stroke=GREY_L, w=1.2)
    s.path(f"M{fmt(cx + r)},{fmt(cy)} A{r:g},{r:g} 0 0 0 {fmt(cx - r)},{fmt(cy)}", stroke=RULE, w=1, dash="3 3")
    for t, c in FAN:
        a = math.radians(t)
        tx, ty = cx + r * math.cos(a), cy - r * math.sin(a)
        s.line(cx, cy, tx, ty, stroke=NAVY, w=1.8, arrow=True)
        if 0 < t <= 90:
            s.line(tx, ty, tx, cy, stroke=FLAME_INK, w=1.1, dash="2 3", cap="butt")
        lab = f"{t}°  ·  cos = {num(c, 2)}"
        if t == 0:
            s.text(tx + 8, ty - 6, lab, size=10.5, weight=700)
        elif t == 180:
            s.text(tx - 8, ty - 6, lab, size=10.5, weight=700, anchor="end")
        elif t == 90:
            s.text(tx, ty - 7, lab, size=10.5, weight=700, anchor="middle")
        else:
            s.text(tx + 6, ty - 6, lab, size=10.5, weight=700)
    # the shadows on the axis, as short labelled brackets
    s.text(cx + 8, cy + 15, "dotted shadow on the x-axis = the cosine", size=10,
           fill=FLAME_INK, italic=True)
    return s.render()


# ---------------------------------------------------------------- figure 2: three arrows on a grid (Problem 2)
def three_arrows(uid: str) -> str:
    """ANSWER overlay for Problem 2, beside the answer at 2.8in (269px) for 280 units (k = 0.96): labels of 9.8 units or
    more print at 7.1pt. Moved off the worksheet in QA: the drawn arrows showed (c) (perpendicular, against) at a glance.
    The plane-of-a-and-b sketch beside Problem 4 was dropped for the same reason: drawn to scale, it showed φ = 60°."""
    s = Svg(280, 280, uid, "Three arrows from the origin on a grid from minus 3 to 3: p points up and right, q points "
                           "up and left, r points down and left. Only the tips are labelled p, q and r")
    u, o = 40.0, 140.0

    def X(v):
        return o + v * u

    def Y(v):
        return o - v * u
    for t in range(-3, 4):
        s.line(X(t), Y(-3), X(t), Y(3), stroke=RULE, w=0.7)
        s.line(X(-3), Y(t), X(3), Y(t), stroke=RULE, w=0.7)
    s.line(X(-3), Y(0), X(3) + 6, Y(0), stroke=GREY, w=1.1, arrow=True)
    s.line(X(0), Y(-3), X(0), Y(3) - 6, stroke=GREY, w=1.1, arrow=True)
    for t in (-3, -2, -1, 1, 2, 3):
        s.text(X(t), Y(0) + 12, num(t), size=9.8, fill=GREY, anchor="middle")
        s.text(X(0) - 4, Y(t) + 3.5, num(t), size=9.8, fill=GREY, anchor="end")
    s.text(X(3) + 4, Y(0) - 5, "x", size=10, fill=GREY, italic=True)
    s.text(X(0) + 6, Y(3) + 2, "y", size=10, fill=GREY, italic=True)
    for name, v, col, dx, dy in (("p", P, NAVY, 8, 0), ("q", Q, STEEL_INK, -9, 0), ("r", R, VIOLET_INK, 10, 15)):
        s.line(X(0), Y(0), X(v[0]), Y(v[1]), stroke=col, w=2.4, arrow=True)
        s.text(X(v[0]) + dx, Y(v[1]) + dy - 3, name, size=13, weight=700, fill=col, anchor="start" if dx > 0 else "end")
    return s.render()


# ---------------------------------------------------------------- figure 3: Problem 5's answer, the plane of a, 4a and b
def plane_answer(uid: str) -> str:
    """ANSWER overlay for Problem 5. Printed under the answer at 645px for 640 units (k = 1.0): labels 9.8+ units.
    4a stretches a four times; the angle to b and the cosine stay put, only the dot product grows."""
    s = Svg(640, 188, uid, "Problem 5: stretching a to 4a along the same line. The angle to b stays 60 degrees; the "
                           "dotted shadow of the tip on b grows from 0.71 to 2.83, so the dot product grows from 1 to 4 "
                           "but the cosine stays 0.5")
    S, ox, oy = 55.0, 24.0, 168.0
    u = (math.cos(math.radians(60)), math.sin(math.radians(60)))          # b's direction
    a_len, a4_len = norm(A), norm(A4)
    assert abs(a4_len - 5.657) < 1e-3

    def P_(x, y):
        return ox + x * S, oy - y * S
    # b's line, extended (dashed) past its tip to hold the longer shadow
    sh1, sh4 = dot(A, B) / norm(B), dot(A4, B) / norm(B)
    assert abs(sh1 - 0.707) < 1e-3 and abs(sh4 - 2.828) < 1e-3
    far = P_(u[0] * (sh4 + 0.15), u[1] * (sh4 + 0.15))
    s.line(ox, oy, far[0], far[1], stroke=VIOLET_INK, w=1, dash="5 4")
    bt = P_(*B_TIP)
    s.line(ox, oy, bt[0], bt[1], stroke=VIOLET_INK, w=2.6, arrow=True)
    s.text(bt[0] - 10, bt[1] - 4, "b", size=13, weight=700, fill=VIOLET_INK, anchor="end")
    # a (solid) and its stretch 4a (dashed continuation along the same line)
    a_tip, a4_tip = P_(a_len, 0), P_(a4_len, 0)
    s.line(a_tip[0], a_tip[1], a4_tip[0], a4_tip[1], stroke=GOLD_INK, w=2.2, dash="7 4", arrow=True)
    s.line(ox, oy, a_tip[0], a_tip[1], stroke=STEEL_INK, w=2.6, arrow=True)
    s.text(a_tip[0] - 2, a_tip[1] + 15, "a", size=13, weight=700, fill=STEEL_INK, anchor="end")
    s.text(a4_tip[0], a4_tip[1] + 15, "4a", size=13, weight=700, fill=GOLD_INK, anchor="end")
    # shadows of the two tips on b: dotted perpendiculars
    for tip, sh, name in ((a_tip, sh1, "shadow 0.71"), (a4_tip, sh4, "shadow 2.83")):
        f = P_(u[0] * sh, u[1] * sh)
        s.line(tip[0], tip[1], f[0], f[1], stroke=FLAME_INK, w=1.3, dash="2 3", cap="butt")
        s.circle(f[0], f[1], 3, fill=FLAME_INK)
        s.text(f[0] + 9, f[1] - (9 if sh == sh1 else 3), name, size=10.2, weight=700, fill=FLAME_INK)
    rr = 34
    s.path(f"M{fmt(ox + rr)},{fmt(oy)} A{rr},{rr} 0 0 0 {fmt(ox + rr * 0.5)},{fmt(oy - rr * math.sin(math.radians(60)))}",
           stroke=NAVY, w=1.6)
    s.text(ox + 20, oy - 5, "φ", size=11, weight=700)
    s.text(344, 22, "φ = 60° for a and for 4a", size=10.5, weight=700)
    s.text(344, 40, "dot = shadow × ‖b‖", size=10.5, weight=700)
    s.text(344, 58, "a · b = 0.71 × 1.41 = 1", size=10.5, weight=700)
    s.text(344, 74, "4a · b = 2.83 × 1.41 = 4", size=10.5, weight=700)
    s.text(344, 96, "cos φ = 0.5 both times: the stretch changed", size=10.2, fill=GREY, italic=True)
    s.text(344, 110, "the length, not the angle.", size=10.2, fill=GREY, italic=True)
    s.circle(ox, oy, 2.6, fill=NAVY)
    return s.render()


# ---------------------------------------------------------------- figure 4: the rogue coordinate (Problem 7)
def rogue(uid: str) -> str:
    """Prints beside Problem 7 at 3.1in (298px) for 300 units (k = 0.99): labels of 9.6 units or more print at 7.1pt.
    One coordinate (100) is cut off with a break mark; the others are drawn at true scale. No cosine is printed."""
    s = Svg(300, 210, uid, "Grouped bars for coordinates 1, 2 and 3 of x and y. Coordinate 1 is 100 for both and is "
                           "cut off by a zigzag break; coordinates 2 and 3 are plus and minus 1 at true scale, with "
                           "opposite signs for x and y")
    s.defs.append(f'<pattern id="{uid}-hatch" width="5" height="5" patternUnits="userSpaceOnUse" '
                  f'patternTransform="rotate(45)"><rect width="5" height="5" fill="#ffffff"/>'
                  f'<line x1="0" y1="0" x2="0" y2="5" stroke="{VIOLET_INK}" stroke-width="1.8"/></pattern>')
    L, R, zero, unit = 44, 290, 104, 34.0

    def Yv(v):
        return zero - v * unit
    for t in (-2, -1, 0, 1, 2):
        s.line(L, Yv(t), R, Yv(t), stroke=RULE if t else NAVY, w=0.8 if t else 1.2)
        s.text(L - 5, Yv(t) + 3.5, num(t), size=9.8, fill=GREY, anchor="end")
    s.line(L, Yv(-2.1), L, Yv(2.2), stroke=NAVY, w=1.2)
    s.text(L - 4, 10, "value", size=9.8, fill=GREY, anchor="end", italic=True)
    gw, bw = (R - L) / 3, 26
    for g in range(3):
        gx = L + g * gw + gw / 2
        s.text(gx, Yv(-2) + 15, f"coordinate {g + 1}", size=9.8, fill=GREY, anchor="middle")
        for k, (vec, fill, ink, tag) in enumerate(((X, STEEL_T, STEEL_INK, "x"), (Y, f"url(#{uid}-hatch)", VIOLET_INK, "y"))):
            v = vec[g]
            x0 = gx - bw - 2 if k == 0 else gx + 2
            top = min(v, 2.0)                                      # the 100 is capped at the axis end
            y1, y2 = sorted((Yv(0), Yv(top)))
            s.rect(x0, y1, bw, y2 - y1, fill=fill, stroke=ink, sw=1)
            if v == 100:
                yb = Yv(1.45)                                       # zigzag break across the column
                pts = " ".join(f"{fmt(x0 + i * bw / 6)},{fmt(yb + (4 if i % 2 else -4))}" for i in range(7))
                s.add(f'<rect x="{fmt(x0 - 1)}" y="{fmt(yb - 3)}" width="{fmt(bw + 2)}" height="6" fill="#ffffff"/>')
                s.add(f'<polyline points="{pts}" fill="none" stroke="{FLAME_INK}" stroke-width="1.6"/>')
                s.text(x0 + bw / 2, Yv(2) - 5, "100", size=10.5, weight=700, anchor="middle")
            else:
                s.text(x0 + bw / 2, (y1 - 4) if v > 0 else (y2 + 12), num(v), size=10, weight=700, anchor="middle")
    # legend
    s.rect(L + 6, 194, 14, 9, fill=STEEL_T, stroke=STEEL_INK, sw=1)
    s.text(L + 25, 202, "x", size=10, weight=700)
    s.rect(L + 52, 194, 14, 9, fill=f"url(#{uid}-hatch)", stroke=VIOLET_INK, sw=1)
    s.text(L + 71, 202, "y (hatched)", size=10, weight=700)
    s.text(R, 202, "zigzag = bar cut off", size=9.8, fill=FLAME_INK, anchor="end", italic=True)
    return s.render()


# ---------------------------------------------------------------- figure 5 (summary): cat, mat, tired and the shadow
def cat_mat(uid: str) -> str:
    """Prints in the summary's figure box at the full column width (645px) for 640 units (k = 1.0): labels of 9.4
    units or more print at 7.1pt. Plane of cat and mat at true angles (33 units per unit of length)."""
    s = Svg(640, 118, uid, "The plane of cat and mat: mat points along x, cat points at 45 degrees, and the dotted "
                           "shadow of cat on mat has length 1, so the dot product is 1. Stretching cat to (3, 3) gives "
                           "shadow 3 and the same angle. tired points out of the page, at 90 degrees to both")
    S, ox, oy = 33.0, 46.0, 102.0
    s.line(ox, oy, ox + 3.4 * S, oy, stroke=GREY_L, w=1, dash="4 3")
    cat3 = (ox + CAT3[0] * S, oy - CAT3[1] * S)
    cat = (ox + CAT[0] * S, oy - CAT[1] * S)
    mat = (ox + MAT[0] * S, oy)
    s.line(cat[0], cat[1], cat3[0], cat3[1], stroke=GOLD_INK, w=2, dash="6 3", arrow=True)
    s.line(cat3[0], cat3[1], cat3[0], oy, stroke=FLAME_INK, w=1.1, dash="2 3", cap="butt")
    s.line(cat[0], cat[1], cat[0], oy, stroke=FLAME_INK, w=1.4, dash="2 3", cap="butt")
    s.line(ox, oy, mat[0], mat[1], stroke=STEEL_INK, w=2.6, arrow=True)
    s.line(ox, oy, cat[0], cat[1], stroke=GOLD_INK, w=2.6, arrow=True)
    s.circle(ox, oy, 2.4, fill=NAVY)
    s.path(f"M{fmt(ox + 22)},{oy} A22,22 0 0 0 {fmt(ox + 22 * math.cos(math.radians(45)))},"
           f"{fmt(oy - 22 * math.sin(math.radians(45)))}", stroke=NAVY, w=1.4)
    s.text(cat[0] + 6, oy - 6, "φ = 45°", size=10.2, weight=700)
    s.text(ox - 6, oy + 4, "mat", size=10.2, weight=700, fill=STEEL_INK, anchor="end")
    s.text(ox + 1, oy + 15, "shadow 1", size=10.2, weight=700, fill=FLAME_INK)
    s.text(cat[0] - 6, cat[1] + 2, "cat", size=10.2, weight=700, fill=GOLD_INK, anchor="end")
    s.text(cat3[0] + 6, cat3[1] + 4, "cat′ = (3, 3)", size=10.2, weight=700, fill=GOLD_INK)
    s.text(cat3[0] + 5, oy - 8, "shadow 3", size=10.2, weight=700, fill=FLAME_INK)
    # the sums, in two columns
    tx = 250
    s.text(tx, 16, "cat · mat = shadow 1 × ‖mat‖ 1 = 1", size=10.8, weight=700)
    s.text(tx, 34, "cos φ = 1 ÷ (1.41 × 1) = 0.71, so φ = 45°", size=10.8, weight=700)
    s.text(tx, 52, "cat′ · mat = 3, but cos φ is still 0.71", size=10.8, weight=700, fill=GOLD_INK)
    s.text(tx, 68, "(the shadow grew, the angle did not)", size=10, fill=GREY, italic=True)
    s.circle(tx + 9, 96, 8.5, fill="#ffffff", stroke=NAVY, sw=1.5)
    s.circle(tx + 9, 96, 2.6, fill=NAVY)
    s.text(tx + 26, 100, "tired = (0, 0, 1): out of the page, 90° to both, so cos φ = 0", size=10.8, weight=700)
    return s.render()


FIGURES = {"angle-fan": angle_fan, "three-arrows": three_arrows, "plane-answer": plane_answer,
           "rogue": rogue, "cat-mat": cat_mat}

WORKSHEET = [
    Place("angle-fan", "before", "The useful angles: same length, different angle. Left of the vertical arrow the "
                                 "shadow, and the cosine, is negative."),
    Place("three-arrows", "answer:2", "Problem 2: q is at 90° to p, and r points exactly against it.", width="2.8in"),
    Place("rogue", "problem:7", "x and y, coordinate by coordinate (the 100s are cut off).", width="3.1in"),
    Place("plane-answer", "answer:5", "Problem 5: stretching a does not turn it.", width="full"),
]
SUMMARY = [
    Place("cat-mat", "figure", ""),
]
PROCEDURE = [("Dot product", "multiply matching, add"), ("Norms", "√(a · a) for each"),
             ("Divide", "cos φ = dot ÷ lengths"), ("Read the cosine", "1 same, 0 right, −1 against")]
WORKSPACE = {
    1: [Template("(a) u · v = 2·1 + 1·4 + 3·__ = __\n(b) v · w = 1·0 + __ + __ = __"),
        Lines(2, "(c) What does a dot product of zero tell you about the angle?")],
    2: [Template("(a) p · q = __ + __ = __\n(b) p · r = __ + __ = __"),
        Table(["(c) the two arrows", "lean the same way", "perpendicular", "point against each other"],
              [["p and q", "", "", ""], ["p and r", "", "", ""]], lead="(c) Tick one box in each row.", full=True)],
    3: [Template("(a) __ + __ + __ = __, so the length is √__ = __\n(b) __ + __ + __ = __, so the length is √__ = __\n"
                 "(c) __ + __ + __ + __ = __, so the length is √__ = __"), Dots("XS")],
    4: [Template("(a) a · b = __   ‖a‖ = __   ‖b‖ = __\n(b) cos φ = __ ÷ (__ × __) = __, so φ = __°\n"
                 "(c) dot product = __ × __ × cos __° = __"), Dots("S")],
    5: [Ticks("(a) Guess first: the dot product", ["changes", "stays the same"]),
        Ticks("      and the cosine", ["changes", "stays the same"]),
        Row(Dots("M", "(b) the dot product"), Dots("M", "(b) the cosine"))],
    6: [Table(["candidate", "q · c", "cos φ", "same direction as q?"], [["c₁", "", "", ""], ["c₂", "", "", ""]], full=True),
        Template("(a) the raw dot product prefers: __   (b) cosine prefers: __   (c) same direction: __"), Dots("XS")],
    7: [Template("(a) x · y = __ ;  ‖x‖ = ‖y‖ = √__ ;  cos φ = __ ÷ __ = __\n(b) (1, −1) · (−1, 1) = __ ;  cos φ = __"),
        Lines(3, "(c) What is wrong with the student’s conclusion?")],
    8: [Template("(a) 0.20 × 0.50 = __ ;  __ × 0.25 = __"), Lines(2, "(b) Why is it smaller than every one of the factors?")],
    9: [Template("(a) q̂ = (__, __, __)   ĉ₂ = (__, __, __)\n(b) q̂ · ĉ₂ = __, the same as the __ from Problem __"),
        Lines(2, "(c) Why would a search tool do this?")],
}
