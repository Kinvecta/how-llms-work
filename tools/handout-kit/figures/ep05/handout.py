"""Episode 5 handout extras: secants closing in on a tangent, the surprisal curve and its tangent, the chain
template, and the summary's "a slope is a local guide" picture.

Follows figures/ep09/handout.py (the frozen API). Every number a figure draws is computed below from the
episode's rules and asserted against the values worksheet.md, summary.md and the notebook state.
"""
from __future__ import annotations

import math
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from handout_types import Fig, Lines, Place, Row, Table, Template, Ticks
from svgkit import (
    FLAME_INK,
    FLAME_T,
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
    fmt,
    num,
)


# ---------------------------------------------------------------- numbers from the episode
def secant(f, z, step):
    return (f(z + step) - f(z)) / step


SQ = lambda z: z * z
assert [round(secant(SQ, 3, h), 2) for h in (1, 0.1, 0.01)] == [7, 6.1, 6.01]          # Problem 0
assert [round(secant(SQ, 4, h), 2) for h in (1, 0.1, 0.01)] == [9, 8.1, 8.01]          # Problem 1
Z1 = 4.0
SLOPE1 = 2 * Z1                                                        # power rule
assert SLOPE1 == 8 and SQ(Z1) == 16 and SQ(5) == 25 and SQ(5) - SQ(4) == 9
assert abs(secant(SQ, 5, 0.5) - 10.5) < 1e-9                                           # Problem 2

S = lambda p: -math.log(p)
P3_SLOPE = -1 / 0.5
assert P3_SLOPE == -2 and round(S(0.5), 3) == 0.693 and round(S(0.52), 3) == 0.654 and round(S(0.9), 3) == 0.105
assert round(S(0.5) + 0.02 * P3_SLOPE, 3) == 0.653                                     # Problem 3
TAN = lambda p: S(0.5) + P3_SLOPE * (p - 0.5)
P_ZERO = 0.5 + S(0.5) / 2
assert round(P_ZERO, 4) == 0.8466 and abs(TAN(P_ZERO)) < 1e-12 and round(TAN(0.9), 3) == -0.107   # Problem 8
assert round(S(0.5) - S(0.9), 3) == 0.588

# chains (Problems 4 to 6)
assert 8 * 4 == 32 and 2 * (2 ** 2 + 1) * (2 * 2) == 40 == 4 * 2 ** 3 + 4 * 2
R6, P6 = 0.60, 0.40
INNER, OUTER = R6 * P6 / (P6 + R6) ** 2, -1 / P6
assert round(INNER, 2) == 0.24 == round(P6 * (1 - P6), 2) and OUTER == -2.5 and round(OUTER * INNER, 2) == -0.6
assert round(S(P6), 3) == 0.916


def softmax_p(z, R):
    return math.exp(z) / (math.exp(z) + R)


Z0_6 = math.log(P6)
for dz, p_new, s_new, drop in ((0.1, 0.424, 0.857, 0.059), (1.0, 0.644, 0.439, 0.477)):           # Problem 7 table
    p = softmax_p(Z0_6 + dz, R6)
    assert round(p, 3) == p_new and round(S(p), 3) == s_new and round(S(P6) - S(p), 3) == drop
    assert S(P6) - S(p) < dz * 0.60                                     # real drop is less than the straight line

assert round(S(0.09), 3) == 2.408 and round(-1 / 0.09, 1) == -11.1                     # Problem 9
FWD, CEN = ((4 * 1.01) ** 2 - 16) / 0.01, ((4 * 1.01) ** 2 - (4 * 0.99) ** 2) / 0.02
assert round(FWD, 2) == 32.16 and round(CEN, 2) == 32.0                                # Problem 10

