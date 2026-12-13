"""Site-only figures for Episode 12 (Momentum, by Hand), drawn for the episode page, not printed on the handouts.

The README places one with a marker comment on its own line:

    <!--fig new:ep12-NAME | Caption.-->

tools/site_figures_new.py merges NEW_FIGURES and NEW_STACKED from this module (see its docstring for the rules).

Why new figures: the kit's Episode 12 figures (tools/handout-kit/figures/ep12/handout.py) are worksheet figures ("sketch
yours here", the worksheet's gamma 1/4 and 3/4, a summary figure 470 units wide whose labels would print at 6.7px on a
phone). These four draw the episode's own numbers: the flat stretch (push 1, gamma 0.9, top speed 10, 1,009 steps), the
valley z squared (eta 0.25, gamma 0.5 and 0.9), the stretched bowl (steep knob 1, -1, 0, 0.5, ...; gentle knob v = 0.04,
0.0584, ...) and the two valleys (eta 0.01, gamma 0.8, from z = 2 and from z = -3). Every number is computed from the
rule v <- gamma v + push, z <- z - v, and asserted against the README's text (and again, from first principles, in
/home/claude/rollout/ep12/numbers_check.py).

Size: the single-panel figure is 308 units wide and every label is 10.2 units or more, so on a 390px phone (306 CSS px)
it prints at 10px or more. The three two-panel figures have a stacked phone version.
"""
from __future__ import annotations

import itertools
import sys
from collections.abc import Callable
from fractions import Fraction as Fr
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
    MINT_T,
    NAVY,
    RULE,
    STEEL_INK,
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


# ---------------------------------------------------------------- the rule, and the episode's numbers
def ball(slope: Callable[[float], float], eta, gamma, z0, n):
    """The ball: v <- gamma v + eta slope(z), then z <- z - v, v starting at 0. Returns ([v_1..v_n], [z_0..z_n])."""
    v, z, vs, zs = 0, z0, [], [z0]
    for _ in range(n):
        v = gamma * v + eta * slope(z)
        z = z - v
        vs.append(v)
        zs.append(z)
    return vs, zs


def close(a, b, tol=1e-9):
    return abs(float(a) - float(b)) <= tol


# flat stretch: slope 0.001, eta 0.1, gamma 0.9; counted in ten-thousandths, so the push is 1
V9, _ = ball(lambda z: Fr(1), Fr(1), Fr(9, 10), Fr(0), 24)
assert [float(v) for v in V9[:3]] == [1, 1.9, 2.71]
assert [V9[1] - V9[0], V9[2] - V9[1]] == [Fr(9, 10), Fr(81, 100)]               # the gains +0.9, +0.81
V5, _ = ball(lambda z: Fr(1), Fr(1), Fr(1, 2), Fr(0), 24)
TOP9, TOP5 = 1 / (1 - Fr(9, 10)), 1 / (1 - Fr(1, 2))
assert (TOP9, TOP5) == (10, 2) and V9[-1] < TOP9 and V5[-1] < TOP5 and float(TOP9 - V9[-1]) < 1


def steps_for_distance(gamma, push=Fr(1, 10000), dist=1):
    v = z = Fr(0)
    n = 0
    while z < dist:
        v = gamma * v + push
        z += v
        n += 1
    return n


assert steps_for_distance(Fr(0)) == 10000 and steps_for_distance(Fr(9, 10)) == 1009      # README: 10,000 and 1,009

# the valley z squared: slope 2z, eta 0.25 (push z/2), start 1
_, W_Z = ball(lambda z: 2 * z, Fr(1, 4), Fr(0), Fr(1), 7)
_, B5_Z = ball(lambda z: 2 * z, Fr(1, 4), Fr(1, 2), Fr(1), 7)
_, B9_Z = ball(lambda z: 2 * z, Fr(1, 4), Fr(9, 10), Fr(1), 7)
assert [str(z) for z in W_Z[:4]] == ["1", "1/2", "1/4", "1/8"] and W_Z[6] == Fr(1, 64)
assert [str(z) for z in B5_Z] == ["1", "1/2", "0", "-1/4", "-1/4", "-1/8", "0", "1/16"]
assert [round(float(z), 3) for z in B9_Z[1:5]] == [0.5, -0.2, -0.73, -0.842]

