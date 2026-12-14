"""Episode 12 handout extras: velocity building up to its top speed, the valley and the stretched-bowl sketch axes,
and the summary's staircase. Same shape as figures/ep09/handout.py (read its header for the API and the rules).

Truth: every number drawn is computed from the ball's rule (v <- gamma v + push, z <- z - v) and asserted against the
values worksheet.md and summary.md state (exact fractions via Fraction where the worksheet uses them). Worksheet
figures carry no answers; the answer versions go on the Answers pages.
"""
from __future__ import annotations

import sys
from fractions import Fraction as Fr
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from handout_types import Dots, Fig, Lines, Place, Row, Table, Template, Ticks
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

try:  # a translated edition spaces legend items by the longer of the English and translated label
    from i18n import label_len
except ImportError:  # drawn on its own, outside the build: English
    label_len = len

WHITE = "#ffffff"


# ---------------------------------------------------------------- numbers from the episode
def speeds(push, g, n):
    """v after steps 1..n under a steady push (the flat stretch)."""
    out, v = [], 0
    for _ in range(n):
        v = g * v + push
        out.append(v)
    return out


V9 = speeds(1.0, 0.9, 12)                                  # Problem 0 / summary, ten-thousandths
assert [round(v, 3) for v in V9[:3]] == [1, 1.9, 2.71] and round(V9[3], 3) == 3.439 and round(V9[-1], 3) == 7.176
assert [round(v, 3) for v in V9] == [1, 1.9, 2.71, 3.439, 4.095, 4.686, 5.217, 5.695, 6.126, 6.513, 6.862, 7.176]
TOP9 = 1.0 / (1 - 0.9)
assert round(TOP9, 9) == 10
V5 = speeds(3.0, 0.5, 6)                                   # answer 1: push 3, gamma 0.5
assert [round(v, 4) for v in V5[:5]] == [3, 4.5, 5.25, 5.625, 5.8125] and abs(3 / (1 - 0.5) - 6) < 1e-12
V8 = speeds(1.0, 0.8, 6)                                   # answer 2: push 1, gamma 0.8
assert [round(v, 3) for v in V8[:6]] == [1, 1.8, 2.44, 2.952, 3.362, 3.689] and abs(1 / (1 - 0.8) - 5) < 1e-9


def run_steps(push, g, dist=1.0):
    v = z = 0.0
    n = 0
    while z < dist - 1e-12:
        v = g * v + push
        z += v
        n += 1
    return n


assert (run_steps(1e-4, 0.8), run_steps(1e-4, 0.0), run_steps(1e-4, 0.9)) == (2004, 10000, 1009)   # answer 3, summary


def ball(g, z0=Fr(1), n=4, push_of=lambda z: z / 2):
    """The valley z^2 with eta = 1/4: push = z/2. Returns [(v, z)] for steps 0..n, exact."""
    v, z, out = Fr(0), z0, [(Fr(0), z0)]
    for _ in range(n):
        v = g * v + push_of(z)
        z = z - v
        out.append((v, z))
    return out


