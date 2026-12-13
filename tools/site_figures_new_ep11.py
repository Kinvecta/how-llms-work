"""Site-only figures for Episode 11 (Where Gradient Descent Gets Stuck), drawn for the episode page, not printed on the handouts.

The README places one with a marker comment on its own line:

    <!--fig new:ep11-NAME | Caption.-->

tools/site_figures_new.py merges NEW_FIGURES from this module (see its docstring for the rules).

Why new figures: the kit's Episode 11 figures (tools/handout-kit/figures/ep11/handout.py) draw the worksheet's numbers
(the saddle z1^2 - 2 z2^2, the curve 3z^4 - 8z^3 - 18z^2 + 135, Ravi's start (1, 0.0001)), and its summary figure is 470
units wide, so on a phone its labels would print under 7px. These four draw the episode's own numbers: the saddle
z1^2 - z2^2 with eta = 0.25 from (1, 0.001), and the curve 3z^4 + 4z^3 - 12z^2 + 32 with eta = 0.01.

Every number is computed from the episode's formulas and asserted against the README's printed (rounded) values; the same
checks are made again, from first principles, in /home/claude/rollout/ep11/numbers_check.py.

Size: every figure is 304 units wide and every label is 10.2 units or more, so on a 390px phone (a figure in a section
card is 306 CSS px wide) the smallest label prints at 10.2 x 306 / 304 = 10.3px. The panels are stacked one above the other
in the single drawing, so the phone version is the same drawing.
"""
from __future__ import annotations

import itertools
import math
import sys
from collections.abc import Callable
from pathlib import Path

KIT_FIGURES = Path(__file__).resolve().parent / "handout-kit" / "figures"
if str(KIT_FIGURES) not in sys.path:
    sys.path.insert(0, str(KIT_FIGURES))

from svgkit import (
    FLAME,
    FLAME_INK,
    GOLD,
    GOLD_INK,
    GREY,
    GREY_L,
    MINT,
    MINT_INK,
    NAVY,
    RULE,
    STEEL_INK,
    STEEL_T,
    Svg,
    esc,
    fmt,
)

WHITE = "#ffffff"
SZ = 10.2          # every label is at least this many units
W = 304            # every figure's width


def halo_text(s: Svg, x, y, text, size=SZ, weight=400, fill=NAVY, anchor="start", italic=False, halo=3.2):
    """A label with a white halo (the figure's own background), so it reads over a line without hiding it.
    (Local copy: importing it from site_figures_new would be circular, that module imports this one.)"""
    style = ' font-style="italic"' if italic else ""
    s.add(f'<text x="{fmt(x)}" y="{fmt(y)}" font-size="{size}" font-weight="{weight}" fill="{fill}" text-anchor="{anchor}"'
          f'{style} stroke="{WHITE}" stroke-width="{halo}" stroke-linejoin="round" paint-order="stroke">{esc(text)}</text>')


# ================================================================ the episode's numbers
# ---- the saddle: f = z1^2 - z2^2, slopes 2 z1 and -2 z2, eta = 0.25, start (1, 0.001)
ETA_S = 0.25
START_S = (1.0, 0.001)
F1, F2 = 1 - ETA_S * 2, 1 + ETA_S * 2              # the two factors, 1 - 2 eta and 1 + 2 eta
assert (F1, F2) == (0.5, 1.5)


def saddle_run(steps: int):
    """The run by the rule itself (slope, quarter of it, subtract), not by the closed form."""
    z1, z2 = START_S
    out = [(z1, z2)]
    for _ in range(steps):
        z1, z2 = z1 - ETA_S * (2 * z1), z2 - ETA_S * (-2 * z2)
        out.append((z1, z2))
    return out


RUN = saddle_run(18)


def z1_at(k):
    return RUN[k][0]


def z2_at(k):
    return RUN[k][1]


def loss_at(k):
    return RUN[k][0] ** 2 - RUN[k][1] ** 2


