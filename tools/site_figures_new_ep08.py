"""Site-only figures for Episode 8 (Maximum Likelihood), drawn for the website's episode page.

tools/site_figures_new.py merges NEW_FIGURES and NEW_STACKED from this module (see its docstring for the rules). An
episode README places a figure with a marker comment on its own line:

    <!--fig new:ep08-NAME | Caption.-->

The kit's Episode 8 figures draw the worksheet's numbers (0.50 and 0.50, 0.80 and 0.50, the dots (1, 1), (2, 2), (3, 6))
or are too wide for a phone; these four draw the episode's own: the probabilities 0.30 and 0.60 (model 1) and 0.40 and
0.50 (model 2), the underflow of 0.5 to the power n, and Episode 7's dots with lines A and B at tau = 1. Every number is
computed from the episode's formulas and asserted against the README's text before it is drawn.

Each drawing function is fn(uid, stack=False). stack=True is the phone version where there is one (the two-panel
figures: the panels one above the other, drawn larger) so every label prints at 10px or more on a 390px phone.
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


def _halo(s: Svg, x, y, text, size=10.2, weight=400, fill=NAVY, anchor="start", halo=3):
    """A label with a white halo (the figure's own background), so it reads over a line without hiding it."""
    s.add(f'<text x="{fmt(x)}" y="{fmt(y)}" font-size="{size}" font-weight="{weight}" fill="{fill}" text-anchor="{anchor}"'
          f' stroke="{WHITE}" stroke-width="{halo}" stroke-linejoin="round" paint-order="stroke">{esc(text)}</text>')


# ---------------------------------------------------------------- the episode's numbers (README, Worked by hand)
def nll(p: float) -> float:
    return -math.log(p)                                # surprisal, nats


MODELS = {"Model 1": (0.30, 0.60), "Model 2": (0.40, 0.50)}
LIK = {m: a * b for m, (a, b) in MODELS.items()}
LOSS = {m: nll(LIK[m]) / 2 for m in MODELS}
assert (round(LIK["Model 1"], 2), round(LIK["Model 2"], 2)) == (0.18, 0.20)
assert (round(nll(LIK["Model 1"]), 3), round(LOSS["Model 1"], 3), round(LOSS["Model 2"], 3)) == (1.715, 0.857, 0.805)
assert LIK["Model 2"] > LIK["Model 1"] and LOSS["Model 2"] < LOSS["Model 1"]       # higher likelihood, lower loss
assert (round(math.log(LIK["Model 1"]), 3), round(math.log(LIK["Model 2"]), 3)) == (-1.715, -1.609)
assert (round(math.log(LIK["Model 1"]) / 2, 3), round(math.log(LIK["Model 2"]) / 2, 3)) == (-0.857, -0.805)
# the mean of the surprisals gives the same loss (road 2)
assert abs((nll(0.30) + nll(0.60)) / 2 - LOSS["Model 1"]) < 1e-12

TAU1_CONST = 0.5 * math.log(2 * math.pi)               # the price of a perfect hit at tau = 1
assert round(math.log(2 * math.pi), 3) == 1.838 and round(TAU1_CONST, 3) == 0.919


def cost(miss: float) -> float:
    """Negative log likelihood of one dot at tau = 1."""
    return TAU1_CONST + miss * miss / 2


assert round(cost(0), 3) == 0.919 and round(cost(1), 3) == 1.419 and cost(1) == cost(-1)
SQ = {"line A": 1.0, "line B": 1 / 6}                  # sum of squared errors, Episode 7's dots
CONST3 = 3 * round(TAU1_CONST, 3)                      # the README prints 3 x 0.919 = 2.757
assert round(CONST3, 3) == 2.757
TOTAL = {k: 3 * TAU1_CONST + 0.5 * v for k, v in SQ.items()}
assert (round(TOTAL["line A"], 3), round(TOTAL["line B"], 3)) == (3.257, 2.840)
assert (round(0.5 * SQ["line A"], 3), round(0.5 * SQ["line B"], 3)) == (0.5, 0.083)
assert abs(0.5 * SQ["line A"] / (0.5 * SQ["line B"]) - 6) < 1e-12                  # line B's misses cost one sixth of line A's


# ---------------------------------------------------------------- 1. the likelihood as an area
def likelihood_area(uid: str, stack: bool = False) -> str:
    """Worked by hand, block 2: each model's two probabilities as the sides of a rectangle in a unit square, drawn to
    scale, so the area is the likelihood. stack=True is the phone version: the two squares one above the other."""
    width, height = (262, 492) if stack else (340, 270)
    S = 104.0 if stack else 112.0                      # side of the unit square: it stands for probability 1
    s = Svg(width, height, uid,
            "The likelihood as an area, to scale: the dashed square is probability 1 on each side. Model 1 gives the two "
            "observed words 0.30 and 0.60, a rectangle of area 0.18 and a loss of 0.857. Model 2 gives them 0.40 and "
            "0.50, a bigger rectangle of area 0.20 and a smaller loss, 0.805")
    sz = 10.4
    blocks = []
    for i, (name, (a, b)) in enumerate(MODELS.items()):
        x0 = 44.0 if stack else 44.0 + i * 160.0
        y0 = 40.0 + (i * 224.0 if stack else 0.0)
        blocks.append((name, a, b, x0, y0))
    for name, a, b, x0, y0 in blocks:
        best = name == "Model 2"
        s.text(x0 - 4, y0 - 14, name, size=sz, weight=700)
        s.rect(x0, y0, S, S, fill="none", stroke=GREY, sw=1, dash="3 3")
        rw, rh = a * S, b * S
        s.rect(x0, y0 + S - rh, rw, rh, fill=MINT_T if best else GOLD_T, stroke=MINT_INK if best else GOLD_INK, sw=1.6)
        assert abs(rw * rh / (S * S) - a * b) < 1e-9                         # the drawn area is the likelihood
        s.text(x0 + rw, y0 + S + 13, f"{a:.2f}", size=sz, weight=700, anchor="middle")
        s.text(x0 - 5, y0 + S - rh + 3.6, f"{b:.2f}", size=sz, weight=700, anchor="end")
        s.text(x0 + S / 2, y0 + S + 32, f"{a:.2f} × {b:.2f} = {a * b:.2f}", size=11.2, weight=700, anchor="middle")
        s.text(x0 + S / 2, y0 + S + 48, f"loss {LOSS[name]:.3f}", size=sz, weight=700,
               fill=MINT_INK if best else GOLD_INK, anchor="middle")
    ny = 40.0 + S + 74 if not stack else 40.0 + 224.0 + S + 66
    s.text(10, ny, "width: the first word's probability", size=sz, fill=GREY)
    s.text(10, ny + 13, "height: the second word's probability", size=sz, fill=GREY)
    s.text(10, ny + 26, "area: the likelihood", size=sz, fill=GREY)
    s.text(10, ny + 39, "dashed square: probability 1 on each side", size=sz, fill=GREY)
    return s.render()


# ---------------------------------------------------------------- 2. underflow
def underflow(uid: str, stack: bool = False) -> str:
    """Worked by hand, block 3: the size of 0.5 to the power n, as a power of ten, against n. Drawn from the real float64
    values: n = 1000 is still held, n = 1075 rounds to zero. (One layout: it already fits a 306px phone.)"""
    n_hold, n_zero = 1000, 1075
    assert 0.5 ** n_hold == 9.332636185032189e-302 and round(0.5 ** n_hold / 1e-302, 2) == 9.33
    assert 0.5 ** n_zero == 0.0 and 0.5 ** (n_zero - 1) > 0.0                # the README: 0.5^1075 rounds to zero
    e_hold, e_zero = n_hold * math.log10(0.5), n_zero * math.log10(0.5)
    assert round(e_hold, 1) == -301.0 and round(e_zero, 1) == -323.6
    assert e_zero < math.log10(5e-324) < e_hold and round(math.log10(5e-324), 1) == -323.3   # n = 1075 sits inside the band
    W, H = 300, 270
    s = Svg(W, H, uid,
            "The size of 0.5 to the power n against n, as a power of ten. The line falls steadily. At n = 1000 the product "
            "is about 9.33 times ten to the minus 302, still held. At n = 1075 an ordinary float64 computer rounds it to zero, "
            "the underflow. Its log is a sum and stays an ordinary number")
    sz = 10.4
    L, R, T, B = 66.0, 286.0, 34.0, 214.0              # plot box: n from 0 to 1200, exponent from 0 to -400
    nmax, emin = 1200.0, -400.0

    def X(n):
        return L + n / nmax * (R - L)

    def Y(e):
        return T + e / emin * (B - T)
    s.text(4, 14, "how small 0.5ⁿ gets", size=sz, weight=700)
    for e, lab in ((0, "1"), (-100, "10⁻¹⁰⁰"), (-200, "10⁻²⁰⁰"), (-300, "10⁻³⁰⁰")):
        s.line(L, Y(e), R, Y(e), stroke=RULE, w=0.6)
        s.text(L - 5, Y(e) + 3.6, lab, size=10, fill=GREY, anchor="end")
    for n in (0, 400, 800, 1200):
        s.line(X(n), T, X(n), B, stroke=RULE, w=0.6)
        s.line(X(n), B, X(n), B + 3, stroke=NAVY, w=1)
        s.text(X(n), B + 14, str(n), size=10, fill=GREY, anchor="middle")
    s.line(L, B, R + 4, B, stroke=NAVY, w=1.2)
    s.line(L, B, L, T - 6, stroke=NAVY, w=1.2)
    s.text((L + R) / 2, B + 28, "n, the number of probabilities multiplied", size=sz, weight=700, anchor="middle")
    s.rect(L, Y(-323.3), R - L, B - Y(-323.3), fill=FLAME_T, stroke="none")           # below the smallest float64 (about 4.94e-324, log10 -323.3): nothing to hold
    s.line(L, Y(0), X(n_zero), Y(e_zero), stroke=NAVY, w=2)
    s.circle(X(n_hold), Y(e_hold), 4.4, fill=GOLD, stroke=GOLD_INK, sw=1.5)
    _halo(s, X(n_hold) - 8, Y(e_hold) - 5, "n = 1000: 9.33 × 10⁻³⁰²", size=sz, weight=700, fill=GOLD_INK, anchor="end")
    _halo(s, X(n_hold) - 8, Y(e_hold) + 8, "still held", size=sz, weight=600, fill=GOLD_INK, anchor="end")
    s.circle(X(n_zero), Y(e_zero), 4.4, fill=FLAME_T, stroke=FLAME_INK, sw=1.8)
    s.line(X(n_zero), Y(e_zero) + 6, X(n_zero), Y(-372), stroke=FLAME_INK, w=1.6, arrow=True)
    s.text(X(n_zero) - 10, Y(-346), "n = 1075: rounds to 0", size=sz, weight=700, fill=FLAME_INK, anchor="end")
    s.text(X(n_zero) - 10, Y(-346) + 13, "(underflow)", size=sz, weight=600, fill=FLAME_INK, anchor="end")
    s.text(W / 2, H - 6, "its log is a sum: an ordinary number", size=sz, fill=GREY, anchor="middle")
    return s.render()


# ---------------------------------------------------------------- 3. the four moves on both models
def four_moves(uid: str, stack: bool = False) -> str:
    """Worked by hand, block 3: the four moves as four rows, with model 1 and model 2 side by side. Model 2 is ahead on
    every row, so no move changes the winner; only the flip turns "higher" into "lower". One layout, 306 units wide."""
    rows = [("likelihood", LIK["Model 1"], LIK["Model 2"], 2, "higher"),
            ("take ln", math.log(LIK["Model 1"]), math.log(LIK["Model 2"]), 3, "higher"),
            ("÷ N = 2", math.log(LIK["Model 1"]) / 2, math.log(LIK["Model 2"]) / 2, 3, "higher"),
            ("flip the sign", LOSS["Model 1"], LOSS["Model 2"], 3, "lower")]
    W, H = 306, 292
    s = Svg(W, H, uid,
            "The four moves from likelihood to loss, on both models. Model 1: 0.18, then ln gives minus 1.715, divided by 2 "
            "gives minus 0.857, flipped gives the loss 0.857. Model 2: 0.20, minus 1.609, minus 0.805, then the loss 0.805. "
            "Model 2 is ahead after every move, and after the flip it is the smaller number, which is the better loss")
    sz = 10.4
    cw, ch = 88.0, 36.0
    cx = (120.0, 216.0)
    s.text(cx[0] + cw / 2, 14, "Model 1", size=sz, weight=700, anchor="middle")
    s.text(cx[0] + cw / 2, 27, "0.30, 0.60", size=sz, fill=GREY, anchor="middle")
    s.text(cx[1] + cw / 2, 14, "Model 2", size=sz, weight=700, anchor="middle")
    s.text(cx[1] + cw / 2, 27, "0.40, 0.50", size=sz, fill=GREY, anchor="middle")
    y = 38.0
    for i, (label, v1, v2, dp, better) in enumerate(rows):
        ahead = (v2 > v1) if better == "higher" else (v2 < v1)
        assert ahead                                    # model 2 is ahead on every row
        s.text(0, y + ch / 2 + 3.6, label, size=sz, weight=700)
        for j, v in enumerate((v1, v2)):
            win = j == 1
            tint, ink = (MINT_T, MINT_INK) if win else (STEEL_T, STEEL_INK)
            s.rect(cx[j], y, cw, ch, fill=tint, stroke=ink, sw=1.4, rx=6)
            txt = f"{v:.{dp}f}".replace("-", "−")
            s.text(cx[j] + cw / 2, y + ch / 2 + 4, txt, size=11.6, weight=700, anchor="middle")
            if i < len(rows) - 1:
                s.line(cx[j] + cw / 2, y + ch + 2, cx[j] + cw / 2, y + ch + 14, stroke=NAVY, w=1.2, arrow=True)
        y += ch + 16
    s.text(0, y + 1, "The right-hand column (model 2) is ahead after each move.", size=sz, fill=GREY)
    s.text(0, y + 14, "Last row: a lower loss is better.", size=sz, fill=GREY)
    return s.render()


# ---------------------------------------------------------------- 4. the bell curve's price
def bell_cost(uid: str, stack: bool = False) -> str:
    """Worked by hand, block 4: left, the price of one miss at tau = 1 (0.919 plus half the miss squared); right, the
    totals of lines A and B as a constant plus half the squared misses, drawn from zero. stack=True: panels one above
    the other."""
    width, height = (262, 394) if stack else (368, 204)
    s = Svg(width, height, uid,
            "Left: the price of one miss at tau equals 1 is 0.919 plus half the miss squared, a parabola that bottoms out at "
            "0.919 for a perfect hit and reaches 1.419 at a miss of 1. Right: over Episode 7's three dots, both lines pay the "
            "same constant, 3 times 0.919 is 2.757. Line A adds 0.5 for its squared misses, a total of 3.257. Line B adds "
            "0.083, a total of 2.840")
    sz = 10.4
    # ---- left panel: cost(miss) for miss in -1.5 .. 1.5
    x0, y0 = 40.0, 30.0
    pw, ph = (190.0 if stack else 124.0), (110.0 if stack else 112.0)
    ymax = 2.4                                         # nats
    mmax = 1.5

    def X(m):
        return x0 + (m + mmax) / (2 * mmax) * pw

    def Y(c):
        return y0 + ph - c / ymax * ph
    s.text(4, 14, "price of one miss, τ = 1", size=sz, weight=700)
    for c in (0, 1, 2):
        s.line(x0, Y(c), x0 + pw, Y(c), stroke=RULE, w=0.6)
        s.text(x0 - 5, Y(c) + 3.6, str(c), size=10, fill=GREY, anchor="end")
    for m in (-1, 0, 1):
        s.line(X(m), y0, X(m), y0 + ph, stroke=RULE, w=0.6)
        s.line(X(m), y0 + ph, X(m), y0 + ph + 3, stroke=NAVY, w=1)
        s.text(X(m), y0 + ph + 14, str(m).replace("-", "−"), size=10, fill=GREY, anchor="middle")
    s.line(x0, y0 + ph, x0 + pw + 3, y0 + ph, stroke=NAVY, w=1.2)
    s.line(x0, y0 + ph, x0, y0 - 4, stroke=NAVY, w=1.2)
    s.text(x0 + pw / 2, y0 + ph + 29, "miss, y − ŷ", size=sz, weight=700, anchor="middle", italic=True)
    s.curve(cost, X, Y, -mmax, mmax, n=60, stroke=NAVY, w=1.9)
    s.circle(X(0), Y(cost(0)), 4.4, fill=GOLD, stroke=GOLD_INK, sw=1.5)
    s.circle(X(1), Y(cost(1)), 4.4, fill=GOLD, stroke=GOLD_INK, sw=1.5)
    _halo(s, X(0), Y(cost(0)) - 9, "0.919", size=sz, weight=700, fill=GOLD_INK, anchor="middle")
    _halo(s, X(1) - 7, Y(cost(1)) - 8, "1.419", size=sz, weight=700, fill=GOLD_INK, anchor="end")

    # ---- right panel: stacked bars from zero
    if stack:
        bx0, by = 54.0, y0 + ph + 98.0
        k = 48.0                                       # px per nat
        s.text(4, by - 24, "totals over the three dots", size=sz, weight=700)
    else:
        bx0, by = 208.0, y0 + 14.0
        k = 31.0
        s.text(172, 14, "totals over three dots", size=sz, weight=700)
    for i, name in enumerate(("line A", "line B")):
        yb = by + i * 52.0
        c, q = CONST3, 0.5 * SQ[name]
        assert abs((c + q) - TOTAL[name]) < 6e-4                           # 2.757 + 0.5 = 3.257, 2.757 + 0.083 = 2.840
        s.text(bx0 - 5, yb + 15, name, size=sz, weight=700,
               anchor="end")
        s.rect(bx0, yb, c * k, 22, fill=STEEL_T, stroke=STEEL_INK, sw=1.3)
        s.rect(bx0 + c * k, yb, q * k, 22, fill=GOLD_T, stroke=GOLD_INK, sw=1.3)
        s.text(bx0, yb - 5, f"2.757 + {q:.3f} = {TOTAL[name]:.3f}".replace("0.500", "0.5"), size=sz, weight=700)
    ly = by + 2 * 52.0 - 6
    s.rect(bx0 - 36, ly, 14, 11, fill=STEEL_T, stroke=STEEL_INK, sw=1.2)
    s.text(bx0 - 18, ly + 9, "3 × 0.919, the same for both", size=sz, weight=600)
    s.rect(bx0 - 36, ly + 18, 14, 11, fill=GOLD_T, stroke=GOLD_INK, sw=1.2)
    s.text(bx0 - 18, ly + 27, "half the squared misses", size=sz, weight=600)
    s.text(bx0 - 36, ly + 46, "bars start at 0", size=sz, fill=GREY)
    return s.render()


NEW_FIGURES: dict[str, Callable[..., str]] = {
    "ep08-likelihood-area": likelihood_area,
    "ep08-underflow": underflow,
    "ep08-four-moves": four_moves,
    "ep08-bell-cost": bell_cost,
}
# The phone versions: every site figure has one. The two-panel figures stack their panels one above the other (drawn
# larger); underflow and four-moves are single-column drawings already 300 units wide, so their phone copy is the same
# drawing, with every label at 10 units or more.
NEW_STACKED: dict[str, Callable[[str], str]] = {name: (lambda uid, fn=fn: fn(uid, True)) for name, fn in NEW_FIGURES.items()}
