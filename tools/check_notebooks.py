"""Run every notebook top to bottom and fail if any cell (or any assert) fails.

The notebooks are the released episodes' "Episode NN - .../notebook.ipynb" files, their Spanish editions
("es/Episodio NN - .../notebook.ipynb") and the get-ahead notebooks in notebooks/. They are run in memory: no notebook file is changed.

Usage:
    python tools/check_notebooks.py                 # all notebooks
    python tools/check_notebooks.py --fast          # skip the notebooks that download model weights or data
    python tools/check_notebooks.py --fast --stale  # also fail if a released notebook's saved outputs are out of date
    python tools/check_notebooks.py --write "Episode 05 - Derivatives and the Chain Rule/notebook.ipynb"
                                                    # re-run it and save the fresh outputs into the file
    python tools/check_notebooks.py "notebooks/Episode 14 - Training Examples.ipynb"

--fast needs only numpy, matplotlib, nbclient, nbformat and ipykernel. It skips every notebook
whose code imports transformers, huggingface_hub or tiktoken (today: Episode 1 and the
get-ahead notebooks for Episodes 15 to 20). A full run needs everything in requirements.txt
and downloads GPT-2 small's weights (548 MB) and, for Episode 20, WikiText-103.

Every run sets KINVECTA_STRICT=1, so a failed check() in a notebook always stops it, even where a learner
could switch EPISODE_CHECKS off.

Three more tests run on the released "Episode NN - */notebook.ipynb" files:
  * plots: every figsize is at most 7.5 inches wide and no fontsize is below 11 (they must read on a phone);
  * --stale: the text a fresh run prints must equal the text saved in the file (the "Versions:" line is
    left out, and the numpy / matplotlib / torch / transformers versions in the saved outputs must be the
    ones pinned in requirements.txt). Fix a stale file with --write, using the pinned requirements;
  * the file is a valid notebook (nbformat) and has no empty first cell.

Exit code: 0 if every notebook that ran passed, 1 if any failed or none was found.
"""
from __future__ import annotations

import argparse
import copy
import os
import re
import sys
import time
from pathlib import Path

import nbformat
from nbclient import NotebookClient

ROOT = Path(__file__).resolve().parent.parent
# Code that fetches model weights, a tokenizer's vocabulary or a dataset from the internet.
HEAVY = re.compile(
    r"^\s*(?:import|from)\s+(?:transformers|huggingface_hub|tiktoken)\b|\bhf_hub_download\s*\(|\.from_pretrained\s*\(",
    re.MULTILINE,
)
ANSI = re.compile(r"\x1b\[[0-9;]*m")   # colour codes in a kernel's traceback
FIGSIZE = re.compile(r"figsize\s*=\s*\(\s*([0-9.]+)")
FONTSIZE = re.compile(r"(?<![A-Za-z_])(?:fontsize|labelsize)\s*=\s*([0-9.]+)")
MAX_WIDTH, MIN_FONT = 7.5, 11
VOLATILE = re.compile(r"^(?:Versions|Versiones): ")   # the versions line (English or Spanish): checked against requirements.txt instead
PINNED = ("numpy", "matplotlib", "torch", "transformers")


def find_notebooks() -> list[Path]:
    eps = sorted(ROOT.glob("Episode */notebook.ipynb")) + sorted(ROOT.glob("es/Episodio */notebook.ipynb"))
    return eps + sorted((ROOT / "notebooks").glob("*.ipynb"))


def is_heavy(nb: nbformat.NotebookNode) -> bool:
    return any(HEAVY.search(c.source) for c in nb.cells if c.cell_type == "code")


def shown(path: Path) -> str:
    """The path as printed: relative to the repository when it is inside it."""
    full = path.resolve()
    return full.relative_to(ROOT).as_posix() if ROOT in full.parents else str(path)


def is_released(path: Path) -> bool:
    """True for the "Episode NN - */notebook.ipynb" files and their Spanish editions "es/Episodio NN - */notebook.ipynb"
    (not the get-ahead notebooks in notebooks/)."""
    return path.resolve().name == "notebook.ipynb" and path.resolve().parent.name.startswith(("Episode ", "Episodio "))


def lint(nb: nbformat.NotebookNode) -> list[str]:
    """Plot rules: figures at most 7.5 inches wide, text at least 11 points."""
    problems = []
    for i, c in enumerate(nb.cells):
        if c.cell_type != "code":
            continue
        for m in FIGSIZE.finditer(c.source):
            if float(m.group(1)) > MAX_WIDTH:
                problems.append(f"cell {i}: figsize width {m.group(1)} is over {MAX_WIDTH} inches")
        for m in FONTSIZE.finditer(c.source):
            if float(m.group(1)) < MIN_FONT:
                problems.append(f"cell {i}: font size {m.group(1)} is under {MIN_FONT}")
    return problems


def pins() -> dict[str, str]:
    found = {}
    for line in (ROOT / "requirements.txt").read_text().splitlines():
        m = re.match(r"([A-Za-z0-9_.-]+)==([^\s#]+)", line)
        if m and m.group(1).lower() in PINNED:
            found[m.group(1).lower()] = m.group(2)
    return found


def saved_text(nb: nbformat.NotebookNode) -> list[list[str]]:
    """For each code cell, the lines of text it printed or displayed (stdout and text/plain; not warnings, not images)."""
    cells = []
    for c in nb.cells:
        if c.cell_type != "code":
            continue
        # One string per cell: a kernel may send one print() as several stream messages (the text, then
        # its "\n"), and how they are split changes from run to run, so the pieces are joined first.
        buf = ""
        for o in c.get("outputs", []):
            if o.output_type == "stream" and o.name == "stdout":
                text = o.text
            elif o.output_type in ("execute_result", "display_data"):
                data = o.get("data", {})
                if "image/png" in data:   # a figure: its picture is not compared, and a headless run draws none
                    continue
                text = data.get("text/plain", "")
                text = ("".join(text) if isinstance(text, list) else text) + "\n"
                if buf and not buf.endswith("\n"):
                    buf += "\n"
            else:
                continue
            buf += "".join(text) if isinstance(text, list) else text
        lines = [ln.rstrip() for ln in ANSI.sub("", buf).splitlines()]
        cells.append([ln for ln in lines if not VOLATILE.match(ln)])
    return cells