# the closed form agrees with the rule, step by step
for _k in range(19):
    assert abs(z1_at(_k) - 0.5 ** _k) < 1e-15 and abs(z2_at(_k) - 0.001 * 1.5 ** _k) < 1e-12

# the README's table (Worked by hand, "The whole run"): step -> (z1, z2, loss), as printed
TABLE = {0: (1, 0.001, 1.000), 1: (0.5, 0.0015, 0.250), 2: (0.25, 0.00225, 0.062), 3: (0.125, 0.0034, 0.016),
         4: (0.0625, 0.0051, 0.004), 6: (0.016, 0.011, 0.000), 8: (0.004, 0.026, -0.001), 11: (0.000, 0.086, -0.007),
         12: (0.000, 0.130, -0.017), 16: (0.000, 0.657, -0.431), 17: (0.000, 0.985, -0.971), 18: (0.000, 1.48, -2.18)}
for _k, (_a, _b, _l) in TABLE.items():
    assert abs(z1_at(_k) - _a) < 0.0006, (_k, z1_at(_k), _a)
    assert abs(z2_at(_k) - _b) < 0.00051 if _b < 0.1 else abs(z2_at(_k) - _b) < 0.0051, (_k, z2_at(_k), _b)
    assert abs(loss_at(_k) - _l) < (0.0051 if abs(_l) >= 1 else 0.0006), (_k, loss_at(_k), _l)
assert round(z2_at(16), 3) == 0.657 and round(z2_at(17), 3) == 0.985 and round(z2_at(18), 2) == 1.48
assert round(loss_at(16), 3) == -0.431 and round(loss_at(17), 3) == -0.971 and round(loss_at(18), 2) == -2.18

# "From step 4 to step 11 the loss is within 0.01 of zero": eight steps, and z2 first passes 1 at step 18
LOOKS_FINISHED = [k for k in range(19) if abs(loss_at(k)) <= 0.01]
assert [k for k in LOOKS_FINISHED if k >= 3] == list(range(4, 12)) and len(range(4, 12)) == 8
assert 0 not in LOOKS_FINISHED and all(abs(loss_at(k)) > 0.01 for k in (3, 12))
assert z2_at(17) < 1 < z2_at(18)
GROWTH_4_TO_11 = z2_at(11) / z2_at(4)
assert round(GROWTH_4_TO_11) == 17 and abs(GROWTH_4_TO_11 - 1.5 ** 7) < 1e-9

# ---- the two valleys: f(z) = 3z^4 + 4z^3 - 12z^2 + 32, slope 12z (z - 1)(z + 2), eta = 0.01
ETA_V = 0.01


def vf(z):
    return 3 * z ** 4 + 4 * z ** 3 - 12 * z ** 2 + 32


def vs(z):
    return 12 * z * (z - 1) * (z + 2)


for _z in (-3, -2.2, -1, -0.5, 0.3, 0.5, 1.7, 2):                    # the factored slope is the slope of f
    assert abs(vs(_z) - (12 * _z ** 3 + 12 * _z ** 2 - 24 * _z)) < 1e-9
    assert abs((vf(_z + 1e-6) - vf(_z - 1e-6)) / 2e-6 - vs(_z)) < 1e-4 * max(1, abs(vs(_z)))
LEVEL = (-2, 0, 1)
assert [vs(z) for z in LEVEL] == [0, 0, 0]
assert [vf(z) for z in LEVEL] == [0, 32, 27]                          # deep valley, hilltop, shallow valley
assert vs(-0.5) == 13.5 and vs(0.5) == -7.5


def walk(z, n=4000):
    for _ in range(n):
        z = z - ETA_V * vs(z)
    return z


STEP_A = 0.5 - ETA_V * vs(0.5)                                         # 0.575
STEP_B = -0.5 - ETA_V * vs(-0.5)                                       # -0.635
assert (round(STEP_A, 3), round(STEP_B, 3)) == (0.575, -0.635)
assert (round(ETA_V * -vs(0.5), 3), round(ETA_V * vs(-0.5), 3)) == (0.075, 0.135)
END_A, END_B = walk(0.5), walk(-0.5)
assert abs(END_A - 1) < 1e-9 and abs(END_B + 2) < 1e-9
assert round(vf(END_A)) == 27 and round(vf(END_B)) == 0 and 0.5 - (-0.5) == 1


