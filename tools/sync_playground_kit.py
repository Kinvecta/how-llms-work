"""Copy the shared playground kit into every playground page.

Each playground is one self-contained HTML file (it works offline and on GitHub Pages with no other
files). The shared look and engine live in tools/playground-kit/ and are copied into each page between
<style id="pg-kit"> ... </style> and <script id="pg-kit"> ... </script>. Run this after editing the kit:

    python tools/sync_playground_kit.py          # update every Episode NN/playground.html and the hub
    python tools/sync_playground_kit.py --check  # exit 1 if any page is out of date (used in CI)
"""
import math
import random
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
KIT = ROOT / "tools" / "playground-kit"

def topo() -> str:
    rnd = random.Random(7)
    paths = []
    for cx, cy, n in [(220, 260, 9), (690, 610, 8), (760, 140, 5), (120, 760, 6)]:
        ph = [rnd.uniform(0, 6.28) for _ in range(4)]
        for k in range(1, n + 1):
            r = 26 * k
            pts = []
            for i in range(73):
                a = i / 72 * 2 * math.pi
                rr = r * (1 + .10 * math.sin(3 * a + ph[0] + k * .3) + .06 * math.sin(5 * a + ph[1]) + .04 * math.sin(2 * a + ph[2]))
                pts.append(f"{cx + rr * math.cos(a):.0f} {cy + rr * math.sin(a):.0f}")
            paths.append("M" + " L".join(pts) + "Z")
    svg = ("<svg xmlns='http://www.w3.org/2000/svg' width='900' height='900' viewBox='0 0 900 900'>"
           "<path d='" + " ".join(paths) + "' fill='none' stroke='%238FB4E8' stroke-opacity='.07' stroke-width='1.2'/></svg>")
    return 'url("data:image/svg+xml,' + svg.replace('"', "'").replace("<", "%3C").replace(">", "%3E").replace("#", "%23") + '")'

def strip(js: str) -> str:
    """Drop indentation and comments (except the leading doc block) from the inlined kit; kit.js itself stays readable."""
    head, sep, body = js.partition("'use strict';")
    body = re.sub(r"^[ \t]+", "", body, flags=re.MULTILINE)
    body = re.sub(r"^//.*\n", "", body, flags=re.MULTILINE)
    body = re.sub(r"[ \t]*/\*[^\n]*?\*/", "", body)
    body = re.sub(r"\n\s*\n", "\n", body)
    return head + sep + body

def kit():
    css = (KIT / "kit.css").read_text().replace(":root{", ":root{--topo:" + topo() + ";", 1)
    logo = (KIT / "logo.svg").read_text().strip().replace("\\", "\\\\").replace("'", "\\'")
    js = (KIT / "kit.js").read_text().replace("__LOGO_SVG__", logo)
    return css, strip(js)

def pages():
    found = sorted(ROOT.glob("Episode */playground.html")) + sorted(ROOT.glob("docs/interactive/*.html"))
    if "--only" in sys.argv:  # --only PATH [PATH ...]: refresh just these pages
        only = {(ROOT / a).resolve() for a in sys.argv[sys.argv.index("--only") + 1:] if not a.startswith("--")}
        found = [p for p in found if p.resolve() in only]
    return found

def main():
    known = {"--check", "--only"}
    flags = [a for a in sys.argv[1:] if a.startswith("-")]
    if any(f not in known for f in flags):
        print("usage: sync_playground_kit.py [--check] [--only PATH ...]")
        sys.exit(0 if {"-h", "--help"} & set(flags) else 2)
    css, js = kit()
    stale = []
    for p in pages():
        s = p.read_text()
        n = re.sub(r'(<style id="pg-kit">).*?(</style>)', lambda m: m.group(1) + "\n" + css + "\n" + m.group(2), s, count=1, flags=re.DOTALL)
        n = re.sub(r'(<script id="pg-kit">).*?(</script>)', lambda m: m.group(1) + "\n" + js + "\n" + m.group(2), n, count=1, flags=re.DOTALL)
        if n != s:
            stale.append(p.relative_to(ROOT).as_posix())
            if "--check" not in sys.argv:
                p.write_text(n)
    if "--check" in sys.argv and stale:
        print("playground kit out of date in:", *stale, sep="\n  ")
        sys.exit(1)
    print(("updated " if stale else "all up to date ") + str(len(stale)) + " page(s)")

if __name__ == "__main__":
    main()