B4 = ball(Fr(1, 4))
assert [str(z) for _, z in B4] == ["1", "1/2", "1/8", "-1/32", "-7/128"] and [str(v) for v, _ in B4] == ["0", "1/2", "3/8", "5/32", "3/128"]
WALK4 = [Fr(1, 2) ** k for k in range(5)]
assert [str(z) for z in WALK4] == ["1", "1/2", "1/4", "1/8", "1/16"]
B7 = ball(Fr(3, 4))
assert [str(z) for _, z in B7] == ["1", "1/2", "-1/8", "-17/32", "-73/128"] and [str(v) for v, _ in B7] == ["0", "1/2", "5/8", "13/32", "5/128"]
assert round(float(B7[4][1]), 3) == -0.570 and round(float(B4[3][1]), 3) == -0.031 and round(float(B4[4][1]), 3) == -0.055
# Problem 6: z1^2 + 25 z2^2, eta = 0.04, gamma = 1/4: steep push = 2 z2, walker factor 1 - 2 = -1
B6 = ball(Fr(1, 4), push_of=lambda z: 2 * z)
assert [str(z) for _, z in B6] == ["1", "-1", "1/2", "-1/8", "-1/32"] and [str(v) for v, _ in B6] == ["0", "2", "-3/2", "5/8", "-3/32"]
WALK6 = [(-1) ** k for k in range(5)]
# Problem 5: the saddle z2, push -0.2 z2, gamma 0.5 (hundredths); walker multiplies by 1.2
S5 = ball(Fr(1, 2), z0=Fr(1), n=3, push_of=lambda z: -Fr(1, 5) * z)
assert [float(z) for _, z in S5] == [1, 1.2, 1.54, 2.018] and [float(v) for v, _ in S5] == [0, -0.2, -0.34, -0.478]
# Problem 6b: push 0.08 z1
S6B = ball(Fr(1, 4), n=2, push_of=lambda z: Fr(2, 25) * z)
assert [float(v) for v, _ in S6B] == [0, 0.08, 0.0936] and [float(z) for _, z in S6B] == [1, 0.92, 0.8264]
# summary mistake: gamma 0.9 in the valley with eta = 0.25 gives z = 0.5, -0.2, -0.73, -0.84 (rounded)
_b9 = ball(Fr(9, 10), n=4)
assert [round(float(z), 2) for _, z in _b9[1:]] == [0.5, -0.2, -0.73, -0.84]
assert abs(0.99 ** 100 - 0.366) < 1e-3


# ---------------------------------------------------------------- drawing helpers
class Frame:
    def __init__(self, x0, x1, y0, y1, px0, px1, pyb, pyt):
        self.x0, self.x1, self.y0, self.y1 = x0, x1, y0, y1
        self.px0, self.px1, self.pyb, self.pyt = px0, px1, pyb, pyt

    def X(self, v):
        return self.px0 + (v - self.x0) / (self.x1 - self.x0) * (self.px1 - self.px0)

    def Y(self, v):
        return self.pyb - (v - self.y0) / (self.y1 - self.y0) * (self.pyb - self.pyt)


def axes_box(s: Svg, f: Frame, xticks, yticks, xlabel, ylabel, tick=9.8, yfmt=num, zero_bold=True):
    for t in xticks:
        s.line(f.X(t), f.pyt, f.X(t), f.pyb, stroke=RULE, w=0.7)
    for t in yticks:
        s.line(f.px0, f.Y(t), f.px1, f.Y(t), stroke=RULE, w=0.7)
    zy = f.Y(0) if f.y0 <= 0 <= f.y1 else f.pyb
    s.line(f.px0, zy, f.px1 + 5, zy, stroke=NAVY, w=1.6 if zero_bold else 1.2, arrow=True)
    s.line(f.px0, f.pyb, f.px0, f.pyt - 5, stroke=NAVY, w=1.2, arrow=True)
    for t in xticks:
        s.line(f.X(t), f.pyb - 2.5, f.X(t), f.pyb + 2.5, stroke=NAVY, w=1)
        s.text(f.X(t), f.pyb + 13, num(t), size=tick, fill=GREY, anchor="middle")
    for t in yticks:
        s.line(f.px0 - 2.5, f.Y(t), f.px0 + 2.5, f.Y(t), stroke=NAVY, w=1)
        s.text(f.px0 - 6, f.Y(t) + 3.5, yfmt(t), size=tick, fill=GREY, anchor="end")
    s.text((f.px0 + f.px1) / 2, f.pyb + 28, xlabel, size=10.2, weight=600, anchor="middle")
    s.add(f'<text transform="translate(10 {fmt((f.pyt + f.pyb) / 2)}) rotate(-90)" font-size="10.2" font-weight="600" '
          f'fill="{NAVY}" text-anchor="middle">{ylabel}</text>')


