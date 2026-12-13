"""Episode 9 handout extras: the figures, where they go, the fill-in tables and the summary's step flow.

THIS FILE IS THE REFERENCE EXAMPLE for figures/epNN/handout.py (and figures/review-part-N/handout.py).
Copy its shape; tools/handout_render.py imports it by path when it builds Episode NN's designed handouts.
Every name below is optional: an episode with no handout.py still builds (no figures, a dot grid per problem).

  FIGURES    {name: function(uid) -> SVG string}. Draw with svgkit.Svg; pass `uid` to Svg so arrow-marker ids
             stay unique when two figures share a page. The renderer also writes svg/<name>.svg next to this
             file on every build (a reviewable copy: commit it).
  WORKSHEET  [Place(figure, anchor, caption, width)]:
               "before"     inside the Before you start card, full width
               "problem:N"  beside problem N's text (N = 0 is the worked example); width = the figure column,
                            e.g. "2.9in" (default 3.2in)
               "answer:N"   with answer N on the Answers pages: beside it, or below it with width="full"
  SUMMARY    [Place(figure, anchor, caption)]: "figure" (boxed, after the rules and example, with the summary's
             "Numbers from the episode" note beside it), "example" (inside the worked-example card),
             "mistake" (inside the mistake-to-avoid card; keep it small, the summary must stay one page)
  PROCEDURE  the summary's step flow: 3 to 6 (step, detail) pairs; keep each detail to about 20 characters
  WORKSPACE  {problem number: [work parts]} printed under the problem, in order (handout_types.py):
             Table, Dots, Lines, Template, Ticks, Matrix, Chain, Fig, Row(part, part). "__" in any text is a blank.
             No entry: one dot grid, sized by level. The last writing box on a page grows to fill the page.

Rules the build checks (it fails with a message naming this file):
  - every Place.figure and Fig name is in FIGURES; every anchor matches a problem or an answer;
    WORKSPACE keys are problem numbers; sizes are S, M, L, XS, XL or inches; PROCEDURE has 3 to 6 pairs
  - every figure label prints at 7pt or more (font size x printed width / viewBox width). Draw at print
    size: 1 SVG unit = 1 CSS px at the width the figure prints, labels 9.5 units or more
  - the summary is exactly one page; nothing is wider than its column or taller than a page
Rules the build cannot check, so check them yourself:
  - TRUTH: compute every number a figure draws from the episode's own rule, and assert it against the
    values worksheet.md, summary.md and the notebook's saved outputs state (see the asserts below)
  - an "answer:N" figure shows the answer; a worksheet figure never gives away its problem's answer
  - colour is never the only cue (labels, marker shapes, dash patterns): the sheets get printed in grey
  - WORKSPACE text (templates, table heads) only scaffolds what the problem asks, in its words
Added Dec 2026 (handout_types.py has the details): Place(..., width="full") under a problem's text, above its
work area; Place(..., height="1.6in") caps a figure's printed height (keeps proportions; summary "figure" slot
also takes width= as a cap); anchor "problem:N-M" prints one figure with problem N for problems N to M; summary
anchor "rules" (foot of the Rules card, about 3.25in wide); Chain(..., labels=[...]) words over the arrows;
Dots/Lines(..., grow=True) take the page's leftover height (grow=False: never). Markdown tables in the sources
are styled by the renderer: never copy one into a Table just to make it readable.
Preview: python3 tools/build_handouts.py --design --out /tmp/epNN NN (add --html to keep the laid-out HTML),
then render every page and look at it, in colour and in grey.

Printed widths of the slots (CSS px, 96 per inch), to size a figure's viewBox: Before you start 633
(the figure prints at 95% of the card); beside a problem = Place.width (3.2in = 307); worked example 278;
under an answer ("full") 645; beside an answer 317; summary "figure" 432; a Fig in a work area = its width.
Scale k = printed px / viewBox width; a label of s units prints at s x k x 0.75 pt, so it needs s >= 9.4 / k.
The API (names above, handout_types.py) is frozen for the rollout: add to it, never rename.
"""
from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import itertools

