"""Episode 11 handout extras: the saddle seen from above, the two valleys, Ravi's flat loss, and the summary's
loss-versus-step picture. Same shape as figures/ep09/handout.py (read its header for the API and the rules).

Truth: every number drawn here is computed from the episode's own rules below and asserted against the values
worksheet.md and summary.md state. Worksheet figures carry no answers; the "answer" versions go on the Answers pages.
The worksheet saddle is z1^2 - 2 z2^2 (slopes 2 z1 and -4 z2); the summary's is the video's z1^2 - z2^2.
"""
from __future__ import annotations

import math
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import itertools

from handout_types import Dots, Fig, Lines, Place, Row, Table, Template, Ticks
from svgkit import (
    FLAME,
    FLAME_INK,
    FLAME_T,
    GOLD,
    GOLD_INK,
    GOLD_T,
    GREY,
    GREY_L,
    MINT,
    MINT_INK,
    NAVY,
    RULE,
    STEEL_INK,
    STEEL_T,
    Svg,
    fmt,
    num,
)

WHITE = "#ffffff"


# ---------------------------------------------------------------- numbers from the episode
# Worksheet saddle z1^2 - 2 z2^2: slopes (2 z1, -4 z2); one step with eta = 0.25 multiplies z1 by 1 - 0.5, z2 by 1 + 1
def saddle_slopes(z1, z2):
    return 2 * z1, -4 * z2


assert saddle_slopes(3, 1) == (6, -4) and saddle_slopes(0.5, 0) == (1, 0) and saddle_slopes(0, 0) == (0, 0)
ETA = 0.25
F1, F2 = 1 - ETA * 2, 1 + ETA * 4
assert (F1, F2) == (0.5, 2.0)
P2 = [(1.0, 0.01)]
for _ in range(2):
    P2.append((P2[-1][0] * F1, P2[-1][1] * F2))
assert [(round(a, 4), round(b, 4)) for a, b in P2] == [(1, 0.01), (0.5, 0.02), (0.25, 0.04)]
assert [round(a * a - 2 * b * b, 4) for a, b in P2] == [0.9998, 0.2492, 0.0593]          # answer 2

# Problem 3: z2 starts at 0.0001 and doubles; first step above 1 is 14
_k3 = next(k for k in range(60) if 0.0001 * 2 ** k > 1)
assert _k3 == 14 and 0.0001 * 2 ** 13 < 1

# Two valleys: L(z) = 3z^4 - 8z^3 - 18z^2 + 135, slope 12z(z - 3)(z + 1)
def L(z):
    return 3 * z ** 4 - 8 * z ** 3 - 18 * z ** 2 + 135


def dL(z):
    return 12 * z * (z - 3) * (z + 1)


assert all(abs(dL(z) - (12 * z ** 3 - 24 * z ** 2 - 36 * z)) < 1e-9 for z in (-2, -0.5, 0.5, 2, 3.3))
assert [dL(z) for z in (-1, 0, 3)] == [0, 0, 0] and (L(-1), L(0), L(3)) == (128, 135, 0)
for z, want in ((-2.5, 264.7), (-2, 175), (-1, 128), (-0.5, 131.7), (0, 135), (0.5, 129.7), (1, 112), (2, 47), (3, 0), (4, 103)):
    assert abs(L(z) - want) < 0.06, (z, L(z))
ETA6 = 0.01
STEPS = {z: z - ETA6 * dL(z) for z in (0.5, -0.5, -2)}
assert (dL(0.5), dL(-0.5), dL(-2)) == (-22.5, 10.5, -120) and \
    [round(STEPS[z], 3) for z in (0.5, -0.5, -2)] == [0.725, -0.605, -0.8]                 # answers 6 and 7

# Ravi: z1^2 - 2 z2^2, eta = 0.25, start (1, 0.0001)
def ravi(k):
    z1, z2 = 0.5 ** k, 0.0001 * 2 ** k
    return z1 * z1 - 2 * z2 * z2, z2