# the stretched bowl: z1^2 + 50 z2^2, eta 0.02, gamma 0.5, start (1, 1)
V_STEEP, Z_STEEP = ball(lambda z: 100 * z, Fr(1, 50), Fr(1, 2), Fr(1), 6)
V_WALK, Z_WALK = ball(lambda z: 100 * z, Fr(1, 50), Fr(0), Fr(1), 6)
assert [float(z) for z in Z_STEEP] == [1, -1, 0, 0.5, -0.25, -0.125, 0.1875]
assert [int(z) for z in Z_WALK] == [1, -1, 1, -1, 1, -1, 1]                              # factor 1 - 100 eta = -1
V_GENT, Z_GENT = ball(lambda z: 2 * z, Fr(1, 50), Fr(1, 2), Fr(1), 4)
assert [round(float(v), 4) for v in V_GENT] == [0.04, 0.0584, 0.0653, 0.0661]
assert [round(float(z), 4) for z in Z_GENT[1:]] == [0.96, 0.9016, 0.8363, 0.7703]

# the two valleys: loss 3z^4 + 4z^3 - 12z^2 + 32, slope 12 z (z - 1)(z + 2), eta 0.01, gamma 0.8
def loss2(z):
    return 3 * z ** 4 + 4 * z ** 3 - 12 * z ** 2 + 32


def slope2(z):
    return 12 * z * (z - 1) * (z + 2)


assert all(close(loss2(z), slope_free) for z, slope_free in ((-2, 0), (0, 32), (1, 27)))
assert all(close(slope2(z), 0) for z in (-2, 0, 1)) and close(slope2(2), 96)
_, A_Z = ball(slope2, 0.01, 0.8, 2.0, 400)           # the ball from z = 2
_, A_W = ball(slope2, 0.01, 0.0, 2.0, 400)           # the walker from z = 2
_, C_Z = ball(slope2, 0.01, 0.8, -3.0, 400)          # the ball from z = -3
_, C_W = ball(slope2, 0.01, 0.0, -3.0, 400)          # the walker from z = -3
assert [round(z, 4) for z in A_Z[:3]] == [2.0, 1.04, 0.2568] and round(A_Z[3], 3) == -0.318 and A_Z[4] < A_Z[3] < 0
assert [round(z, 3) for z in C_Z[:5]] == [-3.0, -1.56, -0.619, -0.032, 0.43] and C_Z[3] < 0 < C_Z[4]
assert [round(z, 3) for z in (A_Z[-1], A_W[-1], C_Z[-1], C_W[-1])] == [-2.0, 1.0, 1.0, -2.0]
assert [round(loss2(z), 3) for z in (A_Z[-1], A_W[-1], C_Z[-1], C_W[-1])] == [0.0, 27.0, 27.0, 0.0]
assert round(A_W[1], 2) == 1.04                                                          # the walker from 2 lands at 1.04


def _axis_ticks(s: Svg, x0, x1, y0, y1, xs, ys, X, Y, xfmt=str, yfmt=str, grid=True):
    for v in ys:
        if grid:
            s.line(x0, Y(v), x1, Y(v), stroke=RULE, w=0.6)
        s.line(x0 - 3, Y(v), x0, Y(v), stroke=NAVY, w=1)
        s.text(x0 - 6, Y(v) + 3.6, yfmt(v), size=10.2, fill=GREY, anchor="end")
    for v in xs:
        s.line(X(v), y1, X(v), y1 + 3, stroke=NAVY, w=1)
        s.text(X(v), y1 + 14, xfmt(v), size=10.2, fill=GREY, anchor="middle")