# ================================================================ drawing helpers
class Plot:
    """A linear map from data (x0..x1, y0..y1) to a panel with its left edge at px0 and its bottom at pyb."""

    def __init__(self, x0, x1, y0, y1, px0, px1, pyb, pyt):
        self.x0, self.x1, self.y0, self.y1 = x0, x1, y0, y1
        self.px0, self.px1, self.pyb, self.pyt = px0, px1, pyb, pyt

    def X(self, v):
        return self.px0 + (v - self.x0) / (self.x1 - self.x0) * (self.px1 - self.px0)

    def Y(self, v):
        return self.pyb - (v - self.y0) / (self.y1 - self.y0) * (self.pyb - self.pyt)


def frame(s: Svg, p: Plot, xticks, yticks, xfmt=str, yfmt=str, grid_x=True, xlabels=True):
    """Light grid, ticks, tick labels and two axes along the panel's left and bottom edges."""
    if grid_x:
        for t in xticks:
            s.line(p.X(t), p.pyt, p.X(t), p.pyb, stroke=RULE, w=0.6)
    for t in yticks:
        s.line(p.px0, p.Y(t), p.px1, p.Y(t), stroke=RULE, w=0.6)
        s.line(p.px0 - 3, p.Y(t), p.px0, p.Y(t), stroke=NAVY, w=1)
        s.text(p.px0 - 6, p.Y(t) + 3.6, yfmt(t), size=SZ, fill=GREY, anchor="end")
    s.line(p.px0, p.pyb, p.px1 + 3, p.pyb, stroke=NAVY, w=1.2)
    s.line(p.px0, p.pyb, p.px0, p.pyt - 4, stroke=NAVY, w=1.2)
    for t in xticks:
        s.line(p.X(t), p.pyb, p.X(t), p.pyb + 3, stroke=NAVY, w=1)
        if xlabels:
            s.text(p.X(t), p.pyb + 14, xfmt(t), size=SZ, fill=GREY, anchor="middle")


def sup(n: int) -> str:
    """A power of ten with a true minus sign: sup(-4) is 10 followed by superscript minus four."""
    table = {"-": "⁻", "0": "⁰", "1": "¹", "2": "²", "3": "³", "4": "⁴", "5": "⁵",
             "6": "⁶", "7": "⁷", "8": "⁸", "9": "⁹"}
    return "10" + "".join(table[c] for c in str(n))


