"""Check the course-wide source registry (docs/sources.md) against every file that cites a source.

Checks, with no network needed:
  * every ID in the registry is unique, is written S<number>, and has a well-formed https link;
  * no two IDs share a link (one source, one ID), and no retired ID is also in use;
  * every ID cited in any markdown file (research briefs, READMEs, summaries, worksheets,
    transcripts, the glossary, ...) exists in docs/sources.md;
  * every entry in docs/sources.md is cited somewhere, and its "Cited in" column names exactly
    the episodes whose research brief mentions it;
  * a translated copy of the registry (es/fuentes.md, named in tools/i18n/es.json "docs_pages") lists exactly the same
    IDs, in the same order, with the same source text and link cells, and the same retired IDs; only the prose, the
    headings and the "Kind and note" and "Cited in" columns are translated. Its IDs do not count as citations;
  * every research brief (and its Spanish edition, es/Episodio NN - .../research-brief.md, whose table sits under
    "## Fuentes (en inglés)" and stays in English) has a Sources table in the one course format
    (| ID | Citation and link | Used for |), each row's link is the registry link for that ID,
    and every ID the brief mentions in its text is in its own table.

With --online it also fetches every registry link (a few sites refuse automated requests and
answer 403 or 429; those are reported as "blocked to bots", not as errors, and need a human check).

Usage:
    python3 tools/check_sources.py            # offline checks (use this in CI)
    python3 tools/check_sources.py --online   # also fetch the links

Exit code: 0 if every check passes, 1 otherwise. Standard library only.
"""
from __future__ import annotations

import argparse
import json
import re
import sys
import urllib.error
import urllib.request
from pathlib import Path
from urllib.parse import urlsplit

ROOT = Path(__file__).resolve().parent.parent
REGISTRY = ROOT / "docs" / "sources.md"
REGISTRY_REL = "docs/sources.md"


def translated_registries() -> list[Path]:
    """The translations of docs/sources.md, from tools/i18n/<lang>.json "docs_pages" (es/fuentes.md)."""
    out = []
    for f in sorted((ROOT / "tools" / "i18n").glob("*.json")):
        if "_" in f.stem:            # epNN_es.json, review-part-1_es.json: figure strings
            continue
        target = json.loads(f.read_text(encoding="utf-8")).get("docs_pages", {}).get(REGISTRY_REL)
        if target and (ROOT / target).exists():
            out.append(ROOT / target)
    return out


def all_tables(lines: list[str]) -> list[list[str]]:
    """Each markdown table of a file, as its lines, in order."""
    tables, cur = [], []
    for x in lines + [""]:
        if x.startswith("|"):
            cur.append(x)
        elif cur:
            tables.append(cur)
            cur = []
    return tables
SKIP_DIRS = {".git", ".venv", "venv", "node_modules", "__pycache__", ".ipynb_checkpoints", ".cache"}
ID_RE = re.compile(r"\bS(\d{1,3})\b")
BRIEF_HEADER = ["ID", "Citation and link", "Used for"]
LINK_IN_CELL = re.compile(r"\]\(\s*(<[^>]*>|[^\s)]*(?:\([^\s)]*\)[^\s)]*)*)\s*\)")
BARE_URL = re.compile(r"https?://[^\s|<>\"]+")
# Sites that answer automated requests with 403/429 although the page is fine for people.
BOT_BLOCKED = ("pnas.org", "doi.org", "microsoft.com", "ibm.com", "youtube.com", "openai.com")
UA = "Mozilla/5.0 (compatible; kinvecta-check-sources/1.0)"


def cells(line: str) -> list[str]:
    parts = line.strip().strip("|").split("|")
    # a literal "\|" inside a cell is not a separator
    out, cur = [], ""
    for p in parts:
        if cur:
            cur += "|" + p
        else:
            cur = p
        if cur.endswith("\\"):
            continue
        out.append(cur.strip())
        cur = ""
    return out


def section(lines: list[str], title: str) -> list[str]:
    """The lines under '## title' up to the next '## ' heading."""
    start = next((k for k, x in enumerate(lines) if x.strip() == f"## {title}"), None)
    if start is None:
        return []
    end = next((k for k in range(start + 1, len(lines)) if lines[k].startswith("## ")), len(lines))
    return lines[start + 1:end]