# ---------------------------------------------------------------- 1. v climbs to its top speed (flat stretch)
def v_levels_off(uid: str, stack: bool = False) -> str:
    """Worked by hand, flat stretch: v by step for gamma = 0.9 (bars) against the walker's constant step and its own top
    speed, 1 / (1 - 0.9) = 10, with gamma = 0.5 (tops out at 2). One panel, the same on a phone."""
    N = 24
    W, H = 308, 306
    s = Svg(W, H, uid,
            "Velocity v, in ten-thousandths, against step on the flat stretch with push 1. For gamma 0.9 the bars are 1, 1.9, "
            "2.71 and on up toward a dashed top speed of 10 = 1 divided by 0.1; for gamma 0.5 a line levels off at 2; the "
            "walker stays at 1. A distance of 1 takes the walker 10,000 steps and the ball with gamma 0.9 1,009")
    L, R, T, B = 34.0, 300.0, 24.0, 172.0
    slot = (R - L) / (N + 1)
    ymax = 11.0

    def X(n):
        return L + (n + 0.5) * slot

    def Y(v):
        return B - v / ymax * (B - T)
    s.text(L - 26, 12, "v, in ten-thousandths", size=10.4, weight=700)
    _axis_ticks(s, L, R, T, B, (1, 6, 12, 18, 24), (0, 2, 4, 6, 8, 10), X, Y)
    bw = slot * 0.72
    for n, v in enumerate(V9, start=1):
        s.rect(X(n) - bw / 2, Y(float(v)), bw, B - Y(float(v)), fill=GOLD_T, stroke=GOLD_INK, sw=0.9)
    s.line(L, Y(float(TOP9)), R, Y(float(TOP9)), stroke=NAVY, w=1.4, dash="5 3")
    s.line(L, Y(1), R, Y(1), stroke=STEEL_INK, w=1.4, dash="2 2")
    pts = [(X(n), Y(float(v))) for n, v in enumerate(V5, start=1)]
    s.path(s.polyline_points(pts), stroke=MINT_INK, w=1.7)
    for x, y in pts[::2]:
        s.rect(x - 2.6, y - 2.6, 5.2, 5.2, fill=WHITE, stroke=MINT_INK, sw=1.4)
    s.line(L, B, R + 4, B, stroke=NAVY, w=1.2)
    s.line(L, B, L, T - 6, stroke=NAVY, w=1.2)
    s.text((L + R) / 2, B + 29, "step", size=10.4, weight=700, anchor="middle", italic=True)
    # legend: each mark named by a label of its own
    ly = B + 46
    s.rect(L, ly - 9, 14, 11, fill=GOLD_T, stroke=GOLD_INK, sw=0.9)
    s.text(L + 20, ly, "the ball, γ = 0.9: v = 1, 1.9, 2.71, …", size=10.2, weight=600)
    s.line(L, ly + 11, L + 14, ly + 11, stroke=NAVY, w=1.4, dash="5 3")
    s.text(L + 20, ly + 15, "its top speed: 1 ÷ (1 − 0.9) = 10", size=10.2, weight=600)
    s.line(L, ly + 29, L + 14, ly + 29, stroke=MINT_INK, w=1.7)
    s.rect(L + 4.4, ly + 26.4, 5.2, 5.2, fill=WHITE, stroke=MINT_INK, sw=1.4)
    s.text(L + 20, ly + 33, "γ = 0.5: levels off at 2", size=10.2, weight=600, fill=MINT_INK)
    s.line(L, ly + 47, L + 14, ly + 47, stroke=STEEL_INK, w=1.4, dash="2 2")
    s.text(L + 20, ly + 51, "the walker (γ = 0): 1 every step", size=10.2, weight=600, fill=STEEL_INK)
    s.text(L, ly + 73, "a distance of 1: walker 10,000 steps,", size=10.2, fill=GREY)
    s.text(L, ly + 86, "ball (γ = 0.9) 1,009", size=10.2, fill=GREY)
    return s.render()


