"""Site-only figures for Episode 10 (Gradient Descent, Part 2: Mean vs Sum, and Mini-batches).

The README places one with a marker comment on its own line:

    <!--fig new:ep10-NAME | Caption.-->

tools/site_figures_new.py merges NEW_FIGURES from this module (see its docstring for the rules).

Why new figures: the kit's Episode 10 figures (tools/handout-kit/figures/ep10/handout.py) draw the worksheet's numbers
(the dots (1, 2) and (3, 4), the slopes 1, 3, 5, 7 and their 16 pairs, W 1.4 / 1.8). These four draw the episode's own:
the dots (1, 2), (2, 4), (3, 5) on line A, the gradients (2, 2/3) and (6, 2), the losses 1/3 -> 0.133 and 1.2, 5.95, 31.7,
the safe limits 0.18 and 0.06, and the W slopes 0, 0, 6 with variance 8, 4, 1.

Every number is computed here from the episode's formulas and asserted against the README's printed (rounded) values; the
same numbers are recomputed from first principles in /home/claude/rollout/ep10/numbers_check.py.

Size: each figure is a single panel 306 units wide and every label is 10.2 units or more, so on a 390px phone (306 CSS px
for a figure in a section card) it prints at 10px or more, with no stacked version needed.
"""
from __future__ import annotations

import math
import sys
from collections.abc import Callable
from itertools import pairwise, product
from pathlib import Path

KIT_FIGURES = Path(__file__).resolve().parent / "handout-kit" / "figures"
if str(KIT_FIGURES) not in sys.path:
    sys.path.insert(0, str(KIT_FIGURES))

from svgkit import (
    FLAME_INK,
    FLAME_T,
    GOLD_INK,
    GOLD_T,
    GREY,
    MINT_INK,
    MINT_T,
    NAVY,
    RULE,
    STEEL_INK,
    STEEL_T,
    Svg,
    esc,
    fmt,
)

WHITE = "#ffffff"
SZ = 10.2          # every label: 10.2 units in a 306-unit drawing prints at 10.2px on a 390px phone
W = 306


def halo_text(s: Svg, x, y, text, size=SZ, weight=400, fill=NAVY, anchor="start", italic=False, halo=3):
    """A label with a white halo (the figure's own background), so it reads over a line without hiding it."""
    style = ' font-style="italic"' if italic else ""
    s.add(f'<text x="{fmt(x)}" y="{fmt(y)}" font-size="{size}" font-weight="{weight}" fill="{fill}" text-anchor="{anchor}"'
          f'{style} stroke="{WHITE}" stroke-width="{halo}" stroke-linejoin="round" paint-order="stroke">{esc(text)}</text>')


# ---------------------------------------------------------------- the episode's numbers (README, Worked by hand)
DOTS = [(1, 2), (2, 4), (3, 5)]                       # Episode 7's three dots, N = 3
N = len(DOTS)


def errors(w, b):
    return [y - (w * u + b) for u, y in DOTS]          # the dot's height minus the line's height


def loss(w, b):
    return sum(e * e for e in errors(w, b)) / N        # the mean of the squared errors


def dot_slopes(w, b):
    return [(-2 * u * e, -2 * e) for (u, _), e in zip(DOTS, errors(w, b))]


def mean_grad(w, b):
    d = dot_slopes(w, b)
    return sum(x for x, _ in d) / N, sum(y for _, y in d) / N


def sum_grad(w, b):
    d = dot_slopes(w, b)
    return sum(x for x, _ in d), sum(y for _, y in d)


def walk(grad, eta, steps, start=(2.0, 0.0)):
    """Losses after 0..steps gradient steps (scored as the mean squared error whichever gradient is used)."""
    w, b = start
    out = [loss(w, b)]
    for _ in range(steps):
        gw, gb = grad(w, b)
        w, b = w - eta * gw, b - eta * gb
        out.append(loss(w, b))
    return out


# line A and its gradients
assert errors(2, 0) == [0, 0, -1] and abs(loss(2, 0) - 1 / 3) < 1e-12
assert dot_slopes(2, 0) == [(0, 0), (0, 0), (6, 2)]
MEAN_G, SUM_G = mean_grad(2, 0), sum_grad(2, 0)
assert abs(MEAN_G[0] - 2) < 1e-12 and abs(MEAN_G[1] - 2 / 3) < 1e-12 and SUM_G == (6, 2)
assert all(abs(s - N * m) < 1e-12 for s, m in zip(SUM_G, MEAN_G))
assert abs(math.atan2(MEAN_G[1], MEAN_G[0]) - math.atan2(SUM_G[1], SUM_G[0])) < 1e-12      # the same direction
assert abs(math.hypot(*SUM_G) / math.hypot(*MEAN_G) - 3) < 1e-12                           # exactly 3 times longer