# ================================================================ 1. the saddle, cut along each knob
def saddle_cuts(uid: str, stack: bool = False) -> str:
    """Key ideas: the saddle z1^2 - z2^2 cut along each knob. z1 is a valley (halved each step: 1, 0.5, 0.25 at steps 0, 1, 2),
    z2 is a hill (times 1.5 each step: 0.657, 0.985, 1.48 at steps 16, 17, 18). Two panels, one above the other."""
    H = 368
    s = Svg(W, H, uid,
            "The saddle f = z1 squared minus z2 squared cut along each knob. Top: along z1 it is a valley, f = z1 squared, "
            "with the bottom at the middle; with eta 0.25 each step halves z1, so z1 goes 1, 0.5, 0.25 at steps 0, 1 and 2, "
            "walking down toward the middle. Bottom: along z2 it is a hill, f = minus z2 squared, with the top at the middle; "
            "each step multiplies z2 by 1.5, so z2 goes 0.657, 0.985, 1.48 at steps 16, 17 and 18, walking down away from "
            "the middle. The middle is level in both cuts, the bottom of one and the top of the other")

    def hops(p, pts, curve_f, factor_label, up):
        """Straight arrows from dot to dot, lifted off the curve (up = -1 draws them above it), with the factor above."""
        xy = [(p.X(z), p.Y(curve_f(z))) for _, z in pts]
        for i in range(len(xy) - 1):
            (xa, ya), (xb, yb) = xy[i], xy[i + 1]
            d = math.hypot(xb - xa, yb - ya)
            ux, uy = (xb - xa) / d, (yb - ya) / d
            nx, ny = uy, -ux                                   # a normal to the hop
            if ny > 0:                                         # make it the one that points up the page
                nx, ny = -nx, -ny
            off = 11
            s.line(xa + ux * 8 + nx * off, ya + uy * 8 + ny * off, xb - ux * 8 + nx * off, yb - uy * 8 + ny * off,
                   stroke=FLAME_INK, w=1.7, arrow=True)
            halo_text(s, (xa + xb) / 2 + nx * (off + 9), (ya + yb) / 2 + ny * (off + 9) + 3.6, factor_label, size=SZ,
                      weight=700, fill=FLAME_INK, anchor="middle")
        return xy

    # ---- top panel: the valley along z1
    p1 = Plot(0, 1.2, 0, 1.4, 44, 288, 124, 34)
    s.text(8, 14, "along z₁: a valley, f = z₁²", size=10.4, weight=700)
    pts1 = [(0, 1.0), (1, 0.5), (2, 0.25)]                                      # (step, z1)
    for k, z in pts1:
        assert abs(z1_at(k) - z) < 1e-12 and (k == 0 or abs(z / pts1[k - 1][1] - F1) < 1e-12)
    frame(s, p1, [0, 0.25, 0.5, 1], [0, 1], xfmt=lambda t: "0" if t == 0 else f"{t:g}", yfmt=lambda t: f"{t:g}")
    s.curve(lambda z: z * z, p1.X, p1.Y, 0, 1.2, n=60, stroke=NAVY, w=1.9)
    xy1 = hops(p1, pts1, lambda z: z * z, "× ½", -1)
    for (x, y), (k, z) in zip(xy1, pts1):
        s.circle(x, y, 4.4, fill=GOLD if k == 0 else WHITE, stroke=GOLD_INK if k == 0 else NAVY, sw=1.6)
        s.text(x, p1.pyb + 27, f"step {k}", size=SZ, weight=700, anchor="middle")
    s.text(p1.px1, p1.pyb + 41, "z₁ (0 is the middle)", size=SZ, weight=600, anchor="end")

    # ---- bottom panel: the hill along z2
    p2 = Plot(0, 1.6, -2.7, 0, 44, 288, 314, 210)
    s.text(8, 192, "along z₂: a hill, f = −z₂²", size=10.4, weight=700)
    pts2 = [(16, z2_at(16)), (17, z2_at(17)), (18, z2_at(18))]
    for (k, z), want in zip(pts2, (0.657, 0.985, 1.48)):
        assert round(z, 3 if k < 18 else 2) == want
    for (_, z), (_, z_next) in itertools.pairwise(pts2):
        assert abs(z_next / z - F2) < 1e-12
    p2xt = [0] + [round(z, 3 if k < 18 else 2) for k, z in pts2]               # ticks at 0 and at the three dots
    frame(s, p2, p2xt, [0, -1, -2], xfmt=lambda t: "0" if t == 0 else f"{t:g}", yfmt=lambda t: "0" if t == 0 else f"−{abs(t):g}")
    s.curve(lambda z: -z * z, p2.X, p2.Y, 0, 1.6, n=60, stroke=NAVY, w=1.9)
    xy2 = hops(p2, pts2, lambda z: -z * z, "× 1.5", 1)
    for (x, y), (k, z) in zip(xy2, pts2):
        s.circle(x, y, 4.4, fill=GOLD if k == 16 else WHITE, stroke=GOLD_INK if k == 16 else NAVY, sw=1.6)
        s.text(x, p2.pyb + 27, f"step {k}", size=SZ, weight=700, anchor="middle")
    s.text(p2.px1, p2.pyb + 41, "z₂ (0 is the middle)", size=SZ, weight=600, anchor="end")
    return s.render()