# ---------------------------------------------------------------- 2. the valley, gamma 0.5 and gamma 0.9
def valley_paths(uid: str, stack: bool = False) -> str:
    """Worked by hand, the valley z squared: z against step for the walker, the ball with gamma 0.5 and the ball with
    gamma 0.9. Same axes on both panels. stack=True is the phone version, the panels one above the other."""
    N = 7
    pw = 170.0 if stack else 136.0                      # plot width of one panel
    ph = 118.0                                          # plot height
    W, H = (276, 448) if stack else (368, 246)
    s = Svg(W, H, uid,
            "z against step in the valley z squared, from z = 1, with the bottom at z = 0 and the same axes on both panels. "
            "Left, gamma 0.5: the walker slides 1/2, 1/4, 1/8 and never crosses; the ball goes 1/2, 0, minus 1/4, minus 1/4, "
            "minus 1/8, 0, plus 1/16, crossing the bottom. Right, gamma 0.9: the ball goes 0.5, minus 0.2, minus 0.73, "
            "minus 0.842, nearly as far out on the other side as it started")
    sz = 10.2

    def panel(x0, y0, title, zs, ink, kind, notes):
        def X(n):
            return x0 + n * pw / N

        def Y(z):
            return y0 + ph / 2 - z * ph / 2
        s.text(x0 + pw / 2, y0 - 14, title, size=10.6, weight=700, anchor="middle")
        for v in (-1, -0.5, 0, 0.5, 1):
            s.line(x0, Y(v), x0 + pw, Y(v), stroke=NAVY if v == 0 else RULE, w=1.2 if v == 0 else 0.6,
                   dash="4 3" if v == 0 else None)
            s.line(x0 - 3, Y(v), x0, Y(v), stroke=NAVY, w=1)
            s.text(x0 - 9, Y(v) + 3.6, num(v, 1) if v else "0", size=sz, fill=GREY, anchor="end")
        for n in range(N + 1):
            s.line(X(n), y0 + ph, X(n), y0 + ph + 3, stroke=NAVY, w=1)
            s.text(X(n), y0 + ph + 14, str(n), size=sz, fill=GREY, anchor="middle")
        s.line(x0, y0 + ph, x0 + pw + 3, y0 + ph, stroke=NAVY, w=1.2)
        s.line(x0, y0 + ph, x0, y0 - 5, stroke=NAVY, w=1.2)
        s.text(x0 + pw / 2, y0 + ph + 28, "step", size=10.4, weight=700, anchor="middle", italic=True)
        walker = [(X(n), Y(float(z))) for n, z in enumerate(W_Z)]
        s.path(s.polyline_points(walker), stroke=STEEL_INK, w=1.3, dash="4 3")
        for x, y in walker:
            s.circle(x, y, 2.9, fill=WHITE, stroke=STEEL_INK, sw=1.4)
        pts = [(X(n), Y(float(z))) for n, z in enumerate(zs)]
        s.path(s.polyline_points(pts), stroke=ink, w=1.8)
        for x, y in pts:
            if kind == "s":
                s.rect(x - 3.4, y - 3.4, 6.8, 6.8, fill=WHITE, stroke=ink, sw=1.6)
            else:
                s.path(f"M{fmt(x)},{fmt(y - 4.8)} L{fmt(x + 4.4)},{fmt(y + 3.4)} L{fmt(x - 4.4)},{fmt(y + 3.4)} z",
                       stroke=ink, w=1.5, fill=WHITE)
        for n, text, dx, dy, anchor in notes:
            halo_text(s, X(n) + dx, Y(float(zs[n])) + dy, text, size=sz, weight=700, fill=ink, anchor=anchor)
        return X, Y

    x1, x2, y1, y2 = (48, 48, 32, 214) if stack else (40, 214, 40, 40)
    panel(x1, y1, "γ = 0.5", B5_Z, MINT_INK, "s",
          [(3, "−1/4", 6, 14, "start"), (2, "0", -7, 15, "end"), (7, "1/16", -2, -9, "middle")])
    panel(x2, y2, "γ = 0.9", B9_Z, FLAME_INK, "^",
          [(2, "−0.2", -8, 5, "end"), (4, "−0.842", 6, 4, "start"), (3, "−0.73", -7, 13, "end")])
    # legend: each mark named by a label of its own
    ly = 214 if not stack else 390
    lx = x1
    s.line(lx, ly - 3.6, lx + 22, ly - 3.6, stroke=STEEL_INK, w=1.3, dash="4 3")
    s.circle(lx + 11, ly - 3.6, 2.9, fill=WHITE, stroke=STEEL_INK, sw=1.4)
    s.text(lx + 28, ly, "the walker", size=sz, weight=600, fill=STEEL_INK)
    lx2 = lx + 100 if not stack else lx
    ly2 = ly if not stack else ly + 14
    s.line(lx2, ly2 - 3.6, lx2 + 22, ly2 - 3.6, stroke=MINT_INK, w=1.8)
    s.rect(lx2 + 7.6, ly2 - 7, 6.8, 6.8, fill=WHITE, stroke=MINT_INK, sw=1.6)
    s.text(lx2 + 28, ly2, "ball, γ = 0.5", size=sz, weight=600, fill=MINT_INK)
    lx3 = (lx2 + 100) if not stack else lx
    ly3 = ly if not stack else ly + 28
    s.line(lx3, ly3 - 3.6, lx3 + 22, ly3 - 3.6, stroke=FLAME_INK, w=1.8)
    s.path(f"M{fmt(lx3 + 11)},{fmt(ly3 - 8.4)} L{fmt(lx3 + 15.4)},{fmt(ly3 - 0.2)} L{fmt(lx3 + 6.6)},{fmt(ly3 - 0.2)} z",
           stroke=FLAME_INK, w=1.5, fill=WHITE)
    s.text(lx3 + 28, ly3, "ball, γ = 0.9", size=sz, weight=600, fill=FLAME_INK)
    s.text(W / 2, H - 3, "dashed line: the bottom, z = 0", size=sz, fill=GREY, anchor="middle")
    return s.render()


