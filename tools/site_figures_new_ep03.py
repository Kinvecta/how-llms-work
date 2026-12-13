"""Site-only figures for Episode 3, Matrices as Machines (the README's "Key ideas" and "Worked by hand" blocks).

Each draws the episode's own numbers: the toy layer W = [[1, 0, 0], [0, 2, 1]], beta = (0, 1), the three toy words
cat = (1, 1, 0), mat = (1, 0, 0), tired = (0, 0, 1) from Episode 2, and the second layer W' = [1, 1]. Every number is
computed here with plain-Python matrix products and asserted against the README's text. tools/site_figures_new.py merges
NEW_FIGURES in. All four are single-panel drawings at most 306 units wide, so on a 390px phone they print at 1:1 or
larger and every label (10 units or more) prints at 10px or more; they need no stacked version.
"""
from __future__ import annotations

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

WHITE = "#ffffff"


def halo_text(s: Svg, x, y, text, size=10.2, weight=400, fill=NAVY, anchor="start", italic=False, halo=3):
    """A label with a white halo (the figure's own background, so it reads over a line without hiding it)."""
    from svgkit import esc
    style = ' font-style="italic"' if italic else ""
    s.add(f'<text x="{fmt(x)}" y="{fmt(y)}" font-size="{size}" font-weight="{weight}" fill="{fill}" text-anchor="{anchor}"'
          f'{style} stroke="{WHITE}" stroke-width="{halo}" stroke-linejoin="round" paint-order="stroke">{esc(text)}</text>')


# ---------------------------------------------------------------- the episode's numbers (README, Worked by hand)
def mm(A, B):
    assert len(A[0]) == len(B), "shape rule"
    return [[sum(A[i][k] * B[k][j] for k in range(len(B))) for j in range(len(B[0]))] for i in range(len(A))]


def mv(W, u):
    return [sum(w * x for w, x in zip(row, u, strict=True)) for row in W]


def T(M):
    return [list(c) for c in zip(*M, strict=True)]


W = [[1, 0, 0], [0, 2, 1]]                       # 2 x 3
BETA = [0, 1]
CAT, MAT, TIRED = [1, 1, 0], [1, 0, 0], [0, 0, 1]
WORDS = {"cat": CAT, "mat": MAT, "tired": TIRED}
U = [CAT, MAT, TIRED]                            # 3 x 3, one word per row
W2 = [[1, 1]]                                    # W', 1 x 2

COLS = T(W)                                      # the columns of W, as points of the output plane
assert COLS == [[1, 0], [0, 2], [0, 1]]
WU = {name: mv(W, u) for name, u in WORDS.items()}
H = {name: [a + b for a, b in zip(WU[name], BETA, strict=True)] for name in WORDS}
assert WU == {"cat": [1, 2], "mat": [1, 0], "tired": [0, 1]}                      # README table, column "W u"
assert H == {"cat": [1, 3], "mat": [1, 1], "tired": [0, 2]}                       # README table, column "W u + beta"
# the column picture: W cat = 1 c1 + 1 c2 + 0 c3
BY_COLS = [sum(CAT[j] * COLS[j][i] for j in range(3)) for i in range(2)]
assert BY_COLS == WU["cat"] == [1, 2]
UWT = mm(U, T(W))
assert T(W) == [[1, 0], [0, 2], [0, 1]]                                           # README: W transposed
assert UWT == [WU["cat"], WU["mat"], WU["tired"]] == [[1, 2], [1, 0], [0, 1]]
assert [[v + b for v, b in zip(r, BETA, strict=True)] for r in UWT] == [H["cat"], H["mat"], H["tired"]]
assert (sum(a * b for a, b in zip(CAT, [r[0] for r in T(W)], strict=True)),
        sum(a * b for a, b in zip(CAT, [r[1] for r in T(W)], strict=True))) == (1, 2)   # README: row 1 by hand
W2W = mm(W2, W)
assert W2W == [[1, 2, 1]] and mv(W2, WU["cat"]) == [3] and mv(W2W, CAT) == [3]            # README: two layers collapse


