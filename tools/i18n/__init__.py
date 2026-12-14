"""Translated editions (Spanish today): the strings are data, this module only looks them up.

    tools/i18n/<lang>.json        shared strings for one language: the handout labels and the markdown keywords the
                                  handout builder reads, the site's section ids, the playground kit's interface text,
                                  and the words a figure may keep as they are ("ln", "MSE", "nats")
    tools/i18n/epNN_<lang>.json   one episode: every English string that episode's figures print (the handout kit's
                                  figures, captions, procedure and work areas, and the site-only figures), with its
                                  translation; optionally a "figures" block of per-figure overrides
                                  ({"<figure name>": {"<English>": "<translation>"}}), looked up first while that
                                  figure is drawn, for a string that needs another translation in one figure

The figure code is not touched: a figure is drawn in English and its text is swapped afterwards, string by string
(Translator.svg), so the geometry and every number stay exactly the English ones. A string that needs a translation
and has none is reported by name (tools/build_site.py and tools/build_handouts.py fail on it), so a changed English
label can never leave a stale or English label on a translated page. To list what an episode needs:

    python3 tools/i18n/extract.py ep07 es      # prints the episode's table, with "" for each missing string

See tools/i18n/README.md for how to add an episode.
"""
from __future__ import annotations

import contextlib
import contextvars
import copy
import dataclasses
import functools
import html
import json
import re
from pathlib import Path
from types import SimpleNamespace

HERE = Path(__file__).resolve().parent
WORD = re.compile(r"[A-Za-z]{2,}")
TAG = re.compile(r"<[^>]+>")


@functools.cache
def shared(lang: str) -> dict:
    """tools/i18n/<lang>.json, or {} when there is none (English)."""
    p = HERE / f"{lang}.json"
    return json.loads(p.read_text(encoding="utf-8")) if p.exists() else {}


@functools.cache
def _episode_file(key: str, lang: str) -> dict:
    p = HERE / f"{key}_{lang}.json"
    return json.loads(p.read_text(encoding="utf-8")) if p.exists() else {}


def episode(key: str, lang: str) -> dict:
    """The "strings" table of tools/i18n/<key>_<lang>.json ({} when the episode has no file)."""
    return _episode_file(key, lang).get("strings", {})


def figure_overrides(key: str, lang: str) -> dict:
    """The optional "figures" block of tools/i18n/<key>_<lang>.json: {figure name: {English: translation}}."""
    return _episode_file(key, lang).get("figures", {})


def has_episode(key: str, lang: str) -> bool:
    return (HERE / f"{key}_{lang}.json").exists()


def section(lang: str, en_id: str) -> str:
    """The heading id a translated page uses for one of the English sections the figure placement looks for."""
    return shared(lang).get("site_sections", {}).get(en_id, en_id) if lang != "en" else en_id


# The Translator whose figure is being drawn right now (None for English). Figure code that spaces things by the length
# of a label can ask label_len() so a longer translation gets room; with no Translator the answer is len(), so the
# English drawing is the same as before.
_DRAWING: contextvars.ContextVar = contextvars.ContextVar("i18n_drawing", default=None)
# The name of the figure being drawn and translated right now (the kit's FIGURES key, or the site figure's "epNN-..."
# name), so a string can have its own translation in one figure ("figures" block of epNN_<lang>.json).
_SCOPE: contextvars.ContextVar = contextvars.ContextVar("i18n_scope", default=None)


def label_len(name: str) -> int:
    """len(name) in English; in a translated figure, the longer of the English label and its translation."""
    tr = _DRAWING.get()
    if tr is None:
        return len(name)
    return max(len(name), len(tr.lookup(name, name)))