# ================================================================ 2. the loss looks finished; the knobs do not
def looks_finished(uid: str, stack: bool = False) -> str:
    """Worked by hand, "The whole run": the loss (top) and the two knobs on a log scale (bottom), on the same steps."""
    H = 330
    s = Svg(W, H, uid,
            "The saddle run from (1, 0.001) with eta 0.25, two views on the same steps 0 to 18. Top: the loss, which falls from 1 "
            "and sits within 0.01 of zero from step 4 to step 11, then drops to minus 2.18 at step 18. Bottom, on a log scale: "
            "z1 halves every step and falls from 1 to about four millionths, while z2 is multiplied by 1.5 every step and rises "
            "from 0.001 to 1.48; between step 4 and step 11 z2 grows 17-fold")
    lo, hi = 40, 296
    p1 = Plot(0, 18, -2.7, 1.2, lo, hi, 136, 34)
    p2 = Plot(0, 18, -6.2, 0.6, lo, hi, 300, 190)
    steps_x = [0, 2, 4, 6, 8, 10, 12, 14, 16, 18]
    # the 'looks finished' stretch, behind both panels
    s.rect(p1.X(4), p1.pyt, p1.X(11) - p1.X(4), p1.pyb - p1.pyt, fill=STEEL_T, stroke="none")
    s.rect(p2.X(4), p2.pyt, p2.X(11) - p2.X(4), p2.pyb - p2.pyt, fill=STEEL_T, stroke="none")
    # ---- top: loss
    s.text(8, 14, "the loss, z₁² − z₂²", size=10.4, weight=700)
    frame(s, p1, steps_x, [1, 0, -1, -2], yfmt=lambda t: "0" if t == 0 else (f"{t:g}" if t > 0 else f"−{abs(t):g}"))
    s.line(p1.px0, p1.Y(0), p1.px1, p1.Y(0), stroke=NAVY, w=0.9)
    # the band of 0.01 around zero is under a pixel tall (0.02 of a unit); drawn 6 units tall so it can be seen
    s.rect(p1.X(4), p1.Y(0) - 3, p1.X(11) - p1.X(4), 6, fill=WHITE, stroke=STEEL_INK, sw=1.0)
    s.curve(lambda k: loss_at(round(k)), p1.X, p1.Y, 0, 18, n=18, stroke=NAVY, w=1.7)
    for k in range(19):
        s.circle(p1.X(k), p1.Y(loss_at(k)), 2.6, fill=WHITE, stroke=NAVY, sw=1.3)
    halo_text(s, p1.X(7.5), p1.Y(0) - 11, "within 0.01 of zero", size=SZ, weight=700, fill=STEEL_INK, anchor="middle")
    halo_text(s, p1.X(7.5), p1.Y(0) - 23, "steps 4 to 11", size=SZ, weight=700, fill=STEEL_INK, anchor="middle")
    ex, ey = p1.X(18), p1.Y(loss_at(18))
    s.circle(ex, ey, 4.4, fill=FLAME, stroke=FLAME_INK, sw=1.4)
    halo_text(s, ex - 9, ey + 4, "step 18: −2.18", size=SZ, weight=700, fill=FLAME_INK, anchor="end")
    # ---- bottom: knobs, log scale
    s.text(8, 172, "the two knobs, on a log scale", size=10.4, weight=700)
    frame(s, p2, steps_x, [-6, -4, -2, 0], yfmt=lambda t: sup(int(t)) if t else "1")
    s.text((p2.px0 + p2.px1) / 2, p2.pyb + 29, "step", size=SZ, weight=600, anchor="middle")
    y1 = [math.log10(z1_at(k)) for k in range(19)]
    y2 = [math.log10(z2_at(k)) for k in range(19)]
    assert all(abs((y1[k + 1] - y1[k]) - math.log10(0.5)) < 1e-9 for k in range(18))
    assert all(abs((y2[k + 1] - y2[k]) - math.log10(1.5)) < 1e-9 for k in range(18))
    assert min(y1) > -6.2 and max(y2) < 0.6 and abs(y2[0] + 3) < 1e-12 and abs(y1[0]) < 1e-12
    s.path(s.polyline_points([(p2.X(k), p2.Y(y1[k])) for k in range(19)]), stroke=NAVY, w=1.8, dash="5 3")
    s.path(s.polyline_points([(p2.X(k), p2.Y(y2[k])) for k in range(19)]), stroke=FLAME_INK, w=2.0)
    s.circle(p2.X(0), p2.Y(y1[0]), 3.4, fill=WHITE, stroke=NAVY, sw=1.5)
    s.circle(p2.X(0), p2.Y(y2[0]), 3.4, fill=WHITE, stroke=FLAME_INK, sw=1.5)
    s.circle(p2.X(18), p2.Y(y2[18]), 3.4, fill=FLAME, stroke=FLAME_INK, sw=1.5)
    halo_text(s, p2.X(0) + 8, p2.Y(y1[0]) - 7, "z₁ starts at 1", size=SZ, weight=700, anchor="start")
    halo_text(s, p2.X(0) + 8, p2.Y(y2[0]) + 14, "z₂ starts at 0.001", size=SZ, weight=700, fill=FLAME_INK, anchor="start")
    halo_text(s, p2.X(10.2), p2.Y(-1.75), "z₂ × 1.5 each step", size=SZ, weight=700, fill=FLAME_INK, anchor="start")
    halo_text(s, p2.X(12.2), p2.Y(-3.0), "z₁ × ½ each step", size=SZ, weight=700, anchor="start")
    halo_text(s, p2.X(7.5), p2.Y(-4.75), "z₂ grows 17-fold", size=SZ, weight=700, fill=STEEL_INK, anchor="middle")
    halo_text(s, p2.X(7.5), p2.Y(-4.75) + 12, "in these steps", size=SZ, weight=700, fill=STEEL_INK, anchor="middle")
    return s.render()