# ---------------------------------------------------------------- 1. the columns of W in the output plane (Key ideas)
def column_picture(uid: str, stack: bool = False) -> str:
    """Key ideas: W's three columns are three points of the output plane; W cat is 1 c1 + 1 c2 + 0 c3 = (1, 2).
    c3 = (0, 1) lies along c2 = (0, 2), so the two arrows are drawn a few units apart (c2 right, c3 left)."""
    alt = ("The output plane, with the three columns of the toy layer's W = [[1, 0, 0], [0, 2, 1]] drawn as arrows from the "
           "origin: c1 = (1, 0) along the first axis, c2 = (0, 2) and c3 = (0, 1) both along the second axis, c3 half as "
           "long as c2. For cat = (1, 1, 0), W times cat is one c1 plus one c2 plus zero of c3: c1 from the origin to "
           "(1, 0), then a copy of c2 on from there up to (1, 2). So W cat = (1, 2)")
    s = Svg(306, 216, uid, alt)
    ox, oy, u = 82.0, 178.0, 46.0

    def X(v):
        return ox + v * u

    def Y(v):
        return oy - v * u
    s.text(4, 13, "the output plane: W u (before the bias)", size=10.4, weight=700)
    for k in range(3):
        s.line(X(k), Y(0), X(k), Y(3), stroke=RULE, w=0.6)
        s.text(X(k), oy + 14, str(k), size=10.2, fill=GREY, anchor="middle")
    for k in range(4):
        s.line(X(0), Y(k), X(2), Y(k), stroke=RULE, w=0.6)
        if k:
            s.text(X(2) + 5, Y(k) + 3.6, str(k), size=10.2, fill=GREY)
    s.line(X(0), Y(0), X(2.3), Y(0), stroke=NAVY, w=1.2)
    s.line(X(0), Y(0), X(0), Y(3.3), stroke=NAVY, w=1.2)
    s.text(X(2.3) + 5, oy + 4, "h₁", size=10.4, weight=700, italic=True)
    s.text(X(0) + 6, Y(3.3) + 4, "h₂", size=10.4, weight=700, italic=True)
    c1, c2, c3 = (tuple(c) for c in COLS)
    off = 3.5                                                                    # c2 and c3 lie on one line: draw them apart
    s.line(X(0) + off, Y(0), X(c2[0]) + off, Y(c2[1]), stroke=VIOLET_INK, w=2.4, arrow=True)
    s.line(X(0) - off, Y(0), X(c3[0]) - off, Y(c3[1]), stroke=MINT_INK, w=2.4, arrow=True)
    s.line(X(0), Y(0), X(c1[0]), Y(c1[1]), stroke=STEEL_INK, w=2.6, arrow=True)
    # the sum for cat: a copy of c2 added tip to tail on c1, dashed
    s.line(X(c1[0]), Y(c1[1]), X(c1[0] + c2[0]), Y(c1[1] + c2[1]), stroke=VIOLET_INK, w=2.2, dash="5 3", arrow=True)
    tip = (c1[0] + c2[0], c1[1] + c2[1])
    assert tip == (1, 2) == tuple(BY_COLS)
    s.circle(X(tip[0]), Y(tip[1]), 4.6, fill=GOLD, stroke=GOLD_INK, sw=1.5)
    halo_text(s, X(tip[0]) + 9, Y(tip[1]) + 4, "W cat", size=10.4, weight=700, fill=GOLD_INK)
    s.text(X(0.5), oy + 29, "c₁ = (1, 0)", size=10.4, weight=700, fill=STEEL_INK, anchor="middle")
    halo_text(s, X(0) - 10, Y(c2[1]) + 4, "c₂ = (0, 2)", size=10.4, weight=700, fill=VIOLET_INK, anchor="end")
    halo_text(s, X(0) - 10, Y(c3[1]) + 4, "c₃ = (0, 1)", size=10.4, weight=700, fill=MINT_INK, anchor="end")
    tx = 204
    s.text(tx, 112, "cat = (1, 1, 0):", size=10.4, weight=700)
    s.text(tx, 127, "1 × c₁", size=10.4)
    s.text(tx, 140, "+ 1 × c₂", size=10.4)
    s.text(tx, 153, "+ 0 × c₃", size=10.4)
    s.text(tx, 168, "= (1, 2)", size=10.4, weight=700, fill=GOLD_INK)
    return s.render()