def halo(s: Svg, x, y, text, size=10, weight=700, fill=NAVY, anchor="start"):
    s.add(f'<text x="{fmt(x)}" y="{fmt(y)}" font-size="{size}" font-weight="{weight}" fill="{fill}" '
          f'text-anchor="{anchor}" stroke="#ffffff" stroke-width="3.2" stroke-linejoin="round" paint-order="stroke">'
          f'{text}</text>')


def marker(s: Svg, x, y, kind, color, r=3.8, fill=WHITE):
    """Distinct marker shapes so a grey print still tells the series apart: o circle, s square, ^ triangle."""
    if kind == "s":
        s.rect(x - r, y - r, 2 * r, 2 * r, fill=fill, stroke=color, sw=1.6)
    elif kind == "^":
        s.path(f"M{fmt(x)},{fmt(y - r - 1)} L{fmt(x + r + 1)},{fmt(y + r)} L{fmt(x - r - 1)},{fmt(y + r)} z", stroke=color,
               w=1.5, fill=fill)
    else:
        s.circle(x, y, r, fill=fill, stroke=color, sw=1.6)


def series(s: Svg, f: Frame, pts, color, kind, dash=None, w=1.7):
    xy = [(f.X(a), f.Y(b)) for a, b in pts]
    s.path(s.polyline_points(xy), stroke=color, w=w, dash=dash)
    for x, y in xy:
        marker(s, x, y, kind, color)


# ---------------------------------------------------------------- figure 1: velocity builds up to a top speed
def _staircase(s: Svg, f: Frame, W: int, bars_color=GOLD_T, bars_ink=GOLD_INK, label_first=3):
    axes_box(s, f, list(range(0, 13, 2)), [0, 2, 4, 6, 8, 10], "step", "v, in ten-thousandths")
    bw = (f.X(1) - f.X(0)) * 0.66
    for n, v in enumerate(V9, start=1):
        s.rect(f.X(n) - bw / 2, f.Y(v), bw, f.Y(0) - f.Y(v), fill=bars_color, stroke=bars_ink, sw=0.9)
    for n in range(1, label_first + 1):
        s.text(f.X(n), f.Y(V9[n - 1]) - 4, num(V9[n - 1], 3), size=9.8, weight=700, anchor="middle")
    s.line(f.px0, f.Y(TOP9), f.px1, f.Y(TOP9), stroke=NAVY, w=1.3, dash="5 3")
    s.line(f.px0, f.Y(1), f.px1, f.Y(1), stroke=STEEL_INK, w=1.2, dash="2 2")


def staircase(uid: str, W: int = 278) -> str:
    """Worksheet, right of Problem 0 (278px wide, k = 1). Only Problem 0's own bars; open for the learner's curves."""
    H = 196
    s = Svg(W, H, uid, "Velocity against step on the flat stretch with gamma 0.9 and push 1: bars 1, 1.9, 2.71 and "
                       "on up toward the dashed top speed of 10; the dotted line at 1 is the walker. Open for your own curves")
    f = Frame(0, 12.6, 0, 10.6, 44, W - 10, 160, 12)
    _staircase(s, f, W)
    s.text(f.px0 + 12, f.Y(TOP9) - 5, "top speed = push ÷ (1 − γ) = 10", size=9.8, weight=700)
    halo(s, f.px1, f.Y(1) - 5, "the walker (γ = 0)", size=9.8, weight=600, fill=STEEL_INK, anchor="end")
    s.text(f.px0 + 8, f.Y(8.2) + 4 - 6, "Problems 1 and 2:", size=9.8, fill=GREY, italic=True)
    s.text(f.px0 + 8, f.Y(8.2) + 4 + 6, "sketch yours here", size=9.8, fill=GREY, italic=True)
    return s.render()