from handout_types import Dots, Fig, Lines, Place, Row, Table, Template
from svgkit import (
    FLAME,
    FLAME_INK,
    FLAME_T,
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
    VIOLET_INK,
    Svg,
    axes,
    fmt,
    mini_valley,
    num,
)


# ---------------------------------------------------------------- numbers from the episode
def walk(factor: float, z0: float, n: int) -> list[float]:
    out = [z0]
    for _ in range(n):
        out.append(out[-1] * factor)
    return out


VALLEY = walk(1 - 2 * 0.1 * 1, 1.0, 3)                       # eta = 0.1, kappa = 1, start 1
assert [round(v, 3) for v in VALLEY] == [1, 0.8, 0.64, 0.512]
LINE = [(0.1, 0.8), (0.25, 0.5), (0.5, 0.0), (0.75, -0.5), (1.0, -1.0), (1.25, -1.5)]   # (eta, factor), kappa = 1
assert all(abs((1 - 2 * eta) - f) < 1e-12 for eta, f in LINE)


ZONES_K2 = [(eta, 1 - 4 * eta) for eta in (0.1, 0.25, 0.4, 0.5, 0.6)]        # Problem 3 answer, kappa = 2
assert [round(f, 2) for _, f in ZONES_K2] == [0.6, 0, -0.6, -1, -1.4]
P4 = {eta: walk(1 - 2 * eta, 1.0, 4) for eta in (0.4, 0.6)}                  # Problem 4 answer
assert next(k for k, z in enumerate(P4[0.4]) if abs(z) < 0.01) == 3 == next(k for k, z in enumerate(P4[0.6]) if abs(z) < 0.01)


def bowl_walk(eta: float, start=(1.0, 1.0), n=2):
    f1, f2 = 1 - 2 * eta, 1 - 4 * eta                        # bowl z1^2 + 2 z2^2
    pts = [start]
    for _ in range(n):
        pts.append((pts[-1][0] * f1, pts[-1][1] * f2))
    return pts, [z1 * z1 + 2 * z2 * z2 for z1, z2 in pts], (f1, f2)


ZIG, ZIG_H, ZIG_F = bowl_walk(0.52)
assert [round(h, 3) for h in ZIG_H] == [3, 2.334, 2.721] and [round(f, 2) for f in ZIG_F] == [-0.04, -1.08]
# Problem 7 (bowl z1^2 + 3 z2^2, start (1, 0.5), eta = 0.4): Sam's height 1.75 -> 1.51, then up to 2.8828, 5.65
_P7 = [(1.0, 0.5)]
for _ in range(3):
    _P7.append((_P7[-1][0] * (1 - 2 * 0.4), _P7[-1][1] * (1 - 6 * 0.4)))
assert [round(a * a + 3 * b * b, 4) for a, b in _P7] == [1.75, 1.51, 2.8828, 5.6472]   # worksheet: 2.8828, then ≈ 5.65