# ---------------------------------------------------------------- 2. W bends, beta moves (the toy layer)
def toy_shift(uid: str, stack: bool = False) -> str:
    """The toy layer's three outputs, before and after the bias: open circle = W u, filled dot = W u + beta."""
    alt = ("The output plane with the toy layer's three outputs, before and after the bias. Open circles are W u: cat at "
           "(1, 2), mat at (1, 0), tired at (0, 1). Each is lifted by the bias beta = (0, 1), drawn as a short arrow, to a "
           "filled dot: cat at (1, 3), mat at (1, 1), tired at (0, 2). All three move by the same amount, so their "
           "positions relative to each other do not change")
    s = Svg(306, 238, uid, alt)
    ox, oy, u = 86.0, 204.0, 44.0

    def X(v):
        return ox + v * u

    def Y(v):
        return oy - v * u
    s.text(4, 13, "the toy layer's outputs", size=10.4, weight=700)
    for k in range(3):
        s.line(X(k), Y(0), X(k), Y(3.4), stroke=RULE, w=0.6)
        s.text(X(k), oy + 14, str(k), size=10.2, fill=GREY, anchor="middle")
    for k in range(4):
        s.line(X(0), Y(k), X(2), Y(k), stroke=RULE, w=0.6)     # no tick numbers up the side: every mark carries its value
    s.line(X(0), Y(0), X(2.3), Y(0), stroke=NAVY, w=1.2)
    s.line(X(0), Y(0), X(0), Y(3.6), stroke=NAVY, w=1.2)
    s.text(X(2.3) + 5, oy + 4, "h₁", size=10.4, weight=700, italic=True)
    s.text(X(0) + 6, Y(3.6) + 4, "h₂", size=10.4, weight=700, italic=True)
    for name in WORDS:
        a, b = WU[name], H[name]
        assert (b[0] - a[0], b[1] - a[1]) == tuple(BETA)
        s.line(X(a[0]), Y(a[1]) - 5.5, X(b[0]), Y(b[1]) + 6, stroke=FLAME_INK, w=1.8, arrow=True)
        s.circle(X(a[0]), Y(a[1]), 4.6, fill=WHITE, stroke=NAVY, sw=1.8)
        s.circle(X(b[0]), Y(b[1]), 4.8, fill=GOLD, stroke=GOLD_INK, sw=1.5)
    # names and values sit at the filled dots; each open circle carries its own value in grey. cat and mat label to the
    # right of their column, tired to the left of the vertical axis, so no label meets another word's mark
    right = {"cat": (X(1) + 10, Y(3) + 4), "mat": (X(1) + 10, Y(1) + 4)}
    for name, (lx, ly) in right.items():
        halo_text(s, lx, ly, f"{name} ({H[name][0]}, {H[name][1]})", size=10.4, weight=700, fill=GOLD_INK)
    halo_text(s, X(0) - 10, Y(2) + 4, f"tired ({H['tired'][0]}, {H['tired'][1]})", size=10.4, weight=700, fill=GOLD_INK,
              anchor="end")
    for name, (dx, dy, anchor) in {"cat": (10, 4, "start"), "mat": (10, -5, "start"), "tired": (-10, 4, "end")}.items():
        a = WU[name]
        halo_text(s, X(a[0]) + dx, Y(a[1]) + dy, f"({a[0]}, {a[1]})", size=10.4, fill=GREY, anchor=anchor)
    # key, one row above the plot
    ky = 31
    s.circle(9, ky - 3.6, 4.6, fill=WHITE, stroke=NAVY, sw=1.8)
    s.text(19, ky, "W u", size=10.4, weight=700)
    s.circle(72, ky - 3.6, 4.8, fill=GOLD, stroke=GOLD_INK, sw=1.5)
    s.text(82, ky, "W u + β", size=10.4, weight=700, fill=GOLD_INK)
    s.line(166, ky + 2, 166, ky - 10, stroke=FLAME_INK, w=1.8, arrow=True)
    s.text(174, ky, "β = (0, 1) lifts each", size=10.4, weight=700, fill=FLAME_INK)
    return s.render()