# ================================================================ 3. the two valleys: loss, slope, and where the slope is zero
def two_valleys(uid: str, stack: bool = False) -> str:
    """Worked by hand, "Their heights": the curve with its three level places, and the slope 12z (z - 1)(z + 2) below it."""
    H = 322
    s = Svg(W, H, uid,
            "The curve f = 3 z to the fourth plus 4 z cubed minus 12 z squared plus 32 on top, and its slope 12 z (z minus 1) "
            "(z plus 2) below, on the same z axis. The slope crosses zero at z = minus 2, 0 and 1. On the curve those are "
            "the deep valley at loss 0, the hilltop at loss 32 and the shallow valley at loss 27")
    lo, hi = 40, 292
    zmin, zmax = -2.7, 1.7
    p1 = Plot(zmin, zmax, 0, 48, lo, hi, 140, 34)
    p2 = Plot(zmin, zmax, -90, 60, lo, hi, 290, 200)
    zt = [-2, -1, 0, 1]
    # ---- top: the loss
    s.text(8, 14, "the loss, 3z⁴ + 4z³ − 12z² + 32", size=10.4, weight=700)
    frame(s, p1, zt, [0, 16, 32], xlabels=False, grid_x=False)
    s.curve(vf, p1.X, p1.Y, zmin, zmax, n=120, stroke=NAVY, w=1.9)
    for z in LEVEL:                                                              # guide lines, broken at the lower title
        s.line(p1.X(z), p1.Y(vf(z)), p1.X(z), p1.pyb, stroke=GREY_L, w=0.9, dash="3 3")
        s.line(p2.X(z), p2.pyt - 4, p2.X(z), p2.pyb, stroke=GREY_L, w=0.9, dash="3 3")
    marks = {-2: (MINT, MINT_INK), 0: (FLAME, FLAME_INK), 1: (GOLD, GOLD_INK)}
    for z in LEVEL:
        fill, ink = marks[z]
        s.circle(p1.X(z), p1.Y(vf(z)), 4.6, fill=fill, stroke=ink, sw=1.6)
    halo_text(s, p1.X(0), p1.Y(32) - 21, "hilltop", size=SZ, weight=700, fill=FLAME_INK, anchor="middle")
    halo_text(s, p1.X(0), p1.Y(32) - 9, "loss 32", size=SZ, weight=700, fill=FLAME_INK, anchor="middle")
    halo_text(s, p1.X(1), p1.Y(27) + 17, "shallow valley", size=SZ, weight=700, fill=GOLD_INK, anchor="middle")
    halo_text(s, p1.X(1), p1.Y(27) + 30, "loss 27", size=SZ, weight=700, fill=GOLD_INK, anchor="middle")
    halo_text(s, p1.X(-2), p1.pyb + 17, "deep valley, loss 0", size=SZ, weight=700, fill=MINT_INK, anchor="middle")
    # ---- bottom: the slope
    s.text(8, 188, "its slope, 12z (z − 1)(z + 2), is zero at −2, 0 and 1", size=10.4, weight=700)
    for t in (-50, 0, 40):
        s.line(p2.px0, p2.Y(t), p2.px1, p2.Y(t), stroke=RULE, w=0.6)
        s.line(p2.px0 - 3, p2.Y(t), p2.px0, p2.Y(t), stroke=NAVY, w=1)
        s.text(p2.px0 - 6, p2.Y(t) + 3.6, "0" if t == 0 else (f"{t}" if t > 0 else f"−{abs(t)}"), size=SZ, fill=GREY,
               anchor="end")
    s.line(p2.px0, p2.pyb, p2.px1 + 3, p2.pyb, stroke=NAVY, w=1.2)
    s.line(p2.px0, p2.pyb, p2.px0, p2.pyt - 4, stroke=NAVY, w=1.2)
    s.line(p2.px0, p2.Y(0), p2.px1, p2.Y(0), stroke=NAVY, w=1.1)
    for z in zt:
        s.line(p2.X(z), p2.pyb, p2.X(z), p2.pyb + 3, stroke=NAVY, w=1)
        s.text(p2.X(z), p2.pyb + 14, "0" if z == 0 else (f"{z}" if z > 0 else f"−{abs(z)}"), size=SZ, fill=GREY, anchor="middle")
    s.text((p2.px0 + p2.px1) / 2 + 40, p2.pyb + 29, "z, the one knob", size=SZ, weight=600, anchor="middle")
    s.curve(vs, p2.X, p2.Y, zmin, zmax, n=120, stroke=NAVY, w=1.9)
    for z in LEVEL:
        fill, ink = marks[z]
        s.circle(p2.X(z), p2.Y(0), 4.6, fill=fill, stroke=ink, sw=1.6)
    # the slope's own signs, read from the curve: positive means downhill is to the left
    assert vs(-2.5) < 0 < vs(-1) and vs(0.5) < 0 < vs(1.5)
    return s.render()