# summary: surprisal of "mat" against its score, R = 0.70, start p = 0.30
RS, PS = 0.70, 0.30
ZS = math.log(PS)                                                      # z0, since e^z0 = 0.30
assert abs(softmax_p(ZS, RS) - PS) < 1e-12 and round(S(PS), 3) == 1.204
SLOPE_S = -(1 - PS)
S_Z = lambda z: S(softmax_p(z, RS))
LINE_S = lambda z: S(PS) + SLOPE_S * (z - ZS)
assert round(SLOPE_S, 2) == -0.7 and round(-1 / PS * PS * (1 - PS), 2) == -0.7
for dz, real, line in ((0.1, 1.135, 1.134), (1.0, 0.620, 0.504)):
    assert round(S_Z(ZS + dz), 3) == real and round(LINE_S(ZS + dz), 3) == line
assert round(S(PS) - S_Z(ZS + 1.0), 3) == 0.584 and round(S(PS) - S_Z(ZS + 0.1), 3) == 0.069
assert round(0.7 * 1.0, 2) == 0.70 and round(0.7 * 0.1, 2) == 0.07


# ---------------------------------------------------------------- shared drawing helper
def _frame(s, L, R, T, B, X, Y, xt, yt, xl, yl, xfmt=num, yfmt=num):
    for t in yt:
        s.line(L, Y(t), R, Y(t), stroke=RULE, w=0.6)
        s.line(L - 3, Y(t), L, Y(t), stroke=NAVY, w=1)
        s.text(L - 6, Y(t) + 3.5, yfmt(t), size=9.8, fill=GREY, anchor="end")
    for t in xt:
        s.line(X(t), B, X(t), B + 3, stroke=NAVY, w=1)
        s.text(X(t), B + 14, xfmt(t), size=9.8, fill=GREY, anchor="middle")
    s.line(L, B, R + 2, B, stroke=NAVY, w=1.2)
    s.line(L, B, L, T - 2, stroke=NAVY, w=1.2)


# ---------------------------------------------------------------- W1: secants closing in on the tangent (Problem 1)
def secants(uid: str) -> str:
    """Beside Problem 1 at 3.2in (307px) for 320 units (k = 0.96): labels 9.8 units or more print at 7.1pt."""
    s = Svg(320, 216, uid, "The curve f = z squared near z = 4. The step-1 secant from (4, 16) to (5, 25) rises 9 over a "
                           "run of 1 and leans steeper than the tangent at z = 4")
    L, R, T, B = 36, 312, 12, 170
    z_lo, z_hi, f_lo, f_hi = 3.0, 5.5, 8.0, 31.0

    def X(z):
        return L + (z - z_lo) / (z_hi - z_lo) * (R - L)

    def Y(f):
        return B - (f - f_lo) / (f_hi - f_lo) * (B - T)
    _frame(s, L, R, T, B, X, Y, [3, 3.5, 4, 4.5, 5, 5.5], [10, 15, 20, 25, 30], "z", "f", xfmt=lambda t: num(t, 1))
    s.text(R, B + 28, "z", size=10.4, weight=700, anchor="end", italic=True)
    s.text(L + 4, T + 6, "f", size=10.4, weight=700, italic=True)
    s.curve(SQ, X, Y, z_lo, z_hi, n=100, stroke=NAVY, w=1.9)
    # tangent at z = 4: slope from the power rule
    tz0, tz1 = 3.0, 5.4
    s.line(X(tz0), Y(SQ(Z1) + SLOPE1 * (tz0 - Z1)), X(tz1), Y(SQ(Z1) + SLOPE1 * (tz1 - Z1)), stroke=NAVY, w=1.3)
    # the step-1 secant, with its run and rise
    s.line(X(4), Y(16), X(5), Y(25), stroke=FLAME_INK, w=1.7, dash="5 3")
    s.line(X(4), Y(16), X(5), Y(16), stroke=GREY, w=1)
    s.line(X(5), Y(16), X(5), Y(25), stroke=GREY, w=1)
    s.path(f"M{fmt(X(5) - 7)},{fmt(Y(16))} L{fmt(X(5) - 7)},{fmt(Y(16) - 7)} L{fmt(X(5))},{fmt(Y(16) - 7)}", stroke=GREY, w=1)
    s.text(X(4.5), Y(16) + 12, "run 1", size=9.8, fill=GREY, anchor="middle")
    s.text(X(5) + 5, Y(20.5) + 3.5, "rise 9", size=9.8, fill=GREY)
    s.circle(X(5), Y(25), 3.4, fill="#ffffff", stroke=FLAME_INK, sw=1.5)
    s.circle(X(4), Y(16), 4.6, fill=GOLD, stroke=GOLD_INK, sw=1.5)
    s.text(X(4) - 7, Y(16) - 7, "z = 4", size=9.8, weight=700, anchor="end")
    # legend
    s.line(L + 8, T + 16, L + 30, T + 16, stroke=FLAME_INK, w=1.7, dash="5 3")
    s.text(L + 35, T + 19.5, "step-1 secant", size=9.8, weight=600, fill=FLAME_INK)
    s.line(L + 8, T + 31, L + 30, T + 31, stroke=NAVY, w=1.3)
    s.text(L + 35, T + 34.5, "tangent at z = 4", size=9.8, weight=600)
    s.text(L + 2, 211, "steps 0.1 and 0.01 sit on top of the tangent at this scale", size=9.8, fill=GREY, italic=True)
    return s.render()