# ---------------------------------------------------------------- 3. the whole sentence in one product
def batched_rows(uid: str, stack: bool = False) -> str:
    """Batched: U (one word per row) times W transposed, then beta added to every row. Row 1 (cat) is highlighted."""
    alt = ("The whole sentence in one product. U, one word per row, is 3 by 3: cat (1, 1, 0), mat (1, 0, 0), tired (0, 0, 1). "
           "W transposed is 3 by 2: rows (1, 0), (0, 2), (0, 1). Their product U W transposed is 3 by 2: rows (1, 2), (1, 0), "
           "(0, 1), which are W u for cat, mat and tired. Row 1 comes from cat dotted with each column: 1 and 2. Adding beta "
           "= (0, 1) to every row gives (1, 3), (1, 1), (0, 2)")
    s = Svg(306, 262, uid, alt)
    c = 22.0

    def grid(x, y, M, rows, cols, hi=None, ink=NAVY, band=None):
        if band:
            for (bx, by, bw, bh) in band:
                s.rect(bx, by, bw, bh, fill=GOLD_T, stroke=GOLD_INK, sw=0.9, rx=3, dash="3 2")
        for i in range(rows):
            for j in range(cols):
                if hi and (i, j) in hi:
                    s.rect(x + j * c + 1.5, y + i * c + 1.5, c - 3, c - 3, fill=GOLD_T, stroke=GOLD_INK, sw=1.6, rx=2)
                s.text(x + j * c + c / 2, y + i * c + c / 2 + 4.2, num(M[i][j]), size=12, weight=600, fill=ink, anchor="middle")
        w, h, t = cols * c, rows * c, 5
        s.path(f"M{fmt(x - 3 + t)},{fmt(y)} L{fmt(x - 3)},{fmt(y)} L{fmt(x - 3)},{fmt(y + h)} L{fmt(x - 3 + t)},{fmt(y + h)}",
               stroke=NAVY, w=1.3)
        s.path(f"M{fmt(x + w + 3 - t)},{fmt(y)} L{fmt(x + w + 3)},{fmt(y)} L{fmt(x + w + 3)},{fmt(y + h)} "
               f"L{fmt(x + w + 3 - t)},{fmt(y + h)}", stroke=NAVY, w=1.3)
    ax, ay = 52.0, 136.0                      # U, bottom left
    bx, by = 152.0, 34.0                      # W transposed, top right
    hx = 236.0                                # U W^T + beta, far right
    # the highlight bands: row 1 of U, and row 1 of the answer
    grid(ax, ay, U, 3, 3, band=[(ax - 2, ay, 3 * c + 4, c)])
    grid(bx, by, T(W), 3, 2)
    grid(bx, ay, UWT, 3, 2, hi={(0, 0), (0, 1)})
    grid(hx, ay, [H["cat"], H["mat"], H["tired"]], 3, 2, hi={(0, 0), (0, 1)}, ink=NAVY)
    for i, name in enumerate(WORDS):
        s.text(ax - 9, ay + i * c + c / 2 + 4, name, size=10.4, weight=700, anchor="end")
    s.text(ax + 1.5 * c, ay - 8, "U", size=11, weight=700, anchor="middle")
    s.text(bx + c, by - 8, "Wᵀ", size=11, weight=700, anchor="middle")
    s.text(bx + c, ay - 8, "U Wᵀ", size=11, weight=700, anchor="middle")
    s.text(hx + c, ay - 8, "U Wᵀ + β", size=10.4, weight=700, anchor="middle")
    s.text((bx + 2 * c + hx) / 2, ay + 1.5 * c + 4, "+ β", size=10.4, weight=700, anchor="middle", fill=GOLD_INK)
    s.text(4, 226, "row 1: cat · column 1 = 1, cat · column 2 = 2", size=10.4, weight=700, fill=GOLD_INK)
    s.text(4, 241, "β = (0, 1) is added to every row", size=10.4, fill=GREY)
    s.text(4, 255, "one row per word, in the order of U", size=10.4, fill=GREY)
    return s.render()


