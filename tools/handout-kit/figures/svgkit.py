"""Small helpers for drawing handout figures as clean SVG in the Kinvecta palette.

Every figure is a plain function that returns an SVG string. The figures are vector, print on white
paper with colour as accents, and stay readable in black and white: every region or series also has a
text label, a marker shape or a dash pattern, never colour alone.

Text inherits the handout font ("Inter TT", Inter, sans-serif) from the page, and numbers use tabular
figures, so a figure's labels match the body text.
"""
from __future__ import annotations

import html
import itertools
import math

# brand palette
NAVY, GOLD, FLAME, STEEL, MINT, VIOLET = "#0A1A2F", "#FFC400", "#FF4D3D", "#8FB4E8", "#43E0A8", "#B69CFF"
# darker "ink" versions of the light accents, for lines and text on white paper
GOLD_INK, STEEL_INK, MINT_INK, VIOLET_INK, FLAME_INK = "#9A6F00", "#2F5E9E", "#0E8A60", "#6A4CC7", "#D93A2B"
# pale tints for fills (cheap on ink)
GOLD_T, STEEL_T, MINT_T, VIOLET_T, FLAME_T = "#FFF3C4", "#E3EDFA", "#D9F8EC", "#EEE7FF", "#FFE1DE"
GREY, GREY_L, RULE = "#5B6878", "#A9B4C2", "#D5DCE5"


def esc(s: str) -> str:
    return html.escape(str(s), quote=True)


def fmt(v: float) -> str:
    """Coordinates with at most 2 decimals, so the SVG stays short and the output is byte-stable."""
    s = f"{v:.2f}".rstrip("0").rstrip(".")
    return "0" if s in ("-0", "") else s


def num(v: float, places: int = 4) -> str:
    """A number for a label: as many decimals as it needs (up to `places`), a true minus sign."""
    s = f"{v:.{places}f}".rstrip("0").rstrip(".")
    s = "0" if s in ("-0", "") else s
    return s.replace("-", "\u2212")