RAVI_PRINTED = [(0, 1.0), (1, 0.25), (2, 0.0625), (3, 0.0156), (4, 0.0039), (6, 0.0002), (9, -0.0052)]
for k, v in RAVI_PRINTED:
    assert abs(ravi(k)[0] - v) < 6e-5, (k, ravi(k))
RAVI_ANS = [(k, ravi(k)[0]) for k in range(9, 15)]
assert [round(v, 4) for _, v in RAVI_ANS] == [-0.0052, -0.021, -0.0839, -0.3355, -1.3422, -5.3687]
assert round(ravi(9)[1], 4) == 0.0512 and round(ravi(14)[1], 4) == 1.6384

# Summary: the video's saddle z1^2 - z2^2, eta = 0.25, start (1, 0.001)
def vid(k):
    z1, z2 = 0.5 ** k, 0.001 * 1.5 ** k
    return z1 * z1 - z2 * z2, z2


SUM_PTS = [(0, 1), (1, .25), (2, .0625), (3, .0156), (4, .0039), (6, .0001), (8, -.0006), (11, -.0075), (13, -.0379),
           (15, -.1918), (16, -.4314), (17, -.9707), (18, -2.1842)]
for k, v in SUM_PTS:
    assert abs(vid(k)[0] - v) < 6e-5, (k, vid(k))
assert all(abs(vid(k)[0]) < 0.01 for k in range(4, 12)) and vid(17)[1] < 1 < vid(18)[1]   # "within 0.01 from step 4 to 11"
SUM_BARS = [(0, .001), (6, .0114), (12, .130), (18, 1.478)]
for k, v in SUM_BARS:
    assert abs(vid(k)[1] - v) / v < 0.01, (k, vid(k))
assert abs(1.5 ** 6 - 11.39) < 0.01


# ---------------------------------------------------------------- drawing helpers
class Frame:
    """Linear data-to-pixel maps: x in [x0, x1] -> [px0, px1], y in [y0, y1] -> [py_bottom, py_top]."""

    def __init__(self, x0, x1, y0, y1, px0, px1, pyb, pyt):
        self.x0, self.x1, self.y0, self.y1 = x0, x1, y0, y1
        self.px0, self.px1, self.pyb, self.pyt = px0, px1, pyb, pyt

    def X(self, v):
        return self.px0 + (v - self.x0) / (self.x1 - self.x0) * (self.px1 - self.px0)

    def Y(self, v):
        return self.pyb - (v - self.y0) / (self.y1 - self.y0) * (self.pyb - self.pyt)


def axes_box(s: Svg, f: Frame, xticks, yticks, xlabel, ylabel, ygrid=True, xgrid=True, xfmt=num, yfmt=num, tick=9.8,
             y_at_zero=True):
    """Grid, axes and tick labels; the x axis sits at y = 0 when 0 is in range, labels stay at the bottom."""
    if xgrid:
        for t in xticks:
            s.line(f.X(t), f.pyt, f.X(t), f.pyb, stroke=RULE, w=0.7)
    if ygrid:
        for t in yticks:
            s.line(f.px0, f.Y(t), f.px1, f.Y(t), stroke=RULE, w=0.7)
    zy = f.Y(0) if (y_at_zero and f.y0 <= 0 <= f.y1) else f.pyb
    s.line(f.px0, zy, f.px1 + 5, zy, stroke=NAVY, w=1.2, arrow=True)
    s.line(f.px0, f.pyb, f.px0, f.pyt - 5, stroke=NAVY, w=1.2, arrow=True)
    for t in xticks:
        s.line(f.X(t), f.pyb - 2.5, f.X(t), f.pyb + 2.5, stroke=NAVY, w=1)
        s.text(f.X(t), f.pyb + 13, xfmt(t), size=tick, fill=GREY, anchor="middle")
    for t in yticks:
        s.line(f.px0 - 2.5, f.Y(t), f.px0 + 2.5, f.Y(t), stroke=NAVY, w=1)
        s.text(f.px0 - 6, f.Y(t) + 3.5, yfmt(t), size=tick, fill=GREY, anchor="end")
    s.text((f.px0 + f.px1) / 2, f.pyb + 28, xlabel, size=10.2, weight=600, anchor="middle")
    s.add(f'<text transform="translate(10 {fmt((f.pyt + f.pyb) / 2)}) rotate(-90)" font-size="10.2" font-weight="600" '
          f'fill="{NAVY}" text-anchor="middle">{ylabel}</text>')