# the experiment of the cold open: eta = 0.1, mean against sum
MEAN_WALK = walk(mean_grad, 0.1, 3)
SUM_WALK = walk(sum_grad, 0.1, 3)
assert abs(MEAN_WALK[1] - 2 / 15) < 1e-12 and round(MEAN_WALK[1], 3) == 0.133
assert round(SUM_WALK[1], 2) == 1.20 and round(SUM_WALK[2], 2) == 5.95 and round(SUM_WALK[3], 1) == 31.7
assert all(a > b for a, b in pairwise(MEAN_WALK)) and all(a < b for a, b in pairwise(SUM_WALK[1:]))

# the safe limits: the mean loss is a quadratic bowl with curvature matrix C = (2/N) X^T X, X rows (u, 1)
_sxx = sum(u * u for u, _ in DOTS)                       # 14
_sx = sum(u for u, _ in DOTS)                            # 6
_c = [[2 / N * _sxx, 2 / N * _sx], [2 / N * _sx, 2 / N * N]]
_tr, _det = _c[0][0] + _c[1][1], _c[0][0] * _c[1][1] - _c[0][1] ** 2
C_MAX = _tr / 2 + math.sqrt(_tr * _tr / 4 - _det)         # the largest curvature
assert abs(C_MAX - (17 + math.sqrt(265)) / 3) < 1e-9 and round(C_MAX, 3) == 11.093
LIM_MEAN, LIM_SUM = 2 / C_MAX, 2 / (N * C_MAX)
assert round(LIM_MEAN, 4) == 0.1803 and round(LIM_SUM, 4) == 0.0601 and abs(LIM_SUM - LIM_MEAN / 3) < 1e-12
assert LIM_SUM < 0.1 < LIM_MEAN < 0.3                      # eta = 0.1 sits between the two limits; 0.3 is past the mean's
# the rule: eta on the sum is the same walk as N x eta on the mean
assert all(abs(a - b) < 1e-9 for a, b in zip(walk(sum_grad, 0.1, 6), walk(mean_grad, 0.3, 6)))
# settles / explodes, checked by running the walk
assert walk(mean_grad, 0.1, 60)[-1] < walk(mean_grad, 0.1, 60)[0]
assert walk(sum_grad, 0.1, 12)[-1] > 1e3
assert walk(mean_grad, 0.3, 12)[-1] > 1e3

# mini-batches: the W slopes on line A are 0, 0, 6; the full gradient is their average, 2
SLOPES = [s[0] for s in dot_slopes(2, 0)]
FULL = sum(SLOPES) / N
assert SLOPES == [0, 0, 6] and FULL == 2 == MEAN_G[0]


def batch_distribution(m: int) -> dict[float, float]:
    """Every equally likely batch of m draws (each dot put back), as {batch average: probability}."""
    dist: dict[float, float] = {}
    for combo in product(SLOPES, repeat=m):
        avg = sum(combo) / m
        dist[avg] = dist.get(avg, 0.0) + 1 / N ** m
    return dist


def moments(dist: dict[float, float]) -> tuple[float, float]:
    mean = sum(v * p for v, p in dist.items())
    return mean, sum((v - mean) ** 2 * p for v, p in dist.items())


BATCH = {m: batch_distribution(m) for m in (1, 2, 8)}
STATS = {m: moments(d) for m, d in BATCH.items()}
for mean_, _var in STATS.values():
    assert abs(mean_ - 2) < 1e-9                                   # unbiased at every batch size
assert abs(STATS[1][1] - 8) < 1e-9 and abs(STATS[2][1] - 4) < 1e-9 and abs(STATS[8][1] - 1) < 1e-9
assert [round(math.sqrt(STATS[m][1]), 1) for m in (1, 2, 8)] == [2.8, 2.0, 1.0]
assert abs(BATCH[1][0] - 2 / 3) < 1e-12 and abs(BATCH[1][6] - 1 / 3) < 1e-12
assert abs(BATCH[2][0] - 4 / 9) < 1e-12 and abs(BATCH[2][3] - 4 / 9) < 1e-12 and abs(BATCH[2][6] - 1 / 9) < 1e-12
assert len(BATCH[8]) == 9 and abs(sum(BATCH[8].values()) - 1) < 1e-9