class Svg:
    """Collects SVG elements; `uid` keeps marker ids unique when several figures sit on one page."""

    def __init__(self, w: float, h: float, uid: str, label: str):
        self.w, self.h, self.uid, self.label = w, h, uid, label
        self.parts: list[str] = []
        self.defs: list[str] = []
        self._markers: set[str] = set()

    # ---- primitives
    def add(self, s: str) -> None:
        self.parts.append(s)

    def marker(self, color: str) -> str:
        mid = f"{self.uid}-ah-{color.strip('#')}"
        if mid not in self._markers:
            self._markers.add(mid)
            self.defs.append(
                f'<marker id="{mid}" viewBox="0 0 10 10" refX="8.5" refY="5" markerWidth="6.5" markerHeight="6.5" '
                f'orient="auto-start-reverse"><path d="M0,1 L9,5 L0,9 z" fill="{color}"/></marker>')
        return mid

    def line(self, x1, y1, x2, y2, stroke=NAVY, w=1.2, dash: str | None = None, arrow: bool = False, cap="round"):
        extra = f' stroke-dasharray="{dash}"' if dash else ""
        if arrow:
            extra += f' marker-end="url(#{self.marker(stroke)})"'
        self.add(f'<line x1="{fmt(x1)}" y1="{fmt(y1)}" x2="{fmt(x2)}" y2="{fmt(y2)}" stroke="{stroke}" '
                 f'stroke-width="{w}" stroke-linecap="{cap}"{extra}/>')

    def path(self, d: str, stroke=NAVY, w=1.4, fill="none", dash: str | None = None, arrow: bool = False, opacity=None):
        extra = f' stroke-dasharray="{dash}"' if dash else ""
        if arrow:
            extra += f' marker-end="url(#{self.marker(stroke)})"'
        if opacity is not None:
            extra += f' opacity="{opacity}"'
        self.add(f'<path d="{d}" stroke="{stroke}" stroke-width="{w}" fill="{fill}" stroke-linecap="round" '
                 f'stroke-linejoin="round"{extra}/>')

    def rect(self, x, y, w, h, fill="none", stroke="none", sw=1.0, rx=0.0, dash: str | None = None):
        extra = f' stroke-dasharray="{dash}"' if dash else ""
        self.add(f'<rect x="{fmt(x)}" y="{fmt(y)}" width="{fmt(w)}" height="{fmt(h)}" rx="{fmt(rx)}" '
                 f'fill="{fill}" stroke="{stroke}" stroke-width="{sw}"{extra}/>')

    def circle(self, x, y, r, fill=NAVY, stroke="none", sw=1.2):
        self.add(f'<circle cx="{fmt(x)}" cy="{fmt(y)}" r="{fmt(r)}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}"/>')

    def text(self, x, y, s, size=9.0, weight=400, fill=NAVY, anchor="start", italic=False, base="auto"):
        style = ' font-style="italic"' if italic else ""
        bl = f' dominant-baseline="{base}"' if base != "auto" else ""
        self.add(f'<text x="{fmt(x)}" y="{fmt(y)}" font-size="{size}" font-weight="{weight}" fill="{fill}" '
                 f'text-anchor="{anchor}"{style}{bl}>{esc(s)}</text>')

    def polyline_points(self, pts) -> str:
        return " ".join(f"{'M' if i == 0 else 'L'}{fmt(x)},{fmt(y)}" for i, (x, y) in enumerate(pts))

    def curve(self, f, x_of, y_of, z0, z1, n=80, **kw):
        pts = [(x_of(z0 + (z1 - z0) * i / n), y_of(f(z0 + (z1 - z0) * i / n))) for i in range(n + 1)]
        self.path(self.polyline_points(pts), **kw)

    def arc_arrow(self, x1, y1, x2, y2, lift=10.0, stroke=FLAME, w=1.3):
        """A small curved hop from (x1, y1) to (x2, y2), bulging `lift` units to the left of travel."""
        mx, my = (x1 + x2) / 2, (y1 + y2) / 2
        dx, dy = x2 - x1, y2 - y1
        d = math.hypot(dx, dy) or 1
        cx, cy = mx + dy / d * lift, my - dx / d * lift
        self.path(f"M{fmt(x1)},{fmt(y1)} Q{fmt(cx)},{fmt(cy)} {fmt(x2)},{fmt(y2)}", stroke=stroke, w=w, arrow=True)

    # ---- output
    def render(self) -> str:
        defs = f"<defs>{''.join(self.defs)}</defs>" if self.defs else ""
        return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {fmt(self.w)} {fmt(self.h)}" role="img" '
                f'aria-label="{esc(self.label)}" class="fig-svg" style="font-variant-numeric:tabular-nums">'
                f'<title>{esc(self.label)}</title>{defs}{"".join(self.parts)}</svg>')


def mini_valley(s: Svg, x: float, y: float, w: float, h: float, zs: list[float], color: str, zmax: float = 1.25):
    """A tiny valley icon: the parabola and a walker's path through the positions zs (each z in -zmax..zmax)."""
    def X(z):
        return x + w / 2 + z / zmax * (w / 2)

    def Y(f):
        return y + h - f / (zmax ** 2) * h
    s.curve(lambda z: z * z, X, Y, -zmax, zmax, n=40, stroke=GREY_L, w=1.1)
    pts = [(X(z), Y(z * z)) for z in zs]
    for (x1, y1), (x2, y2) in itertools.pairwise(pts):
        s.line(x1, y1, x2, y2, stroke=color, w=1.3, arrow=True)
    s.circle(*pts[0], 2.4, fill=NAVY)