# ---------------------------------------------------------------- figure 1: the valley, eta = 0.1
def valley(uid: str) -> str:
    """Prints in the worked example's 2.9in column: 278px for 290 units (k = 0.96), so labels are 9.8 units
    or more (7.1pt printed)."""
    s = Svg(290, 200, uid, "The valley f(z) = z squared with eta = 0.1: from z = 1 the walker goes to 0.8, "
                           "0.64 and 0.512, keeping 80 percent of the distance each step")
    z_lo, z_hi, x_lo, x_hi = -0.62, 1.16, 56, 286

    def X(z):
        return x_lo + (z - z_lo) / (z_hi - z_lo) * (x_hi - x_lo)

    def Y(f):
        return 94 - f / 1.36 * 86
    axis_y = Y(0)
    s.line(x_lo - 4, axis_y, x_hi, axis_y, stroke=GREY_L, w=1)
    s.text(x_hi, axis_y + 13, "z", size=10, fill=GREY, anchor="end", italic=True)
    s.curve(lambda z: z * z, X, Y, z_lo, z_hi, stroke=NAVY, w=1.8)
    s.text(2, 14, "f(z) = z²", size=11, weight=700)
    s.text(2, 28, "κ = 1, η = 0.1", size=9.8, fill=GREY)
    s.line(X(0), axis_y - 3, X(0), axis_y + 3, stroke=NAVY, w=1.2)
    s.text(X(0), axis_y + 13, "bottom", size=9.8, fill=GREY, anchor="middle")
    pts = [(X(z), Y(z * z)) for z in VALLEY]
    s.arc_arrow(pts[0][0] - 12, pts[0][1] - 12, pts[-1][0] - 14, pts[-1][1] - 15, lift=-4, stroke=FLAME, w=1.4)
    s.text(pts[-1][0] - 20, pts[-1][1] - 26, "3 steps", size=10, weight=700, fill=FLAME_INK, anchor="end")
    for i, (x, y) in enumerate(pts):
        s.circle(x, y, 4.4 if i == 0 else 3.8, fill=NAVY if i == 0 else "#ffffff", stroke=NAVY if i == 0 else FLAME,
                 sw=1.6)
        if i:
            s.text(x + 5, y + 12, str(i), size=9.8, weight=700, fill=FLAME_INK)
    s.text(pts[0][0] - 8, pts[0][1] + 4, "start", size=9.8, weight=700, anchor="end")
    # distance bars, same x scale: each one is 0.8 of the one above
    labels = ["start", "step 1", "step 2", "step 3"]
    for i, z in enumerate(VALLEY):
        y = 113 + i * 17
        s.text(X(0) - 6, y + 9.5, labels[i], size=9.8, fill=GREY, anchor="end")
        s.rect(X(0), y, X(z) - X(0), 12, fill=GOLD_T if i else STEEL_T, stroke=GOLD_INK if i else STEEL_INK, sw=0.9, rx=2)
        s.text(X(z) + 5, y + 10, num(z), size=10, weight=700)
        s.line(X(z), axis_y + 1, X(z), y, stroke=RULE, w=0.8, dash="2 2")
    s.text(X(0) - 6, 197, "distance to the bottom", size=9.8, fill=GREY, anchor="end", italic=True)
    s.text(x_hi, 197, "× 0.8 each step", size=10.5, weight=700, fill=FLAME_INK, anchor="end")
    return s.render()


