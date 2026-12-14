"""Redesign ONLY the Commit Pulse cards, inspired by the old pulse section.

Owner brief 2026-12-14: do not touch the current design anywhere else.
Look at the old build's Commit Pulse section (dot-graph pulse cards,
pre-redesign commit 3f0d880) as inspiration, and build a similar pulse
motif into the current cards (same canvases, panels, fonts, texts, links).

For each assets/profile-now/pulse-*.svg this tool removes the faint
line-art decoration and inserts a dot-pulse graph (stacked dots per
column, like the old commit-graph pulse cards) in the same accent
colour and card geometry. All text/title/desc/rect markup is preserved
byte-for-byte. Idempotent: re-running replaces the previous dot group.

Usage:  python tools/commit_pulse.py
"""
from __future__ import annotations

import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
NOW = ROOT / "assets" / "profile-now"
ACCENT = "#9A8ECD"

# column heights per card (desktop 8 cols, mobile uses first 4)
PATTERNS = {
    "pulse-compass": [2, 3, 2, 4, 3, 5, 3, 2],
    "pulse-code": [3, 2, 4, 3, 5, 4, 3, 4],
    "pulse-psyche": [2, 4, 3, 3, 5, 2, 4, 3],
    "pulse-profile": [3, 3, 4, 5, 2, 4, 3, 3],
}

GROUP_RE = re.compile(r"<!-- commit-pulse dots -->.*?<!-- /commit-pulse dots -->", re.S)
DECOR_RE = re.compile(
    r'\s*<path d="M356 48[^>]*/>\s*<circle[^>]*/>\s*<circle[^>]*/>'
    r'|\s*<path d="M164 21[^>]*/>\s*<circle[^>]*/>\s*<circle[^>]*/>'
)


def dots_group(pattern: list[int], mobile: bool) -> str:
    if mobile:
        x0, dx, base_y, dy, r = 160, 11, 67, 9, 2.2
        cols = pattern[:4]
        line = f'<path d="M156 {base_y}h46" stroke="{ACCENT}" stroke-opacity=".30" stroke-width="1"/>'
    else:
        x0, dx, base_y, dy, r = 350, 16, 63, 11, 2.6
        cols = pattern
        line = f'<path d="M346 {base_y}h124" stroke="{ACCENT}" stroke-opacity=".30" stroke-width="1"/>'
    dots = [line]
    for i, h in enumerate(cols):
        cx = x0 + i * dx
        for lvl in range(1, h + 1):
            op = round(0.30 + 0.70 * lvl / h, 2)
            dots.append(f'<circle cx="{cx}" cy="{base_y - (lvl - 1) * dy}" r="{r}" fill="{ACCENT}" opacity="{op}"/>')
    return "<!-- commit-pulse dots -->\n  " + "\n  ".join(dots) + "\n  <!-- /commit-pulse dots -->"


def process(path: Path, pattern: list[int], mobile: bool) -> bool:
    text = path.read_text(encoding="utf-8")
    original = text
    text = GROUP_RE.sub("", text)
    text, n = DECOR_RE.subn("", text)
    if n == 0 and "<!-- commit-pulse dots -->" not in original:
        print(f"SKIP {path.name}: decorative line-art not found")
        return False
    group = dots_group(pattern, mobile)
    if "</svg>" not in text:
        print(f"SKIP {path.name}: no closing svg")
        return False
    text = text.replace("</svg>", f"  {group}\n</svg>")
    path.write_text(text, encoding="utf-8")
    print(f"updated {path.name}")
    return text != original


def main() -> None:
    changed = 0
    for stem, pattern in PATTERNS.items():
        changed += process(NOW / f"{stem}.svg", pattern, mobile=False)
        changed += process(NOW / f"{stem}-mobile.svg", pattern, mobile=True)
    print(f"done: {changed}/8 pulse cards updated; texts, panels, geometry unchanged")


if __name__ == "__main__":
    main()