def _stair_answer(uid: str, W: int, vs, top, color, kind, name, label_top) -> str:
    H = 196
    s = Svg(W, H, uid, f"Answer: velocity against step for {name}, climbing to its top speed of {num(top)}")
    f = Frame(0, 12.6, 0, 10.6, 44, W - 10, 160, 12)
    axes_box(s, f, list(range(0, 13, 2)), [0, 2, 4, 6, 8, 10], "step", "v, in ten-thousandths")
    s.line(f.px0, f.Y(top), f.px1, f.Y(top), stroke=color, w=1.5, dash="5 3")
    xy = [(f.X(0), f.Y(0))] + [(f.X(n), f.Y(v)) for n, v in enumerate(vs, start=1)]
    s.path(s.polyline_points(xy), stroke=color, w=1.8)
    for n, v in enumerate(vs, start=1):
        marker(s, f.X(n), f.Y(v), kind, color, r=3.2)
    halo(s, f.px1, f.Y(top) - 6, label_top, fill=color, anchor="end")
    for n in (1, 2, 3):
        halo(s, f.X(n) + 6, f.Y(vs[n - 1]) + 12, num(vs[n - 1], 4), size=9.8, weight=700, fill=color)
    return s.render()


def stair_ans1(uid: str) -> str:
    """ANSWER overlay for Problem 1: gamma 0.5, push 3 (3, 4.5, 5.25, 5.625, ... toward 6)."""
    return _stair_answer(uid, 307, V5 + speeds(3.0, 0.5, 12)[6:], 6, MINT_INK, "s", "gamma 0.5, push 3", "top speed 6")


def stair_ans2(uid: str) -> str:
    """ANSWER overlay for Problem 2: gamma 0.8, push 1 (1, 1.8, 2.44, 2.952, ... toward 5)."""
    return _stair_answer(uid, 307, speeds(1.0, 0.8, 12), 5, VIOLET_INK, "^", "gamma 0.8, push 1", "top speed 5")


# ---------------------------------------------------------------- figures 2 and 3: z against step
def _zframe(W, H, ylo, yhi, foot=34):
    return Frame(0, 4, ylo, yhi, 44, W - 14, H - foot, 14)


def _zbase(s: Svg, f: Frame, yticks):
    axes_box(s, f, [0, 1, 2, 3, 4], yticks, "step", "z")
    halo(s, f.px0 + 8, f.Y(0) - 5, "the bottom", size=9.8, weight=700, fill=NAVY)


def valley_blank(uid: str, W: int = 317, H: int = 232) -> str:
    """Worksheet axes for Problems 4 and 7 (3.3in = 317px, k = 1). Only the walker, printed in Problem 4, is drawn."""
    s = Svg(W, H, uid, "Axes for z against step, 0 to 4 and z from minus 1 to 1. The walker's hollow dots at 1, 1/2, "
                       "1/4, 1/8 and 1/16 are drawn; plot the ball yourself")
    f = _zframe(W, H, -1, 1)
    _zbase(s, f, [-1, -0.75, -0.5, -0.25, 0, 0.25, 0.5, 0.75, 1])
    for k, z in enumerate(WALK4):
        marker(s, f.X(k), f.Y(float(z)), "o", STEEL_INK)
    s.text(f.X(1.15), f.Y(0.5) - 8, "the walker (printed in Problem 4)", size=9.8, fill=STEEL_INK, weight=600)
    return s.render()


