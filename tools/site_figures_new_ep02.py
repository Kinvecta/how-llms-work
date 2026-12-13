"""Site-only figures for Episode 2 (Numbers as Geometry: Vectors), placed from its README with

    <!--fig new:ep02-NAME | Caption.-->

Merged into tools/site_figures_new.NEW_FIGURES by that module. Three figures, all drawn from the episode's own numbers
(cat = (1, 1, 0), mat = (1, 0, 0), tired = (0, 0, 1), cat' = (3, 3, 0)), every one computed here and asserted against
the README: dot products 1 and 0, norms 1.41, 1 and 1, cosines 0.71 and 0, angles 45 and 90 degrees, cat' . mat = 3.

  ep02-list-point-arrow   Key ideas: the list (1, 1, 0) as a point and as an arrow
  ep02-match-and-add      Worked by hand: multiply matching entries and add (cat . mat, cat . tired, cat . cat); a
                          phone version stacks the three blocks
  ep02-shadow-plane       Worked by hand: the plane of cat and mat, the shadow both ways (cat on mat = 1, mat on cat = 0.71)

Palette and sizes follow tools/site_figures_new.py: paper palette only, labels 10.6 units or more, figures at most 320
units wide so a label prints at 10px or more on a 390px phone (306px of figure), and the wide three-block figure has a
stacked version for phones (two blocks over one).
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
    Svg,
    fmt,
)

WHITE = "#ffffff"
SZ = 10.6          # the smallest label of every figure here
W1 = 320           # width of the single-panel figures: 10.6 * 306 / 320 = 10.1px on a 390px phone


def halo(s: Svg, x, y, text, size=SZ, weight=400, fill=NAVY, anchor="start", italic=False, w=3):
    """A label with a white halo, so it reads over a line without hiding it."""
    from svgkit import esc
    st = ' font-style="italic"' if italic else ""
    s.add(f'<text x="{fmt(x)}" y="{fmt(y)}" font-size="{size}" font-weight="{weight}" fill="{fill}" text-anchor="{anchor}"'
          f'{st} stroke="{WHITE}" stroke-width="{w}" stroke-linejoin="round" paint-order="stroke">{esc(text)}</text>')


# ---------------------------------------------------------------- the episode's numbers
def dot(a, b):
    return sum(x * y for x, y in zip(a, b))


def norm(a):
    return math.sqrt(dot(a, a))


def cosine(a, b):
    return dot(a, b) / (norm(a) * norm(b))


def angle(a, b):
    return math.degrees(math.acos(cosine(a, b)))


CAT, MAT, TIRED, CAT3 = (1, 1, 0), (1, 0, 0), (0, 0, 1), (3, 3, 0)
# README, Worked by hand: the dot products, norms, cosines, angles and the scaling check
assert dot(CAT, MAT) == 1 and dot(CAT, TIRED) == 0 and dot(CAT3, MAT) == 3
assert dot(CAT, CAT) == 2 and dot(MAT, MAT) == 1 and dot(TIRED, TIRED) == 1 and dot(CAT3, CAT3) == 18
assert round(norm(CAT), 2) == 1.41 and norm(MAT) == norm(TIRED) == 1 and round(norm(CAT3), 2) == 4.24
assert round(norm(CAT3), 6) == round(3 * norm(CAT), 6)                       # 3 sqrt 2, "3√2 ≈ 4.24" in the all-in-one table
assert round(cosine(CAT, MAT), 2) == 0.71 == round(cosine(CAT3, MAT), 2) and round(angle(CAT, MAT)) == 45
assert cosine(CAT, TIRED) == 0 and round(angle(CAT, TIRED)) == 90
assert cosine(MAT, MAT) == 1 and round(angle(MAT, MAT)) == 0
# the shadow of cat and of cat' on mat: (a . mat) / ||mat||, the dot product here because ||mat|| = 1
SHADOW_CAT_ON_MAT = dot(CAT, MAT) / norm(MAT)
SHADOW_MAT_ON_CAT = dot(CAT, MAT) / norm(CAT)
assert SHADOW_CAT_ON_MAT == 1 and round(SHADOW_MAT_ON_CAT, 2) == 0.71
# "both ways": either shadow times the length of the arrow it falls on is the same dot product
assert abs(SHADOW_CAT_ON_MAT * norm(MAT) - dot(CAT, MAT)) < 1e-12 and abs(SHADOW_MAT_ON_CAT * norm(CAT) - dot(CAT, MAT)) < 1e-12
# where mat's tip lands on cat's line: (mat . cat / cat . cat) cat = (0.5, 0.5, 0), at distance 0.71 from the origin
FOOT_MAT_ON_CAT = tuple(dot(MAT, CAT) / dot(CAT, CAT) * c for c in CAT)
assert FOOT_MAT_ON_CAT == (0.5, 0.5, 0.0) and abs(norm(FOOT_MAT_ON_CAT) - SHADOW_MAT_ON_CAT) < 1e-12


def sg(v: float) -> str:
    return "0" if v == 0 else str(int(v)) if v == int(v) else f"{v:g}"


# ---------------------------------------------------------------- 1. a list, a point, an arrow
def list_point_arrow(uid: str, stack: bool = False) -> str:
    """Key ideas: cat = (1, 1, 0) as three numbers, and the same three numbers as a point and an arrow in the plane of
    axes 1 and 2 (axis 3 is 0, so cat lies in that plane)."""
    s = Svg(W1, 282, uid,
            "The list cat = (1, 1, 0) shown as three boxes holding 1, 1 and 0 under the labels axis 1, axis 2 and axis 3, "
            "and the same list drawn in the plane of axes 1 and 2: a point one step along axis 1 and one along axis 2, "
            "and an arrow from the origin to that point, of length root 2, about 1.41")
    # the list
    s.text(8, 16, "the list", size=SZ, weight=700)
    s.text(8, 47, "cat =", size=12, weight=700, fill=GOLD_INK)
    for i, v in enumerate(CAT):
        x = 56 + i * 44
        s.rect(x, 26, 38, 30, fill=GOLD_T if v else WHITE, stroke=GOLD_INK, sw=1.4)
        s.text(x + 19, 47, str(v), size=14, weight=700, anchor="middle")
        s.text(x + 19, 72, f"axis {i + 1}", size=SZ, fill=GREY, anchor="middle")
    s.text(W1 - 8, 47, "three numbers,", size=SZ, anchor="end")
    s.text(W1 - 8, 61, "so d = 3", size=SZ, anchor="end")
    # the plane
    s.text(8, 98, "the same list, drawn", size=SZ, weight=700)
    ox, oy, u = 46.0, 244.0, 52.0
    px, py = ox + CAT[0] * u, oy - CAT[1] * u
    assert (px, py) == (98.0, 192.0)
    s.line(ox, oy, ox + 2.2 * u, oy, stroke=NAVY, w=1.2)
    s.line(ox, oy, ox, oy - 2.2 * u, stroke=NAVY, w=1.2)
    for k in (1, 2):
        s.line(ox + k * u, oy - 3, ox + k * u, oy + 3, stroke=NAVY, w=1)
        s.line(ox - 3, oy - k * u, ox + 3, oy - k * u, stroke=NAVY, w=1)
        s.text(ox + k * u, oy + 16, str(k), size=SZ, fill=GREY, anchor="middle")
        s.text(ox - 8, oy - k * u + 3.6, str(k), size=SZ, fill=GREY, anchor="end")
    s.text(ox + 2.2 * u + 2, oy + 16, "axis 1", size=SZ, weight=700, italic=True)
    s.text(ox + 8, oy - 2.3 * u + 4, "axis 2", size=SZ, weight=700, italic=True)
    s.line(px, oy, px, py, stroke=GREY, w=1.1, dash="4 3")                         # one step along axis 1
    s.line(ox, py, px, py, stroke=GREY, w=1.1, dash="4 3")                         # one step along axis 2
    ln = math.hypot(px - ox, py - oy)
    s.line(ox, oy, px - (px - ox) / ln * 5.6, py - (py - oy) / ln * 5.6, stroke=GOLD_INK, w=2.6, arrow=True)   # stops at the dot's edge
    s.circle(ox, oy, 2.6, fill=NAVY)
    s.circle(px, py, 4.8, fill=GOLD, stroke=GOLD_INK, sw=1.6)
    halo(s, px + 10, py - 6, "cat", size=12, weight=700, fill=GOLD_INK)
    # what to read off it
    tx = 186
    s.text(tx, 128, "as a point:", size=SZ, weight=700, fill=GOLD_INK)
    s.text(tx, 143, "1 step on axis 1,", size=SZ)
    s.text(tx, 157, "1 step on axis 2,", size=SZ)
    s.text(tx, 171, "0 on axis 3", size=SZ)
    s.text(tx, 198, "as an arrow:", size=SZ, weight=700, fill=GOLD_INK)
    s.text(tx, 213, "from the origin to", size=SZ)
    s.text(tx, 227, "that point, length", size=SZ)
    s.text(tx, 241, f"√2 ≈ {norm(CAT):.2f}", size=SZ)
    return s.render()


# ---------------------------------------------------------------- 2. multiply matching entries, then add
def match_and_add(uid: str, stack: bool = False) -> str:
    """Worked by hand: three blocks of 'multiply matching entries, then add': cat . mat = 1, cat . tired = 0, and
    cat . cat = 2, whose square root is the norm. stack=True is the phone version: two blocks over one."""
    BW, BH, CELL, LAB = 150.0, 168.0, 30.0, 60.0
    blocks = [
        ("cat · mat", "cat", "mat", CAT, MAT, "only axis 1's product\nis nonzero", "sum = 1"),
        ("cat · tired", "cat", "tired", CAT, TIRED, "no axis shared:\nall 0", "sum = 0"),
        ("cat · cat", "cat", "cat", CAT, CAT, "√2 ≈ 1.41\nis ‖cat‖", "sum = 2"),
    ]
    width, height = (2 * BW + 12 + 8, 2 * BH + 4) if stack else (3 * BW + 2 * 12 + 8, BH + 4)
    s = Svg(width, height, uid,
            "Three small tables of multiply matching entries, then add. cat times mat: the products are 1, 0 and 0, so "
            "the sum is 1. cat times tired: the products are 0, 0 and 0, so the sum is 0. cat times cat: the products "
            "are 1, 1 and 0, so the sum is 2, and its square root, 1.41, is the length of cat")
    for n, (title, na, nb, a, b, note, total) in enumerate(blocks):
        x0 = 4.0 + (n % 2 if stack else n) * (BW + 12)          # phone: two blocks over one
        y0 = 2.0 + ((n // 2) * BH if stack else 0)
        prods = [p * q for p, q in zip(a, b)]
        assert sum(prods) == dot(a, b) == int(total.split("= ")[1])
        s.text(x0, y0 + 14, title, size=11.4, weight=700)
        for r, (name, vec) in enumerate(((na, a), (nb, b))):
            y = y0 + 24 + r * 26
            s.text(x0, y + 17, name, size=SZ, weight=700, fill=GREY)
            for c, v in enumerate(vec):
                s.rect(x0 + LAB + c * CELL, y, CELL - 2, 24, fill=WHITE, stroke=RULE, sw=1.2)
                s.text(x0 + LAB + c * CELL + (CELL - 2) / 2, y + 17, str(v), size=12, weight=600, anchor="middle")
        yl = y0 + 24 + 2 * 26 + 2
        s.line(x0, yl, x0 + LAB + 3 * CELL, yl, stroke=NAVY, w=1.2)
        s.text(x0, yl + 21, "products", size=SZ, weight=700, fill=GREY)
        for c, p in enumerate(prods):
            x = x0 + LAB + c * CELL
            if p:
                s.rect(x, yl + 6, CELL - 2, 24, fill=MINT_T, stroke=MINT_INK, sw=1.6)
            else:
                s.rect(x, yl + 6, CELL - 2, 24, fill=WHITE, stroke=RULE, sw=1.2, dash="3 2")
            s.text(x + (CELL - 2) / 2, yl + 23, str(p), size=12, weight=700 if p else 400, anchor="middle",
                   fill=MINT_INK if p else GREY)
        s.text(x0, yl + 50, total, size=11.4, weight=700)
        for k, line in enumerate(note.split("\n")):
            s.text(x0, yl + 66 + 14 * k, line, size=SZ, fill=GREY)
    return s.render()


# ---------------------------------------------------------------- 3. the plane of cat and mat
def shadow_plane(uid: str, stack: bool = False) -> str:
    """Worked by hand: the shadow both ways, in the plane of axes 1 and 2. The sunlight is the dotted line, dropping straight
    from one arrow's tip onto the other's line; the shadow is the thick stretch on that line from the origin to where the
    light lands (cat on mat: 1, drawn just below mat's arrow; mat on cat: 0.71, drawn just beside cat's arrow). Either
    shadow times the length of the arrow it falls on is the same dot product, 1."""
    s = Svg(W1, 262, uid,
            "The plane of cat and mat, with the shadow both ways. Mat points along the horizontal axis, cat up at 45 "
            "degrees. Sunlight dropping straight down from cat's tip lands 1 along mat's line, so cat's shadow on mat is "
            "1, and 1 times the length of mat, 1, gives the dot product 1. Sunlight dropping from mat's tip onto cat's "
            "line lands 0.71 along it, so mat's shadow on cat is 0.71, and 0.71 times the length of cat, 1.41, gives 1 again")
    ox, oy, u = 70.0, 168.0, 120.0
    s.text(8, 14, "the plane of cat and mat", size=SZ, weight=700)
    X = lambda v: ox + v * u
    Y = lambda v: oy - v * u
    h = 0.5                                                                      # mat's tip lands on cat's line at (h, h)
    assert (h, h, 0.0) == FOOT_MAT_ON_CAT
    s.line(ox, oy, X(1.25), oy, stroke=GREY_L, w=1.2, dash="4 3")                 # mat's line
    s.line(ox, oy, X(1.0) + 14, Y(1.0) - 14, stroke=GREY_L, w=1.2, dash="4 3")    # cat's line, a little past its tip
    # the sunlight: dotted drops onto the other arrow's line (right angles)
    s.line(X(1), Y(1), X(1), oy, stroke=FLAME_INK, w=1.6, dash="2 3", cap="butt")
    s.line(X(1), oy, X(h), Y(h), stroke=FLAME_INK, w=1.6, dash="2 3", cap="butt")
    q = 7
    s.path(f"M{fmt(X(1) - q)},{fmt(oy)} L{fmt(X(1) - q)},{fmt(oy - q)} L{fmt(X(1))},{fmt(oy - q)}", stroke=FLAME_INK, w=1.1)
    k = q / math.sqrt(2)                                                           # right-angle mark where mat's drop meets cat's line
    fx, fy = X(h), Y(h)
    s.path(f"M{fmt(fx - k)},{fmt(fy + k)} L{fmt(fx - k + k)},{fmt(fy + k + k)} L{fmt(fx + k)},{fmt(fy + k)}", stroke=FLAME_INK, w=1.1)
    # the shadows: thick segments on the ground line, set just off the arrow they lie along
    s.line(ox, oy + 7, X(1), oy + 7, stroke=FLAME_INK, w=4.2, cap="butt")             # cat's shadow on mat, 0 to 1
    off = 7 / math.sqrt(2)
    s.line(ox - off, oy - off, X(h) - off, Y(h) - off, stroke=FLAME_INK, w=4.2, cap="butt")   # mat's shadow on cat, 0 to 0.71 long
    s.line(ox, oy, X(1), oy, stroke=STEEL_INK, w=2.8, arrow=True)                 # mat
    s.line(ox, oy, X(1), Y(1), stroke=GOLD_INK, w=2.8, arrow=True)                 # cat
    s.circle(ox, oy, 2.6, fill=NAVY)
    r = 26
    s.path(f"M{fmt(ox + r)},{fmt(oy)} A{r},{r} 0 0 0 {fmt(ox + r * math.cos(math.pi / 4))},{fmt(oy - r * math.sin(math.pi / 4))}",
           stroke=NAVY, w=1.4)
    halo(s, ox + 36, oy - 11, "45°", size=SZ, weight=700)
    halo(s, X(1) + 9, Y(1) + 4, "cat (1, 1, 0)", weight=700, fill=GOLD_INK)
    halo(s, X(1) + 9, oy - 5, "mat (1, 0, 0)", weight=700, fill=STEEL_INK)
    halo(s, X(0.5), oy + 27, "cat's shadow on mat: 1", weight=700, fill=FLAME_INK, anchor="middle")
    halo(s, X(0.25) - 14, Y(0.25) - 12, "mat's shadow", weight=700, fill=FLAME_INK, anchor="end")
    halo(s, X(0.25) - 14, Y(0.25) + 1, "on cat: 0.71", weight=700, fill=FLAME_INK, anchor="end")
    # the sums
    y = 222
    s.line(8, y - 14, W1 - 8, y - 14, stroke=RULE, w=1)
    s.text(8, y, "shadow 1 × ‖mat‖ (= 1) = 1", size=SZ, weight=700)
    s.text(8, y + 15, "shadow 0.71 × ‖cat‖ (= 1.41) = 1", size=SZ, weight=700, fill=GOLD_INK)
    s.text(8, y + 30, "the same dot product either way: cat · mat = 1", size=SZ, fill=GREY)
    return s.render()


NEW_FIGURES: dict[str, Callable[..., str]] = {
    "ep02-list-point-arrow": list_point_arrow,
    "ep02-match-and-add": match_and_add,
    "ep02-shadow-plane": shadow_plane,
}
# The test suite wants a phone version for every site figure. Two of these are single panels drawn at 320 units, which
# already print every label at 10px or more at 306px, so their phone version is the same drawing; only the three-block
# figure really changes (two blocks over one).
NEW_STACKED: dict[str, Callable[[str], str]] = {name: (lambda uid, fn=fn: fn(uid, True)) for name, fn in NEW_FIGURES.items()}