# ---------------------------------------------------------------- W2: the surprisal curve and its tangent (Problems 3, 8)
def _surprisal(uid: str, answer: bool) -> str:
    """Beside Problem 3 at 3.2in; the answer version sits beside answer 8. 320 units: labels 9.8 units or more.
    Kept short (175 units) so Problems 2 and 3 share a page."""
    s = Svg(320, 175, uid, "The surprisal curve S = minus ln p with its tangent at p = 0.50"
                           + (", which crosses zero at p = 0.8465. At p = 0.90 the tangent says minus 0.107, below "
                              "zero, where surprisal cannot go; the true value is 0.105" if answer else ""))
    L, R, T, B = 40, 312, 10, 156
    p_lo, p_hi, s_lo, s_hi = 0.3, 1.0, -0.25, 1.3

    def X(p):
        return L + (p - p_lo) / (p_hi - p_lo) * (R - L)

    def Y(v):
        return B - (v - s_lo) / (s_hi - s_lo) * (B - T)
    if answer:
        s.rect(L, Y(0), R - L, B - Y(0), fill=FLAME_T)
    for t in (0, 0.5, 1.0):
        s.line(L, Y(t), R, Y(t), stroke=RULE, w=0.6)
        s.line(L - 3, Y(t), L, Y(t), stroke=NAVY, w=1)
        s.text(L - 6, Y(t) + 3.5, num(t, 1) if t else "0", size=9.8, fill=GREY, anchor="end")
    s.line(L, B, L, T - 2, stroke=NAVY, w=1.2)
    s.line(L, Y(0), R + 2, Y(0), stroke=NAVY, w=1.3)
    s.text(L + 4, T + 4, "S", size=10.4, weight=700, italic=True)
    s.text(R, Y(0) - 5, "p", size=10.4, weight=700, italic=True, anchor="end")
    for p, anc, dx in ((0.5, "end", 3), (0.52, "start", -3)):
        s.line(X(p), B - 3 if False else Y(0) - 3, X(p), Y(0) + 3, stroke=NAVY, w=1.1)
        s.line(X(p), Y(0) + 3, X(p), B + 3, stroke=GREY_L, w=0.9, dash="1.5 3")
        s.text(X(p) + dx, B + 14, num(p, 2) if False else f"{p:.2f}", size=9.8, fill=GREY, anchor=anc, weight=600)
    for p in (0.3, 1.0):
        s.text(X(p), B + 14, num(p, 1), size=9.8, fill=GREY, anchor="middle")
    if answer:   # over the dotted guides, on its own tinted patch
        s.rect(L + 3, Y(0) + 8, 116, 15, fill=FLAME_T)
        s.text(L + 6, Y(0) + 19, "surprisal can't go here", size=9.8, weight=700, fill=FLAME_INK)
    s.curve(S, X, Y, 0.3, 1.0, n=100, stroke=NAVY, w=1.9)
    t_hi = 0.96
    s.line(X(0.3), Y(TAN(0.3)), X(t_hi), Y(TAN(t_hi)), stroke=FLAME_INK, w=1.5, dash="5 3")
    s.circle(X(0.5), Y(S(0.5)), 4.6, fill=GOLD, stroke=GOLD_INK, sw=1.5)
    s.text(X(0.5) + 8, Y(S(0.5)) - 8, "p = 0.50", size=9.8, weight=700)
    s.text(X(0.62), Y(0.95), "S = −ln p", size=9.8, weight=700)
    s.text(X(0.66), Y(0.7), "tangent at p = 0.50", size=9.8, weight=600, fill=FLAME_INK)
    if answer:
        px, py = X(0.9), Y(TAN(0.9))
        s.line(px - 4.5, py - 4.5, px + 4.5, py + 4.5, stroke=FLAME_INK, w=2)
        s.line(px - 4.5, py + 4.5, px + 4.5, py - 4.5, stroke=FLAME_INK, w=2)
        s.text(px - 24, Y(0) + 19, f"line: {num(TAN(0.9), 3)}", size=9.8, weight=700, fill=FLAME_INK, anchor="end")
        s.circle(X(0.9), Y(S(0.9)), 4.2, fill=MINT, stroke=MINT_INK, sw=1.5)
        s.text(X(0.9) + 16, Y(S(0.9)) - 20, f"true {num(S(0.9), 3)}", size=9.8, weight=700, fill=MINT_INK, anchor="end")
    return s.render()