def _valley_answer(uid, W, H, with_7: bool) -> str:
    s = Svg(W, H, uid, "Answer: z against step in the valley. The walker (1, 1/2, 1/4, 1/8, 1/16) slides in; the ball "
                       "with gamma 1/4 goes 1, 1/2, 1/8, -1/32, -7/128, just past the bottom"
            + ("; gamma 3/4 goes 1, 1/2, -1/8, -17/32, -73/128, far past it" if with_7 else ""))
    f = _zframe(W, H, -1, 1, foot=50)
    _zbase(s, f, [-1, -0.75, -0.5, -0.25, 0, 0.25, 0.5, 0.75, 1])
    series(s, f, [(k, float(z)) for k, z in enumerate(WALK4)], STEEL_INK, "o", dash="4 3", w=1.4)
    series(s, f, [(k, float(z)) for k, (_, z) in enumerate(B4)], MINT_INK, "s")
    if with_7:
        series(s, f, [(k, float(z)) for k, (_, z) in enumerate(B7)], FLAME_INK, "^")
    items = (("walker", STEEL_INK, "o", "4 3"), ("ball, γ = 1/4", MINT_INK, "s", None),
             ("ball, γ = 3/4", FLAME_INK, "^", None))[: 3 if with_7 else 2]
    y, x = H - 6, f.px0
    for name, col, kind, dash in items:
        s.line(x, y - 3.5, x + 24, y - 3.5, stroke=col, w=1.6, dash=dash)
        marker(s, x + 12, y - 3.5, kind, col, r=3)
        s.text(x + 29, y, name, size=9.8, weight=650, fill=col)
        x += 29 + 5.4 * label_len(name) + 10
    if with_7:
        assert B7[1][1] > 0 > B7[2][1] and B4[2][1] > 0 > B4[3][1]
        halo(s, f.px1, f.Y(0.5), "γ = 3/4 crosses at step 2", size=9.8, fill=FLAME_INK, anchor="end")
        halo(s, f.px1, f.Y(0.5) + 13, "γ = 1/4 at step 3", size=9.8, fill=MINT_INK, anchor="end")
    else:
        halo(s, f.px1, f.Y(0.5), "ball crosses the bottom at step 3", size=9.8, fill=MINT_INK, anchor="end")
    if with_7:
        halo(s, f.X(4) - 6, f.Y(float(B7[4][1])) + 14, "−73/128 ≈ −0.57", size=9.8, fill=FLAME_INK, anchor="end")
    return s.render()


def valley_ans4(uid: str) -> str:
    return _valley_answer(uid, 317, 248, False)


def valley_ans7(uid: str) -> str:
    return _valley_answer(uid, 317, 248, True)


def steep_blank(uid: str, W: int = 290, H: int = 178) -> str:
    """Worksheet axes for Problem 6a (the steep knob z2): only the start, z = 1, is marked."""
    s = Svg(W, H, uid, "Axes for z2 against step, 0 to 4 and z2 from minus 1.5 to 1.5, with the start at z2 = 1 marked")
    f = _zframe(W, H, -1.5, 1.5)
    _zbase(s, f, [-1.5, -1, -0.5, 0, 0.5, 1, 1.5])
    s.circle(f.X(0), f.Y(1), 4.6, fill=GOLD, stroke=NAVY, sw=1.5)
    s.text(f.X(0.15), f.Y(1) - 8, "start: z₂ = 1", size=9.8, weight=700, fill=GOLD_INK)
    return s.render()


def steep_answer(uid: str) -> str:
    s = Svg(317, 236, uid, "Answer: on the steep knob the walker bounces 1, -1, 1, -1, 1 forever; the ball goes 1, -1, "
                           "1/2, -1/8, -1/32, and its swings shrink")
    f = _zframe(317, 236, -1.5, 1.5, foot=50)
    _zbase(s, f, [-1.5, -1, -0.5, 0, 0.5, 1, 1.5])
    series(s, f, list(enumerate(WALK6)), STEEL_INK, "o", dash="4 3", w=1.4)
    series(s, f, [(k, float(z)) for k, (_, z) in enumerate(B6)], MINT_INK, "s")
    x = f.px0
    for name, col, kind, dash in (("walker: bounces", STEEL_INK, "o", "4 3"), ("ball: swings shrink", MINT_INK, "s", None)):
        s.line(x, 230 - 3.5, x + 24, 230 - 3.5, stroke=col, w=1.6, dash=dash)
        marker(s, x + 12, 230 - 3.5, kind, col, r=3)
        s.text(x + 29, 230, name, size=9.8, weight=650, fill=col)
        x += 29 + 5.4 * label_len(name) + 10
    return s.render()