def halo(s: Svg, x, y, text, size=10, weight=700, fill=NAVY, anchor="start"):
    """Text with a white outline so it stays readable over grid lines and the curve."""
    s.add(f'<text x="{fmt(x)}" y="{fmt(y)}" font-size="{size}" font-weight="{weight}" fill="{fill}" '
          f'text-anchor="{anchor}" stroke="#ffffff" stroke-width="3.2" stroke-linejoin="round" paint-order="stroke">'
          f'{text}</text>')


def flag(s: Svg, x, y, text, pole=26, anchor="start"):
    """A gold start flag planted at (x, y): a pole, a pennant and a label."""
    s.line(x, y, x, y - pole, stroke=NAVY, w=1.3)
    d = 1 if anchor == "start" else -1
    s.path(f"M{fmt(x)},{fmt(y - pole)} L{fmt(x + d * 11)},{fmt(y - pole + 4.5)} L{fmt(x)},{fmt(y - pole + 9)} z",
           stroke=NAVY, w=1, fill=GOLD)
    s.text(x + d * 14, y - pole + 8, text, size=10, weight=700, anchor=anchor)
    s.circle(x, y, 3.4, fill=GOLD, stroke=NAVY, sw=1.3)


# ---------------------------------------------------------------- figure 1: the saddle from above
SW, SH = 317, 224
SF = Frame(-3.5, 3.5, -1.5, 1.5, 34, 309, 192, 20)            # px per unit: 39.3 across, 57.3 up
# fixed 22px arrows along the negative gradient (-2 z1, +4 z2) of z1^2 - 2 z2^2, drawn in screen space
ARROW_LEN = 22


def _field(s: Svg):
    for z1 in range(-3, 4):
        for z2 in (-1, -0.5, 0.5, 1):
            gx, gy = -2 * z1, 4 * z2                          # downhill direction in data units
            dx, dy = gx * (SF.X(1) - SF.X(0)), -gy * (SF.Y(0) - SF.Y(1))
            n = math.hypot(dx, dy)
            x, y = SF.X(z1), SF.Y(z2)
            s.line(x, y, x + dx / n * ARROW_LEN, y + dy / n * ARROW_LEN, stroke=STEEL_INK, w=1.3, arrow=True)


def _saddle_base(s: Svg):
    ax = SF
    for t in range(-3, 4):
        s.line(ax.X(t), ax.pyt, ax.X(t), ax.pyb, stroke="#EEF2F7", w=0.7)
        s.line(ax.X(t), ax.pyb - 2.5, ax.X(t), ax.pyb + 2.5, stroke=NAVY, w=1)
        s.text(ax.X(t), ax.pyb + 13, num(t), size=9.8, fill=GREY, anchor="middle")
    for t in (-1, 0, 1):
        s.line(ax.px0 - 2.5, ax.Y(t), ax.px0 + 2.5, ax.Y(t), stroke=NAVY, w=1)
        s.text(ax.px0 - 6, ax.Y(t) + 3.5, num(t), size=9.8, fill=GREY, anchor="end")
    s.rect(ax.px0, ax.pyt, ax.px1 - ax.px0, ax.pyb - ax.pyt, stroke=GREY_L, sw=0.9)
    s.line(ax.X(0), ax.pyt, ax.X(0), ax.pyb, stroke=RULE, w=0.9)
    s.line(ax.px0, ax.Y(0), ax.px1, ax.Y(0), stroke=GOLD_INK, w=1.8, dash="6 4")
    s.text(ax.px0 + 4, ax.Y(0) - 5, "the ridge (z₂ = 0)", size=9.8, weight=700, fill=GOLD_INK)
    s.text(ax.px1 + 4, ax.pyb + 13, "z₁", size=10.2, weight=600, anchor="end")
    s.text(ax.px0 + 4, ax.pyt - 7, "z₂ (the steep knob)", size=9.8, fill=GREY)
    _field(s)


