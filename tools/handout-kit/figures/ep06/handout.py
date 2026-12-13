"""Episode 6 handout extras: the contour map at (3, 2), the blank and answered f(eta) axes, probability against
target, and the summary's one-step-downhill picture.

Follows figures/ep09/handout.py (the frozen API). Every number a figure draws is computed below from the
episode's rules and asserted against the values worksheet.md, summary.md and the notebook state.
"""
from __future__ import annotations

import math
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from handout_types import (
    Chain,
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
    MINT,
    MINT_INK,
    MINT_T,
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
def f(z1, z2):
    return z1 * z1 + 2 * z2 * z2


def grad(z1, z2):
    return 2 * z1, 4 * z2                       # power rule on each variable, the other frozen


def step_height(start, eta):
    g = grad(*start)
    return f(start[0] - eta * g[0], start[1] - eta * g[1])


START = (3, 2)
G = grad(*START)
assert f(*START) == 17 and G == (6, 8) and math.hypot(*G) == 10                         # Problem 1
assert [round(c, 2) for c in (math.sqrt(2), 1.0)] == [1.41, 1.0]
SEMI = {c: (math.sqrt(c), math.sqrt(c / 2)) for c in (2, 5, 10, 17)}                    # contours of the map
assert [(round(a, 2), round(b, 2)) for a, b in SEMI.values()] == [(1.41, 1.0), (2.24, 1.58), (3.16, 2.24), (4.12, 2.92)]
assert abs(f(*START) - 17) < 1e-12 and abs(SEMI[17][0] ** 2 / 2 * 0 + f(START[0], START[1]) - 17) < 1e-12
assert (round(step_height(START, 0.05), 2), round(step_height(START, 1), 2)) == (12.41, 81)  # Problem 4
for eta in (0.05, 0.3, 0.5, 0.6, 0.7, 1.0):                                                 # Problem 5: f(eta)
    assert abs(step_height(START, eta) - (17 - 100 * eta + 164 * eta ** 2)) < 1e-9
F5 = lambda e: 17 - 100 * e + 164 * e * e
LIMIT5, BEST5 = 100 / 164, 50 / 164
assert round(LIMIT5, 3) == 0.610 and round(BEST5, 3) == 0.305 and round(F5(BEST5), 2) == 1.76
assert (round(F5(0.5), 2), round(F5(0.6), 2), round(F5(0.7), 2)) == (8, 16.04, 27.36)       # Problems 6 and 8
assert abs(F5(LIMIT5) - 17) < 1e-9
assert math.degrees(math.acos(34 / (10 * math.sqrt(13)))) - 19.4 < 0.05                      # Problem 7 (not printed)

PW = {"mat": 0.50, "floor": 0.25, "sofa": 0.15, "other": 0.10}                              # Problem 2
TARGET = {"mat": 1, "floor": 0, "sofa": 0, "other": 0}
SLOPES = {w: round(PW[w] - TARGET[w], 2) for w in PW}
assert abs(sum(PW.values()) - 1) < 1e-12 and abs(sum(SLOPES.values())) < 1e-12
assert list(SLOPES.values()) == [-0.5, 0.25, 0.15, 0.1]

# summary: the episode's start (1, 1)
S0 = (1, 1)
GS = grad(*S0)
assert f(*S0) == 3 and GS == (2, 4) and round(math.hypot(*GS), 2) == 4.47
assert (round(step_height(S0, 0.1), 2), round(step_height(S0, 1), 2)) == (1.36, 19)
P01 = (S0[0] - 0.1 * GS[0], S0[1] - 0.1 * GS[1])
P1 = (S0[0] - GS[0], S0[1] - GS[1])
assert (round(P01[0], 2), round(P01[1], 2)) == (0.8, 0.6) and P1 == (-1, -3)
FS = lambda e: 3 - 20 * e + 36 * e * e
for eta in (0.1, 0.278, 1.0):
    assert abs(step_height(S0, eta) - FS(eta)) < 1e-9
LIM_S, BEST_S = 20 / 36, 10 / 36
assert round(LIM_S, 3) == 0.556 and round(BEST_S, 3) == 0.278 and round(FS(BEST_S), 3) == 0.222
ANGLE_S = math.degrees(math.acos(6 / (math.sqrt(20) * math.sqrt(2))))
assert round(ANGLE_S, 1) == 18.4
assert (5 / 18, 5 / 9) == (10 / 36, 20 / 36)                                                # Problem 10
assert abs(20 / 72 - 5 / 18) < 1e-12 and abs(100 / 328 - 25 / 82) < 1e-12


def _dir_deg(v):
    return math.degrees(math.atan2(v[1], v[0]))


# ---------------------------------------------------------------- W1: contour map of the bowl at (3, 2)
def _arc(s, cx, cy, r, a0, a1, stroke):
    """A circular arc in screen coordinates from math angle a0 to a1 (degrees, y up), radius r."""
    pts = []
    for i in range(21):
        a = math.radians(a0 + (a1 - a0) * i / 20)
        pts.append((cx + r * math.cos(a), cy - r * math.sin(a)))
    s.path(s.polyline_points(pts), stroke=stroke, w=1.3)


def contour_map(uid: str) -> str:
    """Beside Problems 3 and 7 at 3.6in (346px) for 350 units (k = 0.99): labels 9.8 units or more print at 7.3pt."""
    s = Svg(350, 292, uid, "Contour map of the bowl f = z1 squared plus 2 z2 squared, with the bottom of the bowl and "
                           "the point (3, 2) marked. From the point: the gradient arrow and the minus-gradient arrow, "
                           "each drawn one fifth size, three unit directions, and a dotted line to the bottom. The "
                           "angle between minus the gradient and the bottom is left blank")
    u, cx, cy = 29.0, 175.0, 144.0

    def P(z1, z2):
        return cx + z1 * u, cy - z2 * u
    s.line(cx - 5 * u, cy, cx + 5 * u + 4, cy, stroke=RULE, w=0.9)
    s.line(cx, cy + 4 * u, cx, cy - 4 * u - 4, stroke=RULE, w=0.9)
    for t in (-4, -3, -2, -1, 1, 2, 3, 4):
        s.line(cx + t * u, cy - 2.5, cx + t * u, cy + 2.5, stroke=GREY_L, w=1)
    s.text(cx + u, cy - 5, "1", size=9.8, fill=GREY, anchor="middle")   # ticks 1 apart; other numbers sit on contours
    s.text(cx + 5 * u + 6, cy + 14, "z₁", size=10.4, weight=700, anchor="end", italic=True)
    s.text(cx - 6, cy - 4 * u + 4, "z₂", size=10.4, weight=700, italic=True, anchor="end")
    for c, (a, b) in SEMI.items():
        gold = c == 17
        s.add(f'<ellipse cx="{fmt(cx)}" cy="{fmt(cy)}" rx="{fmt(a * u)}" ry="{fmt(b * u)}" fill="none" '
              f'stroke="{GOLD_INK if gold else GREY_L}" stroke-width="{1.9 if gold else 1}"/>')
        s.text(cx + 3, cy - b * u - 2.5, num(c), size=9.8, fill=GOLD_INK if gold else GREY, weight=700 if gold else 400)
    s.text(8, 14, "contours f = 2, 5, 10, 17", size=9.8, fill=GREY)
    bx, by = P(0, 0)
    s.line(bx - 4, by - 4, bx + 4, by + 4, stroke=NAVY, w=1.8)
    s.line(bx - 4, by + 4, bx + 4, by - 4, stroke=NAVY, w=1.8)
    s.text(bx - 6, by + 16, "bottom", size=9.8, weight=700, anchor="end")
    px, py = P(*START)
    for (dx, dy), lab, (ox, oy, anc) in (((1, 0), "(1, 0)", (4, 14, "start")), ((0, 1), "(0, 1)", (-5, 4, "end")),
                                        ((0.6, 0.8), "(0.6, 0.8)", (9, 10, "start"))):
        s.line(px, py, px + dx * u, py - dy * u, stroke=STEEL_INK, w=1.3, arrow=True)
        s.text(px + dx * u + ox, py - dy * u + oy, lab, size=9.8, weight=600, fill=STEEL_INK, anchor=anc)
    gx, gy = G[0] / 5, G[1] / 5
    s.line(px, py, px + gx * u, py - gy * u, stroke=FLAME_INK, w=2.2, arrow=True)
    s.text(px + gx * u - 4, py - gy * u - 5, "gradient (⅕ size)", size=9.8, weight=700, fill=FLAME_INK, anchor="end")
    s.line(px, py, px - gx * u, py + gy * u, stroke=MINT_INK, w=2.2, arrow=True)
    tx, ty = px - gx * u, py + gy * u
    s.line(tx + 2, ty + 5, tx + 22, cy + 3.0 * u + 7, stroke=MINT_INK, w=0.9)
    s.text(tx + 20, cy + 3.0 * u + 19, "−gradient (⅕ size)", size=9.8, weight=700, fill=MINT_INK)
    s.line(px, py, bx, by, stroke=VIOLET_INK, w=1.6, dash="1.5 3.5")
    s.circle(px, py, 5, fill=GOLD, stroke=GOLD_INK, sw=1.6)
    a_m, a_b = _dir_deg((-G[0], -G[1])) % 360, _dir_deg((-START[0], -START[1])) % 360
    _arc(s, px, py, 42, min(a_m, a_b), max(a_m, a_b), NAVY)
    mid = math.radians((a_m + a_b) / 2)
    ax, ay = px + 42 * math.cos(mid), py - 42 * math.sin(mid)
    s.line(ax - 2, ay - 2, ax - 60, ay - 12, stroke=NAVY, w=0.9)
    s.text(ax - 62, ay - 9, "angle = ?", size=10.2, weight=700, anchor="end")
    s.text(8, 284, "(3, 2)", size=9.8, weight=700, fill=GOLD_INK)
    s.text(46, 284, "= your point, on the f = 17 contour", size=9.8, fill=GREY)
    return s.render()


# ---------------------------------------------------------------- W2: f(eta) axes (blank, and the answer)
def _eta_axes(uid: str, answer: bool) -> str:
    """In a work area at 3.1in (298px) for 320 units (k = 0.93): labels 10.2 units or more print at 7.1pt."""
    s = Svg(320, 224, uid, "Axes for the height f against the step size eta, eta from 0 to 0.8 and f from 0 to 30, "
                           "with the start height 17 as a dashed line" + (
                               ". The curve 17 minus 100 eta plus 164 eta squared dips to 1.76 at eta 0.305, comes back "
                               "to 17 at 0.610 and climbs steeply after" if answer else ""))
    L, R, T, B = 40, 306, 16, 184
    e_hi, f_hi = 0.8, 30.0

    def X(e):
        return L + e / e_hi * (R - L)

    def Y(v):
        return B - v / f_hi * (B - T)
    for t in range(9):
        e = t / 10
        s.line(X(e), T, X(e), B, stroke=RULE, w=0.6)
        s.line(X(e), B, X(e), B + 3, stroke=NAVY, w=1)
        s.text(X(e), B + 14, num(e, 1) if t else "0", size=10.2, fill=GREY, anchor="middle")
    for v in range(0, 31, 5):
        s.line(L, Y(v), R, Y(v), stroke=RULE, w=0.6)
        s.line(L - 3, Y(v), L, Y(v), stroke=NAVY, w=1)
        s.text(L - 6, Y(v) + 3.5, str(v), size=10.2, fill=GREY, anchor="end")
    s.line(L, B, R + 3, B, stroke=NAVY, w=1.2)
    s.line(L, B, L, T - 3, stroke=NAVY, w=1.2)
    s.text((L + R) / 2, B + 29, "step size η", size=10.4, weight=700, anchor="middle")
    s.add(f'<text transform="translate(11 {fmt((T + B) / 2)}) rotate(-90)" font-size="10.4" font-weight="700" '
          f'fill="{NAVY}" text-anchor="middle">height f</text>')
    s.line(L, Y(17), R, Y(17), stroke=FLAME_INK, w=1.3, dash="5 3")
    if answer:                           # the right end is where the curve crosses the line
        s.text(X(0.1), Y(17) - 5, "start: f = 17", size=10.2, weight=700, fill=FLAME_INK)
    else:
        s.text(R - 2, Y(17) - 5, "start: f = 17", size=10.2, weight=700, fill=FLAME_INK, anchor="end")
    s.text(R - 2, 12, "η = 1 gives 81: off the chart", size=10.2, fill=GREY, italic=True, anchor="end")
    if answer:
        es = [i / 400 for i in range(321)]
        pts = [(X(e), Y(F5(e))) for e in es if F5(e) <= f_hi]
        below = [(X(e), Y(F5(e))) for e in es if F5(e) <= 17 and e <= LIMIT5]
        s.path("M" + " L".join(f"{fmt(x)},{fmt(y)}" for x, y in below) + f" L{fmt(X(LIMIT5))},{fmt(Y(17))} "
               f"L{fmt(X(0))},{fmt(Y(17))} z", fill=MINT_T, stroke="none")
        s.path(s.polyline_points(pts), stroke=NAVY, w=1.9)
        # the limit as a gold bar on the start line, so the eta = 0.6 point (just left of it) stays visible
        s.line(X(LIMIT5), Y(17) - 9, X(LIMIT5), Y(17) + 9, stroke=GOLD_INK, w=3, cap="butt")
        s.text(X(LIMIT5) - 6, Y(17) - 12, "limit 0.610", size=10.2, weight=700, fill=GOLD_INK, anchor="end")
        for e, ink, lab, dx, dy, anc, fill in ((0.05, NAVY, "0.05: 12.41", 6, -8, "start", "#ffffff"),
                                              (0.5, NAVY, "0.5: 8", 6, 12, "start", "#ffffff"),
                                              (0.6, NAVY, "0.6: 16.04", 6, 14, "start", "#ffffff"),
                                              (0.7, FLAME_INK, "0.7: 27.36", -7, 3, "end", FLAME)):
            s.circle(X(e), Y(F5(e)), 3.6, fill=fill, stroke=ink, sw=1.5)
            s.text(X(e) + dx, Y(F5(e)) + dy, lab, size=10.2, weight=700, fill=ink, anchor=anc)
        s.circle(X(BEST5), Y(F5(BEST5)), 4.4, fill=MINT, stroke=MINT_INK, sw=1.6)
        s.text(X(BEST5), Y(F5(BEST5)) - 22, "best 0.305: 1.76", size=10.2, weight=700, fill=MINT_INK, anchor="middle")
        s.line(X(BEST5), Y(F5(BEST5)) - 18, X(BEST5), Y(F5(BEST5)) - 6, stroke=MINT_INK, w=0.9)
    return s.render()


def eta_blank(uid: str) -> str:
    return _eta_axes(uid, False)


def eta_answer(uid: str) -> str:
    return _eta_axes(uid, True)


# ---------------------------------------------------------------- W3: probability against target (Problem 2)
def prob_target(uid: str) -> str:
    """Beside Problem 2 at 3.2in (307px) for 320 units (k = 0.96): labels 9.8 units or more print at 7.1pt."""
    s = Svg(320, 178, uid, "For the words mat, floor, sofa and other, a bar for the probability (0.50, 0.25, 0.15, "
                           "0.10) and an outlined bar for the target (1, 0, 0, 0), with a blank box under each word "
                           "for slope = p minus target and a blank for the sum")
    L, B, T = 30, 112, 30
    words = list(PW)
    s.rect(L + 6, 4, 14, 11, fill=STEEL_T, stroke=STEEL_INK, sw=1)
    s.text(L + 24, 13, "probability p", size=9.8, weight=600)
    s.rect(L + 112, 4, 14, 11, fill="#ffffff", stroke=NAVY, sw=1.6, dash="3 2")
    s.text(L + 130, 13, "target", size=9.8, weight=600)
    for t in (0, 0.5, 1):
        y = B - t * (B - T)
        s.line(L, y, 316, y, stroke=RULE, w=0.6)
        s.text(L - 5, y + 3.5, num(t, 1) if 0 < t < 1 else str(int(t)), size=9.8, fill=GREY, anchor="end")
    s.line(L, B, 316, B, stroke=NAVY, w=1.2)
    s.line(L, B, L, T - 6, stroke=NAVY, w=1.2)
    for i, w in enumerate(words):
        x = L + 6 + i * 70
        hp, ht = PW[w] * (B - T), TARGET[w] * (B - T)
        s.rect(x, B - hp, 26, hp, fill=STEEL_T, stroke=STEEL_INK, sw=1)
        s.text(x + 13, B - hp - 3, f"{PW[w]:.2f}", size=9.8, weight=700, anchor="middle")
        if ht:
            s.rect(x + 28, B - ht, 26, ht, fill="#ffffff", stroke=NAVY, sw=1.6, dash="3 2")
        else:
            s.line(x + 28, B - 0.8, x + 54, B - 0.8, stroke=NAVY, w=1.8)
        s.text(x + 41, B - ht - 3 if ht else B - 5, str(TARGET[w]), size=9.8, weight=700, anchor="middle", fill=GREY)
        s.text(x + 27, B + 14, w, size=9.8, weight=700, anchor="middle")
        s.rect(x - 1, B + 21, 56, 24, fill="#ffffff", stroke=GREY_L, sw=1.1, rx=4)
    s.text(2, B + 36, "p −", size=9.8, weight=600, fill=GREY) if False else None
    s.text(L + 6, B + 60, "slope = p − target in each box", size=9.8, fill=GREY, italic=True)
    s.text(L + 6, B + 75, "sum =", size=10.4, weight=700)
    s.line(L + 46, B + 76, L + 116, B + 76, stroke=NAVY, w=1.2)
    return s.render()


# ---------------------------------------------------------------- S1: one step downhill, and where it lands
def step_downhill(uid: str) -> str:
    """Summary "rules" slot (foot of the Rules card, 314px wide): 314 units, k = 1, labels 9.8 units or more print
    at 7.4pt. Left: the bowl around the start (1, 1), with the eta = 0.1 and eta = 1 landings on the one line of
    steepest descent. Right: the curve behind them, f(eta) = 3 - 20 eta + 36 eta squared."""
    s = Svg(314, 212, uid, "Contours f = 1 and f = 3 of the bowl z1 squared plus 2 z2 squared. From the start (1, 1) "
                           "the steepest-down line passes eta = 0.1 at (0.8, 0.6), height 1.36, down, and eta = 1 at "
                           "(-1, -3), height 19, up; it misses the bottom (0, 0) by 18.4 degrees. Beside it the curve "
                           "f(eta) = 3 - 20 eta + 36 eta squared: below 3 until eta = 0.556, lowest 0.222 at 0.278")
    u, cx, cy = 40.0, 72.0, 72.0                   # 1 unit = 40px on both axes, so the ellipses are true

    def X(z):
        return cx + z * u

    def Y(z):
        return cy - z * u
    s.line(X(-1.78), cy, X(1.78), cy, stroke=RULE, w=0.8)
    s.line(cx, Y(1.45), cx, Y(-3.25), stroke=RULE, w=0.8)
    for c in (1, 3):
        gold = c == 3
        s.add(f'<ellipse cx="{fmt(cx)}" cy="{fmt(cy)}" rx="{fmt(math.sqrt(c) * u)}" ry="{fmt(math.sqrt(c / 2) * u)}" '
              f'fill="none" stroke="{GOLD_INK if gold else GREY_L}" stroke-width="{1.7 if gold else 1}"/>')
    s.text(X(-0.35), Y(math.sqrt(1.5)) - 4, "f = 3", size=9.8, weight=700, fill=GOLD_INK, anchor="middle")
    s.line(X(0) - 3.5, Y(0) - 3.5, X(0) + 3.5, Y(0) + 3.5, stroke=NAVY, w=1.6)
    s.line(X(0) - 3.5, Y(0) + 3.5, X(0) + 3.5, Y(0) - 3.5, stroke=NAVY, w=1.6)
    s.text(X(0) - 6, Y(0) + 16, "bottom", size=9.8, weight=700, anchor="end")
    # the line of steepest descent from (1, 1): eta = 0.1 lands at P01, eta = 1 at P1
    s.line(X(1), Y(1), X(P1[0]), Y(P1[1]), stroke=FLAME_INK, w=1.3, dash="5 3")
    s.line(X(1), Y(1), X(0), Y(0), stroke=VIOLET_INK, w=1.5, dash="1.5 3.5")
    s.line(X(1), Y(1), X(P01[0]) + 1.5, Y(P01[1]) - 3, stroke=MINT_INK, w=2.2, arrow=True)
    s.circle(X(P01[0]), Y(P01[1]), 3.4, fill=MINT, stroke=MINT_INK, sw=1.3)
    s.text(X(P01[0]) + 2, Y(P01[1]) + 17, "η = 0.1", size=9.8, weight=700, fill=MINT_INK)
    px, py = X(P1[0]), Y(P1[1])
    s.line(px - 4, py - 4, px + 4, py + 4, stroke=FLAME_INK, w=1.8)
    s.line(px - 4, py + 4, px + 4, py - 4, stroke=FLAME_INK, w=1.8)
    s.text(px + 8, py + 4, "η = 1", size=9.8, weight=700, fill=FLAME_INK)
    s.circle(X(1), Y(1), 4.4, fill=GOLD, stroke=GOLD_INK, sw=1.5)
    s.text(X(1) + 2, Y(1) - 8, "start (1, 1)", size=9.8, weight=700, anchor="middle")
    a_m, a_b = _dir_deg((-GS[0], -GS[1])) % 360, _dir_deg((-1, -1)) % 360
    _arc(s, X(1), Y(1), 34, min(a_m, a_b), max(a_m, a_b), NAVY)
    s.text(X(1) - 46, Y(1) + 34, f"{ANGLE_S:.1f}°", size=9.8, weight=700, anchor="end")
    s.line(X(1) - 44, Y(1) + 30, X(1) - 23, Y(1) + 27, stroke=NAVY, w=0.8)
    # the curve behind both steps: f(eta) = 3 - 20 eta + 36 eta^2
    ix0, ix1, iy0, iy1 = 178, 296, 26, 96
    e_hi, f_hi = 0.7, 6.0

    def IX(e):
        return ix0 + e / e_hi * (ix1 - ix0)

    def IY(v):
        return iy1 - v / f_hi * (iy1 - iy0)
    s.text(ix0 - 22, 11, "f(η) = 3 − 20η + 36η²", size=10, weight=700)
    for v in (0, 3, 6):
        s.line(ix0 - 3, IY(v), ix0, IY(v), stroke=NAVY, w=1)
        s.text(ix0 - 6, IY(v) + 3.5, str(v), size=9.8, fill=GREY, anchor="end")
    for e in (0, 0.2, 0.4, 0.6):
        s.line(IX(e), iy1, IX(e), iy1 + 3, stroke=NAVY, w=1)
        s.text(IX(e), iy1 + 13, num(e, 1) if e else "0", size=9.8, fill=GREY, anchor="middle")
    s.line(ix0, iy1, ix1 + 3, iy1, stroke=NAVY, w=1.2)
    s.line(ix0, iy1, ix0, iy0 - 4, stroke=NAVY, w=1.2)
    s.text(ix1 + 6, iy1 + 4, "η", size=10.4, weight=700, italic=True)
    s.line(ix0, IY(3), ix1, IY(3), stroke=FLAME_INK, w=1.1, dash="4 3")
    es = [i / 200 for i in range(141)]
    s.path(s.polyline_points([(IX(e), IY(FS(e))) for e in es if FS(e) <= f_hi]), stroke=NAVY, w=1.8)
    s.circle(IX(0.1), IY(FS(0.1)), 3.2, fill=MINT, stroke=MINT_INK, sw=1.3)
    s.text(IX(0.1) + 3, IY(FS(0.1)) + 13, "0.1", size=9.8, weight=700, fill=MINT_INK, anchor="end")   # the filled dot
    s.circle(IX(BEST_S), IY(FS(BEST_S)), 3.6, fill="#ffffff", stroke=MINT_INK, sw=1.6)
    s.line(IX(BEST_S), IY(FS(BEST_S)) - 5, IX(BEST_S), IY(FS(BEST_S)) - 13, stroke=MINT_INK, w=0.9)    # leader to the hollow dot
    s.text(IX(BEST_S), IY(FS(BEST_S)) - 15, f"best {num(BEST_S, 3)}", size=9.8, weight=700, fill=MINT_INK, anchor="middle")
    s.circle(IX(LIM_S), IY(3), 3.6, fill=GOLD, stroke=GOLD_INK, sw=1.4)
    s.text(IX(LIM_S) - 7, IY(3) - 6, f"limit {num(LIM_S, 3)}", size=9.8, weight=700, fill=GOLD_INK, anchor="end")
    x0 = 160
    s.text(x0, 136, f"η = 0.1: height {num(step_height(S0, 0.1), 2)}, down", size=9.8, weight=700, fill=MINT_INK)
    s.text(x0, 151, f"η = 1: height {num(step_height(S0, 1), 2)}, up", size=9.8, weight=700, fill=FLAME_INK)
    s.text(x0, 166, "(off this chart)", size=9.8, fill=GREY)
    s.text(x0, 186, "−∇f misses the bottom", size=9.8, fill=GREY)
    s.text(x0, 200, f"by {ANGLE_S:.1f}°", size=9.8, fill=GREY)
    return s.render()


FIGURES = {"contour-map": contour_map, "eta-blank": eta_blank, "eta-answer": eta_answer,
           "prob-target": prob_target, "step-downhill": step_downhill}

WORKSHEET = [
    Place("prob-target", "problem:2", "Slope = probability minus target. Fill each box, then the sum.", width="3.2in"),
    Place("contour-map", "problem:3", "The bowl at (3, 2). Arrows from your point: the gradient and minus the gradient "
                                      "(both drawn at ⅕ size) and three unit directions.", width="3.6in"),
    Place("contour-map", "problem:7", "Is the steepest way down (−∇f) the same direction as the line to the bottom?",
          width="3.6in"),
    Place("eta-answer", "answer:5", "Problem 5 on the axes: the dip, the best step 0.305 and the limit 0.610.", width="3.3in"),
]
SUMMARY = [Place("step-downhill", "rules")]
PROCEDURE = [("Partial derivatives", "freeze the rest"), ("Gradient", "the vector of slopes"),
             ("Step", "z − η × gradient"), ("Check the height fell", "η below the limit")]

WORKSPACE = {
    1: [Template("(a) f(3, 2) = 9 + 2 × __ = 9 + __ = __"), Template("(b) ∂f/∂z₂ = 4 × __ = __"),
        Template("(c) ∇f = (__, __) ; length = √(__ + __) = __"), Lines(1)],
    2: [Lines(2, "What does the sum tell you?")],
    3: [Template("(a) ∇f · (1, 0) = (__, __) · (1, 0) = __"), Template("(b) ∇f · (0, 1) = __"),
        Template("(c) ∇f · (0.6, 0.8) = __ × 0.6 + __ × 0.8 = __"),
        Template("(d) steepest: __ ; slope along (−0.6, −0.8) = __")],
    4: [Table(["", "η = 0.05", "η = 1"], [["step: η × ∇f", "", ""], ["new point", "", ""], ["height", "", ""]], wide=True,
              full=True),
        Template("(c) the step that went downhill: η = __")],
    5: [Row(Lines(6, "(a) expand (3 − 6η)², then 2(2 − 8η)², then add:"),
            Fig("eta-blank", width="3.1in", caption="Sketch f(η) here once you have it.")),
        Template("f(η) = __ − __η + __η²"),
        Template("(b) check: η = 0.05 → __ ; η = 1 → __"),
        Lines(3, "(c) 164η² < 100η, so η < __ ÷ __ = __ ≈ __"),
        Lines(2, "(d) best step = half the limit = __ ; f there = __")],
    6: [Ticks("Guess first: η = 0.5 lands", ["below 17", "above 17"]),
        Ticks("Guess first: η = 0.7 lands", ["below 17", "above 17"]),
        Row(Template("(b) η = 0.5: 17 − __ + __ = __\nη = 0.7: 17 − __ + __ = __"),
            Fig("eta-blank", width="3.1in", caption="Mark both heights."))],
    7: [Template("(a) −∇f = (__, __)\nratios: __ ÷ (−3) = __ , __ ÷ (−2) = __ ; same direction?  yes / no"),
        Template("(b) dot = __ ; lengths __ and __ ; cos = __ ; angle = __ degrees")],
    8: [Lines(3, "Height at η = 0.6:"), Lines(2, "What went wrong?")],
    9: [Chain(["g(2)", "f′(g(2))", "g′", "chain slope"], ops=["→", "×", "="]),
        Lines(1, "(b) the long way: f(g(z)) = __ ; slope = __ ; at z = 2: __")],
    10: [Table(["", "point (3, 2)", "point (1, 1)"],
               [["g₁² + g₂²", "", ""], ["g₁² + 2g₂²", "", ""], ["best η", "", ""], ["limit η", "", ""]], wide=True,
               full=True),
         Template("(a) at (3, 2): f(η) = 17 − __η + __η²")],
}