# ---------------------------------------------------------------- figure 2: the factor number line
def factor_line(uid: str, kappa: int = 1, pts=None, note: str = "κ = 1 here", W: int = 700) -> str:
    """Prints at about 0.91 of its units in every slot (633px for 700 in Before you start, 645px under an
    answer, 432px for 470 in the summary), so its labels are 10.4 units or more: 7.1pt printed."""
    pts = LINE if pts is None else pts
    s = Svg(W, 172, uid,
            f"Number line for the learning rate with kappa = {kappa}: the walk slides in below eta = {num(0.5 / kappa)}, "
            f"lands in one step at {num(0.5 / kappa)}, hops and shrinks up to {num(1 / kappa)}, bounces forever at "
            f"{num(1 / kappa)} and blows up above it")
    e_lo, e_hi, x_lo, x_hi = 0.0, 1.42 / kappa, 64, W - 16

    def X(e):
        return x_lo + (e - e_lo) / (e_hi - e_lo) * (x_hi - x_lo)
    band_y, band_h = 80, 18
    h1, h2 = 0.5 / kappa, 1.0 / kappa
    regions = [(0, h1, MINT_T, MINT_INK, "slides in", "from one side", [1.15, 0.8, 0.52, 0.3]),
               (h1, h2, STEEL_T, STEEL_INK, "hops and shrinks", "side to side", [1.15, -0.75, 0.48, -0.28]),
               (h2, e_hi, FLAME_T, FLAME_INK, "blows up", "each hop bigger", [0.4, -0.72, 1.18])]
    for a, b, tint, ink, name, sub, zs in regions:
        s.rect(X(a), band_y, X(b) - X(a), band_h, fill=tint, stroke=ink, sw=0.9)
        cx = (X(a) + X(b)) / 2
        mini_valley(s, cx - 40, 6, 80, 36, zs, ink)
        s.text(cx, 56, name, size=11.2, weight=700, fill=ink, anchor="middle")
        if W >= 600:                     # the narrow version drops the sub-labels to keep the point labels clear
            s.text(cx, 69, sub, size=10.4, fill=GREY, anchor="middle")
    # the two single points
    for e, ink, name in ((h1, GOLD_INK, "lands in one step"), (h2, VIOLET_INK, "bounces forever")):
        s.line(X(e), band_y - 6, X(e), band_y + band_h + 6, stroke=ink, w=2.4, cap="butt")
        s.text(X(e), band_y - 8, name, size=10.4, weight=700, fill=ink, anchor="middle")
    # the episode's six learning rates
    base = band_y + band_h
    s.text(x_lo - 10, base + 17, "η", size=10.8, weight=700, anchor="end", italic=True)
    s.text(x_lo - 10, base + 33, "factor", size=10.4, weight=600, fill=GREY, anchor="end")
    s.text(x_lo - 10, base + 45, f"1 − {2 * kappa}η", size=10.4, fill=GREY, anchor="end")
    s.line(X(0), band_y, X(0), base + 5, stroke=NAVY, w=1.2)
    s.text(X(0), base + 17, "0", size=10.4, anchor="middle")
    s.text(X(0), base + 38, "1", size=10.4, fill=GREY, anchor="middle")
    for e, f in pts:
        s.circle(X(e), band_y + band_h / 2, 3.6, fill="#ffffff", stroke=NAVY, sw=1.5)
        s.text(X(e), base + 17, num(e), size=10.4, weight=600, anchor="middle")
        s.text(X(e), base + 38, num(f), size=10.4, weight=600,
               fill=FLAME_INK if f < -1 else NAVY, anchor="middle")
    # the settling range
    yb = base + 56
    s.path(f"M{fmt(X(0))},{fmt(yb - 5)} L{fmt(X(0))},{fmt(yb)} L{fmt(X(h2))},{fmt(yb)} L{fmt(X(h2))},{fmt(yb - 5)}",
           stroke=NAVY, w=1.2)
    rule = ("settles: 0 < η < 1/κ   ·   lands at η = 1/(2κ)" if kappa == 1 else
            f"settles: 0 < η < 1/{kappa} = {num(h2)}   ·   lands at η = 1/{2 * kappa} = {num(h1)}")
    s.text((X(0) + X(h2)) / 2, yb + 14, rule, size=10.4, weight=700, anchor="middle")
    s.text(X(1.21 / kappa), yb + 14, note, size=10.4, fill=GREY, anchor="middle", italic=True)
    return s.render()


