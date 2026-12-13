"""Episode 4 handout extras: softmax in three panels, the surprisal curve, entropy as area, the summary's two models.

Follows figures/ep09/handout.py (the frozen API). Every number a figure draws is computed below from the
episode's rules and asserted against the values worksheet.md and summary.md state.
"""
from __future__ import annotations

import math
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from handout_types import Dots, Fig, Lines, Place, Row, Table, Template, Ticks
from svgkit import (
    FLAME_INK,
    GOLD,
    GOLD_INK,
    GOLD_T,
    GREY,
    GREY_L,
    NAVY,
    RULE,
    STEEL_INK,
    STEEL_T,
    Svg,
    fmt,
    num,
)


# ---------------------------------------------------------------- numbers from the episode
def softmax(h):
    e = [math.exp(x) for x in h]
    s = sum(e)
    return e, s, [x / s for x in e]


H0 = (0, 1, 2)
E0, S0, P0 = softmax(H0)
assert [round(x, 3) for x in E0] == [1, 2.718, 7.389] and round(S0, 3) == 11.107     # Problem 0
assert [round(x, 3) for x in P0] == [0.09, 0.245, 0.665] and abs(sum(P0) - 1) < 1e-12

S = lambda p: -math.log(p)                                       # surprisal in nats
BITS = lambda p: S(p) / math.log(2)
P4 = [1, 0.5, 0.25, 0.1]
assert [round(S(p), 3) for p in P4] == [0, 0.693, 1.386, 2.303] and round(BITS(0.1), 2) == 3.32      # Problem 4
assert [round(BITS(p), 3) for p in (0.5, 0.25)] == [1, 2] and round(S(0.05), 2) == 3.0

PC = [0.5, 0.25, 0.25]                                           # Model C, Problem 5
AREAS = [p * S(p) for p in PC]
HC = sum(AREAS)
assert [round(a, 4) for a in AREAS] == [0.3466] * 3 and round(HC, 3) == 1.04 and round(HC / math.log(2), 2) == 1.5
assert round(math.log(3), 3) == 1.099 and HC < math.log(3)
assert round(math.exp(HC), 2) == 2.83


def entropy(ps):
    return -sum(p * math.log(p) for p in ps)


A = [0.30, 0.20, 0.15, 0.35]                                     # summary's Model A and B
B = [0.01, 0.01, 0.97, 0.01]
assert round(entropy(A), 3) == 1.335 and round(entropy(B), 2) == 0.17
assert round(1 / A[0], 2) == 3.33 and round(1 / B[0]) == 100


# ---------------------------------------------------------------- W1: softmax in three panels (worked example)
def softmax_panels(uid: str) -> str:
    """Prints in the worked example's 2.9in column: 278px for 290 units (k = 0.96), labels 9.8 units or more."""
    s = Svg(290, 236, uid, "Softmax of the scores 0, 1, 2 in three panels: the scores, then their exponentials "
                           "1, 2.718, 7.389 with sum 11.107, then the probabilities 0.090, 0.245, 0.665 with sum 1")
    x0 = 54
    rows = ["h = 0", "h = 1", "h = 2"]
    panels = [("1  scores h", list(H0), 52.0, STEEL_T, STEEL_INK, lambda v: num(v), None),
              ("2  exp(h)", E0, 16.0, "#CFD8E6", NAVY, lambda v: num(v, 3), f"sum = {S0:.3f}"),
              ("3  probabilities", P0, 118.0, GOLD_T, GOLD_INK, lambda v: f"{v:.3f}", "sum = 1.000")]
    top = 2
    for k, (title, vals, scale, fill, ink, lab, tot) in enumerate(panels):
        y = top + k * 80
        s.text(0, y + 11, title, size=10.4, weight=700)
        if tot:
            s.text(288, y + 11, tot, size=10.4, weight=700, fill=ink if k == 2 else NAVY, anchor="end")
        s.line(x0, y + 16, x0, y + 16 + 3 * 17 - 3, stroke=NAVY, w=1.1)
        big = max(vals)
        for i, v in enumerate(vals):
            by = y + 17 + i * 17
            s.text(x0 - 6, by + 10, rows[i], size=9.8, fill=GREY, anchor="end")
            gold = k == 2 and v == big
            if v > 0:
                s.rect(x0, by, v * scale, 13, fill=GOLD if gold else fill, stroke=GOLD_INK if gold else ink, sw=0.9, rx=2)
            s.text(x0 + v * scale + 5, by + 10.5, lab(v), size=10, weight=700, fill=GOLD_INK if gold else NAVY)
        if k < 2:
            ay = y + 70
            s.line(x0 - 36, ay - 6, x0 - 36, ay + 9, stroke=FLAME_INK, w=1.5, arrow=True)
            s.text(x0 - 28, ay + 5, ["exponentiate", "add, divide"][k], size=10, weight=700, fill=FLAME_INK)
    return s.render()