def _hollow(s: Svg, z1, z2):
    s.circle(SF.X(z1), SF.Y(z2), 4.2, fill=WHITE, stroke=NAVY, sw=1.7)


def saddle(uid: str) -> str:
    """Worksheet, beside Problem 1 (prints in 3.3in = 317px, k = 1). No answers: the points carry coordinates only."""
    s = Svg(SW, SH, uid, "The saddle z1 squared minus 2 z2 squared seen from above, with arrows showing the downhill "
                         "direction and four marked points: (3, 1), (0.5, 0), (0, 0) and the Problem 2 start (1, 0.01)")
    _saddle_base(s)
    _hollow(s, 3, 1)
    s.text(SF.px1 - 2, SF.Y(1) + 15, "(3, 1)", size=10, weight=700, anchor="end")
    _hollow(s, 0.5, 0)
    s.text(SF.X(0.5) + 2, SF.Y(0) + 15, "(0.5, 0)", size=10, weight=700, anchor="middle")
    _hollow(s, 0, 0)
    s.text(SF.X(0) - 8, SF.Y(0) + 15, "(0, 0)", size=10, weight=700, anchor="end")
    s.circle(SF.X(1), SF.Y(0.01), 4.4, fill=GOLD, stroke=NAVY, sw=1.5)
    s.text(SF.X(1) + 8, SF.Y(0) - 8, "start (1, 0.01)", size=10, weight=700, fill=GOLD_INK)
    s.text(SF.px1, SH - 3, "arrows: the downhill direction, all drawn the same length", size=9.8, fill=GREY,
           anchor="end", italic=True)
    return s.render()


def saddle_answer1(uid: str) -> str:
    """ANSWER overlay for Problem 1: the slope pairs at the three points and what (0, 0) is."""
    s = Svg(SW, SH + 18, uid, "Problem 1 on the saddle: slopes 6 and minus 4 at (3, 1), 1 and 0 at (0.5, 0), 0 and 0 at "
                              "(0, 0), which is level in every direction but not a valley")
    _saddle_base(s)
    for p in ((3, 1), (0.5, 0), (0, 0)):
        _hollow(s, *p)
    s.text(SF.px1 - 2, SF.Y(1) + 15, "6, −4", size=10, weight=700, anchor="end")
    s.text(SF.X(0.5) + 2, SF.Y(0) + 15, "1, 0", size=10, weight=700, anchor="middle")
    s.text(SF.X(0) - 8, SF.Y(0) + 15, "0, 0", size=10, weight=700, anchor="end")
    s.text(SF.px0, SH - 1, "(0, 0): level every way, but a saddle: up in z₁, down in z₂", size=9.8, weight=700,
           fill=FLAME_INK)
    s.text(SF.px0, SH + 11, "labels: the two slopes (2z₁, −4z₂) at each point", size=9.8, fill=GREY, italic=True)
    return s.render()


def saddle_answer2(uid: str) -> str:
    """ANSWER overlay for Problem 2: the walk (1, 0.01) -> (0.5, 0.02) -> (0.25, 0.04) hugging the ridge."""
    s = Svg(SW, SH + 30, uid, "Problem 2 on the saddle: from (1, 0.01) each step halves z1 and doubles z2, reaching "
                              "(0.5, 0.02) and then (0.25, 0.04)")
    _saddle_base(s)
    pts = [(SF.X(a), SF.Y(b)) for a, b in P2]
    for (x1, y1), (x2, y2) in itertools.pairwise(pts):
        s.arc_arrow(x1 - 1, y1 - 5, x2 + 1, y2 - 5, lift=-9, stroke=FLAME_INK, w=1.6)
    for i, (x, y) in enumerate(pts):
        s.circle(x, y, 3.8, fill=GOLD if i == 0 else WHITE, stroke=FLAME_INK if i else NAVY, sw=1.6)
        s.text(x - (4 if i == 2 else 0), SF.Y(0) + 15 + (11 if i == 2 else 0), str(i), size=10.5, weight=700,
               fill=FLAME_INK, anchor="middle")
    s.text(SF.px0, SH - 1, "0: (1, 0.01) · 1: (0.5, 0.02) · 2: (0.25, 0.04)", size=9.8, weight=700)
    s.text(SF.px0, SH + 11, "each step: z₁ × ½ (shrinks), z₂ × 2 (grows)", size=9.8, weight=700, fill=FLAME_INK)
    s.text(SF.px0, SH + 23, "the loss falls: 0.9998, 0.2492, 0.0593", size=9.8, fill=GREY, italic=True)
    return s.render()