# ---------------------------------------------------------------- figure 3: one good step is not enough
def zigzag(uid: str) -> str:
    """Prints at 3.5in (336px) for 360 units, so k = 0.933: labels 10.2 units or more print at 7.1pt."""
    s = Svg(360, 208, uid, "Contours of the bowl z1 squared plus 2 z2 squared. With eta = 0.52 the walker goes from "
                           "height 3 to 2.334, then back up to 2.721")
    u = 58.0                                   # px per unit, same on both axes so the ellipses are true
    cx, cy = 124, 102

    def P(z1, z2):
        return cx + z1 * u, cy - z2 * u
    for k, h in enumerate((0.5, 1, 2, 3)):
        rx, ry = (h ** 0.5) * u, ((h / 2) ** 0.5) * u
        s.add(f'<ellipse cx="{cx}" cy="{cy}" rx="{fmt(rx)}" ry="{fmt(ry)}" fill="none" stroke="{GREY_L}" '
              f'stroke-width="0.9"/>')
        s.text(cx - rx - 2, cy - 3 if k % 2 else cy + 10, num(h), size=10.2, fill=GREY, anchor="end")
    s.line(cx - 112, cy, cx + 112, cy, stroke=RULE, w=0.8)
    s.line(cx, cy - 92, cx, cy + 92, stroke=RULE, w=0.8)
    s.text(cx + 115, cy + 4, "z₁", size=10.5, fill=GREY)
    s.text(cx + 5, 12, "z₂ (the steep knob)", size=10.2, fill=GREY)
    s.circle(cx, cy, 2.2, fill=NAVY)
    pts = [P(*p) for p in ZIG]
    for (x1, y1), (x2, y2) in itertools.pairwise(pts):
        s.line(x1, y1, x2, y2, stroke=FLAME, w=1.6, arrow=True)
    names = ["start", "step 1", "step 2"]
    offs = [(8, 6, ""), (7, 13, ""), (-8, -6, "end")]
    for i, ((x, y), h) in enumerate(zip(pts, ZIG_H)):
        s.circle(x, y, 3.8, fill=NAVY if i == 0 else "#ffffff", stroke=NAVY if i == 0 else FLAME, sw=1.5)
        dx, dy, anchor = offs[i]
        s.text(x + dx, y + dy, f"{names[i]}: {num(h, 3)}", size=10.5, weight=700, anchor=anchor or "start")
    # heights as bars: down, then up
    bx, by, bw, bh = 258, 44, 26, 116
    s.text(bx - 4, 14, "height", size=10.5, weight=700)
    s.line(bx - 4, by + bh, bx + 3 * (bw + 8), by + bh, stroke=GREY_L, w=1)
    for i, h in enumerate(ZIG_H):
        hh = h / 3 * bh
        x = bx + i * (bw + 8)
        s.rect(x, by + bh - hh, bw, hh, fill=[STEEL_T, GOLD_T, FLAME_T][i], stroke=[STEEL_INK, GOLD_INK, FLAME_INK][i],
               sw=0.9, rx=2)
        s.text(x + bw / 2, by + bh - hh - 4, num(h, 3), size=10.2, weight=600, anchor="middle")
        s.text(x + bw / 2, by + bh + 12, ["start", "1", "2"][i], size=10.2, fill=GREY, anchor="middle")
    s.text(bx + 47, by + bh + 26, "down, then up", size=10.5, weight=700, fill=FLAME_INK, anchor="middle")
    s.text(bx + 47, by + bh + 39, "factors −0.04, −1.08", size=10.2, fill=GREY, anchor="middle")
    return s.render()


def factor_line_narrow(uid: str) -> str:
    """The same number line drawn for the summary's 4.5in slot, so its labels print at the same size."""
    return factor_line(uid, W=470)


def zones_answer(uid: str) -> str:
    """ANSWER overlay for Problem 3: the same number line for kappa = 2, with the five learning rates placed."""
    return factor_line(uid, kappa=2, pts=ZONES_K2, note="κ = 2 (Problem 3)")


P4_AXES = {"x_range": (0, 4), "y_range": (-1, 1), "x_ticks": [0, 1, 2, 3, 4], "y_ticks": [-1, -0.5, 0, 0.5, 1],
               "x_label": "step", "y_label": "z", "w": 300, "h": 170, "hline": None}


def p4_blank(uid: str) -> str:
    """Worksheet: blank z-vs-step axes to sketch both walks of Problem 4 (start z = 1 is the only given)."""
    return axes(uid, "Blank axes, z against step, to sketch the two walks of Problem 4", **P4_AXES,
                notes=[(0.12, 0.86, "start: z = 1", GREY)])