# ---------------------------------------------------------------- 1. mean and sum: same direction, 3 times longer
def mean_sum_gradient(uid: str, stack: bool = False) -> str:
    """Worked by hand, "Combine them": the two gradients on line A as arrows in the (W slope, beta slope) plane, drawn to
    one scale on both axes, so the same direction and the 3 to 1 length are what the eye sees."""
    alt = ("Two arrows from the same point in a plane whose horizontal axis is the slope for W and whose vertical axis is the "
           "slope for beta, drawn to the same scale on both axes. The mean gradient ends at (2, 2/3). The sum gradient "
           "ends at (6, 2): the same direction, three times as long, so three mean-length pieces fill it.")
    ox, oy, k = 44.0, 124.0, 40.0                           # origin and pixels per unit, the same on both axes
    height = 160
    s = Svg(W, height, uid, alt)

    def X(v):
        return ox + v * k

    def Y(v):
        return oy - v * k
    for v in (0, 2, 4, 6):                                  # W slope ticks
        s.line(X(v), oy, X(v), oy + 4, stroke=NAVY, w=1)
        s.text(X(v), oy + 16, str(v), size=SZ, fill=GREY, anchor="middle")
        if v:
            s.line(X(v), Y(2.4), X(v), oy, stroke=RULE, w=0.6)
    for v in (0, 1, 2):                                     # beta slope ticks
        s.line(ox - 4, Y(v), ox, Y(v), stroke=NAVY, w=1)
        s.text(ox - 8, Y(v) + 3.6, str(v), size=SZ, fill=GREY, anchor="end")
        if v:
            s.line(ox, Y(v), X(6.3), Y(v), stroke=RULE, w=0.6)
    s.line(ox, oy, X(6.3), oy, stroke=NAVY, w=1.2)
    s.line(ox, oy, ox, Y(2.4), stroke=NAVY, w=1.2)
    s.text(X(6.3), oy + 30, "slope for W", size=SZ, weight=700, anchor="end", italic=True)
    s.text(ox + 6, Y(2.4) + 4, "slope for β", size=SZ, weight=700, italic=True)
    # the sum: the long arrow, with a dot at each mean-length along it
    s.line(ox, oy, X(SUM_G[0]) - 3, Y(SUM_G[1]) + 1, stroke=FLAME_INK, w=2.2, arrow=True)
    for t in (1, 2):
        s.circle(X(MEAN_G[0] * t), Y(MEAN_G[1] * t), 3.2, fill=WHITE, stroke=NAVY, sw=1.3)
    halo_text(s, X(SUM_G[0]) - 3, Y(SUM_G[1]) - 8, "sum: (6, 2)", weight=700, fill=FLAME_INK, anchor="end")
    # the mean: the short arrow on top of it
    s.line(ox, oy, X(MEAN_G[0]) - 2, Y(MEAN_G[1]) + 1, stroke=GOLD_INK, w=3.4, arrow=True)
    halo_text(s, X(MEAN_G[0]) + 8, Y(MEAN_G[1]) + 17, "mean: (2, 2/3)", weight=700, fill=GOLD_INK)
    s.circle(ox, oy, 3.2, fill=NAVY)
    return s.render()


