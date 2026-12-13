"""Site-only figures for Episode 1 (README: "Key ideas", "The numbers, measured" and "Key terms").

Merged into tools/site_figures_new.NEW_FIGURES by that module; an episode README places one with

    <!--fig new:ep01-NAME | Caption.-->

Four figures, all drawn from the episode's own numbers (never the worksheet's toy tables): the function with its dials
(Llama 2 70B's file, GPT-2 small's output), the four prefixes of "The cat sat ..." with their top three tokens, the ten
factors of the whole-sentence product, and the four stages that set the dials. Each is one panel about 300 units wide,
so every label prints at 10px or more on a 390px phone and none needs a stacked version.

Each number is computed here and asserted against the README's text, the research brief or the notebook's saved output.
No figure shows a per-token probability of the running sentence, a sum of the top five, a byte count for GPT-2 or any
other answer to a Check, Try it, worksheet problem or playground mission (see /home/claude/rollout/ep01/leaks.md).
"""
from __future__ import annotations

import json
import math
import re
import sys
from collections.abc import Callable
from pathlib import Path

KIT_FIGURES = Path(__file__).resolve().parent / "handout-kit" / "figures"
if str(KIT_FIGURES) not in sys.path:
    sys.path.insert(0, str(KIT_FIGURES))

from svgkit import (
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
EP = Path(__file__).resolve().parents[1] / "Episode 01 - What an LLM Really Is"
README = (EP / "README.md").read_text()
BRIEF = (EP / "research-brief.md").read_text()
_nb = json.loads((EP / "notebook.ipynb").read_text())
NB_OUT = "".join("".join(o.get("text", [])) for c in _nb["cells"] if c["cell_type"] == "code" for o in c.get("outputs", []))

# ---------------------------------------------------------------- the episode's numbers
V = 50_257
LLAMA_PARAMS, BYTES_EACH = 70e9, 2
LLAMA_GB = LLAMA_PARAMS * BYTES_EACH / 1e9
assert LLAMA_GB == 140 and V == 50257
assert "70 billion parameters × 2 bytes each = 140 GB" in README and "roughly 500 lines of C" in README
assert "vocabulary of 50,257" in README and "|V| = 50,257" in NB_OUT

# GPT-2 small after "The cat sat on the" (notebook, Step 3): the five bars drawn in the function picture's output
TOP5 = [("floor", 7.6), ("bed", 6.5), ("couch", 5.4), ("ground", 5.2), ("edge", 4.8)]
_m = re.search(r"p\( next \| 'The cat sat on the' \)\n((?:\s+'[^']+'\s+[\d.]+%\n)+)", NB_OUT)
_read = [(g.group(1).strip(), float(g.group(2))) for g in re.finditer(r"'([^']+)'\s+([\d.]+)%", _m.group(1))][:5]
assert _read == TOP5

# The four prefixes (notebook, Step 4): top three tokens, whole-number percent, as the notebook prints them
PREFIXES = [
    ("The cat sat", [("on", 22), ("in", 13), ("down", 7)]),
    ("The cat sat on", [("the", 45), ("a", 11), ("her", 10)]),
    ("The cat sat on the mat because", [("it", 22), ("she", 19), ("he", 18)]),
    ("The cat sat on the mat because it", [("was", 32), ("had", 9), ("didn", 6)]),
]
for prefix, rows in PREFIXES:
    line = re.search(rf"'{re.escape(prefix)}'\s+top 3: (.*)", NB_OUT).group(1)
    got = [(w.strip("'").strip(), int(p)) for w, p in re.findall(r"('[^']+')\s+(\d+)%", line)]
    assert got == rows, (prefix, got, rows)
    assert rows[0][1] == max(p for _, p in rows)                                  # our sentence's word is rank 1
# the README table's four rows: on 22%, the 45%, it 22%, was 32%, each rank 1
assert [rows[0] for _, rows in PREFIXES] == [("on", 22), ("the", 45), ("it", 22), ("was", 32)]
for tok, p in [("on", 22), ("the", 45), ("it", 22), ("was", 32)]:
    assert f"| {tok} | {p}% (1) |" in README

# The sentence: 11 GPT-2 tokens, ten factors (notebook, Steps 2 and 7)
TOKENS = ["The", "cat", "sat", "on", "the", "mat", "because", "it", "was", "tired", "."]
assert len(TOKENS) == 11 and "number of tokens: 11" in NB_OUT and "Our sentence is 11 GPT-2 tokens" in README
assert " ".join(TOKENS[:-1]) + "." == "The cat sat on the mat because it was tired."
FACTORS = len(TOKENS) - 1
assert FACTORS == 10 and "the ten tokens after \"The\"" in README and "1.5 × 10⁻¹⁷" in README
assert "p(sentence | 'The') = exp(-38.76) = 1.5e-17" in NB_OUT      # (the value -38.76 itself is never drawn)

# The stages (research brief, section 4; video 6:35 to 7:41)
STAGE_NUMBERS = {"labelers": 40, "prompts": 13_000, "rank_lo": 4, "rank_hi": 9, "rl_prompts": 31_000, "aime_from": 15.6, "aime_to": 71.0}
for needle in ("about 40 labelers wrote answers to about 13,000 prompts", "ranked 4 to 9 answers per prompt",
               "about 31,000 more prompts", "from 15.6% to 71.0%", "Episodes 7–19, 28", "Episode 31", "Episode 26 (sampling)",
               "Later in Part V"):
    assert needle in BRIEF, needle


def halo_text(s: Svg, x, y, text, size=10.2, weight=400, fill=NAVY, anchor="start", halo=3):
    s.add(f'<text x="{fmt(x)}" y="{fmt(y)}" font-size="{size}" font-weight="{weight}" fill="{fill}" text-anchor="{anchor}"'
          f' stroke="{WHITE}" stroke-width="{halo}" stroke-linejoin="round" paint-order="stroke">{esc(text)}</text>')


# ---------------------------------------------------------------- 1. the function and its dials
def function_and_dials(uid: str, stack: bool = False) -> str:
    """Key ideas: text in, p(next | prefix) out, with the dials theta inside and the file/code split of Llama 2 70B."""
    W, H = 300, 328
    s = Svg(W, H, uid,
            "The text so far, the prefix The cat sat on the, goes down into a box that is a function with dials theta. "
            "On disk, Llama 2 70B is 70 billion numbers at 2 bytes each, 140 gigabytes, plus about 500 lines of C that "
            "run them. Out of the box comes a probability for every token: GPT-2 small gives 50,257 numbers that add to 1")
    # input
    s.text(W / 2, 13, "in: the text so far (the prefix)", size=10.4, weight=700, anchor="middle")
    s.rect(52, 20, 196, 28, fill=STEEL_T, stroke=STEEL_INK, sw=1.2, rx=6)
    s.text(W / 2, 39, "The cat sat on the", size=12.4, weight=700, anchor="middle")
    s.line(W / 2, 50, W / 2, 80, stroke=NAVY, w=1.6, arrow=True)
    # the machine
    s.rect(8, 84, 284, 150, fill=WHITE, stroke=NAVY, sw=1.7, rx=10)
    s.text(W / 2, 103, "the model: one function with dials θ", size=10.8, weight=700, anchor="middle")
    for i, (cx, ang) in enumerate(((36, -60), (72, 25), (108, 140))):
        cy = 142
        s.circle(cx, cy, 12.5, fill=GOLD_T, stroke=GOLD_INK, sw=1.6)
        s.line(cx, cy, cx + 9.5 * math.cos(math.radians(ang)), cy - 9.5 * math.sin(math.radians(ang)), stroke=NAVY, w=1.8)
    s.text(36, 172, "dials θ:", size=10.4, weight=700)
    s.text(36, 185, "set by training,", size=10.2, fill=GREY)
    s.text(36, 198, "only read in use", size=10.2, fill=GREY)
    s.line(146, 114, 146, 212, stroke=RULE, w=1)
    s.text(156, 124, "For scale, Llama 2 70B", size=10.2, weight=700)
    s.text(156, 136, "on disk:", size=10.2, weight=700)
    s.text(156, 151, "70 billion numbers", size=10.4)
    s.text(156, 164, "× 2 bytes", size=10.4)
    s.text(156, 179, f"= {LLAMA_GB:.0f} GB", size=11.6, weight=700, fill=GOLD_INK)
    s.text(156, 195, "plus about 500 lines of C", size=10.2)
    s.text(156, 207, "that run them", size=10.2)
    s.text(W / 2, 226, "knowledge lives in the numbers, not the code", size=10.2, fill=GREY, anchor="middle", italic=True)
    s.line(W / 2, 236, W / 2, 262, stroke=NAVY, w=1.6, arrow=True)
    # output: the five measured bars, then "..."
    s.text(W / 2, 276, "out: a probability for every token", size=10.4, weight=700, anchor="middle")
    base, k, x0, bw, gap = 322.0, 4.4, 30.0, 14.0, 7.0                    # 1 percent = 4.4 units
    for i, (_, p) in enumerate(TOP5):
        x = x0 + i * (bw + gap)
        s.rect(x, base - p * k, bw, p * k, fill=STEEL_T, stroke=STEEL_INK, sw=1)
    s.text(x0 + 5 * (bw + gap) + 4, base - 4, "…", size=14, weight=700, fill=GREY)
    s.line(x0 - 4, base, x0 + 5 * (bw + gap) + 20, base, stroke=NAVY, w=1.2)
    s.text(172, 300, "GPT-2 small: 50,257", size=10.4, weight=700)
    s.text(172, 313, "numbers, one per token,", size=10.2)
    s.text(172, 326, "adding to 1", size=10.2)
    return s.render()


# ---------------------------------------------------------------- 2. the prefix grows
def prefix_grows(uid: str, stack: bool = False) -> str:
    """Numbers, measured: block 2. The top three tokens at each of the table's four prefixes, one distribution each."""
    W, H = 300, 326
    s = Svg(W, H, uid,
            "Four prefixes, each with its own top three next tokens, measured on GPT-2 small. After The cat sat: on 22 percent, "
            "in 13, down 7. After The cat sat on: the 45, a 11, her 10. After The cat sat on the mat because: it 22, she 19, "
            "he 18. After The cat sat on the mat because it: was 32, had 9, didn 6. The first token of each is the word our "
            "sentence uses next, marked in gold, and is rank 1 every time")
    k = 2.9                                                            # units per percent
    lx, bx = 64.0, 70.0                                                # label right edge, bar start
    s.rect(8, 6, 14, 10, fill=GOLD_T, stroke=GOLD_INK, sw=1.4)
    s.text(28, 15, "= the word our sentence uses next", size=10.2, weight=600)
    y = 34.0
    for prefix, rows in PREFIXES:
        s.text(8, y, f"after “{prefix}”", size=10.4, weight=700)
        for i, (w, p) in enumerate(rows):
            yy = y + 6 + i * 16
            top = i == 0
            s.text(lx, yy + 10.5, w, size=10.4, weight=700 if top else 400, anchor="end")
            s.rect(bx, yy, p * k, 13, fill=GOLD_T if top else STEEL_T, stroke=GOLD_INK if top else STEEL_INK,
                   sw=1.4 if top else 1, rx=1.5)
            s.text(bx + p * k + 5, yy + 10.5, f"{p}%", size=10.4, weight=700 if top else 400,
                   fill=GOLD_INK if top else NAVY)
        s.line(bx, y + 3, bx, y + 6 + 3 * 16 - 3, stroke=NAVY, w=1.1)
        y += 6 + 3 * 16 + 16
    s.text(8, H - 6, "top 3 of 50,257 tokens; whole-number percents", size=10.2, fill=GREY, italic=True)
    return s.render()


# ---------------------------------------------------------------- 3. the ten factors
def chain_of_factors(uid: str, stack: bool = False) -> str:
    """Numbers, measured: block 4. A staircase: row t has the prefix (tokens 1..t) in steel and token t+1 in gold."""
    cw, rh, x0, ytop = 25.0, 17.5, 8.0, 56.0
    W, H = 306, 298
    s = Svg(W, H, uid,
            "A staircase of ten rows over the eleven tokens The cat sat on the mat because it was tired and a full stop. Row t "
            "marks the tokens already read, the prefix, and the one token being predicted. The first row predicts cat "
            "from The; the last predicts the full stop from the ten tokens before it. Ten rows are ten factors, multiplied "
            "into about 1.5 times 10 to the minus 17")
    for j, tok in enumerate(TOKENS):                                    # column headings, written upward
        cx = x0 + j * cw + cw / 2 + 3.5
        s.add(f'<text x="{fmt(cx)}" y="{fmt(ytop - 6)}" font-size="10.4" font-weight="{700 if j else 400}" '
              f'fill="{NAVY if j else GREY}" transform="rotate(-90 {fmt(cx)} {fmt(ytop - 6)})">{esc(tok)}</text>')
    for t in range(1, FACTORS + 1):                                     # row t: prefix = tokens[:t], predicted = tokens[t]
        y = ytop + (t - 1) * rh
        for j in range(t + 1):
            gold = j == t
            s.rect(x0 + j * cw + 1, y + 1, cw - 2, rh - 2, fill=GOLD_T if gold else STEEL_T,
                   stroke=GOLD_INK if gold else STEEL_INK, sw=1.5 if gold else 0.9, rx=2)
            if gold:                                                    # the factor's number, inside its gold cell
                s.text(x0 + j * cw + cw / 2, y + 12.6, str(t), size=10.4, weight=700, fill=GOLD_INK, anchor="middle")
    xs = x0 + len(TOKENS) * cw + 12
    for t in range(1, FACTORS):                                         # the multiplication signs between rows
        s.text(xs, ytop + t * rh + 4, "×", size=11, weight=700, fill=GREY, anchor="middle")
    yb = ytop + FACTORS * rh + 16
    s.rect(8, yb - 9, 14, 10, fill=STEEL_T, stroke=STEEL_INK, sw=1)
    s.text(28, yb, "already read: the prefix", size=10.2)
    s.rect(160, yb - 9, 14, 10, fill=GOLD_T, stroke=GOLD_INK, sw=1.5)
    s.text(180, yb, "token being predicted", size=10.2)
    s.text(8, yb + 18, "gold numbers: factor 1 to 10. “The” has no factor.", size=10.2, fill=GREY)
    s.text(8, yb + 36, f"{FACTORS} factors multiplied: about 1.5 × 10⁻¹⁷", size=11.4, weight=700)
    return s.render()


# ---------------------------------------------------------------- 4. the four stages
def stages(uid: str, stack: bool = False) -> str:
    """Key terms: how the dials get set. Pretraining, post-training and reasoning RL set theta; inference reads it."""
    W = 300
    n = STAGE_NUMBERS
    boxes = [
        ("1  Pretraining", "sets θ", "Episodes 7–19, 28", STEEL_T, STEEL_INK,
         ["predict the next token everywhere in a huge text;", "the text supplies its own answers"]),
        ("2  Post-training", "sets θ", "Episode 31", STEEL_T, STEEL_INK,
         [f"InstructGPT: about {n['labelers']} people wrote answers to about", f"{n['prompts']:,} prompts, then ranked {n['rank_lo']} to {n['rank_hi']} of the model's",
          "answers per prompt; the model practised on about", f"{n['rl_prompts']:,} more prompts"]),
        ("3  Reasoning RL (newer)", "sets θ", "Part V", STEEL_T, STEEL_INK,
         ["rewards answers that can be checked (math, code);", f"R1-Zero's AIME 2024 score: {n['aime_from']}% to {n['aime_to']}% (v1)"]),
        ("4  Inference", "reads θ", "Episode 26", MINT_T, MINT_INK,
         ["run the finished dials, one token at a time;", "this is the part you use"]),
    ]
    heights = [24 + 13.5 * len(b[5]) + 6 for b in boxes]
    H = int(sum(heights) + 14 * 3 + 16)
    s = Svg(W, H, uid,
            "Four stages. One, pretraining, sets the dials theta by predicting the next token in a huge text, Episodes 7 to 19 "
            "and 28. Two, post-training, about 40 people wrote answers to about 13,000 prompts, then ranked 4 to 9 of the model's answers per prompt, and "
            "the model practised on about 31,000 more prompts, Episode 31. Three, reasoning reinforcement learning, a newer stage, "
            "raised DeepSeek-R1-Zero's AIME 2024 score from 15.6 to 71.0 percent in the first paper version. Four, inference, only reads the dials, Episode 26")
    y = 6.0
    for (title, role, where, fill, ink, lines), h in zip(boxes, heights):
        s.rect(6, y, W - 12, h, fill=fill, stroke=ink, sw=1.4, rx=7)
        s.text(14, y + 16, title, size=10.8, weight=700)
        s.text(14 + 5.7 * len(title) + 8, y + 16, "· " + role, size=10.2, weight=600, fill=ink)
        s.text(W - 14, y + 16, where, size=10.2, fill=GREY, anchor="end")
        for i, ln in enumerate(lines):
            s.text(14, y + 31 + 13.5 * i, ln, size=10.2)
        y += h
        if y < H - 20:
            s.line(W / 2, y + 1, W / 2, y + 13, stroke=NAVY, w=1.4, arrow=True)
            y += 14
    return s.render()


NEW_FIGURES: dict[str, Callable[..., str]] = {
    "ep01-function-and-dials": function_and_dials,
    "ep01-prefix-grows": prefix_grows,
    "ep01-chain-of-factors": chain_of_factors,
    "ep01-stages": stages,
}
# Every figure is one panel that already prints at 10px or more on a phone, so its phone version is the same drawing
# (tools/test_site_features.py requires a phone version for every site figure).
NEW_STACKED: dict[str, Callable[[str], str]] = {name: (lambda uid, fn=fn: fn(uid, True)) for name, fn in NEW_FIGURES.items()}