def table_rows(block: list[str]) -> tuple[list[str], list[list[str]]]:
    header, rows = [], []
    for x in block:
        if not x.startswith("|"):
            continue
        c = cells(x)
        if not header:
            header = c
        elif set("".join(c)) <= set("-: "):
            continue
        else:
            rows.append(c)
    return header, rows


def link_of(cell: str) -> str | None:
    m = LINK_IN_CELL.search(cell)
    if m:
        return m.group(1).strip("<>")
    m = BARE_URL.search(cell)
    return m.group(0).rstrip(".,;") if m else None


def norm(url: str) -> str:
    return url.replace("(", "%28").replace(")", "%29").rstrip("/")


def markdown_files() -> list[Path]:
    files = []
    for p in ROOT.rglob("*.md"):
        rel = p.relative_to(ROOT)
        if SKIP_DIRS.intersection(rel.parts[:-1]) or p == REGISTRY or p in translated_registries():
            continue
        files.append(p)
    return sorted(files)


def episode_of(p: Path) -> int | None:
    m = re.match(r"(?:Episode|Episodio) (\d\d) - ", p.parent.name)
    return int(m.group(1)) if m and p.name == "research-brief.md" else None


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--online", action="store_true", help="also fetch every registry link")
    args = ap.parse_args()
    errors: list[str] = []
    notes: list[str] = []

    if not REGISTRY.exists():
        print(f"missing {REGISTRY.relative_to(ROOT)}")
        return 1
    lines = REGISTRY.read_text(encoding="utf-8").splitlines()

    # ---- the registry ----
    header, rows = table_rows(section(lines, "All sources"))
    want = ["ID", "Source", "Link", "Kind and note", "Cited in"]
    if header != want:
        errors.append(f"docs/sources.md: the 'All sources' table header must be {want}, found {header}")
    registry: dict[str, dict] = {}
    for c in rows:
        if len(c) != len(want):
            errors.append(f"docs/sources.md: a row has {len(c)} cells, expected {len(want)}: {c[0] if c else '?'}")
            continue
        sid, source, link_cell, _kind, cited_in = c
        if not re.fullmatch(r"S\d{1,3}", sid):
            errors.append(f"docs/sources.md: bad ID {sid!r} (write S followed by a number)")
            continue
        if sid in registry:
            errors.append(f"docs/sources.md: ID {sid} appears twice")
            continue
        url = link_of(link_cell)
        if not url or not re.fullmatch(r"https://[^\s]+", url) or not urlsplit(url).netloc:
            errors.append(f"docs/sources.md: {sid} has no well-formed https link ({link_cell!r})")
            url = url or ""
        if not source:
            errors.append(f"docs/sources.md: {sid} has no source text")
        eps = {int(n) for n in re.findall(r"\d+", cited_in)} if cited_in.startswith("Ep") else None
        if eps is None:
            errors.append(f"docs/sources.md: {sid} 'Cited in' must look like 'Ep 1, 4'")
            eps = set()
        registry[sid] = {"url": url, "eps": eps}
    by_url: dict[str, list[str]] = {}
    for sid, r in registry.items():
        by_url.setdefault(norm(r["url"]), []).append(sid)
    for url, sids in by_url.items():
        if len(sids) > 1:
            errors.append(f"docs/sources.md: {', '.join(sids)} share one link ({url}): one source needs one ID")

    _h, retired_rows = table_rows(section(lines, "Retired IDs"))
    retired = {c[0] for c in retired_rows if c and re.fullmatch(r"S\d{1,3}", c[0])}
    for sid in sorted(retired & set(registry)):
        errors.append(f"docs/sources.md: {sid} is both retired and in the registry")

    # ---- a translated copy of the registry: same IDs, citations and links, in the same order ----
    en_rows = {c[0]: c for c in rows if len(c) == len(want)}
    for copy in translated_registries():
        rel = copy.relative_to(ROOT)
        tables = [table_rows(t) for t in all_tables(copy.read_text(encoding="utf-8").splitlines())]
        if len(tables) < 2:
            errors.append(f"{rel}: expected the sources table and the retired-IDs table")
            continue
        (_th, trows), (_rh, rrows) = tables[0], tables[1]
        if [c[0] for c in trows] != [c[0] for c in rows]:
            errors.append(f"{rel}: its IDs are not the IDs of docs/sources.md, in the same order")
        for c in trows:
            en = en_rows.get(c[0])
            if en is None or len(c) != len(want):
                continue
            if c[1] != en[1] or c[2] != en[2]:
                errors.append(f"{rel}: {c[0]}: the source and link cells must be exactly those of docs/sources.md")
            if sorted(int(n) for n in re.findall(r"\d+", c[4])) != sorted(registry[c[0]]["eps"]):
                errors.append(f"{rel}: {c[0]}: 'Cited in' names other episodes than docs/sources.md")
        if {c[0] for c in rrows if c} != retired:
            errors.append(f"{rel}: its retired IDs are not those of docs/sources.md")

    # ---- every file that cites an ID ----
    used_in_brief: dict[str, set[int]] = {}
    used_anywhere: set[str] = set()
    for p in markdown_files():
        text = p.read_text(encoding="utf-8")
        rel = p.relative_to(ROOT)
        ep = episode_of(p)
        found = {f"S{n}" for n in ID_RE.findall(text)}
        for sid in sorted(found):
            if sid in retired:
                errors.append(f"{rel}: cites retired ID {sid}")
            elif sid not in registry:
                errors.append(f"{rel}: cites {sid}, which is not in docs/sources.md")
            else:
                used_anywhere.add(sid)
                if ep is not None:
                    used_in_brief.setdefault(sid, set()).add(ep)

        if ep is None:
            continue
        # ---- the brief's own Sources table ----
        blines = text.splitlines()
        th, trows = table_rows(section(blines, "Sources") or section(blines, "Fuentes (en inglés)"))
        if th != BRIEF_HEADER:
            errors.append(f"{rel}: the Sources table header must be {BRIEF_HEADER}, found {th}")
            continue
        listed: set[str] = set()
        for c in trows:
            if len(c) != 3:
                errors.append(f"{rel}: a Sources row has {len(c)} cells, expected 3: {c[0] if c else '?'}")
                continue
            sid = c[0]
            if sid in listed:
                errors.append(f"{rel}: {sid} is listed twice in its Sources table")
            listed.add(sid)
            if sid not in registry:
                continue  # already reported above
            url = link_of(c[1])
            if not url or norm(url) != norm(registry[sid]["url"]):
                errors.append(f"{rel}: {sid} links to {url!r}, the registry link is {registry[sid]['url']!r}")
        for sid in sorted(found - listed):
            if sid in registry:
                errors.append(f"{rel}: mentions {sid} but does not list it in its Sources table")

    # ---- the registry against the use ----
    for sid, r in sorted(registry.items(), key=lambda kv: int(kv[0][1:])):
        if sid not in used_anywhere:
            errors.append(f"docs/sources.md: {sid} is not cited anywhere (remove it, or retire it)")
            continue
        actual = used_in_brief.get(sid, set())
        if actual != r["eps"]:
            errors.append(f"docs/sources.md: {sid} 'Cited in' says Ep {sorted(r['eps'])}, the briefs say Ep {sorted(actual)}")

    # ---- links ----
    if args.online:
        for sid, r in sorted(registry.items(), key=lambda kv: int(kv[0][1:])):
            url = r["url"]
            if not url:
                continue
            status = fetch_status(url)
            host = urlsplit(url).netloc
            if status is not None and 200 <= status < 400:
                continue
            if status in (403, 429) or (status is None and any(h in host for h in BOT_BLOCKED)):
                notes.append(f"{sid}: HTTP {status} from {host}: blocked to bots, check by hand ({url})")
            else:
                errors.append(f"{sid}: link does not load (status {status}): {url}")

    for n in notes:
        print("note:", n)
    for e in errors:
        print("error:", e)
    print(f"{len(registry)} sources, {len(retired)} retired IDs, {len(errors)} errors" + (" (online)" if args.online else ""))
    return 1 if errors else 0


def fetch_status(url: str) -> int | None:
    for method in ("HEAD", "GET"):
        req = urllib.request.Request(url, method=method, headers={"User-Agent": UA, "Accept": "*/*"})
        try:
            with urllib.request.urlopen(req, timeout=30) as resp:
                return resp.status
        except urllib.error.HTTPError as e:
            if method == "HEAD" and e.code in (400, 403, 405, 501):
                continue
            return e.code
        except Exception:  # noqa: BLE001  (any network failure counts as unreachable)
            if method == "HEAD":
                continue
            return None
    return None


if __name__ == "__main__":
    sys.exit(main())