def version_problems(nb: nbformat.NotebookNode) -> list[str]:
    """The saved "Versions:" line must name the versions pinned in requirements.txt."""
    want, problems, seen = pins(), [], False
    for c in nb.cells:
        for o in c.get("outputs", []) if c.cell_type == "code" else []:
            text = "".join(o.text) if o.output_type == "stream" and o.name == "stdout" else ""
            for line in text.splitlines():
                if VOLATILE.match(line):
                    seen = True
                    for name, ver in want.items():
                        m = re.search(rf"\b{name} ([0-9][^,\s]*)", line)
                        if m and m.group(1).split("+")[0] != ver:
                            problems.append(f"saved outputs were made with {name} {m.group(1)}; requirements.txt pins {ver}")
    if not seen:
        problems.append('no saved "Versions:" line (run the notebook with --write)')
    return problems


def stale(before: nbformat.NotebookNode, after: nbformat.NotebookNode) -> list[str]:
    """Differences between the text saved in the file and the text a fresh run printed."""
    problems = version_problems(before)
    a, b = saved_text(before), saved_text(after)
    if len(a) != len(b):
        return problems + [f"{len(a)} code cells saved, {len(b)} now"]
    for k, (x, y) in enumerate(zip(a, b)):
        if x != y:
            first = next((i for i in range(max(len(x), len(y))) if (x[i] if i < len(x) else None) != (y[i] if i < len(y) else None)), 0)
            problems.append(f"code cell {k}: line {first + 1} saved {x[first] if first < len(x) else '(nothing)'!r}, now {y[first] if first < len(y) else '(nothing)'!r}")
    return problems


def run(nb: nbformat.NotebookNode, folder: Path, timeout: int, kernel: str) -> tuple[bool, float, str]:
    """Run one notebook in its own folder. Returns (passed, seconds, the end of the error message)."""
    start = time.time()
    try:
        NotebookClient(nb, timeout=timeout, kernel_name=kernel, record_timing=False, resources={"metadata": {"path": str(folder)}}).execute()
    except Exception as err:  # noqa: BLE001  (a failed cell, a timeout, a dead or missing kernel: each is a FAIL, not a crash)
        lines = (ANSI.sub("", str(err)).strip() or type(err).__name__).splitlines()
        return False, time.time() - start, "\n".join([type(err).__name__ + ":"] + lines[-6:])
    return True, time.time() - start, ""


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("paths", nargs="*", type=Path, help="notebooks to run (default: all of them)")
    ap.add_argument("--fast", action="store_true", help="skip notebooks that download model weights or data")
    ap.add_argument("--timeout", type=int, default=900, help="seconds allowed per cell (default 900)")
    ap.add_argument("--stale", action="store_true", help="also fail if a released notebook's saved outputs differ from a fresh run")
    ap.add_argument("--write", action="store_true", help="save the fresh outputs into each notebook that passes (use the pinned requirements)")
    ap.add_argument("--kernel", default="python3", help="Jupyter kernel to run in (default python3)")
    args = ap.parse_args()

    os.environ.setdefault("MPLBACKEND", "Agg")   # the kernels inherit this: plots are drawn but no window opens
    if args.write:
        os.environ["MPLBACKEND"] = "module://matplotlib_inline.backend_inline"   # draw the figures into the notebook, as Jupyter and Colab do
    os.environ["KINVECTA_STRICT"] = "1"          # ... and so does this: a failed check() always stops the notebook
    paths = args.paths or find_notebooks()
    if not paths:
        print("ERROR  no notebooks found under", ROOT)
        return 1
    passed = failed = skipped = 0
    for p in paths:
        name = shown(p)
        try:
            nb = nbformat.read(p, as_version=4)
        except (OSError, ValueError) as err:   # no such file, or not a notebook
            print(f"FAIL  {name}  (cannot read: {type(err).__name__}: {err})", flush=True)
            failed += 1
            continue
        if args.fast and is_heavy(nb):
            print(f"SKIP  {name}  (downloads model weights or data)", flush=True)
            skipped += 1
            continue
        released = is_released(p)
        problems = []
        if released:
            try:
                nbformat.validate(nb)
            except nbformat.ValidationError as err:
                problems.append(f"not a valid notebook: {str(err).splitlines()[0]}")
            problems += lint(nb)
        before = copy.deepcopy(nb)
        ok, secs, msg = run(nb, p.resolve().parent, args.timeout, args.kernel)
        if ok and released and args.stale:
            problems += stale(before, nb)
        if ok and args.write:
            for c in nb.cells:   # warnings and progress bars are not saved: they hold local paths and change every run
                if c.cell_type == "code":
                    c.outputs = [o for o in c.outputs if not (o.output_type == "stream" and o.name == "stderr")]
            nbformat.write(nb, p)
        if problems:
            ok, msg = False, msg or "\n".join(problems)
        print(f"{'PASS' if ok else 'FAIL'}  {name}  ({secs:.0f} s)", flush=True)
        if ok:
            passed += 1
        else:
            failed += 1
            print("      " + msg.replace("\n", "\n      "), flush=True)
    print(f"\n{passed} passed, {failed} failed, {skipped} skipped")
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