def surprisal(uid: str) -> str:
    return _surprisal(uid, False)


def surprisal_p8(uid: str) -> str:
    return _surprisal(uid, True)


# ---------------------------------------------------------------- W3: the chain template (Problems 4, 5, 6)
def _chain(uid: str, kind: str) -> str:
    """A Fig in the work area at 6.4in (614px) for 620 units (k = 0.99): labels 9.8 units or more."""
    spec = {
        "p4": (["z = 1", "g(z) = 4z", "f(g) = (4z)²"], ["g′", "f′(g)"], ["", "g = ", "f(g) = "], "chain slope = f′(g) × g′ ="),
        "p5": (["z = 2", "g(z) = z² + 1", "f(g) = (z² + 1)²"], ["g′", "f′(g)"], ["", "g = ", "f(g) = "],
               "chain slope = f′(g) × g′ ="),
        "p6": (["z = ln 0.40", "p = eᶻ ÷ (eᶻ + R)", "S = −ln p"], ["inner link", "outer link"], ["", "p = ", "S = "],
               "chain slope = outer × inner ="),
    }[kind]
    boxes, arrows, vals, final = spec
    s = Svg(620, 104, uid, "Chain template: three boxes joined by two arrows, with blank slots for each value and "
                           "each slope, and a final slot for the chain slope " + kind)
    bx = [2, 235, 468]
    bw, by, bh = 150, 8, 32
    for i, (x, t) in enumerate(zip(bx, boxes)):
        s.rect(x, by, bw, bh, fill=STEEL_T, stroke=STEEL_INK, sw=1.2, rx=6)
        s.text(x + bw / 2, by + 20.5, t, size=11, weight=700, anchor="middle")
        if vals[i]:
            _slot(s, x + bw / 2, 58, vals[i], 50)
    for i, a in enumerate(arrows):
        x1, x2 = bx[i] + bw + 4, bx[i + 1] - 4
        s.line(x1, by + 17, x2, by + 17, stroke=NAVY, w=1.6, arrow=True)
        s.text((x1 + x2) / 2, by + 11, a, size=10.4, weight=700, fill=FLAME_INK, anchor="middle")
        _slot(s, (x1 + x2) / 2, 58, f"{a} =" if kind != "p6" else "slope =", 36)
    s.line(2, 72, 618, 72, stroke=RULE, w=0.8)
    s.text(2, 94, final, size=11, weight=700)
    s.line(172, 96, 290, 96, stroke=NAVY, w=1.1)
    return s.render()