# ---------------------------------------------------------------- W2: the surprisal curve
def _surprisal(uid: str, answer: bool) -> str:
    """Prints in Problem 4's work area (and beside answer 4) at 3.2in (307px) for 320 units (k = 0.96): labels 9.8
    units or more. The worksheet copy has no bits axis: with it, p = 0.5 and 0.25 met the curve exactly at the 1- and
    2-bit ticks, which read off the bits answers (removed in QA)."""
    s = Svg(320, 170, uid, "The surprisal curve y = minus ln p for p from 0.05 to 1, nats on the left axis and bits on "
                           "the right" + (", with the four answers marked" if answer else ""))
    L, R, T, B = 36, 282, 12, 130
    p_lo, p_hi, y_hi = 0.0, 1.0, 3.0

    def X(p):
        return L + (p - p_lo) / (p_hi - p_lo) * (R - L)

    def Y(v):
        return B - v / y_hi * (B - T)
    for v in (0, 0.5, 1, 1.5, 2, 2.5, 3):
        s.line(L, Y(v), R, Y(v), stroke=RULE, w=0.6)
        s.line(L - 3, Y(v), L, Y(v), stroke=NAVY, w=1)
        s.text(L - 6, Y(v) + 3.5, num(v, 1) if v % 1 else str(int(v)), size=9.8, fill=GREY, anchor="end")
    for b in ((1, 2, 3, 4) if answer else ()):
        v = b * math.log(2)
        s.line(R, Y(v), R + 3, Y(v), stroke=STEEL_INK, w=1)
        s.text(R + 6, Y(v) + 3.5, str(b), size=9.8, weight=600, fill=STEEL_INK)
    for p in (0.1, 0.25, 0.5, 1):
        s.line(X(p), T, X(p), B, stroke=GREY_L, w=0.9, dash="1.5 3")
        s.line(X(p), B, X(p), B + 3, stroke=NAVY, w=1)
        s.text(X(p), B + 14, num(p), size=9.8, fill=GREY, anchor="middle")
    s.line(L, B, R + 2, B, stroke=NAVY, w=1.2)
    s.line(L, B, L, T - 3, stroke=NAVY, w=1.2)
    s.curve(S, X, Y, 0.05, 1.0, n=120, stroke=NAVY, w=1.9)
    s.text(X(0.5), B + 28, "p", size=10.4, weight=700, anchor="middle", italic=True)
    s.text(L + 2, 9, "nats", size=10, weight=700)
    if answer:
        s.text(R + 3, 9, "bits", size=10, weight=700, fill=STEEL_INK)
    else:
        s.text(X(0.53), 29, "← rarer: more surprising", size=9.8, fill=FLAME_INK, weight=600)
        s.text(X(0.53), 48, "mark your four answers", size=9.8, fill=GREY, italic=True)
    if answer:
        for p, dx, dy, anc in ((1, -6, -15, "end"), (0.5, 7, -5, "start"), (0.25, 7, -5, "start"), (0.1, 7, -4, "start")):
            s.circle(X(p), Y(S(p)), 4.2, fill=GOLD, stroke=GOLD_INK, sw=1.4)
            s.text(X(p) + dx, Y(S(p)) + dy, f"{num(S(p), 3)} · {num(BITS(p), 2)} bit{'' if abs(BITS(p) - 1) < 0.01 else 's'}",
                   size=9.8, weight=700, anchor=anc)
    return s.render()


def surprisal(uid: str) -> str:
    return _surprisal(uid, False)


def surprisal_answer(uid: str) -> str:
    return _surprisal(uid, True)