# ---------------------------------------------------------------- figure 2: two valleys, full width
VW, VH = 640, 232
VF = Frame(-2.5, 4.0, 0, 270, 52, 628, 190, 14)


def _valley_base(s: Svg):
    axes_box(s, VF, [-2, -1, 0, 1, 2, 3, 4], [0, 50, 100, 150, 200, 250], "z", "loss L(z)", tick=9.8)
    s.curve(L, VF.X, VF.Y, -2.5, 4.0, n=160, stroke=NAVY, w=2)
    s.text(VF.X(1.3), VF.Y(240), "L(z) = 3z⁴ − 8z³ − 18z² + 135", size=10.5, weight=700)


def valleys(uid: str) -> str:
    """Worksheet, full width (645px: k = 1). Only the three gold start flags; no slope-zero marks, no heights."""
    s = Svg(VW, VH, uid, "The curve L of z equals 3 z to the fourth minus 8 z cubed minus 18 z squared plus 135, "
                         "from z = minus 2.5 to 4, with gold start flags at z = 0.5 and minus 0.5 (Problem 6) and "
                         "minus 2 (Problem 7)")
    _valley_base(s)
    flag(s, VF.X(0.5), VF.Y(L(0.5)), "6: z = 0.5", pole=44, anchor="start")
    flag(s, VF.X(-0.5), VF.Y(L(-0.5)), "6: z = −0.5", pole=44, anchor="end")
    flag(s, VF.X(-2), VF.Y(L(-2)), "7: z = −2", pole=30, anchor="start")
    return s.render()


def valleys_answer(uid: str) -> str:
    """ANSWER overlay for Problems 5 to 7: the three level places named, and the one step from each start."""
    s = Svg(VW, VH + 16, uid, "Answers on the curve: deep valley at z = 3 with loss 0, hilltop at z = 0 with loss 135, "
                              "shallow valley at z = minus 1 with loss 128; one step from 0.5 lands at 0.725, from "
                              "minus 0.5 at minus 0.605 and from minus 2 at minus 0.8")
    _valley_base(s)
    for z, txt, lx, ly, anc in ((3, "deep valley, loss 0", 2.75, 82, "middle"), (0, "hilltop, loss 135", 0, 240, "middle"),
                                (-1, "shallow valley, loss 128", -1, 92, "middle")):
        x, y = VF.X(z), VF.Y(L(z))
        s.line(x, y + (6 if ly < L(z) else -6), VF.X(lx) if z == 3 else x, VF.Y(ly) + (-12 if ly < L(z) else 4),
               stroke=MINT_INK, w=1)
        s.circle(x, y, 5, fill=MINT, stroke=MINT_INK, sw=1.6)
        halo(s, VF.X(lx), VF.Y(ly), f"z = {num(z)}: {txt}", fill=MINT_INK, anchor=anc)
    for z0 in (0.5, -0.5, -2):
        z1 = STEPS[z0]
        x0, y0, x1, y1 = VF.X(z0), VF.Y(L(z0)), VF.X(z1), VF.Y(L(z1))
        s.arc_arrow(x0, y0 - 6, x1, y1 - 6, lift=(12 if z1 > z0 else -12), stroke=FLAME_INK, w=1.7)
        s.circle(x1, y1, 3.4, fill=WHITE, stroke=FLAME_INK, sw=1.6)
        s.circle(x0, y0, 3.6, fill=GOLD, stroke=NAVY, sw=1.3)
    halo(s, VF.X(0.5) + 2, VF.Y(175), "0.5 → 0.725", fill=FLAME_INK, anchor="start")
    halo(s, VF.X(-0.5) + 2, VF.Y(175), "−0.5 → −0.605", fill=FLAME_INK, anchor="end")
    halo(s, VF.X(-2.0) + 8, VF.Y(L(-2)) - 14, "−2 → −0.8", fill=FLAME_INK, anchor="start")
    s.text(VF.px0 + 4, VH + 12, "big dots: the three slope-zero places · arrows: one step with η = 0.01 (filled start, open landing)", size=9.8, fill=GREY,
           italic=True)
    return s.render()