# ---------------------------------------------------------------- summary figure
def summary_stairs(uid: str) -> str:
    """Summary slot: 432px for 470 units (k = 0.919), so labels are 10.3 units or more (7.1pt printed)."""
    W, H = 470, 168
    s = Svg(W, H, uid, "Velocity against step for slope 0.001, eta 0.1, gamma 0.9, counted in ten-thousandths: bars 1, 1.9, "
                       "2.71 and on up toward the top speed of 10; the walker stays at 1. At right: a distance of 1 takes "
                       "the walker 10,000 steps and the ball 1,009")
    f = Frame(0, 12.6, 0, 10.8, 40, 300, 124, 10)
    axes_box(s, f, list(range(0, 13, 2)), [0, 2, 4, 6, 8, 10], "step", "v", tick=10.3)
    bw = (f.X(1) - f.X(0)) * 0.66
    for n, v in enumerate(V9, start=1):
        s.rect(f.X(n) - bw / 2, f.Y(v), bw, f.Y(0) - f.Y(v), fill=GOLD_T, stroke=GOLD_INK, sw=0.9)
    for n in (1, 2, 3):
        s.text(f.X(n), f.Y(V9[n - 1]) - 4, num(V9[n - 1], 3), size=10.3, weight=700, anchor="middle")
    s.line(f.px0, f.Y(TOP9), f.px1, f.Y(TOP9), stroke=NAVY, w=1.3, dash="5 3")
    s.text(f.px0 + 12, f.Y(TOP9) - 4, "top speed = push ÷ (1 − γ) = 10", size=10.3, weight=700)
    s.line(f.px0, f.Y(1), f.px1, f.Y(1), stroke=STEEL_INK, w=1.2, dash="2 2")
    halo(s, f.px1, f.Y(1) - 6, "the walker (γ = 0): 1", size=10.3, weight=600, fill=STEEL_INK, anchor="end")
    # the callout: a distance of 1, to scale
    x0 = 322
    s.text(x0, 14, "a distance of 1 takes", size=10.3, weight=700)
    s.text(x0, 26, "(slope 0.001, η = 0.1)", size=10.3, fill=GREY)
    for i, (name, n, ink, tint, ln) in enumerate((("walker", "10,000", STEEL_INK, STEEL_T, 140),
                                                  ("ball, γ = 0.9", "1,009", GOLD_INK, GOLD_T, 140 * 1009 / 10000))):
        y = 44 + i * 44
        s.text(x0, y, f"{name}: {n} steps", size=10.3, weight=700, fill=ink)
        s.rect(x0, y + 5, ln, 13, fill=tint, stroke=ink, sw=0.9, rx=2)
    s.text(x0, 134, "bars to the same scale", size=10.3, fill=GREY, italic=True)
    return s.render()


FIGURES = {"staircase": staircase, "stair-ans1": stair_ans1, "stair-ans2": stair_ans2, "valley-blank": valley_blank,
           "valley-ans4": valley_ans4, "valley-ans7": valley_ans7, "steep-blank": steep_blank,
           "steep-answer": steep_answer, "summary-stairs": summary_stairs, "valley-blank7": valley_blank}

WORKSHEET = [
    Place("staircase", "problem:0", "Problem 0 drawn: v climbs toward the top speed."),
    Place("stair-ans1", "answer:1", "Problem 1: γ = 0.5, push 3.", width="3.2in"),
    Place("stair-ans2", "answer:2", "Problem 2: γ = 0.8, push 1.", width="3.2in"),
    Place("valley-ans4", "answer:4", "Problem 4: the ball crosses the bottom at step 3.", width="3.3in"),
    Place("steep-answer", "answer:6", "Problem 6a: the walker bounces, the ball’s swings shrink.", width="3.3in"),
    Place("valley-ans7", "answer:7", "Problem 7: more memory, more overshoot.", width="3.3in"),
]
SUMMARY = [Place("summary-stairs", "figure", "")]
PROCEDURE = [("Find the push", "η × slope"), ("Keep a share", "v ← γ·v + push"), ("Move", "z ← z − v"),
             ("Know the top speed", "push ÷ (1 − γ)")]