def _slot(s, cx, y, label, line_w):
    """`label` then a blank line to write on, centred on cx."""
    wt = len(label) * 5.6
    x0 = cx - (wt + line_w + 4) / 2
    s.text(x0, y, label, size=10, weight=600, fill=GREY)
    s.line(x0 + wt + 4, y + 2, x0 + wt + 4 + line_w, y + 2, stroke=NAVY, w=1.1)


def chain_p4(uid: str) -> str:
    return _chain(uid, "p4")


def chain_p5(uid: str) -> str:
    return _chain(uid, "p5")


def chain_p6(uid: str) -> str:
    return _chain(uid, "p6")


# ---------------------------------------------------------------- S1: a slope is a local guide (summary)
def local_guide(uid: str) -> str:
    """Summary 'figure' slot with no note beside it: about 620px for 640 units (k = 0.97)."""
    s = Svg(640, 116, uid, "Surprisal of mat against its score, with R = 0.70. The tangent at z0 = ln 0.30 touches the "
                           "curve for a nudge of 0.1 (line 1.134, real 1.135) but sits below it for a step of 1.0 (line 0.504, real 0.620): "
                           "the line says a drop of 0.70, the real drop is 0.584")
    L, R, T, B = 34, 300, 6, 94
    z_lo, z_hi, s_lo, s_hi = -1.5, 0.0, 0.3, 1.45

    def X(z):
        return L + (z - z_lo) / (z_hi - z_lo) * (R - L)

    def Y(v):
        return B - (v - s_lo) / (s_hi - s_lo) * (B - T)
    _frame(s, L, R, T, B, X, Y, [-1.5, -1, -0.5, 0], [0.5, 1.0], "z", "S", xfmt=lambda t: num(t, 1) if t % 1 else str(int(t)),
           yfmt=lambda t: num(t, 1))
    s.text(R + 6, B + 4, "z", size=10.4, weight=700, italic=True)
    s.text(L - 14, T + 8, "S", size=10.4, weight=700, italic=True)
    s.curve(S_Z, X, Y, -1.5, 0.0, n=100, stroke=NAVY, w=1.9)
    z_a = ZS - 0.28
    s.line(X(z_a), Y(LINE_S(z_a)), X(0.0), Y(LINE_S(0.0)), stroke=FLAME_INK, w=1.5, dash="5 3")
    z1, z2 = ZS + 0.1, ZS + 1.0
    s.circle(X(ZS), Y(S(PS)), 4.4, fill=GOLD, stroke=GOLD_INK, sw=1.5)
    s.text(X(ZS) + 8, Y(S(PS)) - 7, "start 1.204", size=9.8, weight=700)
    s.circle(X(z1), Y(S_Z(z1)), 3.2, fill="#ffffff", stroke=NAVY, sw=1.4)
    s.line(X(z2), Y(S_Z(z2)), X(z2), Y(LINE_S(z2)), stroke=GREY, w=1.2)
    s.circle(X(z2), Y(S_Z(z2)), 4, fill=MINT, stroke=MINT_INK, sw=1.4)
    px, py = X(z2), Y(LINE_S(z2))
    s.line(px - 4, py - 4, px + 4, py + 4, stroke=FLAME_INK, w=1.8)
    s.line(px - 4, py + 4, px + 4, py - 4, stroke=FLAME_INK, w=1.8)
    s.text(px + 8, Y(S_Z(z2)) - 7, f"real {S_Z(z2):.3f}", size=9.8, weight=700, fill=MINT_INK)
    s.text(px - 8, B - 3, f"line {LINE_S(z2):.3f}", size=9.8, weight=700, fill=FLAME_INK, anchor="end")
    x0 = 388
    s.text(x0, 14, "Nudge +0.1", size=10.4, weight=700)
    s.text(x0, 27, f"line {num(LINE_S(z1), 3)}, real {num(S_Z(z1), 3)}: they touch", size=10, fill=GREY)
    s.text(x0, 54, "Step +1.0", size=10.4, weight=700, fill=FLAME_INK)
    s.text(x0, 67, "line says a 0.70 drop;", size=10, fill=GREY)
    s.text(x0, 80, f"the real drop is {num(S(PS) - S_Z(z2), 3)}", size=10, weight=700, fill=FLAME_INK)
    s.text(x0, 112, "tangent at z₀ = ln 0.30 (R = 0.70)", size=9.8, fill=GREY, italic=True)
    return s.render()


