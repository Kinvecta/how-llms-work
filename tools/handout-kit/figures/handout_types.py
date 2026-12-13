"""Shared types for the per-episode handout files (figures/epNN/handout.py and figures/review-part-N/handout.py).

A problem's work area is a list of parts, printed in order under the problem text:

    WORKSPACE = {
        1: [Table(["step", "z"], [["0", "2"], ["1", ""]]), Dots("M")],
        3: [Template("(a) settles for __ < η < __"), Lines(2)],
        5: [Row(Table(...), Fig("p5-axes"))],          # side by side
        6: [Ticks("Guess first: the height", ["goes down", "goes up"]), Dots("S")],
        8: [Matrix("AB ="), Matrix("BA ="), Lines(2)],
        9: [Chain(["outer slope", "inner slope", "chain"], ops=["×", "="])],
    }

A bare number is shorthand for Dots(inches); a size letter S, M or L for Dots(letter). In any text, "__"
prints as a blank to write on.

Growth (paginate.js): the page's last problem card gets the page's leftover height. A box marked grow=True
takes all of it; otherwise the card's last dot grid takes it (a dot grid beside a table only when the card has
no other); a card with ruled lines and no dot grid grows its last Lines block by at most its own height (two
lines at least) and puts the rest in a "work" dot grid at the end of the card. grow=False: never grows.
"""
from __future__ import annotations

from dataclasses import dataclass, field

SIZES = {"XS": 0.6, "S": 1.0, "M": 1.7, "L": 2.6, "XL": 3.4}   # inches of writing space


@dataclass
class Place:
    """Where a figure goes. anchor:
       worksheet: "before" (Before you start), "problem:N" (beside problem N; 0 = the worked example),
                  "problem:N-M" (one figure for problems N to M: printed once with problem N, and problems N+1
                  to M name its page), "answer:N" (an ANSWER overlay version, printed with answer N)
       summary:   "figure" (boxed, after the rules and worked example), "example" (inside the worked-example
                  card), "mistake" (inside the mistake-to-avoid card) or "rules" (at the foot of the Rules card,
                  in the space the rules leave; about 3.25in wide)
    width: beside a problem, the figure column's CSS width (default 3.2in), or "full" to print it across the
           card under the problem text, above the work area; with an answer, a CSS width for the column beside
           it, or "full" to print it under the answer (across the whole answer, also when a side figure shares
           the anchor); in the summary's "figure" slot, the widest the figure may print (default: the 4.5in
           column beside the note, or the full box without a note).
    height: the tallest the drawing may print (CSS length, e.g. "1.6in"); the figure keeps its proportions, so a
           wide figure capped in height prints narrower and centred. Use it to keep a summary on one page; the
           build still checks that every label prints at 7pt or more. The build checks anchors and names.
    """
    figure: str
    anchor: str
    caption: str = ""
    width: str = ""            # CSS width override for a figure beside a problem, e.g. "2.6in"; or "full"
    height: str = ""           # cap on the printed height of the drawing, e.g. "1.5in" (added Dec 2026)


@dataclass
class Table:
    """A fill-in table. Empty cells are for the learner; filled cells are the givens (printed grey).
    wide=True gives roomy cells (fractions, sums); full=True stretches it across the card (wide tables)."""
    head: list[str]
    rows: list[list[str]] = field(default_factory=list)
    lead: str = ""
    space: float | str = 0.0   # writing space under the table (inches or S/M/L); 0 for none
    wide: bool = False
    full: bool = False


@dataclass
class Dots:
    size: float | str = "M"
    label: str = "work"
    grow: bool | None = None   # True: this box takes the page's leftover height; False: never grows


@dataclass
class Lines:
    n: int = 3
    label: str = ""
    grow: bool | None = None   # True: takes all the leftover height (no cap); False: never grows


@dataclass
class Template:
    """One or more fill-in lines, e.g. "gradient = (__, __); length = √(__ + __) = __". Lines split on \\n."""
    text: str


@dataclass
class Ticks:
    """Predict-first tick boxes: a question and its options, each with a box to tick."""
    question: str
    options: list[str]


@dataclass
class Matrix:
    """A blank matrix grid with printed brackets, cells big enough for working like 1·2 + 2·1."""
    label: str = ""
    rows: int = 2
    cols: int = 2


@dataclass
class Chain:
    """Chained boxes, e.g. outer slope × inner slope = chain. labels: optional words over each arrow or
    operator (same order as ops; "" for none), e.g. Chain(["z", "u", "y"], ops=["→", "→"], labels=["× 4", "square"])."""
    boxes: list[str]
    ops: list[str] = field(default_factory=list)
    labels: list[str] = field(default_factory=list)


@dataclass
class Fig:
    """A figure from FIGURES drawn inside the work area (blank axes to sketch on, a grid to fill)."""
    name: str
    width: str = "3.2in"
    caption: str = ""


@dataclass
class Row:
    """Parts side by side."""
    parts: list = field(default_factory=list)

    def __init__(self, *parts):
        self.parts = list(parts)