# ---------------------------------------------------------------- 2. the experiment: loss after each step
def loss_steps(uid: str, stack: bool = False) -> str:
    """Worked by hand, "One step, both ways": the loss after 0 to 3 steps of eta = 0.1 on the mean and on the sum."""
    alt = ("Paired bars for the loss after each of three steps of size 0.1 from line A, always scored as the mean squared "
           "error. Start: 0.333 for both. On the mean: 0.133, 0.127, 0.124, falling. On the sum: 1.2, 5.95, 31.7, "
           "climbing fast.")
    x0, base, top = 38.0, 150.0, 30.0
    ymax = 35.0
    sc = (base - top) / ymax
    s = Svg(W, 214, uid, alt)
    for v in (0, 10, 20, 30):
        s.line(x0, base - v * sc, W - 6, base - v * sc, stroke=RULE if v else NAVY, w=0.6 if v else 1.2)
        s.text(x0 - 5, base - v * sc + 3.6, str(v), size=SZ, fill=GREY, anchor="end")
    s.text(x0 - 30, top - 16, "loss", size=SZ, weight=700, italic=True)
    group_w = (W - 6 - x0) / 4
    bw = 18.0
    # legend, in the empty space above the start bar, between the gridlines at 10 and 20
    ly = base - 15 * sc - 14
    s.rect(x0 + 8, ly, 13, 10, fill=GOLD_T, stroke=GOLD_INK, sw=1.2)
    s.text(x0 + 26, ly + 9, "mean", size=SZ, weight=700, fill=GOLD_INK)
    s.rect(x0 + 8, ly + 16, 13, 10, fill=FLAME_T, stroke=FLAME_INK, sw=1.2)
    s.text(x0 + 26, ly + 25, "sum", size=SZ, weight=700, fill=FLAME_INK)
    names = ["start", "step 1", "step 2", "step 3"]
    for i, name in enumerate(names):
        c = x0 + group_w * (i + 0.5)
        s.text(c, base + 14, name, size=SZ, fill=NAVY, anchor="middle")
        if i == 0:
            v = MEAN_WALK[0]
            s.rect(c - bw / 2, base - v * sc, bw, v * sc, fill=RULE, stroke=GREY, sw=1.2)
            s.text(c, base - v * sc - 5, f"{v:.3f}", size=SZ, anchor="middle")
            continue
        m, sm = MEAN_WALK[i], SUM_WALK[i]
        s.rect(c - 18 - bw / 2, base - m * sc, bw, m * sc, fill=GOLD_T, stroke=GOLD_INK, sw=1.2)
        s.text(c - 18, base - 5, f"{m:.3f}", size=SZ, weight=700, fill=GOLD_INK, anchor="middle")
        s.rect(c + 18 - bw / 2, base - sm * sc, bw, sm * sc, fill=FLAME_T, stroke=FLAME_INK, sw=1.2)
        lab = f"{sm:.1f}" if sm < 2 or sm > 20 else f"{sm:.2f}"
        s.text(c + 18, base - sm * sc - 5, lab, size=SZ, weight=700, fill=FLAME_INK, anchor="middle")
    s.text(W / 2, base + 34, "η = 0.1 both times, from line A", size=SZ, fill=GREY, anchor="middle")
    s.text(W / 2, base + 49, "loss always scored as the mean squared error", size=SZ, fill=GREY, anchor="middle")
    return s.render()


# ---------------------------------------------------------------- 3. the safe limits
def safe_limits(uid: str, stack: bool = False) -> str:
    """Worked by hand, "Why": the step sizes that settle and explode on the mean and on the sum, with eta = 0.1 on both and
    the 0.3 that the sum's 0.1 acts like on the mean."""
    alt = ("A step-size axis from 0 to 0.35 with two rows. On the mean, step sizes below 0.18 settle and larger ones "
           "explode. On the sum, step sizes below 0.06 settle and larger ones explode. The step size 0.1 is marked on both "
           "rows: it settles on the mean and explodes on the sum. A third marker at 0.3 on the mean row shows what 0.1 on "
           "the sum acts like.")
    x0, x1 = 20.0, 292.0
    emax = 0.35

    def X(e):
        return x0 + e / emax * (x1 - x0)

    s = Svg(W, 232, uid, alt)
    for e in (0.1, 0.2, 0.3):
        s.line(X(e), 14, X(e), 192, stroke=RULE, w=0.6)

    def row(y, title, limit, markers):
        s.text(x0, y - 7, title, size=SZ, weight=700)
        s.rect(X(0), y, X(limit) - X(0), 24, fill=MINT_T, stroke=MINT_INK, sw=1.3)
        s.rect(X(limit), y, X(emax) - X(limit), 24, fill=FLAME_T, stroke=FLAME_INK, sw=1.3)
        s.text((X(0) + X(limit)) / 2, y + 16, "settles", size=SZ, fill=MINT_INK, anchor="middle", weight=700)
        s.text((X(limit) + X(emax)) / 2, y + 16, "explodes", size=SZ, fill=FLAME_INK, anchor="middle", weight=700)
        s.line(X(limit), y + 24, X(limit), y + 33, stroke=NAVY, w=1.4)
        for e, lines in markers:                               # a triangle under the bar, pointing up at it
            p = f"M{fmt(X(e))},{fmt(y + 25)} L{fmt(X(e) - 5)},{fmt(y + 35)} L{fmt(X(e) + 5)},{fmt(y + 35)} Z"
            s.path(p, stroke=NAVY, w=1, fill=GOLD_INK)
            for j, t in enumerate(lines):
                s.text(X(e), y + 49 + 13 * j, t, size=SZ, weight=700, anchor="middle")
    # the limit labels sit beside the tick under each bar's boundary
    row(24, "mean: settles when η is below 0.18", LIM_MEAN, [(0.1, ["η = 0.1"]), (0.3, ["the sum's 0.1", "acts like 0.3"])])
    s.text(X(LIM_MEAN) + 4, 24 + 45, "0.18", size=SZ, weight=700)
    row(124, "sum: settles when η is below 0.06", LIM_SUM, [(0.1, ["η = 0.1"])])
    s.text(X(LIM_SUM) - 4, 124 + 45, "0.06", size=SZ, weight=700, anchor="end")
    s.line(x0, 192, x1, 192, stroke=NAVY, w=1.2)
    for e in (0, 0.1, 0.2, 0.3):
        s.line(X(e), 192, X(e), 196, stroke=NAVY, w=1)
        s.text(X(e), 209, f"{e:g}", size=SZ, fill=GREY, anchor="middle")
    s.text(x1, 225, "step size η", size=SZ, weight=700, anchor="end", italic=True)
    return s.render()