FIGURES = {"secants": secants, "surprisal": surprisal, "surprisal-p8": surprisal_p8, "chain-p4": chain_p4,
           "chain-p5": chain_p5, "chain-p6": chain_p6, "local-guide": local_guide}

WORKSHEET = [
    Place("secants", "problem:1", "The step-1 secant leans steeper than the tangent at z = 4."),
    Place("surprisal", "problem:3", "The curve and its tangent at p = 0.50 (only 0.50 and 0.52 marked)."),
    Place("surprisal-p8", "answer:8", "Problem 8: the straight line goes below 0; the true surprisal at 0.90 is 0.105."),
]
SUMMARY = [Place("local-guide", "figure")]
PROCEDURE = [("Split into links", "z → p → surprisal"), ("Slope of each link", "one slope per link"),
             ("Multiply the slopes", "the chain rule"), ("Drop = step × slope", "small steps only")]

WORKSPACE = {
    1: [Table(["Step", "New value", "Change", "Slope"],
              [["1", "5² = 25", "25 − 16 = 9", "9 ÷ 1 = 9"], ["0.1", "", "", ""], ["0.01", "", "", ""]],
              lead="Write each row here (first row done for you):", wide=True, full=True),
        Template("power rule: 2z = __ ; the slopes close in on __")],
    2: [Template("(a) 2z + Δ = 2 × __ + __ = __"), Template("(b) 5.5² = __ ; − 25 = __ ; ÷ 0.5 = __")],
    3: [Template("(a) slope = −1 ÷ __ = __"), Template("(b) 0.693 + (__)(__) = __"),
        Template("(c) true value = __ ; difference = __"), Lines(1, "Comment:")],
    4: [Fig("chain-p4", width="6.4in"), Lines(2, "(b) the long way: f(g(z)) = __ ; slope = __ ; at z = 1: __")],
    5: [Fig("chain-p5", width="6.4in"),
        Template("(b) z⁴ → slope __\n2z² → slope __\n1 → slope __ ; total at z = 2: __")],
    6: [Fig("chain-p6", width="6.4in"), Template("(a) f′(p) = −1 ÷ __ = __"),
        Lines(5, "(b) quotient rule:"), Template("(c) p(1 − p) = __ × __ = __\n(d) __ × __ = __ ; −(1 − p) = __")],
    7: [Ticks("Guess first: the real drop is", ["more than", "less than", "equal to"]),
        Table(["raise z by", "step × slope", "real drop", "gap"], [["+0.1", "", "0.059", ""], ["+1.0", "", "0.477", ""]],
              wide=True), Lines(1, "Which is bigger, and by how much?")],
    8: [Lines(4)],
    9: [Template("(a) −ln 0.09 = ln 100 − ln 9 = __ − __ = __"), Template("(b) −1 ÷ __ = __"), Lines(1, "(c) The difference says:")],
    10: [Row(Template("forward:\nf(1.01) = __\n(__ − 16) ÷ 0.01 = __"),
             Template("central:\nf(1.01) = __ , f(0.99) = __\n(__ − __) ÷ 0.02 = __")),
         Lines(2, "(c) Which is closer to 32, and why?")],
}
