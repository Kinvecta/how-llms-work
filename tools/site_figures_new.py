"""Site-only figures: drawn for the website's episode pages, not printed on the handouts.

An episode README places one with a marker comment on its own line:

    <!--fig new:ep06-NAME | Caption.-->

and tools/site_figures.inline_figures() looks "ep06-NAME" up in NEW_FIGURES at the end of this file: a dict from
"epNN-NAME" to a function fn(uid) -> svg string. Draw with the helpers of tools/handout-kit/figures/svgkit.py and in
the paper palette (navy text, white background, pale tints), exactly as the handout figures do: site_figures.recolour()
then turns every colour into its dark-theme value, and an unknown colour fails the build by name. Pass `uid` to
svgkit.Svg so marker ids stay unique when several figures sit on one page. Compute every number from the episode's own
formulas and assert it against the episode's text; use labels, shapes or dashes, never colour alone.

Size: a figure about 340 to 360 units wide must keep every label at 10 units or more (the site shrinks a figure to about
306 CSS px on a 390px phone and scrolls it sideways when a label would print under 8.5px; see site_figures.PHONE_W).

Episode 6 (the README's "Key ideas" and "Worked by hand" blocks). The kit's Episode 6 figures draw the worksheet's
numbers (the point (3, 2), 17 - 100 eta + 164 eta squared, probabilities 0.50 / 0.25 / 0.15 / 0.10); these three draw the
episode's own: the point (1, 1), 3 - 20 eta + 36 eta squared, Model A's 0.30 / 0.20 / 0.15 / 0.35.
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
    FLAME_T,
    GOLD,
    GOLD_INK,
    GREY,
    GREY_L,
    MINT_INK,
    MINT_T,
    NAVY,
    RULE,
    STEEL_INK,
    STEEL_T,
    Svg,
    esc,
    fmt,
    num,
)

WHITE = "#ffffff"


def halo_text(s: Svg, x, y, text, size=10.2, weight=400, fill=NAVY, anchor="start", italic=False, halo=3):
    """A label with a white halo (the figure's own background, so it reads over a line without hiding it)."""
    style = ' font-style="italic"' if italic else ""
    s.add(f'<text x="{fmt(x)}" y="{fmt(y)}" font-size="{size}" font-weight="{weight}" fill="{fill}" text-anchor="{anchor}"'
          f'{style} stroke="{WHITE}" stroke-width="{halo}" stroke-linejoin="round" paint-order="stroke">{esc(text)}</text>')


# ---------------------------------------------------------------- the episode's numbers (README, Worked by hand)
def f(z1, z2):
    return z1 * z1 + 2 * z2 * z2                      # the bowl


def grad(z1, z2):
    return 2 * z1, 4 * z2                             # one partial per knob, the other frozen


Z0 = (1, 1)
G = grad(*Z0)
GLEN = math.hypot(*G)
assert f(*Z0) == 3 and G == (2, 4) and round(GLEN, 2) == 4.47 and G[0] ** 2 + G[1] ** 2 == 20

MODEL_A = {"mat": 0.30, "floor": 0.20, "sofa": 0.15, "other": 0.35}   # Episode 4's toy distribution
TARGET = {"mat": 1, "floor": 0, "sofa": 0, "other": 0}               # mat is the observed word
SLOPE = {w: round(MODEL_A[w] - TARGET[w], 2) for w in MODEL_A}
assert abs(sum(MODEL_A.values()) - 1) < 1e-12
assert list(SLOPE.values()) == [-0.70, 0.20, 0.15, 0.35] and abs(sum(SLOPE.values())) < 1e-12
POS = [SLOPE["floor"], SLOPE["sofa"], SLOPE["other"]]
assert round(sum(POS), 2) == 0.70 == -SLOPE["mat"]


# ---------------------------------------------------------------- 1. freeze one knob
def freeze_one_knob(uid: str, stack: bool = False) -> str:
    """Key ideas: the bowl cut two ways through (1, 1). Same axes on both panels, so slope 4 looks twice as steep as 2.
    stack=True is the phone version: the two panels one above the other, each wider, so the labels print at 10px or more."""
    alt = ("The bowl f = z1 squared plus 2 z2 squared cut two ways through the point (z1, z2) = (1, 1), where f = 3, on the "
           "same scales. Left, z2 frozen at 1: the curve f = z1 squared plus 2 rises from 2 to 6 and its tangent at (1, 3) "
           "has slope 2, the partial derivative with respect to z1. Right, z1 frozen at 1: the curve f = 1 plus 2 z2 "
           "squared rises from 1 to 9 and its tangent has slope 4, twice as steep. Together they make the gradient (2, 4)")
    T, B, W = 32.0, 132.0, (190.0 if stack else 124.0)
    ux, uy = W / 2, (B - T) / 9                       # px per unit of z, px per unit of f (both panels)
    size = 10.6 if stack else 10.2
    width, height = (262, 402) if stack else (340, 224)
    s = Svg(width, height, uid, alt)

    def panel(x0, dy, title, fn, slope, axis, expect_ends, expect_tan, curve_label, slope_label):
        def X(z):
            return x0 + z * ux

        def Y(v):
            return dy + B - v * uy
        assert (fn(0), fn(2)) == expect_ends and fn(1) == 3
        t0, t1 = 0.4, 1.6
        tan = lambda z: 3 + slope * (z - 1)
        assert (round(tan(t0), 2), round(tan(t1), 2)) == expect_tan
        assert abs((fn(1 + 1e-6) - fn(1 - 1e-6)) / 2e-6 - slope) < 1e-6
        for v in (0, 3, 6, 9):
            s.line(x0, Y(v), x0 + W, Y(v), stroke=RULE, w=0.6)
            s.line(x0 - 3, Y(v), x0, Y(v), stroke=NAVY, w=1)
            s.text(x0 - 6, Y(v) + 3.6, str(v), size=10, fill=GREY, anchor="end")
        for z in (0, 1, 2):
            s.line(X(z), dy + T, X(z), dy + B, stroke=RULE, w=0.6)
            s.line(X(z), dy + B, X(z), dy + B + 3, stroke=NAVY, w=1)
            s.text(X(z), dy + B + 14, str(z), size=10, fill=GREY, anchor="middle")
        s.line(x0, dy + B, x0 + W + 4, dy + B, stroke=NAVY, w=1.2)
        s.line(x0, dy + B, x0, dy + T - 6, stroke=NAVY, w=1.2)
        s.text(x0 + W / 2, dy + B + 28, axis, size=10.4, weight=700, anchor="middle", italic=True)
        s.text(x0 + W / 2, dy + 15, title, size=10.4, weight=700, anchor="middle")
        s.text(x0, dy + T - 12, "f", size=10.4, weight=700, anchor="middle", italic=True)
        s.curve(fn, X, Y, 0, 2, n=60, stroke=NAVY, w=1.8)
        s.text(x0 + 8, dy + T + 12, curve_label, size=size, weight=600)
        s.line(X(t0), Y(tan(t0)), X(t1), Y(tan(t1)), stroke=FLAME_INK, w=1.8)
        s.text(x0 + W - 2, dy + B - 24, slope_label[0], size=size, weight=700, fill=FLAME_INK, anchor="end")
        s.text(x0 + W - 2, dy + B - 11, slope_label[1], size=size, weight=700, fill=FLAME_INK, anchor="end")
        s.circle(X(1), Y(3), 4.4, fill=GOLD, stroke=GOLD_INK, sw=1.5)

    x1, x2, dy2 = (40, 40, 172) if stack else (34, 204, 0)
    panel(x1, 0, "z₂ frozen at 1", lambda z: z * z + 2, 2, "z₁", (2, 6), (1.8, 4.2),
          "f = z₁² + 2", ("slope 2", "= ∂f/∂z₁"))
    panel(x2, dy2, "z₁ frozen at 1", lambda z: 1 + 2 * z * z, 4, "z₂", (1, 9), (0.6, 5.4),
          "f = 1 + 2z₂²", ("slope 4", "= ∂f/∂z₂"))
    # what the gold dot is: a point of the bowl, in (z₁, z₂), not a position on these plots
    ly = 356 if stack else 178
    s.circle(x1 + 4, ly - 4, 4.4, fill=GOLD, stroke=GOLD_INK, sw=1.5)
    s.text(x1 + 14, ly, "at (z₁, z₂) = (1, 1), f = 3", size=size, weight=700, fill=GOLD_INK)
    gy = ly + 20
    s.text(width / 2, gy, f"∇f = ({G[0]}, {G[1]})", size=12.4, weight=700, anchor="middle")
    s.text(width / 2, gy + 16, "one slope per knob, the others frozen", size=size, fill=GREY, anchor="middle")
    return s.render()


# ---------------------------------------------------------------- 2. softmax slopes
def softmax_slopes(uid: str, stack: bool = False) -> str:
    """Worked by hand, block 1: p, target and the slope p - target for Model A, and the check that the four add to zero.
    stack=True is the phone version: the "adds to zero" check sits under the slopes instead of beside them."""
    s = Svg(272 if stack else 360, 392 if stack else 254, uid,
            "For the four words mat, floor, sofa and other, Model A's probabilities are 0.30, 0.20, 0.15 and 0.35 and the "
            "target is 1, 0, 0 and 0. The slope of mat's surprisal with respect to each score is the probability minus "
            "the target: minus 0.70 for mat, plus 0.20, plus 0.15 and plus 0.35 for the others. The three positive "
            "slopes stack to 0.70, as deep as mat's is negative, so the four add to zero")
    words = list(MODEL_A)
    L = 34.0                                           # axis x
    GW = 54.0 if stack else 46.0                       # width of a word's slot
    bw = 22 if stack else 20                           # width of a bar
    # top row: probability and target, axis 0 to 1
    T1, B1 = 30.0, 88.0
    s.text(L, 13, "probability and target", size=10.4, weight=700)

    def Y1(v):
        return B1 - v * (B1 - T1)
    for t in (0, 0.5, 1):
        s.line(L, Y1(t), L + 4 * GW + 2, Y1(t), stroke=RULE, w=0.6)
        s.text(L - 5, Y1(t) + 3.6, num(t, 1) if t == 0.5 else str(int(t)), size=10.2, fill=GREY, anchor="end")
    s.line(L, B1, L + 4 * GW + 2, B1, stroke=NAVY, w=1.2)
    s.line(L, B1, L, T1 - 6, stroke=NAVY, w=1.2)
    for i, w in enumerate(words):
        x = L + 3 + i * GW
        p, t = MODEL_A[w], TARGET[w]
        s.rect(x, Y1(p), bw, B1 - Y1(p), fill=STEEL_T, stroke=STEEL_INK, sw=1)
        s.text(x + bw / 2, Y1(p) - 3.5, f"{p:.2f}", size=10.2, weight=700, anchor="middle")
        if t:
            s.rect(x + bw + 2, Y1(t), bw, B1 - Y1(t), fill=WHITE, stroke=NAVY, sw=1.6, dash="3 2")
        else:
            s.line(x + bw + 2, B1 - 0.8, x + 2 * bw + 2, B1 - 0.8, stroke=NAVY, w=1.8)
        s.text(x + bw + 2 + bw / 2, Y1(t) - 3.5, str(t), size=10.2, weight=700, anchor="middle", fill=GREY)
        s.text(x + bw + 1, B1 + 14, w, size=10.2, weight=700, anchor="middle")
    lx = 150 if stack else 236
    s.rect(lx, 22, 14, 11, fill=STEEL_T, stroke=STEEL_INK, sw=1)
    s.text(lx + 19, 31, "probability p", size=10.2, weight=600)
    s.rect(lx, 40, 14, 11, fill=WHITE, stroke=NAVY, sw=1.6, dash="3 2")
    s.text(lx + 19, 49, "target", size=10.2, weight=600)

    # bottom row: slope = p - target, zero line, scale -0.8 to +0.4
    y0, k = 172.0, 68.0                                # zero line, px per unit of slope

    def Y2(v):
        return y0 - v * k
    s.text(L, 120, "slope = p − target", size=10.4, weight=700)
    s.line(L, Y2(0.4), L, Y2(-0.8), stroke=NAVY, w=1.2)
    s.line(L, y0, L + 4 * GW + 2, y0, stroke=NAVY, w=1.2)
    s.text(L - 5, y0 + 3.6, "0", size=10.2, fill=GREY, anchor="end")
    for i, w in enumerate(words):
        v = SLOPE[w]
        x = L + 11 + i * GW + (3 if stack else 0)
        up = v > 0
        top = Y2(v) if up else y0
        s.rect(x, top, 24, abs(v) * k, fill=MINT_T if up else FLAME_T, stroke=MINT_INK if up else FLAME_INK, sw=1.4)
        label = ("+" if up else "−") + f"{abs(v):.2f}"
        s.text(x + 12, Y2(v) - 4 if up else Y2(v) + 12, label, size=10.2, weight=700,
               fill=MINT_INK if up else FLAME_INK, anchor="middle")
        s.text(x + 12, 246, w, size=10.2, weight=700, anchor="middle")

    # the check: the three positive slopes stacked, as deep as mat's is negative
    if stack:
        cx0, dy = 34.0, 160.0                          # under the slopes, same left edge
        yc = y0 + dy
    else:
        cx0, dy = 234.0, 0.0
        yc = y0
    s.text(cx0, 120 + dy, "adds to zero", size=10.4, weight=700)
    s.line(cx0 - 4, yc, cx0 + (200 if stack else 122), yc, stroke=NAVY, w=1.2)
    y = yc
    for w in ("other", "sofa", "floor"):               # biggest at the bottom
        h = SLOPE[w] * k
        s.rect(cx0 + 2, y - h, 18, h, fill=MINT_T, stroke=MINT_INK, sw=1.2)
        s.text(cx0 + 25, y - h / 2 + 3.6, f"{w} +{SLOPE[w]:.2f}", size=10.2, weight=600, fill=MINT_INK)
        y -= h
    assert abs((yc - y) / k - 0.70) < 1e-9
    mx = cx0 + 108 if stack else 334
    s.rect(mx, yc, 18, 0.70 * k, fill=FLAME_T, stroke=FLAME_INK, sw=1.4)
    s.text(mx + 9, yc - 5, "mat", size=10.2, weight=700, anchor="middle")
    s.text(mx + 9, yc + 0.70 * k + 12, "−0.70", size=10.2, weight=700, fill=FLAME_INK, anchor="middle")
    if stack:                                          # the sums to the right of the mat bar, as there is room
        tx = mx + 30
        s.text(tx, yc + 14, "0.20 + 0.15", size=10.2)
        s.text(tx, yc + 27, "+ 0.35 = 0.70", size=10.2)
        s.text(tx, yc + 46, "sum = 0", size=11.4, weight=700)
    else:
        s.text(cx0, 198, "0.20 + 0.15 + 0.35", size=10.2)
        s.text(cx0, 211, "= 0.70", size=10.2)
        s.text(cx0, 232, "sum = 0", size=11.4, weight=700)
    return s.render()


# ---------------------------------------------------------------- 3. directional slopes
def directional_slopes(uid: str, stack: bool = False) -> str:
    """Worked by hand, block 2: the gradient is square to the contour, and a slope is the shadow of the gradient.
    stack=True is the phone version: the two panels one above the other, drawn larger, so the labels print at 10px or more."""
    W, H = (276, 462) if stack else (392, 210)
    s = Svg(W, H, uid,
            "Two views of the bowl f = z1 squared plus 2 z2 squared at the point (1, 1), where the gradient is (2, 4). "
            "Left, from above: the contours f = 1, 3 and 6 around the bottom (0, 0), with the gradient drawn at one fifth "
            "size and square to the contour f = 3. Right: the slope in a unit direction is the shadow of the gradient on "
            "that direction, 2 along (1, 0), 4 along (0, 1) and the full length 4.47 along the gradient itself, at angles "
            "of 63.4 and 26.6 degrees to the gradient")
    sz = 10.6 if stack else 10.2
    # ---- numbers
    ux = G[0] / GLEN, G[1] / GLEN
    shadows = {"(1, 0)": G[0], "(0, 1)": G[1], "(2, 4)/√20": G[0] * ux[0] + G[1] * ux[1]}
    assert [round(v, 2) for v in shadows.values()] == [2, 4, 4.47]
    phi1, phi2 = math.degrees(math.acos(G[0] / GLEN)), math.degrees(math.acos(G[1] / GLEN))
    assert (round(phi1, 1), round(phi2, 1)) == (63.4, 26.6) and abs(phi1 + phi2 - 90) < 1e-9
    assert (round(ux[0], 3), round(ux[1], 3)) == (0.447, 0.894)
    tangent = (-G[1], G[0])
    assert tangent[0] * G[0] + tangent[1] * G[1] == 0 and tangent == (-4, 2)         # contour tangent, square to ∇f
    semi = {c: (math.sqrt(c), math.sqrt(c / 2)) for c in (1, 3, 6)}
    assert [(round(a, 2), round(b, 2)) for a, b in semi.values()] == [(1.0, 0.71), (1.73, 1.22), (2.45, 1.73)]
    assert abs(Z0[0] ** 2 / semi[3][0] ** 2 + Z0[1] ** 2 / semi[3][1] ** 2 - 1) < 1e-12   # (1, 1) is on f = 3

    # ---- left: the bowl from above
    u, cx, cy = (33.0, 102.0, 98.0) if stack else (26.0, 80.0, 100.0)

    def P(z1, z2):
        return cx + z1 * u, cy - z2 * u
    s.text(4, 14, "the bowl from above", size=10.4, weight=700)
    for c, (a, b) in semi.items():
        gold = c == 3
        s.add(f'<ellipse cx="{fmt(cx)}" cy="{fmt(cy)}" rx="{fmt(a * u)}" ry="{fmt(b * u)}" fill="none" '
              f'stroke="{GOLD_INK if gold else GREY_L}" stroke-width="{1.9 if gold else 1}"/>')
    bx, by = P(0, 0)
    s.line(bx - 4, by - 4, bx + 4, by + 4, stroke=NAVY, w=1.8)
    s.line(bx - 4, by + 4, bx + 4, by - 4, stroke=NAVY, w=1.8)
    px, py = P(*Z0)
    gx, gy = P(Z0[0] + G[0] / 5, Z0[1] + G[1] / 5)                                   # drawn at one fifth size
    s.line(px, py, gx, gy, stroke=FLAME_INK, w=2.2, arrow=True)
    t = (tangent[0] / math.hypot(*tangent), -tangent[1] / math.hypot(*tangent))      # unit tangent, screen axes
    n = (G[0] / GLEN, -G[1] / GLEN)                                                  # unit gradient, screen axes
    assert abs(t[0] * n[0] + t[1] * n[1]) < 1e-12
    s.line(px - 24 * t[0], py - 24 * t[1], px + 26 * t[0], py + 26 * t[1], stroke=GOLD_INK, w=1.9)
    r = 7.0
    s.path(f"M{fmt(px + r * t[0])},{fmt(py + r * t[1])} L{fmt(px + r * (t[0] + n[0]))},{fmt(py + r * (t[1] + n[1]))} "
           f"L{fmt(px + r * n[0])},{fmt(py + r * n[1])}", stroke=NAVY, w=1.1)
    s.circle(px, py, 4.6, fill=GOLD, stroke=GOLD_INK, sw=1.5)
    halo_text(s, gx + 6, gy - 1, "∇f at (1, 1)", size=sz, weight=700, fill=FLAME_INK)
    halo_text(s, gx + 6, gy + 12, "(drawn ⅕ size)", size=sz, weight=600, fill=FLAME_INK)
    # the contour labels sit on their own lines (a white halo opens the line under the text), one under another at the lower right
    for c, deg in ((1, -30), (3, -47), (6, -62)):
        a, b = semi[c]
        lx, ly = cx + a * u * math.cos(math.radians(deg)), cy - b * u * math.sin(math.radians(deg))
        halo_text(s, lx, ly + 3.6, f"f = {c}", size=sz, weight=700, fill=GOLD_INK if c == 3 else NAVY, anchor="middle",
                  halo=7)
    ny = cy + 1.73 * u + 26
    s.text(4, ny, "× marks the bottom, (0, 0)", size=sz, fill=GREY)
    s.text(4, ny + 13, "∇f is square to the", size=sz, fill=GREY)
    s.text(4, ny + 26, "contour line", size=sz, fill=GREY)

    # ---- right: slope = shadow of ∇f
    v, ox, oy = (27.0, 76.0, 382.0) if stack else (21.0, 226.0, 140.0)
    m = v / 21.0                                                                     # the drawing's own scale, 1 on the wide page

    def Q(z1, z2):
        return ox + z1 * v, oy - z2 * v
    tx0 = 4 if stack else 188
    s.text(tx0, (242 if stack else 14), "slope = shadow of ∇f", size=10.4, weight=700)
    for k in range(5):
        s.line(*Q(k, 0), *Q(k, 4.5), stroke=RULE, w=0.6)
        s.line(*Q(0, k), *Q(4.5, k), stroke=RULE, w=0.6)
    s.line(*Q(0, 0), *Q(4.6, 0), stroke=NAVY, w=1.2)
    s.line(*Q(0, 0), *Q(0, 4.6), stroke=NAVY, w=1.2)
    s.text(Q(4.5, 0)[0] + 5, oy + 4, "z₁", size=10.4, weight=700, italic=True)
    s.text(ox + 6, Q(0, 4.6)[1] + 4, "z₂", size=10.4, weight=700, italic=True)
    tip = Q(*G)
    feet = {"(1, 0)": Q(G[0], 0), "(0, 1)": Q(0, G[1]), "(2, 4)/√20": tip}
    for name, (ex, ey) in feet.items():                      # the shadows: thick bands from O to each foot
        s.add(f'<line x1="{fmt(ox)}" y1="{fmt(oy)}" x2="{fmt(ex)}" y2="{fmt(ey)}" stroke="{STEEL_INK}" stroke-width="6" '
              f'stroke-linecap="butt" opacity="0.35"/>')
    for name in ("(1, 0)", "(0, 1)"):                        # dashed perpendiculars from the tip to the two feet
        s.line(*tip, *feet[name], stroke=GREY, w=1.1, dash="4 3")
    s.line(ox, oy, ox + v, oy, stroke=STEEL_INK, w=1.8, arrow=True)       # the two unit arrows
    s.line(ox, oy, ox, oy - v, stroke=STEEL_INK, w=1.8, arrow=True)
    s.line(ox, oy, *tip, stroke=FLAME_INK, w=2.2, arrow=True)
    r1, r2 = 64 * m, 78 * m
    for r_, a0, a1 in ((r1, 0.0, phi1), (r2, phi1, 90.0)):               # the two angles at O
        pts = [(ox + r_ * math.cos(math.radians(a0 + (a1 - a0) * i / 20)), oy - r_ * math.sin(math.radians(a0 + (a1 - a0) * i / 20)))
               for i in range(21)]
        s.path(s.polyline_points(pts), stroke=NAVY, w=1.2)
    for r_, deg, val in ((r1, 14, phi1), (r2, 76, phi2)):                # the angle's value sits on its own arc
        halo_text(s, ox + r_ * math.cos(math.radians(deg)), oy - r_ * math.sin(math.radians(deg)) + 3.6, f"{val:.1f}°",
                  size=sz, weight=700, anchor="middle")
    halo_text(s, tip[0] + 8, tip[1] + 4, f"∇f = ({G[0]}, {G[1]})", size=sz, weight=700, fill=FLAME_INK)
    halo_text(s, tip[0] + 8, tip[1] + 17, f"length {GLEN:.2f}", size=sz, weight=700, fill=FLAME_INK)
    # the steepest direction's label, outside both arcs, with a leader to the gradient's own shadow
    lx, ly = ox + 84 * m * math.cos(math.radians(26)) + 4, oy - 84 * m * math.sin(math.radians(26))
    hx, hy = ox + 74 * m * n[0], oy + 74 * m * n[1]
    s.line(lx - 3, ly - 4, hx, hy, stroke=STEEL_INK, w=0.9)
    halo_text(s, lx, ly + 3.6, "(2, 4)/√20:", size=sz, weight=600, fill=STEEL_INK)
    halo_text(s, lx, ly + 3.6 + 13, f"{shadows['(2, 4)/√20']:.2f}, steepest", size=sz, weight=700, fill=STEEL_INK)
    halo_text(s, Q(1, 0)[0], oy + 15, f"(1, 0): slope {shadows['(1, 0)']:.0f}", size=sz, weight=700, fill=STEEL_INK, anchor="middle")
    halo_text(s, ox - 7, Q(0, 2)[1] - 2, "(0, 1):", size=sz, weight=600, fill=STEEL_INK, anchor="end")
    halo_text(s, ox - 7, Q(0, 2)[1] + 11, f"slope {shadows['(0, 1)']:.0f}", size=sz, weight=700, fill=STEEL_INK, anchor="end")
    s.text(tx0, oy + (40 if stack else 42), "φ = the angle between ∇f", size=sz, fill=GREY)
    s.text(tx0, oy + (53 if stack else 55), "and each unit direction", size=sz, fill=GREY)
    return s.render()


NEW_FIGURES: dict[str, Callable[..., str]] = {
    "ep06-freeze-one-knob": freeze_one_knob,
    "ep06-softmax-slopes": softmax_slopes,
    "ep06-directional-slopes": directional_slopes,
}
# The phone versions: the same drawing with the panels stacked one above the other (and drawn larger), so that every
# label prints at 10px or more on a 390px phone. site_figures.figure() puts both in the page and CSS shows one.
NEW_STACKED: dict[str, Callable[[str], str]] = {name: (lambda uid, fn=fn: fn(uid, True)) for name, fn in NEW_FIGURES.items()}

# Other episodes keep their site-only figures in their own module, tools/site_figures_new_epNN.py, each defining
# NEW_FIGURES (and optionally NEW_STACKED for figures with a phone version) the same way; they are merged in here, so
# one episode's figures can be added without touching another's.
def _merge_episode_modules() -> None:
    import importlib
    here = Path(__file__).resolve().parent
    for path in sorted(here.glob("site_figures_new_ep[0-9][0-9].py")):
        mod = importlib.import_module(path.stem)
        for name, fn in getattr(mod, "NEW_FIGURES", {}).items():
            if name in NEW_FIGURES:
                raise ValueError(f"{path.name}: site figure {name!r} is defined twice")
            NEW_FIGURES[name] = fn
        NEW_STACKED.update(getattr(mod, "NEW_STACKED", {}))


_merge_episode_modules()