def p4_answer(uid: str) -> str:
    """ANSWER overlay for Problem 4: both walks, sizes equal at every step."""
    ser = [{"pts": list(enumerate(P4[0.4])), "color": STEEL_INK, "marker": "o", "name": "η = 0.4", "dy": -6},
           {"pts": list(enumerate(P4[0.6])), "color": FLAME_INK, "marker": "s", "dash": "4 3", "name": "η = 0.6", "dy": 10}]
    return axes(uid, "Problem 4 answer: z against step for eta = 0.4 (1, 0.2, 0.04, 0.008) and eta = 0.6 "
                     "(1, -0.2, 0.04, -0.008); same size every step", **P4_AXES, series=ser)


FIGURES = {"valley": valley, "factor-line": factor_line, "factor-line-narrow": factor_line_narrow, "zigzag": zigzag,
           "zones-answer": zones_answer, "p4-blank": p4_blank, "p4-answer": p4_answer}

WORKSHEET = [
    Place("factor-line", "before",
          "What the factor 1 − 2ηκ does, with the episode’s six learning rates (κ = 1). For any κ, read the axis as ηκ."),
    Place("valley", "problem:0", "Problem 0 drawn: each step keeps 80% of the distance."),
    Place("zigzag", "problem:7",           # a prompt, not the answer: the caption asks, the answer explains
          "From the video: on the bowl z₁² + 2z₂², η = 0.52 goes down once, then back up. Does Sam’s walk "
          "do the same?", width="3.5in"),
    Place("zones-answer", "answer:3", "Problem 3 on the number line: κ = 2 moves every zone to half the η.", width="full"),
    Place("p4-answer", "answer:4", "Problem 4: the two walks. Same size every step, only the sign differs."),
]
SUMMARY = [
    Place("factor-line-narrow", "figure", "The whole story on one number line (κ = 1; for any κ read the axis as ηκ)."),
]
PROCEDURE = [("Measure the slope", "2κz in the valley"), ("Multiply by η", "η × slope"),
             ("Step downhill", "z ← z − η · slope"), ("Repeat", "same rule, every step"),
             ("Check the factor", "|1 − 2ηκ| < 1 settles")]
WORKSPACE = {
    1: [Row(Table(["step", "z"], [["0", "2"], ["1", "1.2"], ["2", ""], ["3", ""]]), Dots("XS")),
        Template("The walk moves: from one side / hopping from side to side (circle one)")],
    2: [Template("factor 1 − 2ηκ = 1 − 2 × __ × __ = __"),
        Row(Table(["step", "z"], [["0", "4"], ["1", ""], ["2", ""], ["3", ""]]), Dots("XS")),
        Template("Rule check: 1/κ = __, so is 0 < η < __?  yes / no")],
    3: [Template("(a) settles for 0 < η < __ · lands in one step at η = __"),
        Table(["η", "factor 1 − 4η", "what happens"], [["0.1", "", ""], ["0.25", "", ""], ["0.4", "", ""],
                                                     ["0.5", "", ""], ["0.6", "", ""]], full=True)],
    4: [Row(Table(["step", "η = 0.4", "η = 0.6"], [["0", "1", "1"], ["1", "", ""], ["2", "", ""], ["3", "", ""],
                                                 ["4", "", ""]]),
            Fig("p4-blank", width="3.15in", caption="Sketch both walks: z against step.")),
        Template("Steps to get within 0.01: η = 0.4 → __ · η = 0.6 → __")],
    5: [Template("factors: z₁ × __, z₂ × __"),
        Row(Table(["step", "z₁", "z₂", "height z₁² + 3z₂²"], [["0", "1", "1", "4"], ["1", "", "", ""], ["2", "", "", ""]]),
            Dots("XS"))],
    # one writing box per problem: a box beside the table grows when it is the card's only one
    6: [Template("1 − 2η = −(1 − 6η)  →  η = __ · factors __ and __"),
        Row(Table(["step", "z₁", "z₂", "height"], [["0", "1", "1", "4"], ["1", "", "", ""], ["2", "", "", ""],
                                                  ["3", "", "", ""]]), Dots("XS"))],
    7: [Dots("XS"), Lines(2, "What went wrong with Sam’s reasoning?")],
    8: [Dots("S")],
    9: [Dots("L")],
}