# ---------------------------------------------------------------- 4. batch size against noise
def batch_noise(uid: str, stack: bool = False) -> str:
    """Worked by hand, "Batch size against noise": every possible batch average of the W slopes 0, 0, 6 for batches of 1,
    2 and 8, all on one scale, with the full gradient 2 marked. Bar height = how likely that average is."""
    alt = ("Three rows of bars on one horizontal scale from 0 to 6: the average of the W slopes 0, 0, 6 in a batch, with each "
           "dot put back after it is drawn. One dot per batch: 0 with probability 2/3 and 6 with probability 1/3, variance 8. "
           "Two dots: 0, 3, 6 with probabilities 4/9, 4/9, 1/9, variance 4. Eight dots: nine bars bunched around 2, variance 1. "
           "A dashed line marks the full gradient, 2, which is the mean of every row.")
    x0, x1 = 28.0, 288.0
    vmax = 6.0

    def X(v):
        return x0 + v / vmax * (x1 - x0)
    pitch, ph = 106.0, 70.0                                   # row spacing; probability 1.0 would be ph pixels tall
    s = Svg(W, 3 * pitch + 60, uid, alt)
    rows = [(1, "1 dot per batch: variance 8, typical miss ≈ 2.8"),
            (2, "2 dots per batch: variance 4, typical miss 2"),
            (8, "8 dots per batch: variance 1, typical miss 1")]
    top = 14.0
    fr = {1: {0: "2/3", 6: "1/3"}, 2: {0: "4/9", 3: "4/9", 6: "1/9"}}
    for r, (m, title) in enumerate(rows):
        y0 = top + r * pitch
        base = y0 + 18 + 58
        s.text(x0 - 14, y0 + 2, title, size=SZ, weight=700)
        s.line(x0 - 14, base, x1 + 14, base, stroke=NAVY, w=1.0)
        s.line(X(2), y0 + 12, X(2), base, stroke=GOLD_INK, w=1.6, dash="4 3")      # the full gradient, in every row
        bw = 18.0 if m < 8 else 20.0
        for v, p in sorted(BATCH[m].items()):
            h = p * ph
            s.rect(X(v) - bw / 2, base - h, bw, h, fill=STEEL_T, stroke=STEEL_INK, sw=1.2)
            if m in fr:
                halo_text(s, X(v), base - h - 4, fr[m][round(v)], weight=700, fill=STEEL_INK, anchor="middle")
    for r in range(3):                                       # x-axis ticks at 0, 3 and 6 under every row
        rb = top + r * pitch + 18 + 58
        for v in (0, 3, 6):
            s.line(X(v), rb, X(v), rb + 4, stroke=NAVY, w=1)
            if r < 2:
                s.text(X(v), rb + 14, str(v), size=SZ, fill=GREY, anchor="middle")
    base = top + 2 * pitch + 18 + 58
    for v in (0, 2, 4, 6):
        s.line(X(v), base, X(v), base + 4, stroke=NAVY, w=1)
        s.text(X(v), base + 16, str(v), size=SZ, fill=GREY, anchor="middle")
    halo_text(s, X(2) + 6, top + 18 + 30, "full gradient: 2", weight=700, fill=GOLD_INK)
    s.text(W / 2, base + 33, "average of the W slopes in the batch", size=SZ, weight=700, anchor="middle", italic=True)
    s.text(W / 2, base + 48, "bar height = how likely that average is", size=SZ, fill=GREY, anchor="middle")
    return s.render()


NEW_FIGURES: dict[str, Callable[..., str]] = {
    "ep10-mean-sum-gradient": mean_sum_gradient,
    "ep10-loss-steps": loss_steps,
    "ep10-safe-limits": safe_limits,
    "ep10-batch-noise": batch_noise,
}
# Single-panel figures: the phone version is the same drawing (it is already 306 units wide, so every label prints at
# 10px or more on a 390px phone); site_figures_new's test wants every site figure to name one.
NEW_STACKED: dict[str, Callable[[str], str]] = {name: (lambda uid, fn=fn: fn(uid, True)) for name, fn in NEW_FIGURES.items()}
