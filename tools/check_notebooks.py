"""Run every notebook top to bottom and fail if any cell (or any assert) fails.

The notebooks are the released episodes' "Episode NN - .../notebook.ipynb" files and the
get-ahead notebooks in notebooks/. They are run in memory: no notebook file is changed.

Usage:
    python tools/check_notebooks.py                 # all notebooks
    python tools/check_notebooks.py --fast          # skip the notebooks that download model weights or data
    python tools/check_notebooks.py "notebooks/Episode 14 - Training Examples.ipynb"

--fast needs only numpy, matplotlib, nbclient, nbformat and ipykernel. It skips every notebook
whose code imports transformers, huggingface_hub or tiktoken (today: Episode 1 and the
get-ahead notebooks for Episodes 15 to 20). A full run needs everything in requirements.txt
and downloads GPT-2 small's weights (548 MB) and, for Episode 20, WikiText-103.

Exit code: 0 if every notebook that ran passed, 1 if any failed or none was found.
"""
from __future__ import annotations

import argparse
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


def find_notebooks() -> list[Path]:
    eps = sorted(ROOT.glob("Episode */notebook.ipynb"))
    return eps + sorted((ROOT / "notebooks").glob("*.ipynb"))


def is_heavy(nb: nbformat.NotebookNode) -> bool:
    return any(HEAVY.search(c.source) for c in nb.cells if c.cell_type == "code")


def shown(path: Path) -> str:
    """The path as printed: relative to the repository when it is inside it."""
    full = path.resolve()
    return full.relative_to(ROOT).as_posix() if ROOT in full.parents else str(path)


def run(nb: nbformat.NotebookNode, folder: Path, timeout: int) -> tuple[bool, float, str]:
    """Run one notebook in its own folder. Returns (passed, seconds, the end of the error message)."""
    start = time.time()
    try:
        NotebookClient(nb, timeout=timeout, kernel_name="python3", resources={"metadata": {"path": str(folder)}}).execute()
    except Exception as err:  # noqa: BLE001  (a failed cell, a timeout, a dead or missing kernel: each is a FAIL, not a crash)
        lines = (ANSI.sub("", str(err)).strip() or type(err).__name__).splitlines()
        return False, time.time() - start, "\n".join([type(err).__name__ + ":"] + lines[-6:])
    return True, time.time() - start, ""


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("paths", nargs="*", type=Path, help="notebooks to run (default: all of them)")
    ap.add_argument("--fast", action="store_true", help="skip notebooks that download model weights or data")
    ap.add_argument("--timeout", type=int, default=900, help="seconds allowed per cell (default 900)")
    args = ap.parse_args()

    os.environ.setdefault("MPLBACKEND", "Agg")   # the kernels inherit this: plots are drawn but no window opens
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
        ok, secs, msg = run(nb, p.resolve().parent, args.timeout)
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
