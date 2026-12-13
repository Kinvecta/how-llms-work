"""Line icons for the handouts: 24x24, drawn with currentColor so CSS sets their colour.

Kept as plain SVG path data (no icon font, no external request). Use icon("name", cls) in the templates.
"""
from __future__ import annotations

_DOT = '<circle cx="{x}" cy="{y}" r="{r}" fill="currentColor" stroke="none"/>'

ICONS = {
    "video": '<rect x="2.5" y="5" width="19" height="14" rx="4"/><path d="M10 9.2l5 2.8-5 2.8z" fill="currentColor"/>',
    "predict": '<circle cx="12" cy="12" r="9.5"/><path d="M9.3 9.4a2.8 2.8 0 0 1 5.4 1c0 1.9-2.7 2.3-2.7 4.1"/>'
               + _DOT.format(x=12, y=17.6, r=1),
    "pencil": '<path d="M4 20l1.2-4.8L16 4.4l3.6 3.6L8.8 18.8z"/><path d="M13.8 6.6l3.6 3.6"/>',
    "hint": '<path d="M9.2 18h5.6M10.2 21h3.6"/><path d="M12 3a6 6 0 0 0-3.6 10.8c.7.6 1.1 1.3 1.1 2.2h5c0-.9.4-1.6 '
            '1.1-2.2A6 6 0 0 0 12 3z"/>',
    "play": '<rect x="2" y="7" width="20" height="11" rx="5.5"/><path d="M7.5 10.3v4.4M5.3 12.5h4.4"/>'
            + _DOT.format(x=15.5, y=11.3, r=1.2) + _DOT.format(x=18.2, y=13.9, r=1.2),
    "check": '<circle cx="12" cy="12" r="9.5"/><path d="M7.6 12.4l3 3 5.8-6.4"/>',
    "code": '<path d="M8 7l-5 5 5 5M16 7l5 5-5 5M13.6 4.5l-3.2 15"/>',
    "clock": '<circle cx="12" cy="12" r="9.5"/><path d="M12 7v5.2l3.4 2"/>',
    "list": '<path d="M9 6.5h11M9 12h11M9 17.5h11"/>' + _DOT.format(x=4.6, y=6.5, r=1.3)
            + _DOT.format(x=4.6, y=12, r=1.3) + _DOT.format(x=4.6, y=17.5, r=1.3),
    "page": '<path d="M6 2.5h8l4 4v15H6z"/><path d="M14 2.5v4h4M9 12h6M9 16h6"/>',
    "warning": '<path d="M12 3.2l9.6 17H2.4z"/><path d="M12 10v4.8"/>' + _DOT.format(x=12, y=17.5, r=1),
    "arrow": '<path d="M4.5 12h15M13.5 6l6 6-6 6"/>',
    "tag": '<path d="M3 12.2V3.5h8.7l9.3 9.3-8.7 8.7z"/>' + _DOT.format(x=7.6, y=8, r=1.5),
    "rules": '<rect x="3.5" y="3.5" width="17" height="17" rx="3"/><path d="M7.5 9h9M7.5 12h9M7.5 15h5"/>',
    "steps": '<path d="M10 6.5h10M10 12h10M10 17.5h10"/><path d="M4.2 5.4l1.3-.9v4M4 11.2a1.3 1.3 0 0 1 2.4.7c0 '
             '1-2.4 1.6-2.4 2.6h2.6M4 16.4h2.4l-1.2 1.4a1.2 1.2 0 1 1-1.2 1.6"/>',
    "idea": '<path d="M12 2.8v2.4M4.2 6.2l1.7 1.7M19.8 6.2l-1.7 1.7M2.8 13.5h2.4M18.8 13.5h2.4"/>'
            '<path d="M8 17.5a5 5 0 1 1 8 0z"/><path d="M8.5 20.5h7"/>',
    "flow": '<circle cx="5" cy="12" r="2.5"/><circle cx="19" cy="12" r="2.5"/><path d="M7.5 12h6.5M11.5 9l2.8 3-2.8 3"/>',
    "loop": '<path d="M20 11a8 8 0 1 0-2.3 5.7"/><path d="M20 4.5V11h-6.5"/>',
    "star": '<path d="M12 3.2l2.7 5.6 6.1.8-4.5 4.2 1.1 6-5.4-2.9-5.4 2.9 1.1-6-4.5-4.2 6.1-.8z"/>',
    "user": '<circle cx="12" cy="8" r="4"/><path d="M4 21a8 8 0 0 1 16 0"/>',
}


def icon(name: str, cls: str = "ic") -> str:
    """Inline SVG icon; decorative (aria-hidden), the text next to it carries the meaning."""
    return (f'<svg class="{cls}" viewBox="0 0 24 24" aria-hidden="true" fill="none" stroke="currentColor" '
            f'stroke-width="1.9" stroke-linecap="round" stroke-linejoin="round">{ICONS[name]}</svg>')