# ---------------------------------------------------------------- 4. two routes to the same number
def collapse_routes(uid: str, stack: bool = False) -> str:
    """Two layers collapse: cat through W then W' (two steps), or through the single matrix W'W (one step). Both end at 3."""
    alt = ("Two routes from cat to 3. Top route, two layers: cat = (1, 1, 0) goes through W (2 by 3) and becomes (1, 2), then "
           "through W prime = [1, 1] (1 by 2) and becomes 3. Bottom route, one matrix: cat goes through W prime W = "
           "[1, 2, 1] (1 by 3) and becomes 3. Same answer")
    s = Svg(306, 190, uid, alt)

    def box(x, y, w, h, top, bottom, fill, stroke):
        s.rect(x, y, w, h, fill=fill, stroke=stroke, sw=1.6, rx=5)
        s.text(x + w / 2, y + 17, top, size=11, weight=700, anchor="middle", fill=NAVY)
        s.text(x + w / 2, y + 31, bottom, size=10.2, anchor="middle", fill=GREY)

    def val(x, y, text, w, color=NAVY, weight=700):
        s.text(x + w / 2, y + 4, text, size=11, weight=weight, anchor="middle", fill=color)

    def arrow(x1, x2, y):
        s.line(x1, y, x2, y, stroke=GREY, w=1.4, arrow=True)
    # top route
    y1 = 54.0
    s.text(4, 14, "two layers: two steps", size=10.4, weight=700)
    val(4, y1, "cat", 40)
    s.text(24, y1 + 18, "(1, 1, 0)", size=10.2, anchor="middle", fill=GREY)
    arrow(48, 66, y1)
    box(68, y1 - 22, 54, 44, "W", "2 × 3", STEEL_T, STEEL_INK)
    arrow(124, 142, y1)
    val(142, y1, "(1, 2)", 44)
    arrow(188, 206, y1)
    box(208, y1 - 22, 48, 44, "W′", "1 × 2", STEEL_T, STEEL_INK)
    arrow(258, 272, y1)
    val(270, y1, "3", 30, color=GOLD_INK)
    # bottom route
    y2 = 142.0
    s.text(4, 98, "one matrix: one step", size=10.4, weight=700)
    val(4, y2, "cat", 40)
    s.text(24, y2 + 18, "(1, 1, 0)", size=10.2, anchor="middle", fill=GREY)
    arrow(48, 66, y2)
    box(68, y2 - 22, 188, 44, "W′W = [1, 2, 1]", "1 × 3", GOLD_T, GOLD_INK)
    arrow(258, 272, y2)
    val(270, y2, "3", 30, color=GOLD_INK)
    # the two answers are the same number
    s.line(285, y1 + 12, 285, y2 - 12, stroke=GOLD_INK, w=1.6, dash="3 3")
    s.text(279, (y1 + y2) / 2 + 4, "same answer", size=10.4, weight=700, fill=GOLD_INK, anchor="end")
    return s.render()


NEW_FIGURES: dict[str, Callable[..., str]] = {
    "ep03-column-picture": column_picture,
    "ep03-toy-shift": toy_shift,
    "ep03-batched-rows": batched_rows,
    "ep03-collapse-routes": collapse_routes,
}
# Single-panel drawings: the phone version is the same drawing (the site and its tests want every site figure to have
# one). It is 306 units wide, so on a 390px phone it prints at 1:1 and its smallest label (10.2 units) prints at 10.2px.
NEW_STACKED: dict[str, Callable[[str], str]] = {name: (lambda uid, fn=fn: fn(uid, True)) for name, fn in NEW_FIGURES.items()}