# ---------------------------------------------------------------- figure 3: does a flat loss mean finished?
RW, RH = 640, 236
RF = Frame(0, 14, -6, 1, 60, 624, 192, 14)


def _ravi_base(s: Svg, with_q: bool = True):
    axes_box(s, RF, list(range(15)), [-6, -5, -4, -3, -2, -1, 0, 1], "step", "loss", tick=9.8)
    for st in (9, 14):
        s.line(RF.X(st), RF.pyt, RF.X(st), RF.pyb, stroke=GREY, w=1.2, dash="5 4")
    pts = [(RF.X(k), RF.Y(v)) for k, v in RAVI_PRINTED]
    s.path(s.polyline_points(pts), stroke=GREY_L, w=1.2)
    for x, y in pts:
        s.circle(x, y, 3.6, fill=NAVY)
    s.text(RF.X(4.6), RF.Y(0) - 22, "Ravi’s printed losses", size=10, weight=700)
    s.line(RF.X(6), RF.Y(0) - 17, RF.X(6), RF.Y(0) - 7, stroke=NAVY, w=1, arrow=True)
    s.text(RF.X(9) + 4, RF.pyt + 9, "step 9", size=9.8, fill=GREY)
    s.text(RF.X(14) - 4, RF.pyt + 9, "step 14", size=9.8, fill=GREY, anchor="end")
    if with_q:
        s.text(RF.X(11.5), RF.Y(-3), "?", size=40, weight=800, fill=GREY_L, anchor="middle")
        s.text(RF.X(11.5), RF.Y(-3) + 22, "plot steps 9 to 14", size=9.8, fill=GREY, anchor="middle", italic=True)


def ravi_axes(uid: str) -> str:
    """Worksheet, Problem 8: blank continuation. Ravi's seven printed points only; steps 9 to 14 are the learner's."""
    s = Svg(RW, RH, uid, "Axes for the loss against step, 0 to 14, loss from minus 6 to 1. Ravi's seven printed losses "
                         "are drawn; steps 9 to 14 are left empty to plot")
    _ravi_base(s)
    return s.render()


def ravi_answer(uid: str) -> str:
    """ANSWER overlay for Problem 8: steps 9 to 14 plotted, with z2 at steps 9 and 14."""
    s = Svg(RW, RH, uid, "Problem 8 answer: the loss keeps falling after step 9 to minus 0.0052, minus 0.021, minus "
                         "0.0839, minus 0.3355, minus 1.3422 and minus 5.3687 at step 14, as z2 grows from 0.0512 "
                         "to 1.6384")
    _ravi_base(s, with_q=False)
    pts = [(RF.X(k), RF.Y(v)) for k, v in RAVI_ANS]
    s.path(s.polyline_points(pts), stroke=FLAME, w=1.8)
    for i, (x, y) in enumerate(pts):
        s.circle(x, y, 3.8, fill=WHITE, stroke=FLAME_INK, sw=1.7)
    halo(s, RF.X(9) + 7, RF.Y(-0.0052) + 17, "z₂ = 0.0512 at step 9", fill=FLAME_INK)
    halo(s, RF.X(14) - 8, RF.Y(-5.3687) - 3, "z₂ = 1.6384", fill=FLAME_INK, anchor="end")
    halo(s, RF.X(14) - 8, RF.Y(-5.3687) + 11, "loss −5.3687", fill=FLAME_INK, anchor="end")
    halo(s, RF.X(12) + 7, RF.Y(RAVI_ANS[3][1]) + 4, num(RAVI_ANS[3][1]), size=9.8, weight=600, fill=FLAME_INK)
    halo(s, RF.X(13) - 7, RF.Y(RAVI_ANS[4][1]) + 4, num(RAVI_ANS[4][1]), size=9.8, weight=600, fill=FLAME_INK, anchor="end")
    halo(s, RF.X(9) + 7, RF.Y(-3.2), "steps 10 and 11: −0.021, −0.0839", size=9.8, weight=600, fill=FLAME_INK)
    return s.render()


