"""Check that every relative link in the markdown files and notebooks points at a real path.

It reads every .md file and the markdown cells of every .ipynb file, and checks:
  * relative links and images, such as [slides](Episode%2001%20-%20.../slides.pdf);
  * links to this repository's own files on GitHub or Colab (the "Open in Colab" badges),
    which must match a path on the default branch.
Anchors (#section) are ignored, other web links are skipped, and nothing is fetched.
It needs only the Python standard library.

Usage:
    python tools/check_links.py                    # the whole repository
    python tools/check_links.py README.md notebooks  # only these files or folders

Exit code: 0 if every link resolves, 1 if any link is broken or a file cannot be read.
"""
from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path
from urllib.parse import unquote, urlsplit

ROOT = Path(__file__).resolve().parent.parent
REPO = "Kinvecta/how-llms-work"   # links to this repository on GitHub and Colab are checked locally
BRANCH = "main"
SKIP_DIRS = {".git", ".venv", "venv", "node_modules", "__pycache__", ".ipynb_checkpoints",
             ".ruff_cache", ".cache", "gpt2_weights", "wikitext_data"}

FENCE = re.compile(r"^\s{0,3}(```|~~~)")
CODE_SPAN = re.compile(r"(`+)(?:(?!\1).)+?\1")
# [text](target) and ![alt](target): the target is <in angle brackets> or has no spaces (one level of parentheses allowed)
INLINE = re.compile(r"\]\(\s*(<[^>\n]*>|(?:[^\s()\\]|\\.|\((?:[^\s()\\]|\\.)*\))*)")
REFERENCE = re.compile(r"^\s{0,3}\[[^\]\n]+\]:\s*(<[^>\n]*>|\S+)")
HTML_ATTR = re.compile(r"""\b(?:href|src)\s*=\s*(?:"([^"]*)"|'([^']*)')""", re.IGNORECASE)
SCHEME = re.compile(r"^[A-Za-z][A-Za-z0-9+.-]*:")


def find_files(args: list[Path]) -> list[Path]:
    """The .md and .ipynb files to read: the whole repository, or the files and folders given."""
    starts = [p if p.is_absolute() else Path.cwd() / p for p in args] or [ROOT]
    files: set[Path] = set()
    for start in starts:
        if start.is_file():
            files.add(start.resolve())
            continue
        if not start.is_dir():
            raise FileNotFoundError(start)
        for pattern in ("*.md", "*.ipynb"):
            for p in start.rglob(pattern):
                if not SKIP_DIRS.intersection(p.relative_to(start).parts[:-1]):
                    files.add(p.resolve())
    return sorted(files)


def blocks(path: Path) -> list[tuple[str, str]]:
    """The markdown text of a file as (where, text) pairs: one for a .md file, one per markdown cell for a notebook."""
    text = path.read_text(encoding="utf-8")
    if path.suffix != ".ipynb":
        return [("line ", text)]
    out = []
    for i, cell in enumerate(json.loads(text).get("cells", [])):
        if cell.get("cell_type") == "markdown":
            src = cell.get("source", "")
            out.append((f"cell {i}, line ", src if isinstance(src, str) else "".join(src)))
    return out


def targets(text: str) -> list[tuple[int, str]]:
    """Every link target in a piece of markdown, with its line number. Code blocks and `code spans` are not read."""
    found = []
    fence = None
    for n, line in enumerate(text.splitlines(), 1):
        m = FENCE.match(line)
        if m:
            fence = None if fence == m.group(1) else (fence or m.group(1))
            continue
        if fence:
            continue
        line = CODE_SPAN.sub("", line)
        hits = [m.group(1) for m in INLINE.finditer(line)]
        hits += [m.group(1) for m in REFERENCE.finditer(line)]
        hits += [m.group(1) if m.group(1) is not None else m.group(2) for m in HTML_ATTR.finditer(line)]
        for t in hits:
            t = t.strip()
            if t.startswith("<") and t.endswith(">"):
                t = t[1:-1].strip()
            found.append((n, t))
    return found


def own_repo_path(url: str) -> str | None:
    """The file path inside this repository that a GitHub or Colab URL points at, or None for any other URL."""
    parts = urlsplit(url)
    host, path = parts.netloc.lower(), parts.path
    repo = REPO.lower()
    for h, prefix in (("github.com", f"/{repo}/blob/{BRANCH}/"), ("github.com", f"/{repo}/tree/{BRANCH}/"),
                      ("github.com", f"/{repo}/raw/{BRANCH}/"), ("raw.githubusercontent.com", f"/{repo}/{BRANCH}/"),
                      ("colab.research.google.com", f"/github/{repo}/blob/{BRANCH}/")):
        if host in (h, "www." + h) and path.lower().startswith(prefix):
            return path[len(prefix):]
    return None


def check(target: str, base: Path) -> tuple[str, str | None]:
    """Classify one link target. Returns (kind, problem): kind is 'anchor', 'external', 'relative' or 'own'."""
    if not target or target.startswith("#"):
        return "anchor", None
    if target.startswith("//") or SCHEME.match(target):
        inside = own_repo_path(target) if target.lower().startswith(("http://", "https://")) else None
        if inside is None:
            return "external", None
        kind, rel, start = "own", inside, ROOT
    else:
        kind, rel = "relative", target.split("#", 1)[0].split("?", 1)[0]
        start = ROOT if rel.startswith("/") else base
    dest = (start / unquote(rel).lstrip("/")).resolve()
    if dest != ROOT and ROOT not in dest.parents:
        return kind, "points outside the repository"
    if not dest.exists():
        return kind, f"no such path: {dest.relative_to(ROOT).as_posix()}"
    return kind, None


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("paths", nargs="*", type=Path, help="files or folders to check (default: the whole repository)")
    args = ap.parse_args()

    try:
        files = find_files(args.paths)
    except FileNotFoundError as err:
        print(f"ERROR  no such file or folder: {err}")
        return 1
    counts = {"anchor": 0, "external": 0, "relative": 0, "own": 0}
    broken = unreadable = 0
    for path in files:
        name = path.relative_to(ROOT).as_posix() if ROOT in path.parents else str(path)
        try:
            parts = blocks(path)
        except (OSError, ValueError) as err:   # a file that vanished, bad UTF-8 or bad JSON
            print(f"ERROR  {name}: cannot read ({err})")
            unreadable += 1
            continue
        for where, text in parts:
            for line, target in targets(text):
                kind, problem = check(target, path.parent)
                counts[kind] += 1
                if problem:
                    broken += 1
                    print(f"BROKEN  {name}: {where}{line}: {target}\n        {problem}")

    checked = counts["relative"] + counts["own"]
    print(f"\n{len(files)} files, {checked} links checked "
          f"({counts['relative']} relative, {counts['own']} to this repository on GitHub or Colab), "
          f"{counts['external']} other web links and {counts['anchor']} anchors skipped")
    print(f"{broken} broken, {unreadable} unreadable files" if broken or unreadable else "all links resolve")
    return 1 if broken or unreadable else 0


if __name__ == "__main__":
    sys.exit(main())
