"""Site-only figures for Episode 9 (Gradient Descent, Part 1: The Learning Rate, by Hand), drawn for the episode page.

The README places one with a marker comment on its own line:

    <!--fig new:ep09-NAME | Caption.-->

tools/site_figures_new.py merges NEW_FIGURES and NEW_STACKED from this module (see its docstring for the rules).

Why new figures: the kit's Episode 9 figures draw the worksheet's numbers (kappa = 2, the bowl z1^2 + 3 z2^2, Problem 4's eta = 0.4 and 0.6).
These three draw the episode's own: the valley kappa z^2 with its six learning rates, the bowl z1^2 + 2 z2^2 from (1, 1),
and mat's surprisal with R = 0.70. (The kit's `valley` figure, eta = 0.1 from z = 1, does draw the episode's own numbers
and is placed as it is.) Every number is computed from the episode's formulas and asserted against the README's text, and
again from first principles in /home/claude/rollout/ep09/numbers_check.py.

Size: a single-panel figure here is 300 to 306 units wide and every label is 10.2 units or more, so on a 390px phone
(306 CSS px for a figure in a section card) it prints at 10px or more. The two figures with several panels have a stacked
phone version, drawn narrower and larger.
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
    FLAME_INK,
    FLAME_T,
    GOLD,
    GOLD_INK,
    GOLD_T,
    GREY,
    GREY_L,
    MINT_INK,
    NAVY,
    RULE,
    STEEL_INK,
    STEEL_T,
    VIOLET_INK,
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
def factor(eta: float, kappa: float = 1.0) -> float:
    return 1 - 2 * eta * kappa                         # one step multiplies z by this


def walk(eta: float, n: int = 3, z0: float = 1.0, kappa: float = 1.0) -> list[float]:
    zs = [z0]
    for _ in range(n):
        zs.append(zs[-1] * factor(eta, kappa))
    return zs


SIX = [  # (eta, factor, z after steps 1, 2, 3, what happens): the README's table, kappa = 1, start z = 1
    (0.1, 0.8, (0.8, 0.64, 0.512), "slides in"),
    (0.25, 0.5, (0.5, 0.25, 0.125), "halves"),
    (0.5, 0.0, (0, 0, 0), "lands in one step"),
    (0.75, -0.5, (-0.5, 0.25, -0.125), "hops, shrinks"),
    (1.0, -1.0, (-1, 1, -1), "bounces forever"),
    (1.25, -1.5, (-1.5, 2.25, -3.375), "blows up"),
]
for _eta, _f, _zs, _ in SIX:
    assert abs(factor(_eta) - _f) < 1e-12, _eta
    assert all(abs(a - b) < 1e-12 for a, b in zip(walk(_eta)[1:], _zs)), _eta


def bowl_factors(eta: float) -> tuple[float, float]:
    return 1 - 2 * eta, 1 - 4 * eta                    # the bowl z1^2 + 2 z2^2: gradient (2 z1, 4 z2)


def bowl_heights(eta: float, n: int = 3) -> list[float]:
    f1, f2 = bowl_factors(eta)
    return [f1 ** (2 * k) + 2 * f2 ** (2 * k) for k in range(n + 1)]     # start (1, 1)


assert [round(h, 3) for h in bowl_heights(0.1)] == [3, 1.36, 0.669, 0.355]
assert [round(h, 3) for h in bowl_heights(0.52, 2)] == [3, 2.334, 2.721]

R_MAT = 0.70                                           # the other candidates' weight (Episodes 5 and 9)
Z_MAT = math.log(0.30)                                 # start: p = 0.30


def p_mat(z: float) -> float:
    return math.exp(z) / (math.exp(z) + R_MAT)


def surprisal(z: float) -> float:
    return -math.log(p_mat(z))


assert round(Z_MAT, 3) == -1.204 and round(p_mat(Z_MAT), 3) == 0.3 and round(surprisal(Z_MAT), 3) == 1.204


# ---------------------------------------------------------------- 2. six walks (Worked by hand: six learning rates)
def six_walks(uid: str, stack: bool = False) -> str:
    """The six learning rates as six small walks, z against the step number, all on one scale (z from -3.6 to 2.4).
    stack=True is the phone version: two columns of three, each panel wider, labels 10.6 units."""
    cols = 2 if stack else 3
    pw, ph, gap = (130.0, 162.0, 4.0) if stack else (120.0, 158.0, 4.0)
    rows = 6 // cols
    W = cols * pw + (cols - 1) * gap
    H = rows * ph + (22 if not stack else 30)
    sz = 10.6 if stack else 10.2
    alt = ("Six small plots of z against the step number for the valley f(z) = z squared, start z = 1, on one scale. "
           "Eta 0.1, factor 0.8: z goes 1, 0.8, 0.64, 0.512, sliding in. Eta 0.25, factor 0.5: 0.5, 0.25, 0.125, halving. "
           "Eta 0.5, factor 0: 0, 0, 0, landing in one step. Eta 0.75, factor minus 0.5: minus 0.5, 0.25, minus 0.125, "
           "hopping from side to side and shrinking. Eta 1, factor minus 1: minus 1, 1, minus 1, bouncing forever. "
           "Eta 1.25, factor minus 1.5: minus 1.5, 2.25, minus 3.375, blowing up")
    s = Svg(W, H, uid, alt)
    z_hi, z_lo = 2.4, -3.6
    plot_top, plot_h = 34.0, 82.0
    uy = plot_h / (z_hi - z_lo)
    x0, dx = (17.0, 22.0) if stack else (15.0, 19.0)
    inks = {"slides in": (MINT_INK,), "halves": (MINT_INK,), "lands in one step": (GOLD_INK,),
            "hops, shrinks": (STEEL_INK,), "bounces forever": (VIOLET_INK,), "blows up": (FLAME_INK,)}
    for i, (eta, f_, zs, name) in enumerate(SIX):
        c, r = i % cols, i // cols
        ox, oy = c * (pw + gap), r * ph
        ink = inks[name][0]

        def zy(z, oy=oy):
            return oy + plot_top + (z_hi - z) * uy
        s.rect(ox, oy, pw, ph - 6, fill="none", stroke=RULE, sw=0.9, rx=3)
        s.text(ox + 6, oy + 14, f"η = {num(eta, 2)}", size=sz + 0.2, weight=700)
        s.text(ox + 6, oy + 27, f"factor {num(f_, 2)}", size=sz, fill=GREY)
        s.line(ox + x0 - 6, zy(0), ox + x0 + 3 * dx + 5, zy(0), stroke=GREY_L, w=0.9, dash="3 3")
        pts = [(ox + x0 + k * dx, zy(z)) for k, z in enumerate([1.0, *zs])]
        for (xa, ya), (xb, yb) in itertools.pairwise(pts):
            s.line(xa, ya, xb, yb, stroke=ink, w=1.8)
        for k, (x, y) in enumerate(pts):
            s.circle(x, y, 3.6 if k == 0 else 3.3, fill=NAVY if k == 0 else WHITE, stroke=NAVY if k == 0 else ink, sw=1.6)
        s.text(pts[0][0] - 6, pts[0][1] + 3.6, "1", size=sz, anchor="end", fill=GREY)
        s.text(pts[-1][0] + 7, pts[-1][1] + 3.6, num(zs[-1], 3), size=sz, weight=700, fill=ink)
        for k in range(4):
            s.text(ox + x0 + k * dx, oy + plot_top + plot_h + 12, str(k), size=sz, fill=GREY, anchor="middle")
        s.text(ox + 6, oy + ph - 14, name, size=sz, weight=700, fill=ink)
    if not stack:
        s.text(W / 2, H - 5, "z against the step (0 to 3) · one scale · dashed line: the bottom, z = 0", size=10.2,
               fill=GREY, anchor="middle", italic=True)
    else:
        s.text(W / 2, H - 14, "z against the step (0 to 3), one scale", size=10.2, fill=GREY, anchor="middle", italic=True)
        s.text(W / 2, H - 2, "dashed line: the bottom, z = 0", size=10.2, fill=GREY, anchor="middle", italic=True)
    return s.render()


# ---------------------------------------------------------------- 3. the bowl's two factors (Worked by hand: the bowl)
BOWL_ROWS = [  # (eta, label, tag): the step sizes the README's bowl table and its text use
    (0.1, "0.1", "Episode 6's step"),
    (1 / 3, "1/3", "best to repeat"),
    (0.5, "0.5", "the limit"),
    (0.52, "0.52", "down, then up"),
]


def bowl_factors_fig(uid: str, stack: bool = False) -> str:
    """For four step sizes: the size of each knob's factor on the bowl z1^2 + 2 z2^2. The larger one (the slower knob)
    sets the pace and is drawn bold. Single panel, 306 units wide, every label 10.2 or more."""
    W = 306
    rows = []
    for eta, label, tag in BOWL_ROWS:
        f1, f2 = bowl_factors(eta)
        rows.append((eta, label, tag, abs(f1), abs(f2)))
    sizes = {lab: (round(a, 3), round(b, 3)) for _, lab, _, a, b in rows}
    assert sizes == {"0.1": (0.8, 0.6), "1/3": (0.333, 0.333), "0.5": (0.0, 1.0),
                     "0.52": (0.04, 1.08)}
    # claims: the pace is set by the larger size; it is smallest at 1/3 and reaches 1 at the limit 0.5
    pace = {lab: max(a, b) for _, lab, _, a, b in rows}
    assert min(pace, key=pace.get) == "1/3" and abs(pace["0.5"] - 1) < 1e-12 and pace["0.52"] > 1
    gh, bh = 38.0, 13.0
    T = 46.0
    H = T + len(rows) * gh + 26
    alt = ("The size of each knob's factor on the bowl z1 squared plus 2 z2 squared, for four step sizes. "
           "Eta 0.1: z1 0.8 and z2 0.6. Eta one third, the best "
           "step to repeat: both 0.333. Eta 0.5, the limit: z1 0 and z2 1, which does not shrink. Eta 0.52: z1 0.04 and "
           "z2 1.08, larger than 1, so the steep knob grows. The larger of the two sets the pace; it is smallest at one third")
    s = Svg(W, H, uid, alt)
    L0, k = 98.0, 138.0                                     # bars start here; px per unit of size
    s.text(4, 13, "size of each knob's factor", size=10.4, weight=700)
    s.text(4, 27, "(the larger one, in bold, sets the pace)", size=10.2, fill=GREY)
    for i, (eta, label, tag, a, b) in enumerate(rows):
        if label == "1/3":
            s.rect(0, T + i * gh - 4, W, gh - 2, fill=GOLD_T)
    xl = L0 + 1.0 * k
    s.line(xl, T - 6, xl, T + len(rows) * gh - 6, stroke=NAVY, w=1.2, dash="4 3")
    for i, (eta, label, tag, a, b) in enumerate(rows):
        y = T + i * gh
        s.text(4, y + 10, f"η = {label}", size=10.4, weight=700)
        s.text(4, y + 23, tag, size=10.2, fill=GREY)
        for j, (v, name, ink, tint) in enumerate(((a, "z₁", STEEL_INK, STEEL_T), (b, "z₂", FLAME_INK, FLAME_T))):
            yy = y + j * (bh + 2)
            if v > 1e-9:
                s.rect(L0, yy, v * k, bh, fill=tint, stroke=ink, sw=1.1)
            else:
                s.line(L0, yy, L0, yy + bh, stroke=ink, w=2.0)
            big = abs(v - max(a, b)) < 1e-9
            lab = f"{name} {num(v, 3)}"
            if L0 + v * k + 5 < xl < L0 + v * k + 5 + 36:        # the label would sit under the dashed size-1 line: put it inside the bar
                halo_text(s, L0 + v * k - 4, yy + bh - 2.4, lab, size=10.2, weight=700 if big else 400, fill=ink, anchor="end")
            else:
                halo_text(s, L0 + v * k + 5, yy + bh - 2.4, lab, size=10.2, weight=700 if big else 400, fill=ink)
    halo_text(s, xl, T + len(rows) * gh + 10, "1: no closer", size=10.2, weight=700, anchor="middle")
    s.text(L0, T + len(rows) * gh + 10, "0", size=10.2, fill=GREY, anchor="middle")
    return s.render()


# ---------------------------------------------------------------- 4. a floor to fly past, and none (Worked by hand: mat)
def mat_curve(uid: str, stack: bool = False) -> str:
    """Left: the valley z^2 has a floor, and eta = 1.25 flies past it. Right: mat's surprisal has none: it only falls.
    stack=True is the phone version: the panels one above the other, each wider, labels 10.6 units."""
    W, H = (262, 420) if stack else (376, 214)
    sz = 10.6 if stack else 10.2
    alt = ("Two curves. Left, the valley f(z) = z squared has a floor at z = 0: from z = 1 a step of eta = 1.25 flies past "
           "it to z = minus 1.5, on the far wall where f = 2.25. Right, mat's surprisal L(z) = minus ln p against its "
           "score z only falls and flattens toward zero without reaching it: from the start (p = 0.30) a step of eta = 1 "
           "gives p = 0.463 and eta = 5 gives p = 0.934, both still on the same slope")
    s = Svg(W, H, uid, alt)
    # ---- panel geometry
    if stack:
        a = {"x0": 34.0, "w": 206.0, "top": 30.0, "h": 130.0}
        b = {"x0": 34.0, "w": 206.0, "top": 240.0, "h": 130.0}
    else:
        a = {"x0": 26.0, "w": 130.0, "top": 30.0, "h": 140.0}
        b = {"x0": 212.0, "w": 156.0, "top": 30.0, "h": 140.0}

    def axes(p, xlo, xhi, ylo, yhi, xticks, yticks, xname, yname):
        ux, uy = p["w"] / (xhi - xlo), p["h"] / (yhi - ylo)
        X = lambda v: p["x0"] + (v - xlo) * ux         
        Y = lambda v: p["top"] + p["h"] - (v - ylo) * uy
        for v in yticks:
            s.line(p["x0"], Y(v), p["x0"] + p["w"], Y(v), stroke=RULE, w=0.6)
            s.text(p["x0"] - 5, Y(v) + 3.6, num(v, 1) if v != int(v) else str(int(v)), size=10.2, fill=GREY, anchor="end")
        for v in xticks:
            s.line(X(v), p["top"] + p["h"], X(v), p["top"] + p["h"] + 3, stroke=NAVY, w=1)
            s.text(X(v), p["top"] + p["h"] + 14, num(v, 1) if v != int(v) else str(int(v)), size=10.2, fill=GREY, anchor="middle")
        s.line(p["x0"], p["top"] + p["h"], p["x0"] + p["w"] + 3, p["top"] + p["h"], stroke=NAVY, w=1.2)
        s.line(p["x0"], p["top"] + p["h"], p["x0"], p["top"] - 6, stroke=NAVY, w=1.2)
        s.text(p["x0"] + p["w"] / 2, p["top"] + p["h"] + 27, xname, size=sz, weight=700, anchor="middle", italic=True)
        s.text(p["x0"] - 5, p["top"] - 9, yname, size=sz, weight=700, anchor="end", italic=True)
        return X, Y

    # ---- left: the valley
    XA, YA = axes(a, -1.6, 1.6, 0, 2.6, (-1, 0, 1), (0, 1, 2), "z", "f")
    s.text(4, a["top"] - 19, "a valley has a floor", size=sz + 0.2, weight=700)
    s.curve(lambda z: z * z, XA, YA, -1.6, 1.6, n=60, stroke=NAVY, w=1.9)
    z1 = 1.0
    eta = 1.25
    z2 = z1 * factor(eta)
    assert z2 == -1.5 and z2 * z2 == 2.25 > z1 * z1
    s.line(XA(z1) - 4, YA(z1 * z1) - 3, XA(z2) + 5, YA(z2 * z2) + 2.5, stroke=FLAME_INK, w=1.8, arrow=True)
    s.circle(XA(z1), YA(z1 * z1), 4.2, fill=NAVY)
    s.circle(XA(z2), YA(z2 * z2), 4.0, fill=WHITE, stroke=FLAME_INK, sw=1.8)
    s.line(XA(0), YA(0) - 4, XA(0), YA(0) + 4, stroke=NAVY, w=1.6)
    halo_text(s, XA(0), YA(0) - 8, "floor", size=sz, weight=700, anchor="middle")
    halo_text(s, XA(z1) + 6, YA(z1 * z1) + 12, "start", size=sz, weight=700)
    halo_text(s, XA(z2) + 7, YA(z2 * z2) - 7, "z = −1.5", size=sz, weight=700, fill=FLAME_INK)
    halo_text(s, XA(0.0), YA(0.78), "η = 1.25 flies", size=sz, weight=700, fill=FLAME_INK, anchor="middle")
    halo_text(s, XA(0.0), YA(0.78) + 13, "past it", size=sz, weight=700, fill=FLAME_INK, anchor="middle")

    # ---- right: mat's surprisal
    XB, YB = axes(b, -1.6, 3.0, 0, 1.6, (-1, 0, 1, 2, 3), (0, 0.5, 1, 1.5), "mat's score z", "L")
    s.text(b["x0"] - 24, b["top"] - 19, "mat's surprisal has no bottom", size=sz + 0.2, weight=700)
    s.curve(surprisal, XB, YB, -1.6, 3.0, n=80, stroke=NAVY, w=1.9)
    steps = [(0.0, "start", GOLD, GOLD_INK), (1.0, "η = 1", WHITE, STEEL_INK), (5.0, "η = 5", WHITE, STEEL_INK)]
    expect = {0.0: 0.30, 1.0: 0.463, 5.0: 0.934}
    for eta_m, name, fill, ink in steps:
        zz = Z_MAT + 0.70 * eta_m                            # one step: slope -0.70 raises z by 0.70 x eta
        assert abs(p_mat(zz) - expect[eta_m]) < 5e-4, (eta_m, p_mat(zz))
        s.circle(XB(zz), YB(surprisal(zz)), 4.2, fill=fill, stroke=ink, sw=1.8)
    z_s, z_1, z_5 = (Z_MAT + 0.70 * e for e in (0.0, 1.0, 5.0))
    halo_text(s, XB(z_s) - 2, YB(surprisal(z_s)) - 9, "start: p = 0.30", size=sz, weight=700, fill=GOLD_INK)
    halo_text(s, XB(z_1) + 7, YB(surprisal(z_1)) - 8, "η = 1: p = 0.463", size=sz, weight=700, fill=STEEL_INK)
    halo_text(s, XB(z_5) + 4, YB(surprisal(z_5)) - 24, "η = 5:", size=sz, weight=700, fill=STEEL_INK, anchor="middle")
    halo_text(s, XB(z_5) + 4, YB(surprisal(z_5)) - 11, "p = 0.934", size=sz, weight=700, fill=STEEL_INK, anchor="middle")
    s.text(b["x0"] + 4, YB(0) - 20, "L → 0, but", size=sz, fill=GREY, italic=True)
    s.text(b["x0"] + 4, YB(0) - 7, "never reaches it", size=sz, fill=GREY, italic=True)
    return s.render()


NEW_FIGURES: dict[str, Callable[..., str]] = {
    "ep09-six-walks": six_walks,
    "ep09-bowl-factors": bowl_factors_fig,
    "ep09-mat-curve": mat_curve,
}
# Phone versions. The two multi-panel figures stack their panels and are drawn larger, labels 10.6 units or more in a
# drawing about 262 units wide, so they print at 10px or more on a 390px phone. The factor line and the bowl's bars are
# single panels already 300 to 306 units wide with labels of 10.2 or more (10.2px on a phone), so their phone version is
# the same drawing (tools/test_site_features.py wants every site figure to have one).
NEW_STACKED: dict[str, Callable[[str], str]] = {name: (lambda uid, fn=fn: fn(uid, True)) for name, fn in NEW_FIGURES.items()}