# ---------------------------------------------------------------- summary figure: a flat loss that is not finished
UW, UH = 470, 168
UF = Frame(0, 18, -2.5, 1, 40, 300, 128, 22)


def summary_loss(uid: str) -> str:
    """Summary slot: 432px for 470 units (k = 0.919), so labels are 10.3 units or more (7.1pt printed)."""
    s = Svg(UW, UH, uid, "Loss against step for the saddle z1 squared minus z2 squared, eta 0.25, start (1, 0.001): "
                         "within 0.01 of zero from step 4 to step 11, then falling to minus 2.18 at step 18; at the "
                         "right, z2 grows by a factor of 11 every six steps: 0.001, 0.0114, 0.130, 1.478")
    s.text(UF.px0, 11, "loss of the video’s saddle z₁² − z₂²", size=10.3, weight=700)
    axes_box(s, UF, [0, 2, 4, 6, 8, 10, 12, 14, 16, 18], [-2, -1, 0, 1], "step", "loss", tick=10.3)
    # the 'looks finished' band: its true height is 0.02 of a unit (under a pixel); drawn 5px tall so it can be seen
    s.rect(UF.X(4), UF.Y(0) - 2.5, UF.X(11) - UF.X(4), 5, fill=STEEL_T, stroke=STEEL_INK, sw=0.9)
    s.text(UF.X(7.5), UF.Y(0) - 10, "looks finished: within 0.01 of 0", size=10.3, weight=700, fill=STEEL_INK,
           anchor="middle")
    pts = [(UF.X(k), UF.Y(v)) for k, v in SUM_PTS]
    s.path(s.polyline_points(pts), stroke=NAVY, w=1.6)
    for x, y in pts:
        s.circle(x, y, 2.8, fill=WHITE, stroke=NAVY, sw=1.4)
    ex, ey = pts[-1]
    s.circle(ex, ey, 4.4, fill=FLAME, stroke=FLAME_INK, sw=1.4)
    s.text(ex - 10, ey + 4, "step 18: −2.18", size=10.3, weight=700, fill=FLAME_INK, anchor="end")
    # z2 on a log scale, one bar per 6 steps: each is 11 times the one before
    x0, bx = 328, 368
    s.text(x0, 11, "z₂ grows × 11 every 6 steps", size=10.3, weight=700)
    s.text(x0, 23, "(bar length: log scale)", size=10.3, fill=GREY)
    for i, (k, v) in enumerate(SUM_BARS):
        y = 40 + i * 28
        ln = 6 + i * 17
        s.text(x0, y + 11, f"step {k}", size=10.3, fill=GREY)
        s.rect(bx, y, ln, 14, fill=GOLD_T if i < 3 else FLAME_T, stroke=GOLD_INK if i < 3 else FLAME_INK, sw=0.9, rx=2)
        s.text(bx + ln + 5, y + 11, num(v, 4), size=10.3, weight=700, fill=FLAME_INK if i == 3 else NAVY)
    return s.render()


def valleys_7(uid: str) -> str:
    return valleys(uid + "b")


FIGURES = {"valleys-7": valleys_7, "saddle": saddle, "saddle-answer1": saddle_answer1, "saddle-answer2": saddle_answer2, "valleys": valleys,
           "valleys-answer": valleys_answer, "ravi-axes": ravi_axes, "ravi-answer": ravi_answer,
           "summary-loss": summary_loss}