# ---------------------------------------------------------------- 3. the stretched bowl, two knobs
def two_knobs(uid: str, stack: bool = False) -> str:
    """Worked by hand, the stretched bowl: the steep knob z2 (the walker bounces +1, -1; the ball's swings shrink) and
    the gentle knob z1 (v builds: 0.04, 0.0584, 0.0653, 0.0661). stack=True is the phone version."""
    W, H = (276, 480) if stack else (424, 246)
    s = Svg(W, H, uid,
            "The stretched bowl z1 squared plus 50 z2 squared with gamma 0.5 and eta 0.02. Left, the steep knob z2 against "
            "step: the walker with no memory bounces 1, minus 1, 1, minus 1 forever, while the ball goes 1, minus 1, 0, 0.5, "
            "minus 0.25, minus 0.125, 0.1875 and its swings shrink. Right, the gentle knob: the ball's speed v builds, "
            "0.04, 0.0584, 0.0653, 0.0661, because the push keeps pointing the same way")
    sz = 10.2
    # ---- steep knob
    pw, ph = (176.0, 112.0) if stack else (150.0, 112.0)
    x0, y0 = (50.0, 36.0) if stack else (40.0, 36.0)
    Ns = 6

    def X(n):
        return x0 + n * pw / Ns

    def Y(z):
        return y0 + ph / 2 - z * ph / 2.6
    s.text(x0 - 34, y0 - 16, "steep knob z₂", size=10.6, weight=700)
    for v in (-1, 0, 1):
        s.line(x0, Y(v), x0 + pw, Y(v), stroke=NAVY if v == 0 else RULE, w=1.2 if v == 0 else 0.6, dash="4 3" if v == 0 else None)
        s.line(x0 - 3, Y(v), x0, Y(v), stroke=NAVY, w=1)
        s.text(x0 - 6, Y(v) + 3.6, num(v, 0) if v else "0", size=sz, fill=GREY, anchor="end")
    for n in range(Ns + 1):
        s.line(X(n), y0 + ph, X(n), y0 + ph + 3, stroke=NAVY, w=1)
        s.text(X(n), y0 + ph + 14, str(n), size=sz, fill=GREY, anchor="middle")
    s.line(x0, y0 + ph, x0 + pw + 3, y0 + ph, stroke=NAVY, w=1.2)
    s.line(x0, y0 + ph, x0, y0 - 6, stroke=NAVY, w=1.2)
    s.text(x0 + pw / 2, y0 + ph + 28, "step", size=10.4, weight=700, anchor="middle", italic=True)
    walk = [(X(n), Y(float(z))) for n, z in enumerate(Z_WALK)]
    s.path(s.polyline_points(walk), stroke=STEEL_INK, w=1.3, dash="4 3")
    for x, y in walk:
        s.circle(x, y, 2.9, fill=WHITE, stroke=STEEL_INK, sw=1.4)
    pts = [(X(n), Y(float(z))) for n, z in enumerate(Z_STEEP)]
    s.path(s.polyline_points(pts), stroke=MINT_INK, w=1.8)
    for x, y in pts:
        s.rect(x - 3.4, y - 3.4, 6.8, 6.8, fill=WHITE, stroke=MINT_INK, sw=1.6)
    halo_text(s, X(3) + 5, Y(0.5) - 6, "0.5", size=sz, weight=700, fill=MINT_INK)
    halo_text(s, X(6) + 2, Y(float(Z_STEEP[6])) - 10, "0.1875", size=sz, weight=700, fill=MINT_INK, anchor="end")
    # legend under the left panel
    ly = y0 + ph + 48
    s.line(x0 - 30, ly - 3.6, x0 - 8, ly - 3.6, stroke=STEEL_INK, w=1.3, dash="4 3")
    s.circle(x0 - 19, ly - 3.6, 2.9, fill=WHITE, stroke=STEEL_INK, sw=1.4)
    s.text(x0 - 2, ly, "the walker: +1, −1, +1, …", size=sz, weight=600, fill=STEEL_INK)
    s.line(x0 - 30, ly + 13.4, x0 - 8, ly + 13.4, stroke=MINT_INK, w=1.8)
    s.rect(x0 - 22.4, ly + 10, 6.8, 6.8, fill=WHITE, stroke=MINT_INK, sw=1.6)
    s.text(x0 - 2, ly + 17, "the ball: swings shrink", size=sz, weight=600, fill=MINT_INK)
    s.text(x0 - 30, ly + 36, "walker at η = 0.02: factor −1", size=sz, fill=GREY)
    # ---- gentle knob
    gx0, gy0 = (50.0, 288.0) if stack else (252.0, 36.0)
    gw = 176.0 if stack else 150.0
    slot = gw / 4
    vmax = 0.08

    def GY(v):
        return gy0 + ph - v / vmax * ph
    s.text(gx0 - 34, gy0 - 16, "gentle knob z₁: the speed v", size=10.6, weight=700)
    for v in (0, 0.04, 0.08):
        s.line(gx0, GY(v), gx0 + gw, GY(v), stroke=RULE, w=0.6)
        s.line(gx0 - 3, GY(v), gx0, GY(v), stroke=NAVY, w=1)
        s.text(gx0 - 6, GY(v) + 3.6, num(v, 2) if v else "0", size=sz, fill=GREY, anchor="end")
    s.line(gx0, gy0 + ph, gx0 + gw + 3, gy0 + ph, stroke=NAVY, w=1.2)
    s.line(gx0, gy0 + ph, gx0, gy0 - 6, stroke=NAVY, w=1.2)
    for i, v in enumerate(V_GENT):
        cx = gx0 + (i + 0.5) * slot
        s.rect(cx - 11, GY(float(v)), 22, gy0 + ph - GY(float(v)), fill=GOLD_T, stroke=GOLD_INK, sw=1.1)
        s.text(cx, GY(float(v)) - 4, num(float(v), 4), size=sz, weight=700, anchor="middle")
        s.text(cx, gy0 + ph + 14, str(i + 1), size=sz, fill=GREY, anchor="middle")
    s.text(gx0 + gw / 2, gy0 + ph + 28, "step", size=10.4, weight=700, anchor="middle", italic=True)
    s.text(gx0 - 30, gy0 + ph + 48, "the push 0.04 z₁ keeps pointing", size=sz, fill=GREY)
    s.text(gx0 - 30, gy0 + ph + 61, "the same way, so v builds at first", size=sz, fill=GREY)
    return s.render()