STEP4 = ["step", "keep γ·v", "push ½z", "new v", "new z"]
WORKSPACE = {
    1: [Table(["step", "keep γ·v", "+ push", "new v (ten-thousandths)", "new v as a decimal"],
              [["1", "0", "3", "3", ""], ["2", "1.5", "3", "4.5", ""], ["3", "", "", "", ""]], wide=True),
        Template("levels off at v = push ÷ (1 − γ) = __ ÷ __ = __ ten-thousandths = __"), Dots("XS")],
    2: [Ticks("Guess first: at top speed the ball moves", ["2 × the walker’s step", "5 ×", "8 ×"]),
        Row(Table(["step", "keep γ·v", "+ push", "new v"],
                  [["1", "", "1", ""], ["2", "", "1", ""], ["3", "", "1", ""], ["4", "", "1", ""]]), Dots("XS")),
        Template("top speed = push ÷ (1 − γ) = __ ÷ __ = __ · my guess was right? yes / no")],
    3: [Template("top speed per step = __ ten-thousandths = __\nsteps for a distance of 1: 1 ÷ __ = __"),
        Lines(2, "Why is 2,004 a little more?", grow=False), Dots("XS")],
    4: [Table(STEP4, [["0", "", "", "0", "1"], ["1", "", "", "", ""], ["2", "", "", "", ""], ["3", "", "", "", ""],
                      ["4", "", "", "", ""]], wide=True, full=True),
        Table(["step", "0", "1", "2", "3", "4"], [["walker z", "1", "1/2", "1/4", "1/8", "1/16"]], full=True),
        Row(Fig("valley-blank", width="3.3in"), Lines(3, "Does the ball cross the bottom, and when?", grow=False)),
        Dots("S")],
    5: [Template("(a) push for z₂ = 0.1 × (−2z₂) = __ z₂"),
        Table(["step", "keep γ·v", "push −0.2z₂", "new v", "new z₂ (hundredths)"],
              [["0", "", "", "0", "1"], ["1", "", "", "", ""], ["2", "", "", "", ""], ["3", "", "", "", ""]],
              wide=True, full=True),
        Template("walker z₂ after steps 1, 2, 3: __ , __ , __ · the ball is ahead / behind the walker (circle one)"),
        Template("(b) on the ridge, z₂ = 0:"),
        Table(["step", "push", "new v", "new z₂"], [["0", "", "0", "0"], ["1", "", "", ""], ["2", "", "", ""]]),
        Dots("S")],
    6: [Template("(a) push for z₂ = 0.04 × 50z₂ = __ z₂ · the walker's factor at this η: 1 − __ = __"),
        Table(["step", "keep γ·v", "push 2z₂", "new v", "new z₂"],
              [["0", "", "", "0", "1"], ["1", "", "", "", ""], ["2", "", "", "", ""], ["3", "", "", "", ""],
               ["4", "", "", "", ""]], wide=True, full=True),
        Row(Fig("steep-blank", width="3.0in", caption="Sketch the walker and the ball: z₂ against step."),
            Lines(4, "What does the walker do? What does the ball do?")),
        Template("(b) push for z₁ = 0.04 × 2z₁ = __ z₁"),
        Row(Table(["step", "keep γ·v", "push", "new v", "new z₁"],
                  [["0", "", "", "0", "1"], ["1", "", "", "", ""], ["2", "", "", "", ""]]), Dots("XS"))],
    7: [Table(["step", "keep ¾·v", "push ½z", "new v", "new z"],
              [["0", "", "", "0", "1"], ["1", "", "", "", ""], ["2", "", "", "", ""], ["3", "", "", "", ""],
               ["4", "", "", "", ""]], wide=True, full=True),
        Row(Fig("valley-blank7", width="3.3in"), Lines(3, "What went wrong with Dana’s reasoning?", grow=False)),
        Dots("S")],
    8: [Template("(a) one step = __ × __ = __\n(b) steps for a distance of 1: 1 ÷ __ = __\n(c) with η halved: step __ , steps __"),
        Dots("XS")],
    9: [Template("(a) 1 − 0.99¹⁰⁰ = 1 − __ = __ of the top speed\n(b) 0.99ⁿ ≤ __ → n ≥ __ ÷ __ ≈ __ , so the first step is __"),
        Lines(2, "(c) What this says about turning γ up to 0.99:")],
}
