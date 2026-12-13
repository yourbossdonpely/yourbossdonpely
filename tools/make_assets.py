"""Generate gold-on-black profile assets for Don PELY's README.

Usage:  python tools/make_assets.py
Output: assets/*.svg (hero, headings, social/manifesto/project/release cards)

Design language mirrors the BunsDev profile structure (hero banner, heading
banners, social grid, manifesto, project bento, pulse stats, release cards)
with original Don PELY branding. All facts embedded here were verified from
the GitHub API (gh) and dev.to in Dec 2026.
"""
from __future__ import annotations

import html
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
ASSETS = ROOT / "assets"
HEADINGS = ASSETS / "headings"
CARDS = ASSETS / "cards"

BG = "#0B0B0D"
PANEL = "#131316"
GOLD = "#D4AF37"
GOLD_BRIGHT = "#F2CE5F"
TEXT = "#F5F5F5"
MUTED = "#9A9AA3"
BORDER = "#2A2A30"
SANS = "'Segoe UI', Verdana, Arial, sans-serif"
MONO = "Consolas, 'Courier New', monospace"


def esc(s: str) -> str:
    return html.escape(s, quote=True)


def heading_svg(kicker: str, title: str) -> str:
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="1200" height="96" viewBox="0 0 1200 96" role="img">
  <rect width="1200" height="96" rx="14" fill="{BG}"/>
  <rect x="0" y="0" width="6" height="96" rx="3" fill="{GOLD}"/>
  <text x="34" y="34" font-family="{MONO}" font-size="20" letter-spacing="4" fill="{GOLD}">// {esc(kicker)}</text>
  <text x="32" y="76" font-family="{SANS}" font-size="40" font-weight="700" fill="{TEXT}">{esc(title)}</text>
</svg>
"""


def hero_svg() -> str:
    rows = [
        ("repos", "14", "public repos"),
        ("apps", "8", "shipped desktop apps"),
        ("platforms", "3", "Win / macOS / Linux"),
    ]
    stats = []
    x = 60
    for key, big, small in rows:
        stats.append(
            f'<text x="{x}" y="300" font-family="{MONO}" font-size="18" fill="{GOLD}">{key}</text>'
            f'<text x="{x}" y="338" font-family="{SANS}" font-size="34" font-weight="700" fill="{TEXT}">{big}</text>'
            f'<text x="{x + 62}" y="338" font-family="{SANS}" font-size="20" fill="{MUTED}">{esc(small)}</text>'
        )
        x += 380
    stats_svg = "\n    ".join(stats)
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="1200" height="380" viewBox="0 0 1200 380" role="img">
  <defs>
    <linearGradient id="goldfade" x1="0" y1="0" x2="1" y2="0">
      <stop offset="0" stop-color="{GOLD}"/>
      <stop offset="1" stop-color="{GOLD}" stop-opacity="0"/>
    </linearGradient>
  </defs>
  <rect width="1200" height="380" rx="18" fill="{BG}"/>
  <rect x="0" y="0" width="1200" height="6" fill="{GOLD}"/>
  <rect x="0" y="374" width="1200" height="6" fill="{GOLD}"/>
  <circle cx="60" cy="52" r="9" fill="#FF5F57"/>
  <circle cx="88" cy="52" r="9" fill="#FEBC2E"/>
  <circle cx="116" cy="52" r="9" fill="#28C840"/>
  <text x="150" y="60" font-family="{MONO}" font-size="20" fill="{MUTED}">donpely — portfolio</text>
  <text x="56" y="160" font-family="{MONO}" font-size="26" fill="{GOLD}">$ whoami</text>
  <text x="56" y="228" font-family="{SANS}" font-size="72" font-weight="800" fill="{TEXT}">DON PELY</text>
  <text x="58" y="266" font-family="{SANS}" font-size="26" fill="{GOLD_BRIGHT}">Full-Stack Software Engineer</text>
  <rect x="60" y="282" width="1080" height="2" fill="url(#goldfade)" opacity="0.6"/>
  {stats_svg}
</svg>
"""


def social_card_svg(badge: str, name: str, handle: str) -> str:
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="588" height="170" viewBox="0 0 588 170" role="img">
  <rect width="588" height="170" rx="16" fill="{PANEL}" stroke="{BORDER}" stroke-width="2"/>
  <rect x="28" y="42" width="86" height="86" rx="14" fill="{GOLD}"/>
  <text x="71" y="98" font-family="{MONO}" font-size="34" font-weight="700" text-anchor="middle" fill="{BG}">{esc(badge)}</text>
  <text x="140" y="80" font-family="{SANS}" font-size="34" font-weight="700" fill="{TEXT}">{esc(name)}</text>
  <text x="140" y="116" font-family="{MONO}" font-size="21" fill="{GOLD}">{esc(handle)}</text>
</svg>
"""


def manifesto_svg(lines: list[str]) -> str:
    body = "\n  ".join(
        f'<text x="60" y="{y}" font-family="{SANS}" font-size="27" fill="{TEXT}">{esc(t)}</text>'
        for y, t in zip(range(84, 84 + 44 * len(lines), 44), lines)
    )
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="1200" height="280" viewBox="0 0 1200 280" role="img">
  <rect width="1200" height="280" rx="18" fill="{PANEL}" stroke="{GOLD}" stroke-width="2"/>
  <text x="56" y="48" font-family="{MONO}" font-size="20" letter-spacing="3" fill="{GOLD}">MANIFESTO</text>
  {body}
</svg>
"""