# ---------------------------------------------------------------- W3: entropy as area
def _area(uid: str, answer: bool) -> str:
    """Prints beside Problem 5 at 3.6in (346px) for 360 units (k = 0.96): labels 9.8 units or more."""
    s = Svg(360, 206, uid, "Entropy as area. Left: Model C, rectangles of width p and height minus ln p for p = 0.5, "
                           "0.25, 0.25. Right: an even spread over 3 outcomes, three rectangles of width 1/3 and "
                           "height ln 3 = 1.099" + (", with the areas filled in" if answer else ""))
    y_hi, T, B = 1.5, 22, 160
    Hh = lambda v: B - v / y_hi * (B - T)
    pw = 150.0
    for off, title in ((40.0, "Model C"), (208.0, "even spread over 3")):
        s.rect(off, T, pw, B - T, fill="none", stroke=RULE, sw=0.8)
        s.text(off, 14, title, size=10.4, weight=700)
        s.line(off, B, off + pw, B, stroke=NAVY, w=1.2)
        for t in (0, 0.5, 1.0):
            s.line(off, B + 1, off, B + 4, stroke=NAVY, w=1)
        s.text(off, B + 14, "0", size=9.8, fill=GREY, anchor="middle")
        s.text(off + pw, B + 14, "1", size=9.8, fill=GREY, anchor="middle")
        s.text(off + pw / 2, B + 27, "width = probability p", size=9.8, fill=GREY, anchor="middle")
    for v in (0, 0.5, 1, 1.5):
        s.line(37, Hh(v), 40, Hh(v), stroke=NAVY, w=1)
        s.text(34, Hh(v) + 3.5, num(v, 1) if v % 1 else str(int(v)), size=9.8, fill=GREY, anchor="end")
    s.line(40, B, 40, T - 3, stroke=NAVY, w=1.2)
    s.add(f'<text transform="translate(8 {fmt((T + B) / 2)}) rotate(-90)" font-size="9.8" fill="{GREY}" '
          f'text-anchor="middle">−ln p (nats)</text>')
    x = 40.0
    for i, p in enumerate(PC):
        w, h = p * pw, S(p)
        top = Hh(h)
        s.rect(x, top, w, B - top, fill=STEEL_T, stroke=STEEL_INK, sw=1.3)
        cx, cy = x + w / 2, (top + B) / 2
        if answer:
            s.text(cx, cy - 2, "area", size=9.8, fill=GREY, anchor="middle")
            s.text(cx, cy + 11, num(AREAS[i], 3), size=10, weight=700, anchor="middle")
        else:
            s.text(cx, cy + 3, "area", size=9.8, fill=GREY, anchor="middle")
        x += w
    s.text(40 + pw, 14, ("H = " + num(HC, 3)) if answer else "total area = H", size=9.8, weight=700, anchor="end",
           fill=STEEL_INK)
    for i in range(3):
        rx = 208 + i * pw / 3
        s.rect(rx, Hh(math.log(3)), pw / 3, B - Hh(math.log(3)), fill="none", stroke=FLAME_INK, sw=1.3, dash="4 3")
        s.text(rx + pw / 6, B - 6, "1/3", size=9.8, fill=FLAME_INK, anchor="middle", weight=600)
    s.text(208 + pw, 44, "total = ln 3 = 1.099", size=9.8, weight=700, anchor="end", fill=FLAME_INK)
    return s.render()


def area(uid: str) -> str:
    return _area(uid, False)


def area_answer(uid: str) -> str:
    return _area(uid, True)


# ---------------------------------------------------------------- S1: sure is not right
def sure(uid: str) -> str:
    """Summary 'figure' slot with no note beside it: full width of the box, about 620px for 640 units (k = 0.97)."""
    s = Svg(640, 100, uid, "Two models over the words mat, floor, sofa and other. Model A (0.30, 0.20, 0.15, 0.35) has "
                           "entropy 1.335 nats; if the next word is mat its perplexity is 1/0.30 = 3.33. Model B "
                           "(0.01, 0.01, 0.97, 0.01) has entropy 0.17 nats, but if the next word is mat its "
                           "perplexity is 1/0.01 = 100")
    words = ["mat", "floor", "sofa", "other"]
    B, T = 64, 26
    for m, (name, ps, off, hd, ink) in enumerate((("Model A", A, 8, "H = 1.335 nats", STEEL_INK),
                                                   ("Model B", B_, 332, "H = 0.17 nats", FLAME_INK))):
        s.text(off, 12, name, size=11, weight=700)
        s.text(off + 296, 12, hd, size=11, weight=700, fill=ink, anchor="end")
        s.line(off + 24, B, off + 300, B, stroke=NAVY, w=1.2)
        s.line(off + 24, B, off + 24, T - 2, stroke=NAVY, w=1.2)
        for t in (0, 0.5, 1):
            y = B - t * (B - T)
            s.text(off + 19, y + 3.5, num(t, 1) if t % 1 else str(int(t)), size=9.8, fill=GREY, anchor="end")
            if t:
                s.line(off + 24, y, off + 300, y, stroke=RULE, w=0.6)
        for i, (w, p) in enumerate(zip(words, ps)):
            bx = off + 38 + i * 66
            h = p * (B - T)
            ring = i == 0
            s.rect(bx, B - h, 42, h, fill=GOLD_T if ring else STEEL_T, stroke=GOLD_INK if ring else STEEL_INK,
                   sw=1.3 if ring else 0.9)
            s.text(bx + 21, B - h - 4, f"{p:.2f}", size=9.8, weight=700, anchor="middle")
            s.text(bx + 21, B + 15, w, size=9.8, weight=700 if ring else 400, anchor="middle")
            if ring:
                s.rect(bx - 4, B - h - 16, 50, h + 18, fill="none", stroke=GOLD_INK, sw=1.5, rx=6, dash="3 2")
        pm = ps[0]
        s.text(off + 4, B + 29, f"if the next word is mat: perplexity 1/{pm:.2f} = {num(1 / pm, 2)}", size=10,
               weight=700, fill=ink)
    return s.render()


