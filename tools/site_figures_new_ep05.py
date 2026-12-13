"""Site-only figures for Episode 5 (Derivatives and the Chain Rule), drawn for the episode page, not printed on the handouts.

The README places one with a marker comment on its own line:

    <!--fig new:ep05-NAME | Caption.-->

tools/site_figures_new.py merges NEW_FIGURES and NEW_STACKED from this module (see its docstring for the rules).

Why new figures: the kit's Episode 5 figures (tools/handout-kit/figures/ep05/handout.py) draw the worksheet's numbers
(z = 4, p = 0.50, the chains of Problems 4 to 6, a tangent drawn in a figure whose alt text says "above" where the line
is below the curve). These four draw the episode's own: z = 3 and the steps 1, 0.1, 0.01; the tiny chain g(z) = 3z,
f(u) = u^2 at z = 1; and mat's chain at p = 0.30 with R = 0.70. Every number is computed from the episode's formulas and
asserted against the README's text (and again, from first principles, in /home/claude/rollout/ep05/numbers.py).

Size: a single-panel figure here is 300 to 310 units wide and every label is 10.2 units or more, so on a 390px phone
(306 CSS px for a figure in a section card) it prints at 10px or more. The two-panel figures have a stacked phone version.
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
    GOLD_T,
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
    """A label with a white halo (the figure's own background), so it reads over a line without hiding it.
    (Local copy: importing it from site_figures_new would be circular, that module imports this one.)"""
    style = ' font-style="italic"' if italic else ""
    s.add(f'<text x="{fmt(x)}" y="{fmt(y)}" font-size="{size}" font-weight="{weight}" fill="{fill}" text-anchor="{anchor}"'
          f'{style} stroke="{WHITE}" stroke-width="{halo}" stroke-linejoin="round" paint-order="stroke">{esc(text)}</text>')


# ---------------------------------------------------------------- the episode's numbers (README, Worked by hand)
def sq(z):
    return z * z


def secant(f, z, step):
    return (f(z + step) - f(z)) / step


STEPS = (1, 0.1, 0.01)
SECANTS = [round(secant(sq, 3, h), 6) for h in STEPS]
assert SECANTS == [7, 6.1, 6.01] and 2 * 3 == 6
assert [round(s - 6, 6) for s in SECANTS] == list(STEPS)                      # each slope is 6 plus its step
assert sq(4) - sq(3) == 7 and round(sq(3.1) - sq(3), 6) == 0.61 and round(sq(3.01) - sq(3), 6) == 0.0601

# the square grown from 3 by a step h: old square + two strips + one corner
for h in (1, 0.1):
    strips, corner = 2 * 3 * h, h * h
    assert abs(sq(3 + h) - (sq(3) + strips + corner)) < 1e-12
assert (2 * 3 * 1, 1 * 1) == (6, 1) and sq(4) == 16
assert round(2 * 3 * 0.1, 6) == 0.6 and round(0.1 * 0.1, 6) == 0.01

# the tiny chain: g(z) = 3z, f(u) = u^2, z = 1
Z_T, G_T, F_T = 1, 3 * 1, (3 * 1) ** 2
INNER_T, OUTER_T = 3, 2 * G_T
assert (G_T, F_T, INNER_T, OUTER_T, OUTER_T * INNER_T) == (3, 9, 3, 6, 18)
assert 18 * Z_T == 18                                                       # the long way: 9 z^2 has slope 18 z

# mat's chain: z -> p = e^z / (e^z + R) -> S = -ln p, with R = 0.70 held fixed, starting at z = ln 0.30
R = 0.70
P0 = 0.30
Z0 = math.log(P0)
assert abs(R - (0.20 + 0.15 + 0.35)) < 1e-12


def prob(z):
    return math.exp(z) / (math.exp(z) + R)


def surprisal(z):
    return -math.log(prob(z))


INNER_S = R * math.exp(Z0) / (math.exp(Z0) + R) ** 2          # quotient rule
OUTER_S = -1 / P0
assert abs(prob(Z0) - P0) < 1e-12 and round(surprisal(Z0), 3) == 1.204
assert round(INNER_S, 2) == 0.21 == round(P0 * (1 - P0), 2) and round(OUTER_S, 2) == -3.33
assert round(OUTER_S * INNER_S, 2) == -0.70 == round(-(1 - P0), 2)
SLOPE_S = -(1 - P0)
assert abs((surprisal(Z0 + 1e-6) - surprisal(Z0 - 1e-6)) / 2e-6 - SLOPE_S) < 1e-6   # checked with numbers

# the nudge and the step (README, Math Lab table, last two rows)
NUDGE = {
    0.1: {"p": 0.321, "s": 1.135, "pred": 0.070, "real": 0.069},
    1.0: {"p": 0.538, "s": 0.620, "pred": 0.70, "real": 0.584},
}
for dz, row in NUDGE.items():
    assert round(prob(Z0 + dz), 3) == row["p"] and round(surprisal(Z0 + dz), 3) == row["s"]
    assert round(-SLOPE_S * dz, 3) == row["pred"] and round(surprisal(Z0) - surprisal(Z0 + dz), 3) == row["real"]
assert round(surprisal(Z0), 3) == 1.204


def panel_frame(s, x0, B, T, W, X, Y, xt, yt, xfmt, yfmt, size=10):
    """Light grid, ticks and two axes for a plot panel."""
    for v in yt:
        s.line(x0, Y(v), x0 + W, Y(v), stroke=RULE, w=0.6)
        s.line(x0 - 3, Y(v), x0, Y(v), stroke=NAVY, w=1)
        s.text(x0 - 6, Y(v) + 3.6, yfmt(v), size=size, fill=GREY, anchor="end")
    for v in xt:
        s.line(X(v), B, X(v), B + 3, stroke=NAVY, w=1)
        s.text(X(v), B + 14, xfmt(v), size=size, fill=GREY, anchor="middle")
    s.line(x0, B, x0 + W + 4, B, stroke=NAVY, w=1.2)
    s.line(x0, B, x0, T - 6, stroke=NAVY, w=1.2)


# ---------------------------------------------------------------- 1. two chains, slopes on the arrows
def chain_links(uid: str, stack: bool = False) -> str:
    """Key ideas: the whole episode in two chains. Each arrow carries its slope; the slopes multiply."""
    W, H = 308.0, 214.0
    s = Svg(W, H, uid,
            "Two chains of two links, each arrow carrying its slope, and the slopes multiply. Top, the tiny chain at z = 1: "
            "z = 1 goes to g = 3z = 3 with slope 3, then to f = u squared = 9 with slope 6, and 6 times 3 is 18. Bottom, "
            "mat's chain: the score z = ln 0.30 goes to the probability p = 0.30 with slope 0.21, then to the surprisal "
            "1.204 with slope minus 3.33, and minus 3.33 times 0.21 is minus 0.70")
    nw, nh, gap = 66.0, 42.0, 48.0
    x0 = (W - (3 * nw + 2 * gap)) / 2

    def row(y, title, nodes, links, result, foot):
        s.text(x0, y + 11, title, size=10.4, weight=700)
        ny = y + 22
        for i, (cap, val) in enumerate(nodes):
            x = x0 + i * (nw + gap)
            s.rect(x, ny, nw, nh, fill=STEEL_T if i < 2 else GOLD_T, stroke=STEEL_INK if i < 2 else GOLD_INK, sw=1.3, rx=5)
            s.text(x + nw / 2, ny + 15, cap, size=10.2, fill=GREY, anchor="middle")
            s.text(x + nw / 2, ny + 32, val, size=10.4, weight=700, anchor="middle")
        for i, (lab, val) in enumerate(links):
            xa = x0 + i * (nw + gap) + nw
            ym = ny + nh / 2
            s.line(xa + 3, ym, xa + gap - 3, ym, stroke=FLAME_INK, w=1.8, arrow=True)
            s.text(xa + gap / 2, ym - 19, lab, size=10.2, fill=GREY, anchor="middle")
            s.text(xa + gap / 2, ym - 7, val, size=10.4, weight=700, fill=FLAME_INK, anchor="middle")
        s.text(W / 2, ny + nh + 17, result, size=11, weight=700, anchor="middle")
        s.text(W / 2, ny + nh + 30, foot, size=10.2, fill=GREY, anchor="middle")

    row(0, "the tiny chain, at z = 1",
        [("input z", f"{Z_T}"), ("g = 3z", f"g = {G_T}"), ("f = u²", f"f = {F_T}")],
        [("slope", f"{INNER_T}"), ("slope", f"{OUTER_T}")],
        f"{OUTER_T} × {INNER_T} = {OUTER_T * INNER_T}", "outer slope × inner slope")
    row(108, "mat's chain, at p = 0.30",
        [("score z", "ln 0.30"), ("probability", f"p = {P0:.2f}"), ("surprisal", f"S = {surprisal(Z0):.3f}")],
        [("slope", f"{INNER_S:.2f}"), ("slope", "\u2212" + f"{abs(OUTER_S):.2f}")],
        f"({num(OUTER_S, 2)}) × {INNER_S:.2f} = \u2212{abs(OUTER_S * INNER_S):.2f}", "outer slope × inner slope")
    return s.render()


# ---------------------------------------------------------------- 2. secants close in on the tangent
def secants_close_in(uid: str, stack: bool = False) -> str:
    """Worked by hand, block 1: z^2 at z = 3. Left, the curve with the step-1 secant and the tangent; right, the three
    secant slopes closing in on 6. stack=True is the phone version: the two panels one above the other, drawn larger."""
    alt = ("Two views of the slow slope of z squared at z = 3. Left: the curve with its tangent at z = 3, slope 6, and the "
           "secant from z = 3 to z = 4, which rises 7 over a run of 1 and leans steeper; the secants for steps 0.1 and 0.01 "
           "lie on the tangent at this scale. Right: the three secant slopes, 7, 6.1 and 6.01, close in on 6, each above "
           "it by exactly its step")
    size = 10.4 if stack else 10.2
    W, H = (276, 452) if stack else (352, 240)
    s = Svg(W, H, uid, alt)

    # ---- left: the curve
    lx0, lw = (36.0, 228.0) if stack else (30.0, 140.0)
    T, B = 30.0, (172.0 if stack else 150.0)
    z_lo, z_hi, f_lo, f_hi = 2.6, 4.35, 6.0, 18.0

    def X(z):
        return lx0 + (z - z_lo) / (z_hi - z_lo) * lw

    def Y(v):
        return B - (v - f_lo) / (f_hi - f_lo) * (B - T)
    panel_frame(s, lx0, B, T, lw, X, Y, (3, 4), (9, 16), str, str, size=10)
    s.text(lx0 + lw / 2, 14, "z² near z = 3", size=10.4, weight=700, anchor="middle")
    s.text(lx0 + lw + 6, B + 4, "z", size=10.4, weight=700, italic=True)
    s.text(lx0 + 8, T - 8, "f", size=10.4, weight=700, italic=True)
    s.curve(sq, X, Y, z_lo, z_hi, n=70, stroke=NAVY, w=1.9)
    tan = lambda z: 9 + 6 * (z - 3)
    s.line(X(2.65), Y(tan(2.65)), X(4.3), Y(tan(4.3)), stroke=STEEL_INK, w=1.5)
    s.line(X(3), Y(9), X(4), Y(16), stroke=FLAME_INK, w=1.9, dash="5 3")
    s.line(X(3), Y(9), X(4), Y(9), stroke=GREY, w=1)                          # the run
    s.line(X(4), Y(9), X(4), Y(16), stroke=GREY, w=1)                         # the rise
    s.circle(X(4), Y(16), 3.8, fill=WHITE, stroke=FLAME_INK, sw=1.6)
    s.circle(X(3), Y(9), 4.6, fill=GOLD, stroke=GOLD_INK, sw=1.5)
    halo_text(s, X(3.5), Y(9) + 13, "run 1", size=size, fill=GREY, anchor="middle")
    halo_text(s, X(4) + 5, Y(12.5) + 3.6, "rise 7", size=size, fill=GREY)
    ly = B + 26
    s.line(lx0, ly - 4, lx0 + 16, ly - 4, stroke=FLAME_INK, w=1.9, dash="5 3")
    s.text(lx0 + 21, ly, "step 1: slope 7", size=size, weight=700, fill=FLAME_INK)
    s.line(lx0, ly + 13, lx0 + 16, ly + 13, stroke=STEEL_INK, w=1.5)
    s.text(lx0 + 21, ly + 17, "tangent: slope 6", size=size, weight=700, fill=STEEL_INK)
    s.text(lx0, ly + 34, "steps 0.1 and 0.01 lie" if not stack else "steps 0.1 and 0.01 lie on the tangent here", size=size, fill=GREY, italic=True)
    if not stack:
        s.text(lx0, ly + 47, "on the tangent here", size=size, fill=GREY, italic=True)

    # ---- right: the slopes close in on 6
    if stack:
        ry0, rx0, rw, rh = 280.0, 78.0, 176.0, 120.0
    else:
        ry0, rx0, rw, rh = 14.0, 232.0, 112.0, 124.0
    s.text(rx0 - (50 if stack else 40) + (rw + (50 if stack else 40)) / 2, ry0, "the slopes you measure", size=10.4, weight=700,
           anchor="middle")
    lo, hi = 5.9, 7.2

    def XS(v):
        return rx0 + (v - lo) / (hi - lo) * rw
    top = ry0 + 14
    rows = [(top + (i + 0.5) * rh / 3) for i in range(3)]
    s.line(XS(6), top - 2, XS(6), top + rh + 4, stroke=STEEL_INK, w=1.6)
    for h, val, y in zip(STEPS, SECANTS, rows):
        s.text(rx0 - 6, y + 3.6, f"step {num(h, 2)}", size=size, anchor="end")
        s.line(XS(6), y, XS(val), y, stroke=GREY_L, w=1.2, dash="3 2")
        s.circle(XS(val), y, 4.2, fill=WHITE, stroke=FLAME_INK, sw=1.5)
        lab = f"{num(val, 2)} = 6 + {num(h, 2)}"
        if val > 6.5:                                  # the long bar: label on the left of its dot, over the dashes
            halo_text(s, XS(val) - 7, y - 7, lab, size=size, weight=700, anchor="end")
        else:
            halo_text(s, XS(val) + 8, y + 3.6, lab, size=size, weight=700)
    s.text(XS(6), top + rh + 17, "6", size=10.4, weight=700, fill=STEEL_INK, anchor="middle")
    s.text(XS(6) + 8, top + rh + 17, "← the power rule", size=size, fill=STEEL_INK)
    return s.render()


# ---------------------------------------------------------------- 3. the square that grows
def square_grows(uid: str, stack: bool = False) -> str:
    """Worked by hand, block 2: (z + h)^2 = z^2 + 2zh + h^2 as area, for z = 3 and the steps 1 and 0.1, to one scale.
    stack=True is the phone version: the two squares one above the other."""
    alt = ("Why the secant slope of z squared at z = 3 is 6 plus the step. A square of side 3 (area 9) grows by a step Δ "
           "into a square of side 3 + Δ. The new area is the old square, plus two strips of 3 times Δ each, plus a corner "
           "of Δ times Δ. For Δ = 1 the change is 3 + 3 + 1 = 7, so the slope is 7, which is 6 plus 1. For Δ = 0.1 the "
           "change is 0.3 + 0.3 + 0.01 = 0.61, so the slope is 6.1, which is 6 plus 0.1")
    size = 10.4 if stack else 10.2
    u = 27.0 if stack else 25.0                       # units per unit of z, both panels
    W, H = (276, 392) if stack else (344, 186)
    s = Svg(W, H, uid, alt)

    def panel(x0, y0, h, title, strip_label, corner_label, change, slope):
        """The square's lower-left corner at (x0, y0 + 4u): side 3 in STEEL_T, strips in GOLD_T, corner in FLAME_T."""
        base = y0 + 4.2 * u
        s.text(x0, y0 - 6, title, size=10.4, weight=700)
        s.rect(x0, base - 3 * u, 3 * u, 3 * u, fill=STEEL_T, stroke=STEEL_INK, sw=1.3)
        s.text(x0 + 1.5 * u, base - 1.5 * u - 2, "3 × 3", size=size, weight=700, fill=STEEL_INK, anchor="middle")
        s.text(x0 + 1.5 * u, base - 1.5 * u + 11, "= 9", size=size, weight=700, fill=STEEL_INK, anchor="middle")
        # two strips and the corner
        s.rect(x0 + 3 * u, base - 3 * u, h * u, 3 * u, fill=GOLD_T, stroke=GOLD_INK, sw=1.2)                  # right strip
        s.rect(x0, base - (3 + h) * u, 3 * u, h * u, fill=GOLD_T, stroke=GOLD_INK, sw=1.2)                    # top strip
        s.rect(x0 + 3 * u, base - (3 + h) * u, h * u, h * u, fill=FLAME_T, stroke=FLAME_INK, sw=1.2)          # corner
        # labels with leaders
        cx, cy = x0 + (3 + h / 2) * u, base - (3 + h / 2) * u
        sx, sy = x0 + (3 + h / 2) * u, base - 1.5 * u
        ty = base - (3 + h / 2) * u
        if h >= 1:                                    # big enough to hold its own labels
            s.text(sx, sy + 3.6, "3", size=size, weight=700, fill=GOLD_INK, anchor="middle")
            s.text(x0 + 1.5 * u, ty + 3.6, "3", size=size, weight=700, fill=GOLD_INK, anchor="middle")
            s.text(cx, cy + 3.6, "1", size=size, weight=700, fill=FLAME_INK, anchor="middle")
        else:
            s.line(cx + 4, cy - 4, cx + 20, cy - 20, stroke=FLAME_INK, w=1)
            s.text(cx + 22, cy - 19, corner_label, size=size, weight=700, fill=FLAME_INK)
            s.line(sx + 1, sy, sx + 16, sy, stroke=GOLD_INK, w=1)
            s.text(sx + 19, sy + 3.6, strip_label, size=size, weight=700, fill=GOLD_INK)
            s.line(x0 + 1.5 * u, ty, x0 + 1.5 * u, ty - 12, stroke=GOLD_INK, w=1)
            s.text(x0 + 1.5 * u, ty - 15, strip_label, size=size, weight=700, fill=GOLD_INK, anchor="middle")
        if h >= 1:
            s.text(x0 + (3 + h) * u + 8, base - 1.5 * u - 6, "strip", size=size, fill=GOLD_INK)
            s.text(x0 + (3 + h) * u + 8, base - 1.5 * u + 6, "3 × 1", size=size, fill=GOLD_INK)
            s.text(x0 + (3 + h) * u + 8, cy - 6, "corner", size=size, fill=FLAME_INK)
            s.text(x0 + (3 + h) * u + 8, cy + 6, "1 × 1", size=size, fill=FLAME_INK)
        s.text(x0, base + 17, change, size=size, weight=700)
        s.text(x0, base + 31, slope, size=size, weight=700, fill=FLAME_INK)

    if stack:
        panel(18, 24, 1, "step 1: side 3 → 4", "", "", "change 3 + 3 + 1 = 7", "7 ÷ 1 = 6 + 1")
        panel(18, 232, 0.1, "step 0.1: side 3 → 3.1", "3 × 0.1", "0.1 × 0.1",
              "change 0.3 + 0.3 + 0.01 = 0.61", "0.61 ÷ 0.1 = 6 + 0.1")
    else:
        panel(10, 26, 1, "step 1: side 3 → 4", "", "", "change 3 + 3 + 1 = 7", "7 ÷ 1 = 6 + 1")
        panel(186, 26, 0.1, "step 0.1: side 3 → 3.1", "3 × 0.1", "0.1 × 0.1",
              "change 0.3 + 0.3 + 0.01 = 0.61", "0.61 ÷ 0.1 = 6 + 0.1")
    return s.render()


# ---------------------------------------------------------------- 4. the nudge and the step
def nudge_vs_step(uid: str, stack: bool = False) -> str:
    """Worked by hand, block 5: mat's surprisal against its score, the tangent, and the predicted drop against the real
    one for the nudge +0.1 and the step +1.0. stack=True is the phone version: the two panels one above the other."""
    alt = ("The straight-line prediction for mat's surprisal, tested twice. Left: surprisal against mat's score with the "
           "tangent at z = ln 0.30, slope minus 0.70. The curve starts at 1.204; a nudge of 0.1 lands on it at 1.135, "
           "and a step of 1.0 lands at 0.620, where the curve has bent above the straight line. Right: the predicted drop "
           "and the real drop in surprisal. For the nudge of 0.1 they are 0.070 and 0.069. For the step of 1.0 the "
           "prediction is 0.70 and the real drop is 0.584")
    size = 10.4 if stack else 10.2
    W, H = (276, 442) if stack else (352, 214)
    s = Svg(W, H, uid, alt)

    # ---- left: S against z
    lx0, lw = (40.0, 224.0) if stack else (34.0, 144.0)
    T, B = 34.0, (178.0 if stack else 156.0)
    z_lo, z_hi, s_lo, s_hi = Z0 - 0.35, Z0 + 1.25, 0.3, 1.6

    def X(z):
        return lx0 + (z - z_lo) / (z_hi - z_lo) * lw

    def Y(v):
        return B - (v - s_lo) / (s_hi - s_lo) * (B - T)
    panel_frame(s, lx0, B, T, lw, X, Y, (), (0.5, 1.0, 1.5), str, lambda v: num(v, 1) if v % 1 else str(int(v)), size=10)
    s.text(lx0 + lw / 2, 14, "surprisal against mat's score", size=10.4, weight=700, anchor="middle")
    s.text(lx0 + lw + 6, B + 4, "z", size=10.4, weight=700, italic=True)
    s.text(lx0 + 7, T - 1, "S", size=10.4, weight=700, italic=True)
    s.curve(surprisal, X, Y, z_lo, z_hi, n=80, stroke=NAVY, w=1.9)
    line = lambda z: surprisal(Z0) + SLOPE_S * (z - Z0)
    za, zb = Z0 - 0.3, Z0 + 1.2
    s.line(X(za), Y(line(za)), X(zb), Y(line(zb)), stroke=FLAME_INK, w=1.6, dash="5 3")
    z1, z2 = Z0 + 0.1, Z0 + 1.0
    s.circle(X(Z0), Y(surprisal(Z0)), 4.6, fill=GOLD, stroke=GOLD_INK, sw=1.5)
    s.circle(X(z1), Y(surprisal(z1)), 3.6, fill=WHITE, stroke=NAVY, sw=1.5)
    s.circle(X(z2), Y(surprisal(z2)), 4.2, fill=MINT_T, stroke=MINT_INK, sw=1.6)
    y0, y1 = Y(surprisal(Z0)), Y(surprisal(z1))
    s.line(X(Z0) + 3, y0 - 4, X(Z0) + 20, y0 - 22, stroke=GREY, w=0.9)
    halo_text(s, X(Z0) + 23, y0 - 22, f"start {surprisal(Z0):.3f}", size=size, weight=700)
    s.line(X(z1) + 4, y1 - 3, X(z1) + 20, y0 - 5, stroke=GREY, w=0.9)
    halo_text(s, X(z1) + 23, y0 - 6, f"+0.1: {surprisal(z1):.3f}", size=size, weight=700)
    halo_text(s, X(z2) + 7, Y(surprisal(z2)) - 14, "+1.0:", size=size, weight=700, fill=MINT_INK)
    halo_text(s, X(z2) + 7, Y(surprisal(z2)) - 2, f"{surprisal(z2):.3f}", size=size, weight=700, fill=MINT_INK)
    ly = B + 28
    s.line(lx0, ly - 4, lx0 + 16, ly - 4, stroke=FLAME_INK, w=1.6, dash="5 3")
    s.text(lx0 + 21, ly, "straight line, slope −0.70", size=size, weight=600, fill=FLAME_INK)
    s.line(lx0, ly + 12, lx0 + 16, ly + 12, stroke=NAVY, w=1.9)
    s.text(lx0 + 21, ly + 16, "the real curve", size=size, weight=600)

    # ---- right: predicted against real drop
    if stack:
        rx0, ry0, rw, rb = 40.0, 262.0, 224.0, 392.0
    else:
        rx0, ry0, rw, rb = 218.0, 14.0, 128.0, 156.0
    rt = ry0 + 30
    kk = (rb - rt) / 0.8                               # units per unit of drop

    def YD(v):
        return rb - v * kk
    s.text(rx0 + rw / 2, ry0, "drop in surprisal", size=10.4, weight=700, anchor="middle")
    for v in (0, 0.4, 0.8):
        s.line(rx0, YD(v), rx0 + rw, YD(v), stroke=RULE, w=0.6)
        s.line(rx0 - 3, YD(v), rx0, YD(v), stroke=NAVY, w=1)
        s.text(rx0 - 6, YD(v) + 3.6, num(v, 1) if v else "0", size=10, fill=GREY, anchor="end")
    s.line(rx0, rb, rx0 + rw + 4, rb, stroke=NAVY, w=1.2)
    s.line(rx0, rb, rx0, rt - 6, stroke=NAVY, w=1.2)
    bw = 24.0
    groups = [(0.1, rx0 + 14), (1.0, rx0 + rw / 2 + 12)]
    for dz, gx in groups:
        row = NUDGE[dz]
        pred, real = row["pred"], row["real"]
        s.rect(gx, YD(pred), bw, rb - YD(pred), fill=WHITE, stroke=FLAME_INK, sw=1.6, dash="3 2")
        s.rect(gx + bw + 4, YD(real), bw, rb - YD(real), fill=STEEL_T, stroke=STEEL_INK, sw=1.4)
        pl, rl = (f"{pred:.3f}", f"{real:.3f}") if dz == 0.1 else (f"{pred:.2f}", f"{real:.3f}")
        if dz == 0.1:                                  # two short bars side by side: labels stacked above, apart
            s.text(gx + bw / 2 - 5, YD(pred) - 17, pl, size=size, weight=700, fill=FLAME_INK, anchor="middle")
            s.text(gx + bw * 1.5 + 4, YD(real) - 5, rl, size=size, weight=700, fill=STEEL_INK, anchor="middle")
        else:
            s.text(gx + bw / 2, YD(pred) - 5, pl, size=size, weight=700, fill=FLAME_INK, anchor="middle")
            s.text(gx + bw * 1.5 + 4, YD(real) - 5, rl, size=size, weight=700, fill=STEEL_INK, anchor="middle")
        s.text(gx + bw + 2, rb + 14, f"nudge +{dz}" if dz == 0.1 else f"step +{dz}", size=size, weight=700, anchor="middle")
    ly2 = rb + 30
    s.rect(rx0, ly2 - 8, 14, 10, fill=WHITE, stroke=FLAME_INK, sw=1.6, dash="3 2")
    s.text(rx0 + 19, ly2, "predicted: step × 0.70", size=size, weight=600, fill=FLAME_INK)
    s.rect(rx0, ly2 + 6, 14, 10, fill=STEEL_T, stroke=STEEL_INK, sw=1.4)
    s.text(rx0 + 19, ly2 + 14, "real drop", size=size, weight=600, fill=STEEL_INK)
    return s.render()


NEW_FIGURES: dict[str, Callable[..., str]] = {
    "ep05-chain-links": chain_links,
    "ep05-secants-close-in": secants_close_in,
    "ep05-square-grows": square_grows,
    "ep05-nudge-vs-step": nudge_vs_step,
}
# Phone versions: the two-panel figures put the panels one above the other, drawn larger. chain_links is one panel, 308
# units wide with every label 10.2 or more, so its phone version is the same drawing (it prints at 10.1px).
NEW_STACKED: dict[str, Callable[[str], str]] = {name: (lambda uid, fn=fn: fn(uid, True)) for name, fn in NEW_FIGURES.items()}