WORKSHEET = [
    Place("saddle", "problem:1", "The saddle z₁² − 2z₂² from above. Each arrow points the way the walk would step.",
          width="3.3in"),
    Place("saddle-answer1", "answer:1", "Problem 1 on the saddle.", width="3.3in"),
    Place("saddle-answer2", "answer:2", "Problem 2: the first two steps.", width="3.3in"),
    Place("valleys-answer", "answer:6", "Problems 5 to 7 on the curve.", width="full"),
    Place("ravi-answer", "answer:8", "Problem 8: what Ravi’s flat loss was hiding.", width="full"),
]
SUMMARY = [
    Place("summary-loss", "figure", ""),
]
PROCEDURE = [("Factor the slope", "find where it is 0"), ("Compare the heights", "hilltop, shallow, deep"),
             ("Predict the walk", "factor per knob"), ("Check the knobs", "not just the loss")]
WORKSPACE = {
    1: [Table(["point", "slope 2z₁", "slope −4z₂"], [["(3, 1)", "6", "−4"], ["(0.5, 0)", "", ""], ["(0, 0)", "", ""]]),
        Ticks("Is the flat ground at (0, 0) a valley?", ["yes", "no"]),
        Dots("S")],
    2: [Template("factor on z₁: × __ · factor on z₂: × __"),
        Row(Table(["step", "z₁", "z₂", "loss z₁² − 2z₂²"], [["start", "1", "0.01", ""], ["1", "", "", ""], ["2", "", "", ""]],
                  ), Dots("XS"))],
    3: [Ticks("Guess first: steps until z₂ passes 1?", ["about 5", "about 13", "about 100", "about 1000"]),
        Table(["step", "0", "1", "2", "3", "4", "5", "6", "7"], [["z₂", "0.0001", "", "", "", "", "", "", ""]], full=True),
        Table(["step", "8", "9", "10", "11", "12", "13", "14"], [["z₂", "", "", "", "", "", "", ""]], full=True),
        Lines(2, "Exactly how many steps?")],
    4: [Template("one step = η × slope = __ × __ = __\nsteps for a distance of 1: 1 ÷ __ = __ · with η halved: __"),
        Dots("XS")],
    5: [Template("slope = 12z (z − __)(z + __) · slope is zero at z = __ , z = __ , z = __"),
        Row(Table(["z", "loss L(z)", "deep valley / hilltop / shallow valley"],
                  [["", "", ""], ["", "", ""], ["", "", ""]], wide=True), Dots("XS"))],
    6: [Fig("valleys", width="100%"),
        Template("**Start z = 0.5:** 12z = __ , z − 3 = __ , z + 1 = __ → slope __\n"
                 "downhill is to the __ · one step = 0.01 × __ = __ → lands at __\n"
                 "ends in the valley at z = __ , loss __"),
        Template("**Start z = −0.5:** 12z = __ , z − 3 = __ , z + 1 = __ → slope __\n"
                 "downhill is to the __ · one step = 0.01 × __ = __ → lands at __\n"
                 "ends in the valley at z = __ , loss __"),
        Dots("XS")],
    7: [Fig("valleys-7", width="100%"),
        Template("start z = −2: 12z = __ , z − 3 = __ , z + 1 = __ → slope __\n"
                 "downhill is to the __ · one step = 0.01 × __ = __ → lands at __\n"
                 "settles in the valley at z = __ , loss __"),
        Dots("S"), Lines(2, "One thing I could change to reach loss 0:")],
    8: [Fig("ravi-axes", width="100%"),
        Template("z₂ at step 9 = __ · z₂ at step 14 = __ · loss at step 14 = __"),
        Lines(2, "What should Ravi have checked?")],
    9: [Template("(a) settles for 0 < η < __ · (b) factor = 1 − 2 × __ × __ = __ · safe? yes / no"),
        Row(Table(["step", "z"], [["0", "1"], ["1", ""], ["2", ""], ["3", ""]]), Dots("XS"))],
    10: [Template("(a) about __ steps\n(b) 1.5ᵏ = 10⁶ → k = __ ÷ __ ≈ __ , so the first step above is __"),
         Lines(2, "(c) Besides the loss, I would log:")],
}