B_ = B   # the module-level name B (the list) is shadowed inside sure(); keep an alias


FIGURES = {"softmax": softmax_panels, "surprisal": surprisal, "surprisal-answer": surprisal_answer,
           "area": area, "area-answer": area_answer, "sure": sure}

WORKSHEET = [
    Place("softmax", "problem:0", "Problem 0 drawn: exponentiate, then add and divide."),
    Place("area", "problem:5", "Each rectangle: width p, height −ln p. Its area is one term of H.", width="3.6in"),
    Place("surprisal-answer", "answer:4", "Problem 4: rarer is more surprising; the right axis counts bits."),
]
SUMMARY = [
    Place("sure", "figure"),
]
PROCEDURE = [("Exponentiate", "each score"), ("Add", "the exponentials"), ("Divide by the sum", "softmax: p"),
             ("Surprisal", "−ln p of the word"), ("Average, then e^", "perplexity")]

WORKSPACE = {
    1: [Template("(a) 0.5 × 0.2 × 0.1 = __ × __ = __"),
        Template("(b) ln 0.5 + ln 0.2 + ln 0.1 = __ + __ + __ = __ ; ln of (a) = __"),
        Lines(1, "What do you notice?")],
    2: [Table(["h", "exp(h)", "exp ÷ sum", "p"], [["0", "", "", ""], ["0", "", "", ""], ["1", "", "", ""],
                                                  ["sum", "", "", ""], ["check", "", "", "= 1 ?"]]),
        Lines(1)],
    3: [Ticks("Guess first: do the probabilities", ["change", "stay the same"]),
        Row(Table(["h", "exp(h)", "p"], [["2", "", ""], ["0", "", ""]], lead="softmax(2, 0)"),
            Table(["h", "exp(h)", "p"], [["0", "", ""], ["−2", "", ""]], lead="stable form: (12, 10) → (0, −2)"),
            Lines(2, "Same or different? Why?")), Dots(0.35)],
    4: [Row(Table(["", "p", "nats", "bits"], [["a", "0.5", "", ""], ["b", "0.25", "", ""], ["c", "1", "", "—"],
                                             ["d", "0.1", "", ""]]),
            Fig("surprisal", width="3.2in")), Dots(0.35)],
    5: [Table(["outcome", "p", "−ln p", "p × (−ln p)"], [["1", "0.5", "", ""], ["2", "0.25", "", ""],
                                                         ["3", "0.25", "", ""], ["H (nats)", "", "", ""]]),
        Template("(b) H in bits = __ ÷ 0.693 = __"),
        Ticks("(c) Lower entropy:", ["Model C", "the even spread"])],
    6: [Template("(a) surprisal of 0.25 = __ ; perplexity = e<sup>__</sup> = __"),
        Row(Table(["(b) p", "−ln p"], [["0.5", ""], ["0.125", ""]]),
            Table(["(c) p", "−ln p"], [["0.5", ""], ["0.2", ""], ["0.1", ""]]),
            Template("(b) average = __\n(b) perplexity = e<sup>__</sup> = __\n(c) average = __\n"
                     "(c) perplexity = e<sup>__</sup> = __"))],
    7: [Template("(a) 1/6 each: H = __ ; e<sup>H</sup> = __        (b) e<sup>1.040</sup> = __"),
        Lines(2, "Exactly 3? Why or why not?")],
    8: [Table(["word", "p", "−ln p", "p × (−ln p)"], [["rain", "0.94", "0.062", ""], ["snow", "0.02", "3.912", ""],
                                                      ["hail", "0.02", "3.912", ""], ["sleet", "0.02", "3.912", ""],
                                                      ["H (nats)", "", "", ""]]),
        Template("(b) perplexity on “snow” = 1 ÷ __ = __"),
        Lines(3, "(c) What did the student do wrong?")],
    9: [Template("(a) row 1 · u = __ ; row 2 · u = __ ; row 3 · u = __ ; h = (__, __, __)"),
        Row(Table(["(b) h", "exp(h)", "p"], [["1", "", ""], ["2", "", ""], ["3", "", ""]]),
            Lines(2, "(c) Which example matches, and why?"))],
    10: [Template("(a) 3.88 ÷ 0.693 = __ bits"),
         Template("(b) perplexity = e<sup>3.88</sup> = __"),
         Template("(c) 2<sup>5.6</sup> = __ ; same perplexity?  yes / no")],
}