def project_card_svg(name: str, line1: str, line2: str, lang: str, version: str) -> str:
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="588" height="216" viewBox="0 0 588 216" role="img">
  <rect width="588" height="216" rx="16" fill="{PANEL}" stroke="{BORDER}" stroke-width="2"/>
  <rect x="0" y="0" width="588" height="8" rx="4" fill="{GOLD}"/>
  <text x="30" y="62" font-family="{SANS}" font-size="32" font-weight="700" fill="{GOLD_BRIGHT}">{esc(name)}</text>
  <text x="30" y="104" font-family="{SANS}" font-size="22" fill="{TEXT}">{esc(line1)}</text>
  <text x="30" y="136" font-family="{SANS}" font-size="22" fill="{TEXT}">{esc(line2)}</text>
  <circle cx="40" cy="178" r="8" fill="{GOLD}"/>
  <text x="58" y="186" font-family="{MONO}" font-size="20" fill="{MUTED}">{esc(lang)}</text>
  <text x="558" y="186" font-family="{MONO}" font-size="20" text-anchor="end" fill="{GOLD}">{esc(version)}</text>
</svg>
"""


def release_card_svg(name: str, version: str, status: str, date: str) -> str:
    color = GOLD if status == "stable" else "#7DD3FC"
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="588" height="150" viewBox="0 0 588 150" role="img">
  <rect width="588" height="150" rx="16" fill="{PANEL}" stroke="{BORDER}" stroke-width="2"/>
  <text x="30" y="56" font-family="{SANS}" font-size="28" font-weight="700" fill="{TEXT}">{esc(name)}</text>
  <rect x="30" y="78" width="{len(version) * 15 + 28}" height="40" rx="10" fill="{GOLD}"/>
  <text x="44" y="107" font-family="{MONO}" font-size="22" font-weight="700" fill="{BG}">{esc(version)}</text>
  <text x="558" y="107" font-family="{MONO}" font-size="20" text-anchor="end" fill="{color}">{esc(status)} · {esc(date)}</text>
</svg>
"""


HEADINGS_DATA = [
    ("find me", "Find Me", "social.svg"),
    ("why i build", "Why I Build", "note.svg"),
    ("latest obsessions", "Latest Obsessions", "projects.svg"),
    ("stack & tools", "Stack & Tools", "stack.svg"),
    ("commit pulse", "Commit Pulse", "pulse.svg"),
    ("latest releases", "Latest Releases", "releases.svg"),
]

SOCIALS = [
    ("IG", "Instagram", "@yourbossdonpely", "social-instagram.svg"),
    ("X", "X / Twitter", "@YourBossDonPely", "social-x.svg"),
    ("DEV", "DEV Community", "@yourbossdonpely", "social-dev.svg"),
    ("GH", "GitHub", "@yourbossdonpely", "social-github.svg"),
]

MANIFESTO = [
    "I build software people can keep: native, offline-first",
    "desktop apps, privacy-respecting tools, and e-commerce",
    "stores engineered to sell. No bloat, no dark patterns —",
    "just fast tools that do the job and look like gold doing it.",
]

PROJECTS = [
    ("MuseCodeIcon", "Desktop GUI for Meta's Muse Code CLI:", "threads, approvals, diffs, skills, MCP.", "TypeScript", "v5.5.3", "project-musecodeicon.svg"),
    ("Driver Radar", "Windows driver scanner verified against", "the Microsoft Update Catalog.", "JavaScript", "v2.1.4", "project-driver-radar.svg"),
    ("ISDM", "Segmented, resumable download manager.", "Fast, gold, and relentless.", "Kotlin", "v10.2.0", "project-isdm.svg"),
    ("TaskManagerOG", "Native, privacy-first system monitor for", "Windows, macOS and Linux.", "C++", "v0.3.2", "project-tmog.svg"),
    ("SkillGet", "56,000+ open-source agent skills harvested", "into local SKILL.md folders.", "Python", "v0.5.0", "project-skillget.svg"),
    ("OS Cleaner", "Cross-platform system cleaner and disk", "analyzer. Tauri 2 + React.", "Tauri", "v0.13.1", "project-oscleaner.svg"),
]

RELEASES = [
    ("MuseCodeIcon", "v5.5.3", "stable", "Dec 13", "release-musecodeicon.svg"),
    ("ISDM", "v10.2.0", "stable", "Dec 12", "release-isdm.svg"),
    ("DriverRadar", "v2.1.4", "stable", "Dec 10", "release-driver-radar.svg"),
    ("TaskManagerOG", "v0.3.2", "pre-release", "Dec 12", "release-tmog.svg"),
]


def main() -> None:
    HEADINGS.mkdir(parents=True, exist_ok=True)
    CARDS.mkdir(parents=True, exist_ok=True)
    (ASSETS / "hero.svg").write_text(hero_svg(), encoding="utf-8")
    for kicker, title, fname in HEADINGS_DATA:
        (HEADINGS / fname).write_text(heading_svg(kicker, title), encoding="utf-8")
    for badge, name, handle, fname in SOCIALS:
        (CARDS / fname).write_text(social_card_svg(badge, name, handle), encoding="utf-8")
    (CARDS / "manifesto.svg").write_text(manifesto_svg(MANIFESTO), encoding="utf-8")
    for name, l1, l2, lang, ver, fname in PROJECTS:
        (CARDS / fname).write_text(project_card_svg(name, l1, l2, lang, ver), encoding="utf-8")
    for name, ver, status, date, fname in RELEASES:
        (CARDS / fname).write_text(release_card_svg(name, ver, status, date), encoding="utf-8")
    count = 1 + len(HEADINGS_DATA) + len(SOCIALS) + 1 + len(PROJECTS) + len(RELEASES)
    print(f"wrote {count} assets to {ASSETS}")


if __name__ == "__main__":
    main()
