"""Episode 3 handout extras: shape-rule boxes, the reference strip, scale-the-columns grid, the product grid,
three blank 3x2 grids, and the toy layer on cat.

Shape and rules: see figures/ep09/handout.py (the reference). Every number drawn is computed here (plain-Python
matrix products) and asserted against worksheet.md, summary.md and the notebook's rules.
"""
from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from handout_types import (
    Dots,
    Fig,
    Lines,
    Matrix,
    Place,
    Row,
    Template,
    Ticks,
)
from svgkit import (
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


# ---------------------------------------------------------------- numbers from the episode
def mm(A, B):
    assert len(A[0]) == len(B), "shape rule"
    return [[sum(A[i][k] * B[k][j] for k in range(len(B))) for j in range(len(B[0]))] for i in range(len(A))]


def mv(W, u):
    return [sum(w * x for w, x in zip(row, u)) for row in W]


def shape(M):
    return len(M), len(M[0])


# Problem 0 and the summary: the toy layer on cat
W0, BETA0, CAT = [[1, 0, 0], [0, 2, 1]], [0, 1], [1, 1, 0]
WU0 = mv(W0, CAT)
H0 = [a + b for a, b in zip(WU0, BETA0)]
assert WU0 == [1, 2] and H0 == [1, 3]
WP0 = [[1, 1]]
assert mv(WP0, WU0) == [3] and mm(WP0, W0) == [[1, 2, 1]] and mv(mm(WP0, W0), CAT) == [3]
# the summary's worked product
SA, SB = [[1, 0, 1], [0, 2, 0]], [[1, 0], [0, 1], [1, 1]]
assert mm(SA, SB) == [[2, 1], [0, 2]]
# Problem 1
assert shape(mm([[0] * 3] * 2, [[0] * 4] * 3)) == (2, 4) and shape(mm([[0] * 2] * 4, [[0] * 2] * 2)) == (4, 2)
assert shape(mm([[0] * 3], [[0]] * 3)) == (1, 1)
# Problem 2
W2, U2 = [[2, 0], [1, 1]], [3, 2]
C1, C2 = (2, 1), (0, 1)
assert (W2[0][0], W2[1][0]) == C1 and (W2[0][1], W2[1][1]) == C2 and mv(W2, U2) == [6, 5]
SC1, SC2 = (3 * C1[0], 3 * C1[1]), (2 * C2[0], 2 * C2[1])
assert SC1 == (6, 3) and SC2 == (0, 2) and (SC1[0] + SC2[0], SC1[1] + SC2[1]) == (6, 5)
# Problem 3
W3, B3, U3 = [[1, 2, 0], [0, 1, 1]], [1, -1], [2, 1, 3]
assert mv(W3, U3) == [4, 4] and [a + b for a, b in zip(mv(W3, U3), B3)] == [5, 3]
# Problem 4
A4, B4 = [[1, 2, 0], [0, 1, 3]], [[1, 0], [2, 1], [0, 1]]
AB4 = mm(A4, B4)
assert AB4 == [[5, 2], [2, 4]] and shape(mm(B4, A4)) == (3, 3)
# Problem 5
S5, D5 = [[0, 1], [1, 0]], [[2, 0], [0, 1]]
assert mm(S5, D5) == [[0, 1], [2, 0]] and mm(D5, S5) == [[0, 2], [1, 0]] and mm(S5, D5) != mm(D5, S5)
assert mv(mm(S5, D5), [3, 5]) == [5, 6] and mv(mm(D5, S5), [3, 5]) == [10, 3]
# Problem 6
W6, U6, B6 = [[1, 0, 1], [2, 1, 0]], [[1, 1, 0], [0, 2, 1], [3, 0, 1]], [0, 1]
W6T = [list(c) for c in zip(*W6)]
UW6 = mm(U6, W6T)
assert W6T == [[1, 2], [0, 1], [1, 0]] and UW6 == [[1, 3], [1, 2], [4, 6]]
assert [[v + b for v, b in zip(r, B6)] for r in UW6] == [[1, 4], [1, 3], [4, 7]]
# Problem 7
WW7 = mm([[1, 3]], W6)
assert WW7 == [[7, 3, 1]] and mv([[1, 3]], mv(W6, [1, 1, 0])) == [10] and mv(WW7, [1, 1, 0]) == [10]
assert mv([[1, 3]], [a + b for a, b in zip(mv(W6, [1, 1, 0]), B6)]) == [13] and 10 + mv([[1, 3]], B6)[0] == 13
# Problem 8
W81, W82 = [[2, 0], [0, 2]], [[1, 1], [0, 1]]
assert mm(W82, W81) == [[2, 2], [0, 2]] and mv(W82, mv(W81, [1, 3])) == [8, 6] == mv(mm(W82, W81), [1, 3])
# Problem 10
assert 3072 * 768 == 2359296 and 3072 * 768 + 3072 == 2362368 and round(2362368 * 2 / 1e6, 1) == 4.7


# ---------------------------------------------------------------- drawing helpers
def mat(s: Svg, x, y, rows, cols, cw, ch, vals=None, *, blank=False, hi=None, tint=None, size=11, ink=NAVY,
        brackets=True, box_stroke=RULE):
    """A matrix with printed brackets. vals: rows x cols numbers (None = empty cell). blank: draw empty boxes.
    hi: {(i, j): (fill, stroke)} to highlight cells. tint: {(i, j): fill}."""
    if vals is not None and not isinstance(vals[0], (list, tuple)):
        vals = [[v] for v in vals]                       # a flat list is a column vector
    for i in range(rows):
        for j in range(cols):
            cx, cy = x + j * cw, y + i * ch
            if blank or (hi and (i, j) in hi):
                f, st = (hi or {}).get((i, j), ("#ffffff", box_stroke))
                s.rect(cx + 1.5, cy + 1.5, cw - 3, ch - 3, fill=f, stroke=st, sw=1.6 if (hi and (i, j) in hi) else 0.9, rx=2)
            if vals is not None and vals[i][j] is not None:
                s.text(cx + cw / 2, cy + ch / 2 + size * 0.36, num(vals[i][j]), size=size, weight=600, fill=ink,
                       anchor="middle")
    if brackets:
        w, h, t = cols * cw, rows * ch, 5
        s.path(f"M{fmt(x - 3 + t)},{fmt(y)} L{fmt(x - 3)},{fmt(y)} L{fmt(x - 3)},{fmt(y + h)} L{fmt(x - 3 + t)},{fmt(y + h)}",
               stroke=NAVY, w=1.3)
        s.path(f"M{fmt(x + w + 3 - t)},{fmt(y)} L{fmt(x + w + 3)},{fmt(y)} L{fmt(x + w + 3)},{fmt(y + h)} "
               f"L{fmt(x + w + 3 - t)},{fmt(y + h)}", stroke=NAVY, w=1.3)


def cells(s: Svg, x, y, rows, cols, c, fill=STEEL_T, stroke=STEEL_INK):
    for i in range(rows):
        for j in range(cols):
            s.rect(x + j * c, y + i * c, c, c, fill=fill, stroke=stroke, sw=0.9)


# ---------------------------------------------------------------- figure 1: the reference strip (Before you start)
def reference_strip(uid: str) -> str:
    """Prints in Before you start: 633px for 660 units (k = 0.959): labels of 9.8 units or more print at 7.1pt."""
    s = Svg(660, 116, uid, "Three reminders. The shape rule: the inner sizes of (m by k)(k by r) must match and the "
                           "outer sizes are the result. One entry of AB is row i of A dotted with column j of B. "
                           "In ABu the matrix next to u, B, acts first")
    # panel 1: the shape rule
    s.text(4, 12, "Shape rule", size=10.5, weight=700)
    s.text(4, 48, "(m × k)(k × r) = m × r", size=13, weight=700)
    # inner pair under the two k: gold bracket; outer m and r in navy
    s.path("M33,56 L33,62 L88,62 L88,56", stroke=GOLD_INK, w=1.6)
    s.text(60, 76, "inner: must match", size=10, weight=700, fill=GOLD_INK, anchor="middle")
    s.text(4, 96, "outer sizes are the result", size=10, fill=GREY, italic=True)
    # panel 2: row i · column j
    x0 = 232
    s.text(x0, 12, "Each entry is one dot product", size=10.5, weight=700)
    gy = 22
    mat(s, x0 + 6, gy + 18, 3, 3, 14, 14, blank=True, hi={(0, 0): (GOLD_T, GOLD_INK), (0, 1): (GOLD_T, GOLD_INK),
                                                           (0, 2): (GOLD_T, GOLD_INK)})
    mat(s, x0 + 96, gy, 3, 3, 14, 14, blank=True, hi={(0, 1): (GOLD_T, GOLD_INK), (1, 1): (GOLD_T, GOLD_INK),
                                                       (2, 1): (GOLD_T, GOLD_INK)})
    s.text(x0 + 27, gy + 76, "A: row i", size=9.8, fill=GOLD_INK, weight=700, anchor="middle")
    s.text(x0 + 117, gy + 76, "B: column j", size=9.8, fill=GOLD_INK, weight=700, anchor="middle")
    s.text(x0 + 148, gy + 50, "→", size=13, weight=700)
    s.text(x0 + 164, gy + 40, "entry (i, j)", size=10, weight=700)
    s.text(x0 + 164, gy + 53, "of AB", size=10, weight=700)
    # panel 3: ABu, B first
    x1 = 510
    s.text(x1, 12, "Order: ABu means B first", size=10.5, weight=700)
    for k, (t, col) in enumerate((("u", NAVY), ("B", GOLD_INK), ("A", STEEL_INK))):
        bx = x1 + k * 54
        s.rect(bx, 34, 34, 26, fill="#ffffff", stroke=col, sw=1.6, rx=4)
        s.text(bx + 17, 52, t, size=13, weight=700, fill=col, anchor="middle")
        if k < 2:
            s.line(bx + 36, 47, bx + 52, 47, stroke=GREY, w=1.3, arrow=True)
    s.text(x1, 78, "read it right to left:", size=10, fill=GREY, italic=True)
    s.text(x1, 91, "first B, then A", size=10, fill=GREY, italic=True)
    return s.render()


# ---------------------------------------------------------------- figure 2: the shape rule as boxes (Problem 1)
def shape_boxes(uid: str) -> str:
    """Prints at 6.4in (614px) for 640 units (k = 0.959): labels of 9.8 units or more print at 7.1pt.
    The done-for-you product (2x3)(3x4) = 2x4 drawn as cell grids."""
    s = Svg(640, 156, uid, "The shape rule drawn as boxes: A is 2 by 3, B is 3 by 4. The 3 columns of A and the 3 rows "
                           "of B match, so AB takes the outer sizes 2 by 4")
    c = 22
    ax, bx_, rx = 60, 232, 440
    top = 36
    # A: 2 x 3, vertically centred on B (3 rows)
    ay = top + c / 2
    cells(s, ax, ay, 2, 3, c)
    cells(s, bx_, top, 3, 4, c)
    cells(s, rx, ay, 2, 4, c, fill=GOLD_T, stroke=GOLD_INK)
    s.text(ax + 1.5 * c, 16, "A", size=12, weight=700, anchor="middle")
    s.text(bx_ + 2 * c, 16, "B", size=12, weight=700, anchor="middle")
    s.text(rx + 2 * c, 16, "AB", size=12, weight=700, anchor="middle")
    s.text((ax + 3 * c + bx_) / 2, ay + c + 5, "×", size=16, weight=700, anchor="middle")
    s.text((bx_ + 4 * c + rx) / 2, ay + c + 5, "=", size=16, weight=700, anchor="middle")
    # outer sizes, navy: rows of A, columns of B, then on the result
    s.text(ax - 8, ay + c + 4, "2", size=12, weight=700, anchor="end")
    s.text(rx - 8, ay + c + 4, "2", size=12, weight=700, anchor="end")
    s.text(rx + 4 * c + 8, ay + c + 4, "4", size=12, weight=700)
    s.text(bx_ + 4 * c + 8, top + 1.5 * c + 4, "4", size=12, weight=700)
    # inner sizes: gold brackets under A's 3 columns and beside B's 3 rows
    s.path(f"M{ax},{ay + 2 * c + 6} L{ax},{ay + 2 * c + 11} L{ax + 3 * c},{ay + 2 * c + 11} L{ax + 3 * c},{ay + 2 * c + 6}",
           stroke=GOLD_INK, w=1.8)
    s.text(ax + 1.5 * c, ay + 2 * c + 25, "3 columns", size=10, weight=700, fill=GOLD_INK, anchor="middle")
    s.path(f"M{bx_ - 6},{top} L{bx_ - 11},{top} L{bx_ - 11},{top + 3 * c} L{bx_ - 6},{top + 3 * c}", stroke=GOLD_INK, w=1.8)
    s.text(bx_ - 11, top + 3 * c + 14, "3 rows", size=10, weight=700, fill=GOLD_INK, anchor="end")
    s.text(bx_ - 56, top + 3 * c + 32, "3 = 3: match ✓", size=10.5, weight=700, fill=MINT_INK, anchor="middle")
    s.text(320, 152, "(m × k)(k × r) = m × r:  inner sizes match, outer sizes are the result", size=10.5, weight=700,
           anchor="middle")
    return s.render()


# ---------------------------------------------------------------- figure 3: scale the columns (Problem 2)
def scale_grid(uid: str, answer: bool = False) -> str:
    """Prints in the work area at 2.5in (240px) for 240 units (k = 1.0): labels of 9.6 units or more print at 7.1pt.
    Worksheet: columns of W printed from the origin, grid left blank to sketch 3c1 then 2c2. Answer: the sketch done."""
    s = Svg(240, 196, uid, "Grid from 0 to 7 across and 0 to 6 up. Column 1 of W, c1 = (2, 1), and column 2, "
                           "c2 = (0, 1), are drawn from the origin" + ("; the answer scales c1 by 3 to (6, 3), adds "
                           "2 c2 = (0, 2) tip to tail, and lands on (6, 5)" if answer else ". Sketch 3 c1, then add 2 c2"))
    u, ox, oy = 26.0, 24.0, 170.0

    def X(v):
        return ox + v * u

    def Y(v):
        return oy - v * u
    for t in range(8):
        s.line(X(t), Y(0), X(t), Y(6), stroke=RULE, w=0.7)
    for t in range(7):
        s.line(X(0), Y(t), X(7), Y(t), stroke=RULE, w=0.7)
    s.line(X(0), Y(0), X(7) + 6, Y(0), stroke=NAVY, w=1.2, arrow=True)
    s.line(X(0), Y(0), X(0), Y(6) - 6, stroke=NAVY, w=1.2, arrow=True)
    for t in range(8):
        s.text(X(t), Y(0) + 13, str(t), size=9.8, fill=GREY, anchor="middle")
    for t in range(1, 7):
        s.text(X(0) - 5, Y(t) + 3.5, str(t), size=9.8, fill=GREY, anchor="end")
    s.text(X(7) + 8, Y(0) + 4, "x", size=10, fill=GREY, italic=True)
    if answer:
        s.line(X(0), Y(0), X(6), Y(3), stroke=NAVY, w=2, dash="6 3", arrow=True)
        s.line(X(6), Y(3), X(6), Y(5), stroke=VIOLET_INK, w=2.2, arrow=True)
        s.line(X(0), Y(0), X(6), Y(5), stroke=GOLD_INK, w=2.8, arrow=True)
        s.text(X(3) + 6, Y(1.5) + 14, "3 c₁ = (6, 3)", size=10, weight=700, fill=NAVY)
        s.text(X(6) + 7, Y(4) - 2, "+ 2 c₂", size=10, weight=700, fill=VIOLET_INK)
        s.text(X(6) + 7, Y(4) + 11, "= (0, 2)", size=10, weight=700, fill=VIOLET_INK)
        s.text(X(3) - 4, Y(2.5) - 8, "Wu = (6, 5)", size=10.5, weight=700, fill=GOLD_INK, anchor="end")
    s.line(X(0), Y(0), X(C1[0]), Y(C1[1]), stroke=NAVY, w=2.4, arrow=True)
    s.line(X(0), Y(0), X(C2[0]), Y(C2[1]), stroke=VIOLET_INK, w=2.4, arrow=True)
    s.text(X(C1[0]) + 3, Y(C1[1]) + 14, "c₁", size=11, weight=700, fill=NAVY)
    s.text(X(C2[0]) + 5, Y(C2[1]) - 4, "c₂", size=11, weight=700, fill=VIOLET_INK)
    return s.render()


def scale_answer(uid: str) -> str:
    return scale_grid(uid, answer=True)


# ---------------------------------------------------------------- figure 4: the product by the grid (Problem 4)
def product_grid(uid: str, answer: bool = False) -> str:
    """Prints at 2.3in (221px) for 224 units (k = 0.99): labels of 9.6 units or more print at 7.1pt.
    A bottom-left, B top-right, AB bottom-right; entry (1, 1) and its row and column bands are gold."""
    s = Svg(224, 172, uid, "The product grid for A times B: A (2 by 3) bottom left, B (3 by 2) top right. The result "
                           "AB (2 by 2) bottom right; entry (1, 1) is highlighted with row 1 of A and column 1 of B in gold"
                           + (". Answer: AB = [[5, 2], [2, 4]]" if answer else ". Its four cells are blank"))
    c = 24
    bx, by = 104, 6
    ax, ay = 10, by + 3 * c + 10
    gold = (GOLD_T, GOLD_INK)
    # bands first (behind the numbers)
    s.rect(ax - 2, ay, 3 * c + 4, c, fill=GOLD_T, stroke=GOLD_INK, sw=0.9, rx=3, dash="3 2")
    s.rect(bx, by - 2, c, 3 * c + 4, fill=GOLD_T, stroke=GOLD_INK, sw=0.9, rx=3, dash="3 2")
    mat(s, ax, ay, 2, 3, c, c, A4, size=12)
    mat(s, bx, by, 3, 2, c, c, B4, size=12)
    mat(s, bx, ay, 2, 2, c, c, AB4 if answer else None, blank=not answer, hi={(0, 0): gold}, size=12)
    s.text(ax + 1.5 * c, ay - 7, "A", size=12, weight=700, anchor="middle")
    s.text(bx + 2 * c + 12, by + 1.5 * c + 4, "B", size=12, weight=700)
    s.text(bx + 2 * c + 12, ay + c + 4, "AB", size=12, weight=700)
    s.text(4, 155, "gold: row 1 of A · column 1 of B", size=9.8, weight=700, fill=GOLD_INK)
    s.text(4, 168, "→ entry (1, 1) of AB", size=9.8, weight=700, fill=GOLD_INK)
    return s.render()


def product_answer(uid: str) -> str:
    return product_grid(uid, answer=True)


# ---------------------------------------------------------------- figure 5: three blank 3 x 2 grids (Problem 6)
def three_grids(uid: str) -> str:
    """Prints full width in the work area at 6.4in (614px) for 640 units (k = 0.959): labels 9.8+ units print at 7.1pt.
    Blank 3 x 2 grids for W transposed, for U W transposed, and for U W transposed plus beta."""
    s = Svg(640, 90, uid, "Three blank grids with 3 rows and 2 columns to fill in: W transposed, then U times W "
                           "transposed, then U times W transposed plus beta added to every row")
    cw, ch = 58, 24
    for k, (lab, sub) in enumerate((("Wᵀ =", ""), ("U Wᵀ =", ""), ("U Wᵀ + β =", ""))):
        x = 74 + k * 208 + (14 if k == 2 else 0)
        s.text(x - 12, 8 + 1.5 * ch + 4, lab, size=12, weight=700, anchor="end")
        mat(s, x, 8, 3, 2, cw, ch, blank=True, size=12)
    return s.render()


# ---------------------------------------------------------------- figure 6 (summary): the toy layer on cat
def toy_layer(uid: str) -> str:
    """Prints in the summary's figure box at the full column width (645px) for 640 units (k = 1.0): labels of 9.4 units
    or more print at 7.1pt."""
    s = Svg(640, 97, uid, "The toy layer on cat: the column cat = (1, 1, 0), 3 numbers in, goes into W (2 by 3, rows "
                           "(1, 0, 0) and (0, 2, 1)) and gives Wu = (1, 2), row 1 dot cat = 1 and row 2 dot cat = 2. "
                           "Adding beta = (0, 1) gives h = (1, 3), 2 numbers out. Two layers, one matrix: W prime "
                           "times W is [1, 2, 1], which gives 3 on cat, the same as W prime on (1, 2)")
    ch = 17
    y0 = 18
    s.text(4, 11, "u = cat: 3 in", size=10, weight=700)
    mat(s, 12, y0, 3, 1, 26, ch, CAT, size=11.5)
    s.text(64, y0 + 1.5 * ch + 5, "→", size=14, weight=700)
    s.text(84, 11, "W  (2 × 3)", size=10, weight=700)
    mat(s, 86, y0 + ch / 2, 2, 3, 24, ch, W0, size=11.5, hi={(0, j): (GOLD_T, GOLD_INK) for j in range(3)})
    s.text(172, y0 + 1.5 * ch + 5, "=", size=14, weight=700)
    s.text(190, 11, "Wu", size=10, weight=700)
    mat(s, 192, y0 + ch / 2, 2, 1, 26, ch, WU0, size=11.5)
    # the two row-dot annotations, aligned with the rows of Wu
    s.text(232, y0 + ch / 2 + 13, "row 1 · cat = 1·1 + 0·1 + 0·0 = 1", size=10, weight=600)
    s.text(232, y0 + 1.5 * ch + 13, "row 2 · cat = 0·1 + 2·1 + 1·0 = 2", size=10, weight=600)
    s.text(440, y0 + 1.5 * ch + 5, "+", size=14, weight=700)
    s.text(456, 11, "β", size=10, weight=700)
    mat(s, 458, y0 + ch / 2, 2, 1, 26, ch, BETA0, size=11.5)
    s.text(504, y0 + 1.5 * ch + 5, "=", size=14, weight=700)
    s.text(522, 11, "h: 2 out", size=10, weight=700, fill=GOLD_INK)
    mat(s, 524, y0 + ch / 2, 2, 1, 26, ch, H0, size=12, ink=GOLD_INK, hi={(i, 0): (GOLD_T, GOLD_INK) for i in range(2)})
    # second strip: two layers, one matrix
    s.line(4, 74, 636, 74, stroke=RULE, w=1)
    s.text(4, 91, "Two layers, one matrix:  W′ = [1, 1] on (1, 2) gives 3;   W′W = [1, 2, 1] on cat gives 3 as well.",
           size=10.8, weight=700)
    return s.render()


# ---------------------------------------------------------------- figure 7 (summary, Rules card): the worked product
SAB = mm(SA, SB)


def summary_product(uid: str) -> str:
    """Prints at the foot of the summary's Rules card (about 3.25in = 312px): drawn at 312 units, 1 unit = 1px, labels
    9.8 units or more (7.4pt). The summary's worked product AB = [[2, 1], [0, 2]] on the product grid; entry (1, 1)
    and its row of A and column of B in gold, the dot product written beside it."""
    s = Svg(312, 132, uid, "The worked product on the grid: A = [[1, 0, 1], [0, 2, 0]] bottom left, B = [[1, 0], [0, 1], "
                           "[1, 1]] top right, AB = [[2, 1], [0, 2]] bottom right. Entry (1, 1) is row 1 of A dotted with "
                           "column 1 of B: 1·1 + 0·0 + 1·1 = 2")
    c = 21
    bx, by = 92, 4
    ax, ay = 14, by + 3 * c + 8
    gold = (GOLD_T, GOLD_INK)
    s.rect(ax - 2, ay, 3 * c + 4, c, fill=GOLD_T, stroke=GOLD_INK, sw=0.9, rx=3, dash="3 2")
    s.rect(bx, by - 2, c, 3 * c + 4, fill=GOLD_T, stroke=GOLD_INK, sw=0.9, rx=3, dash="3 2")
    mat(s, ax, ay, 2, 3, c, c, SA, size=11)
    mat(s, bx, by, 3, 2, c, c, SB, size=11)
    mat(s, bx, ay, 2, 2, c, c, SAB, hi={(0, 0): gold}, size=11)
    s.text(ax + 1.5 * c, ay - 6, "A", size=11, weight=700, anchor="middle")
    s.text(bx + 2 * c + 10, by + 1.5 * c + 4, "B", size=11, weight=700)
    s.text(bx + 2 * c + 10, ay + c + 4, "AB", size=11, weight=700)
    r1, c1 = SA[0], [row[0] for row in SB]
    terms = " + ".join(f"{a}·{b}" for a, b in zip(r1, c1))
    assert SAB[0][0] == sum(a * b for a, b in zip(r1, c1)) == 2
    tx = 172
    s.text(tx, ay + 2, "entry (1, 1) of AB:", size=10, weight=700, fill=GOLD_INK)
    s.text(tx, ay + 16, "row 1 of A · column 1 of B", size=9.8, fill=GOLD_INK)
    s.text(tx, ay + 32, f"= {terms} = {SAB[0][0]}", size=10.5, weight=700, fill=GOLD_INK)
    s.text(tx, 26, "(2 × 3)(3 × 2) = 2 × 2", size=10, weight=700)
    s.text(tx, 40, "inner 3 = 3, so it exists", size=9.8, fill=GREY, italic=True)
    return s.render()


FIGURES = {"reference-strip": reference_strip, "shape-boxes": shape_boxes, "scale-grid": scale_grid,
           "scale-answer": scale_answer, "product-grid": product_grid, "product-answer": product_answer,
           "three-grids": three_grids, "toy-layer": toy_layer,
           "summary-product": summary_product}

WORKSHEET = [
    Place("reference-strip", "before", "The three moves of this episode, in one strip."),
    Place("scale-answer", "answer:2", "Problem 2(b): 3 c₁, then + 2 c₂, lands on Wu.", width="3.0in"),
    Place("product-answer", "answer:4", "Problem 4: the grid filled in.", width="2.6in"),
]
SUMMARY = [
    Place("summary-product", "rules", ""),
    Place("toy-layer", "figure", ""),
]
PROCEDURE = [("Check the shapes", "inner sizes match"), ("One entry at a time", "(i, j) = row i · col j"),
             ("Fill every entry", "all m × r of them"), ("Add the bias", "layer: h = Wu + β")]
WORKSPACE = {
    1: [Fig("shape-boxes", width="6.4in", caption="The done-for-you product (a) drawn as boxes."),
        Template("(b) inner __ and __ → exists?  yes / no → shape __ × __\n"
                 "(c) inner __ and __ → exists?  yes / no → shape __ × __\n"
                 "(d) inner __ and __ → exists?  yes / no → shape __ × __"), Dots("XS")],
    2: [Template("(a) row 1 · u = __ ;  row 2 · u = __ ;  Wu = (__, __)"),
        Row(Fig("scale-grid", width="2.5in"),
            Template("(b) Sketch 3 c₁ on the grid, then add 2 c₂ tip to tail.\n3 × c₁ = (__, __)\n2 × c₂ = (__, __)\n"
                     "add: (__, __)\nDo the two ways agree?  yes / no")), Dots(0.35)],
    3: [Template("(a) W is __ × __ ;  u has __ numbers ;  the output has __ numbers\n"
                 "(b) row 1 · u = __ ;  row 2 · u = __ ;  Wu = (__, __) ;  h = (__, __)"), Dots("XS")],
    4: [Row(Fig("product-grid", width="2.3in"),
            Template("(1, 1) = __ + __ + __ = __\n(1, 2) = __ + __ + __ = __\n"
                     "(2, 1) = __ + __ + __ = __\n(2, 2) = __ + __ + __ = __\n(a) AB is __ × __\n(b) BA would be __ × __")),
        Dots(0.35)],
    5: [Ticks("(a) Guess first: SD and DS are", ["equal", "not equal"]),
        Row(Matrix("SD =", 2, 2), Matrix("DS =", 2, 2)),
        Row(Template("SD u = __ ;  acts first: __"), Template("DS u = __ ;  acts first: __")), Dots(0.35)],
    6: [Template("(a) shape of U Wᵀ: __ × __"),
        Fig("three-grids", width="6.4in"),
        Dots(0.35, "work: one row of U at a time")],
    7: [Row(Matrix("W′W =", 1, 3), Template("shape: __ × __")),
        Row(Template("(b) layer by layer:  Wu = (__, __) ;  W′(Wu) = __"), Template("single matrix:  (W′W)u = __")),
        Row(Template("(c) W′(Wu + β) = W′(__, __) = __"), Template("(W′W)u + W′β = __ + __ = __")), Dots(0.35)],
    8: [Row(Matrix("W₂W₁\u00a0=", 2, 2), Template("(b) W₁u = (__, __)\nW₂(W₁u) = (__, __)\n(W₂W₁)u = (__, __)")),
        Lines(3, "(c) What is wrong with the student’s claim, and what would make a second layer add power?")],
    9: [Template("(a) r₁ · r₂ = __ ;  ‖r₁‖ = __ ;  ‖r₂‖ = __\n(b) cos φ = __ ÷ (__ × __) = __ ;  lean the same way?  yes / no"),
        Dots("XS")],
    10: [Template("(a) W holds __ × __ = __ numbers\n(b) knobs = __ + __ = __\n(c) __ × 2 bytes = __ bytes ≈ __ MB"),
         Dots("XS")],
}