# ---------------------------------------------------------------- 4. the two valleys, from both sides
def two_valleys(uid: str, stack: bool = False) -> str:
    """Worked by hand, the two valleys: the same ball (gamma 0.8, eta 0.01) from z = 2 and from z = -3, drawn on the
    loss 3z^4 + 4z^3 - 12z^2 + 32. stack=True is the phone version."""
    W, H = (276, 452) if stack else (414, 244)
    s = Svg(W, H, uid,
            "The loss 3 z to the fourth plus 4 z cubed minus 12 z squared plus 32 has a deep valley at z = minus 2, loss 0, a "
            "hilltop at z = 0, loss 32, and a shallow valley at z = 1, loss 27. Left, from z = 2 the ball goes 1.04, 0.2568, "
            "minus 0.318, over the hilltop, and settles in the deep valley while the walker stops in the shallow one. "
            "Right, from z = minus 3 the ball goes minus 1.56, minus 0.619, minus 0.032, plus 0.43, over the hilltop at "
            "step 4, and settles in the shallow valley while the walker ends in the deep one")
    sz = 10.2
    pw, ph = (178.0, 120.0) if stack else (160.0, 120.0)
    zlo, zhi, fmax = -3.1, 2.1, 76.0

    def panel(x0, y0, title, zs, ball_end, walker_end, start_label, hop_notes, hill_note):
        def X(z):
            return x0 + (z - zlo) / (zhi - zlo) * pw

        def Y(v):
            return y0 + ph - v / fmax * ph
        s.text(x0 - 34, y0 - 16, title, size=10.6, weight=700)
        for v in (0, 32, 64):
            s.line(x0, Y(v), x0 + pw, Y(v), stroke=RULE, w=0.6)
            s.line(x0 - 3, Y(v), x0, Y(v), stroke=NAVY, w=1)
            s.text(x0 - 6, Y(v) + 3.6, str(v), size=sz, fill=GREY, anchor="end")
        for z in (-3, -2, -1, 0, 1, 2):
            s.line(X(z), y0 + ph, X(z), y0 + ph + 3, stroke=NAVY, w=1)
            s.text(X(z), y0 + ph + 14, num(z, 0) if z else "0", size=sz, fill=GREY, anchor="middle")
        s.line(x0, y0 + ph, x0 + pw + 3, y0 + ph, stroke=NAVY, w=1.2)
        s.line(x0, y0 + ph, x0, y0 - 6, stroke=NAVY, w=1.2)
        s.text(x0 + pw / 2, y0 + ph + 28, "z", size=10.4, weight=700, anchor="middle", italic=True)
        s.curve(loss2, X, Y, zlo, zhi, n=90, stroke=NAVY, w=1.7)
        # where each run ends (the walker: hollow square; the ball: ring) and the hilltop's tick
        wx, wy = X(walker_end), Y(loss2(walker_end))
        s.rect(wx - 6.4, wy - 6.4, 12.8, 12.8, fill=WHITE, stroke=STEEL_INK, sw=1.8)
        bx, by = X(ball_end), Y(loss2(ball_end))
        s.circle(bx, by, 5.6, fill=MINT_T, stroke=MINT_INK, sw=1.8)
        # the ball's hops, each landing marked with its step number
        pts = [(X(z), Y(loss2(z))) for z in zs]
        for (xa, ya), (xb, yb) in itertools.pairwise(pts):
            s.line(xa, ya, xb, yb, stroke=FLAME_INK, w=1.5, dash="3 2")
        s.circle(*pts[0], 4.6, fill=GOLD, stroke=GOLD_INK, sw=1.5)
        for k, (x, y) in enumerate(pts[1:], start=1):
            s.circle(x, y, 3.2, fill=WHITE, stroke=FLAME_INK, sw=1.6)
        for k, dx, dy in hop_notes:
            halo_text(s, pts[k][0] + dx, pts[k][1] + dy, str(k), size=sz, weight=700, fill=FLAME_INK, anchor="middle")
        halo_text(s, pts[0][0] + start_label[1], pts[0][1] + start_label[2], start_label[0], size=sz, weight=700,
                  fill=GOLD_INK, anchor=start_label[3])
        halo_text(s, X(0) + hill_note[0], Y(32) + hill_note[1], "hilltop, 32", size=sz, weight=600, anchor="middle")
        return X, Y

    gx, gy, hx, hy = (50, 34, 50, 222) if stack else (40, 34, 246, 34)
    panel(gx, gy, "from z = 2", A_Z[:4], A_Z[-1], A_W[-1], ("start", -9, 4, "end"), [(1, 0, -10), (2, -1, -9), (3, -8, 15)],
          (4, -24))
    panel(hx, hy, "from z = −3", C_Z[:5], C_Z[-1], C_W[-1], ("start", 8, -9, "start"),
          [(1, -9, -5), (2, -9, -6), (3, 0, -9), (4, 11, -6)], (4, -24))
    # legend under both panels (four rows on a phone, two on a wide screen)
    ly = (gy + ph + 50) if not stack else (hy + ph + 50)
    items = [(0, 0), (1, 0), (0, 1), (1, 1)] if not stack else [(0, 0), (0, 1), (0, 2), (0, 3)]
    pos = [(40 + 152 * c, ly + 17 * r) for c, r in items] if not stack else [(40, ly + 15 * r) for _, r in items]
    (x, y), (x2, y2), (x3, y3), (x4, y4) = pos
    s.circle(x + 4, y - 3.6, 4.6, fill=GOLD, stroke=GOLD_INK, sw=1.5)
    s.text(x + 14, y, "start", size=sz, weight=600, fill=GOLD_INK)
    s.line(x2 + (0 if stack else 12), y2 - 3.6, x2 + (18 if stack else 30), y2 - 3.6, stroke=FLAME_INK, w=1.5, dash="3 2")
    s.circle(x2 + (9 if stack else 21), y2 - 3.6, 3.2, fill=WHITE, stroke=FLAME_INK, sw=1.6)
    s.text(x2 + (24 if stack else 36), y2, "ball, γ = 0.8, step by step", size=sz, weight=600, fill=FLAME_INK)
    s.circle(x3 + 4, y3 - 3.6, 5.6, fill=MINT_T, stroke=MINT_INK, sw=1.8)
    s.text(x3 + 14, y3, "where the ball settles", size=sz, weight=600, fill=MINT_INK)
    s.rect(x4 - 0.8, y4 - 8.4, 9.6, 9.6, fill=WHITE, stroke=STEEL_INK, sw=1.8)
    s.text(x4 + 14, y4, "where the walker ends", size=sz, weight=600, fill=STEEL_INK)
    return s.render()


NEW_FIGURES: dict[str, Callable[..., str]] = {
    "ep12-v-levels-off": v_levels_off,
    "ep12-valley-paths": valley_paths,
    "ep12-two-knobs": two_knobs,
    "ep12-two-valleys": two_valleys,
}
# The phone versions: the two-panel figures stacked one above the other (see site_figures_new.py). v-levels-off is one
# panel, 308 units wide with every label 10.2 or more, so its phone version is the same drawing.
NEW_STACKED: dict[str, Callable[[str], str]] = {name: (lambda uid, fn=fn: fn(uid, True)) for name, fn in NEW_FIGURES.items()}