# ================================================================ 4. two starts a distance of 1 apart
def two_walks(uid: str, stack: bool = False) -> str:
    """Worked by hand, "The first step of each walk": starts at 0.5 and -0.5 on the same curve, eta = 0.01."""
    H = 252
    s = Svg(W, H, uid,
            "The curve 3 z to the fourth plus 4 z cubed minus 12 z squared plus 32 with two walks, eta 0.01. A start at z = 0.5 "
            "steps to 0.575, keeps stepping to the right and settles in the shallow valley at z = 1, loss 27. A start at "
            "z = minus 0.5, a distance of 1 away on the other side of the hilltop, steps to minus 0.635, keeps stepping to the "
            "left and settles in the deep valley at z = minus 2, loss 0. Downhill points away from the hilltop on both sides")
    zmin, zmax = -2.7, 1.7
    p = Plot(zmin, zmax, 0, 58, 40, 292, 190, 40)
    s.text(8, 14, "two walks, η = 0.01", size=10.4, weight=700)
    frame(s, p, [-2, -1, 0, 1], [0, 20, 40], xfmt=lambda t: "0" if t == 0 else (f"{t}" if t > 0 else f"−{abs(t)}"), grid_x=False)
    s.text(p.px1, p.pyb + 44, "z, the one knob", size=SZ, weight=600, anchor="end")
    s.curve(vf, p.X, p.Y, zmin, zmax, n=120, stroke=NAVY, w=1.9)

    # the rest of each walk, drawn along the curve in the walk's own colour, with the arrow at the valley
    def along(z_from, z_to, n=40):
        return [(p.X(z_from + (z_to - z_from) * i / n), p.Y(vf(z_from + (z_to - z_from) * i / n))) for i in range(n + 1)]
    for z_from, z_to, ink in ((STEP_A, END_A - 0.13, GOLD_INK), (STEP_B, END_B + 0.13, MINT_INK)):
        pts = along(z_from, z_to)
        s.path(s.polyline_points(pts[:-3]), stroke=ink, w=3.0, dash="5 3")
        s.line(*pts[-4], *pts[-1], stroke=ink, w=3.0, arrow=True)
    # the starts (the first steps, 0.075 and 0.135, are 4 and 8 units long here: too short to draw apart from the start)
    for z0, ink in ((0.5, GOLD_INK), (-0.5, MINT_INK)):
        s.circle(p.X(z0), p.Y(vf(z0)), 4.6, fill=WHITE, stroke=ink, sw=2)
    hy = p.Y(vf(0))
    halo_text(s, p.X(0.5) - 4, hy - 32, "start 0.5", size=SZ, weight=700, fill=GOLD_INK)
    halo_text(s, p.X(0.5) - 4, hy - 20, "first step → 0.575", size=SZ, weight=700, fill=GOLD_INK)
    halo_text(s, p.X(-0.5) - 3, hy - 32, "start −0.5", size=SZ, weight=700, fill=MINT_INK, anchor="end")
    halo_text(s, p.X(-0.5) - 3, hy - 20, "first step ← −0.635", size=SZ, weight=700, fill=MINT_INK, anchor="end")
    halo_text(s, p.X(0), hy + 22, "hilltop", size=SZ, weight=700, fill=FLAME_INK, anchor="middle")
    # the two valleys the walks settle in
    s.circle(p.X(1), p.Y(vf(1)), 4.8, fill=GOLD, stroke=GOLD_INK, sw=1.6)
    s.circle(p.X(-2), p.Y(vf(-2)), 4.8, fill=MINT, stroke=MINT_INK, sw=1.6)
    halo_text(s, p.X(1), p.Y(vf(1)) + 19, "settles at 1", size=SZ, weight=700, fill=GOLD_INK, anchor="middle")
    halo_text(s, p.X(1), p.Y(vf(1)) + 32, "loss 27", size=SZ, weight=700, fill=GOLD_INK, anchor="middle")
    halo_text(s, p.X(-2), p.pyb + 30, "settles at −2, loss 0", size=SZ, weight=700, fill=MINT_INK, anchor="middle")
    # the distance between the starts
    by = hy - 56
    s.line(p.X(-0.5), by, p.X(0.5), by, stroke=GREY, w=1.1)
    s.line(p.X(-0.5), by - 3, p.X(-0.5), by + 3, stroke=GREY, w=1.1)
    s.line(p.X(0.5), by - 3, p.X(0.5), by + 3, stroke=GREY, w=1.1)
    halo_text(s, p.X(0), by - 6, "starts 1 apart", size=SZ, weight=700, fill=GREY, anchor="middle")
    return s.render()


NEW_FIGURES: dict[str, Callable[..., str]] = {
    "ep11-saddle-cuts": saddle_cuts,
    "ep11-looks-finished": looks_finished,
    "ep11-two-valleys": two_valleys,
    "ep11-two-walks": two_walks,
}
# Phone versions: each drawing is already one column of stacked panels, 304 units wide with every label 10.2 or more, so its
# phone version is the same drawing (it prints at 10.3px on a 390px phone).
NEW_STACKED: dict[str, Callable[[str], str]] = {name: (lambda uid, fn=fn: fn(uid, True)) for name, fn in NEW_FIGURES.items()}