class Translator:
    """English -> lang for one episode (key "ep07"). Calling it on a string returns the translation; a string with an
    English word (two letters or more, not in the language's "keep" list) and no entry is recorded in .missing."""

    def __init__(self, key: str, lang: str):
        self.key, self.lang = key, lang
        self.table = {**shared(lang).get("strings", {}), **episode(key, lang)}
        self.figures = figure_overrides(key, lang)
        self.keep = set(shared(lang).get("keep", []))
        self.missing: list[str] = []

    def needs(self, s: str) -> bool:
        return any(w not in self.keep for w in WORD.findall(TAG.sub("", s)))

    def lookup(self, s: str, default=None):
        """The translation of s: the current figure's own entry first, then the flat table; default when neither."""
        own = self.figures.get(_SCOPE.get()) or {}
        return own[s] if s in own else self.table.get(s, default)

    @contextlib.contextmanager
    def scope(self, name: str | None):
        """While inside, lookups use figure `name`'s overrides first (None: the flat table only)."""
        token = _SCOPE.set(name)
        try:
            yield
        finally:
            _SCOPE.reset(token)

    def __call__(self, s: str) -> str:
        if (t := self.lookup(s)) is not None:
            return t
        if self.needs(s) and s not in self.missing:
            self.missing.append(s)
        return s

    def errors(self) -> list[str]:
        """One line per missing string (empty when the table is complete)."""
        return [f"{self.key} ({self.lang}): no translation for {s!r}; add it to tools/i18n/{self.key}_{self.lang}.json"
                for s in self.missing]

    # ---- a drawn figure
    def svg(self, svg: str, name: str | None = None) -> str:
        """The figure with its aria-label, <title> and every piece of <text> translated. Tags, attributes and numbers
        are kept, so the drawing is the English one with other words on it. name: the figure's name, for its
        overrides (when None, the scope already set, if any)."""
        if name is not None:
            with self.scope(name):
                return self.svg(svg)
        def text_run(m: re.Match) -> str:
            parts = re.split(r"(<[^>]+>)", m.group(2))
            out = [p if (i % 2 or not p.strip()) else html.escape(self(html.unescape(p)), quote=True)
                   for i, p in enumerate(parts)]
            return m.group(1) + "".join(out) + m.group(3)
        svg = re.sub(r'(\saria-label=")([^"]*)(")', lambda m: m.group(1) + html.escape(self(html.unescape(m.group(2))), quote=True) + m.group(3), svg)
        svg = re.sub(r"(<title>)(.*?)(</title>)", lambda m: m.group(1) + html.escape(self(html.unescape(m.group(2))), quote=False) + m.group(3),
                     svg, flags=re.DOTALL)
        return re.sub(r"(<text\b[^>]*>)(.*?)(</text>)", text_run, svg, flags=re.DOTALL)

    def fn(self, fn, name: str | None = None):
        """A figure function (uid -> svg, or (uid, stack) -> svg) whose drawing comes out translated. name: the
        figure's name, so its overrides apply while it is drawn and translated."""
        def drawn(*a, **k):
            token = _DRAWING.set(self)
            try:
                with self.scope(name):
                    svg = fn(*a, **k)
                    return self.svg(svg)
            finally:
                _DRAWING.reset(token)
        return drawn

    # ---- a handout kit (tools/handout-kit/figures/epNN/handout.py)
    def value(self, v):
        """Any kit value with its strings translated: str, list, tuple, dict values and dataclass fields."""
        if isinstance(v, str):
            return self(v)
        if isinstance(v, list):
            return [self.value(x) for x in v]
        if isinstance(v, tuple):
            return tuple(self.value(x) for x in v)
        if dataclasses.is_dataclass(v) and not isinstance(v, type):
            new = copy.copy(v)
            for f in dataclasses.fields(v):
                if f.name in ("figure", "anchor", "width", "height", "name", "size", "space") or f.name.startswith("_"):
                    continue
                setattr(new, f.name, self.value(getattr(v, f.name)))
            return new
        if isinstance(getattr(v, "parts", None), (list, tuple)):   # handout_types.Row (not a dataclass)
            new = copy.copy(v)
            new.parts = self.value(list(v.parts))
            return new
        return v

    def kit(self, kit):
        """The kit as a namespace: the same attributes, with translated figures, captions, procedure and work areas.
        None stays None."""
        if kit is None:
            return None
        ns = SimpleNamespace(**{k: getattr(kit, k) for k in dir(kit) if not k.startswith("__")})
        ns.__file__ = kit.__file__
        ns.FIGURES = {name: self.fn(fn, name) for name, fn in (getattr(kit, "FIGURES", {}) or {}).items()}
        for attr in ("WORKSHEET", "SUMMARY", "PROCEDURE", "EPISODE_MAP"):
            if getattr(kit, attr, None) is not None:
                setattr(ns, attr, self.value(getattr(kit, attr)))
        if getattr(kit, "WORKSPACE", None) is not None:
            ns.WORKSPACE = {n: self.value(spec) for n, spec in kit.WORKSPACE.items()}
        return ns