def axes(uid: str, label: str, x_range, y_range, x_ticks, y_ticks, x_label: str, y_label: str,
         w: float = 320, h: float = 190, grid: bool = True, series=None, notes=None, hline=None) -> str:
    """Sketch axes, blank for the worksheet or with `series` drawn for an ANSWER overlay.

    series: list of dicts {pts: [(x, y)...], color, dash, marker ("o" | "s" | "^"), name}
    notes:  list of (x, y, text, color) in data coordinates
    hline:  (y, text) a dashed reference line, e.g. the start height or the bottom
    """
    s = Svg(w, h, uid, label)
    L, R, T, B = 40, w - 14, 14, h - 30
    (x0, x1), (y0, y1) = x_range, y_range

    def X(v):
        return L + (v - x0) / (x1 - x0) * (R - L)

    def Y(v):
        return B - (v - y0) / (y1 - y0) * (B - T)
    if grid:
        for t in x_ticks:
            s.line(X(t), T, X(t), B, stroke=RULE, w=0.7)
        for t in y_ticks:
            s.line(L, Y(t), R, Y(t), stroke=RULE, w=0.7)
    zero_y = Y(0) if y0 <= 0 <= y1 else B
    s.line(L, zero_y, R + 4, zero_y, stroke=NAVY, w=1.2, arrow=True)
    s.line(L, B, L, T - 4, stroke=NAVY, w=1.2, arrow=True)
    for t in x_ticks:
        s.line(X(t), zero_y - 2.5, X(t), zero_y + 2.5, stroke=NAVY, w=1)
        s.text(X(t), B + 13, num(t), size=9.5, fill=GREY, anchor="middle")
    for t in y_ticks:
        s.line(L - 2.5, Y(t), L + 2.5, Y(t), stroke=NAVY, w=1)
        s.text(L - 5, Y(t) + 3.5, num(t), size=9.5, fill=GREY, anchor="end")
    s.text((L + R) / 2, h - 3, x_label, size=10, weight=600, anchor="middle")
    s.add(f'<text transform="translate(11 {fmt((T + B) / 2)}) rotate(-90)" font-size="10" font-weight="600" '
          f'fill="{NAVY}" text-anchor="middle">{esc(y_label)}</text>')
    if hline:
        s.line(L, Y(hline[0]), R, Y(hline[0]), stroke=FLAME_INK, w=1, dash="4 3")
        s.text(R, Y(hline[0]) - 4, hline[1], size=7.8, fill=FLAME_INK, anchor="end")
    for k, ser in enumerate(series or []):
        pts = [(X(a), Y(b)) for a, b in ser["pts"]]
        s.path(s.polyline_points(pts), stroke=ser.get("color", FLAME), w=1.6, dash=ser.get("dash"))
        for (px, py) in pts:
            m = ser.get("marker", "o")
            c = ser.get("color", FLAME)
            if m == "s":
                s.rect(px - 3.2, py - 3.2, 6.4, 6.4, fill="#ffffff", stroke=c, sw=1.5)
            elif m == "^":
                s.path(f"M{fmt(px)},{fmt(py - 4)} L{fmt(px + 3.8)},{fmt(py + 3)} L{fmt(px - 3.8)},{fmt(py + 3)} z",
                       stroke=c, w=1.4, fill="#ffffff")
            else:
                s.circle(px, py, 3.2, fill="#ffffff", stroke=c, sw=1.5)
        if ser.get("name"):                       # legend, top right, line sample + marker + name
            c = ser.get("color", FLAME)
            lx, ly = R - 74, T + 10 + k * 14
            s.rect(lx - 6, ly - 8, 80, 13, fill="#ffffff")
            s.line(lx, ly - 2, lx + 16, ly - 2, stroke=c, w=1.6, dash=ser.get("dash"))
            if ser.get("marker", "o") == "s":
                s.rect(lx + 4.8, ly - 5.2, 6.4, 6.4, fill="#ffffff", stroke=c, sw=1.5)
            else:
                s.circle(lx + 8, ly - 2, 3.2, fill="#ffffff", stroke=c, sw=1.5)
            s.text(lx + 22, ly + 1.5, ser["name"], size=9.5, weight=650, fill=c)
    for (a, b, t, c) in notes or []:
        s.text(X(a), Y(b), t, size=9.5, weight=600, fill=c)
    return s.render()
