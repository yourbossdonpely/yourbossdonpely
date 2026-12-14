"""Generate gold-on-black profile assets for Don PELY's README.

Usage:  python tools/make_assets.py
Output: assets/*.svg (animated hero + static fallback, headings,
social/manifesto/project/news/release cards, each with a mobile variant)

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


def mobile_name(fname: str) -> str:
    return fname.replace(".svg", "-mobile.svg")


def hero_animated_svg() -> str:
    """Hero with SMIL typing reveals, blinking cursor and shimmer sweep.

    All content is visible in the base state, so viewers without SMIL
    support still see the full banner; animations only enhance it.
    """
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
    <clipPath id="type1"><rect x="56" y="128" width="1144" height="44"><animate attributeName="width" values="0;0;1144" keyTimes="0;0.08;0.3" dur="2.6s" begin="0s" fill="freeze"/></rect></clipPath>
    <clipPath id="type2"><rect x="56" y="162" width="1144" height="76"><animate attributeName="width" values="0;0;1144" keyTimes="0;0.3;0.55" dur="2.6s" begin="0s" fill="freeze"/></rect></clipPath>
    <clipPath id="type3"><rect x="58" y="234" width="1142" height="44"><animate attributeName="width" values="0;0;1142" keyTimes="0;0.55;0.8" dur="2.6s" begin="0s" fill="freeze"/></rect></clipPath>
  </defs>
  <rect width="1200" height="380" rx="18" fill="{BG}"/>
  <rect x="0" y="0" width="1200" height="6" fill="{GOLD}"/>
  <rect x="0" y="374" width="1200" height="6" fill="{GOLD}"/>
  <circle cx="60" cy="52" r="9" fill="#FF5F57"/>
  <circle cx="88" cy="52" r="9" fill="#FEBC2E"/>
  <circle cx="116" cy="52" r="9" fill="#28C840"/>
  <text x="150" y="60" font-family="{MONO}" font-size="20" fill="{MUTED}">donpely — portfolio</text>
  <g clip-path="url(#type1)"><text x="56" y="160" font-family="{MONO}" font-size="26" fill="{GOLD}">$ whoami</text></g>
  <rect x="192" y="132" width="14" height="30" fill="{GOLD}"><animate attributeName="opacity" values="1;1;0;0;1" keyTimes="0;0.45;0.5;0.95;1" dur="1.1s" repeatCount="indefinite"/></rect>
  <g clip-path="url(#type2)"><text x="56" y="228" font-family="{SANS}" font-size="72" font-weight="800" fill="{TEXT}">DON PELY</text></g>
  <g clip-path="url(#type3)"><text x="58" y="266" font-family="{SANS}" font-size="26" fill="{GOLD_BRIGHT}">Full-Stack Software Engineer</text></g>
  <rect x="60" y="282" width="1080" height="2" fill="url(#goldfade)" opacity="0.6"/>
  <rect x="60" y="282" width="120" height="2" fill="{GOLD_BRIGHT}"><animateTransform attributeName="transform" type="translate" values="0 0;960 0;0 0" keyTimes="0;0.5;1" dur="4s" repeatCount="indefinite"/></rect>
  {stats_svg}
</svg>
"""


def news_card_svg(repo: str, date: str, msg: str) -> str:
    """Full-width field-note card. Keep msg under ~80 chars."""
    chip_w = len(repo) * 14 + 30
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="1200" height="150" viewBox="0 0 1200 150" role="img">
  <rect width="1200" height="150" rx="16" fill="{PANEL}" stroke="{BORDER}" stroke-width="2"/>
  <rect x="0" y="0" width="8" height="150" rx="4" fill="{GOLD}"/>
  <rect x="36" y="28" width="{chip_w}" height="38" rx="10" fill="{GOLD}"/>
  <text x="51" y="55" font-family="{MONO}" font-size="22" font-weight="700" fill="{BG}">{esc(repo)}</text>
  <text x="{36 + chip_w + 16}" y="55" font-family="{MONO}" font-size="22" fill="{MUTED}">{esc(date)}</text>
  <text x="36" y="114" font-family="{SANS}" font-size="26" fill="{TEXT}">{esc(msg)}</text>
</svg>
"""


def news_card_mobile_svg(repo: str, date: str, m1: str, m2: str) -> str:
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="600" height="200" viewBox="0 0 600 200" role="img">
  <rect width="600" height="200" rx="16" fill="{PANEL}" stroke="{BORDER}" stroke-width="2"/>
  <rect x="0" y="0" width="8" height="200" rx="4" fill="{GOLD}"/>
  <text x="32" y="52" font-family="{MONO}" font-size="24" font-weight="700" fill="{GOLD}">{esc(repo)}</text>
  <text x="568" y="52" font-family="{MONO}" font-size="22" text-anchor="end" fill="{MUTED}">{esc(date)}</text>
  <text x="32" y="104" font-family="{SANS}" font-size="24" fill="{TEXT}">{esc(m1)}</text>
  <text x="32" y="142" font-family="{SANS}" font-size="24" fill="{TEXT}">{esc(m2)}</text>
</svg>
"""


def heading_mobile_svg(kicker: str, title: str) -> str:
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="600" height="96" viewBox="0 0 600 96" role="img">
  <rect width="600" height="96" rx="14" fill="{BG}"/>
  <rect x="0" y="0" width="6" height="96" rx="3" fill="{GOLD}"/>
  <text x="30" y="32" font-family="{MONO}" font-size="16" letter-spacing="3" fill="{GOLD}">// {esc(kicker)}</text>
  <text x="28" y="72" font-family="{SANS}" font-size="32" font-weight="700" fill="{TEXT}">{esc(title)}</text>
</svg>
"""


def social_card_mobile_svg(badge: str, name: str, handle: str) -> str:
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="600" height="150" viewBox="0 0 600 150" role="img">
  <rect width="600" height="150" rx="16" fill="{PANEL}" stroke="{BORDER}" stroke-width="2"/>
  <rect x="26" y="37" width="76" height="76" rx="14" fill="{GOLD}"/>
  <text x="64" y="88" font-family="{MONO}" font-size="30" font-weight="700" text-anchor="middle" fill="{BG}">{esc(badge)}</text>
  <text x="128" y="72" font-family="{SANS}" font-size="32" font-weight="700" fill="{TEXT}">{esc(name)}</text>
  <text x="128" y="106" font-family="{MONO}" font-size="20" fill="{GOLD}">{esc(handle)}</text>
</svg>
"""


def manifesto_mobile_svg(lines: list[str]) -> str:
    body = "\n  ".join(
        f'<text x="48" y="{y}" font-family="{SANS}" font-size="26" fill="{TEXT}">{esc(t)}</text>'
        for y, t in zip(range(78, 78 + 42 * len(lines), 42), lines)
    )
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="600" height="360" viewBox="0 0 600 360" role="img">
  <rect width="600" height="360" rx="18" fill="{PANEL}" stroke="{GOLD}" stroke-width="2"/>
  <text x="44" y="46" font-family="{MONO}" font-size="18" letter-spacing="3" fill="{GOLD}">MANIFESTO</text>
  {body}
</svg>
"""


def project_card_mobile_svg(name: str, line1: str, line2: str, lang: str, version: str) -> str:
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="600" height="216" viewBox="0 0 600 216" role="img">
  <rect width="600" height="216" rx="16" fill="{PANEL}" stroke="{BORDER}" stroke-width="2"/>
  <rect x="0" y="0" width="600" height="8" rx="4" fill="{GOLD}"/>
  <text x="30" y="62" font-family="{SANS}" font-size="32" font-weight="700" fill="{GOLD_BRIGHT}">{esc(name)}</text>
  <text x="30" y="104" font-family="{SANS}" font-size="22" fill="{TEXT}">{esc(line1)}</text>
  <text x="30" y="136" font-family="{SANS}" font-size="22" fill="{TEXT}">{esc(line2)}</text>
  <circle cx="40" cy="178" r="8" fill="{GOLD}"/>
  <text x="58" y="186" font-family="{MONO}" font-size="20" fill="{MUTED}">{esc(lang)}</text>
  <text x="570" y="186" font-family="{MONO}" font-size="20" text-anchor="end" fill="{GOLD}">{esc(version)}</text>
</svg>
"""


def release_card_mobile_svg(name: str, version: str, status: str, date: str) -> str:
    color = GOLD if status == "stable" else "#7DD3FC"
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="600" height="150" viewBox="0 0 600 150" role="img">
  <rect width="600" height="150" rx="16" fill="{PANEL}" stroke="{BORDER}" stroke-width="2"/>
  <text x="30" y="56" font-family="{SANS}" font-size="28" font-weight="700" fill="{TEXT}">{esc(name)}</text>
  <rect x="30" y="78" width="{len(version) * 15 + 28}" height="40" rx="10" fill="{GOLD}"/>
  <text x="44" y="107" font-family="{MONO}" font-size="22" font-weight="700" fill="{BG}">{esc(version)}</text>
  <text x="570" y="107" font-family="{MONO}" font-size="20" text-anchor="end" fill="{color}">{esc(status)} · {esc(date)}</text>
</svg>
"""


HEADINGS_DATA = [
    ("find me", "Find Me", "social.svg"),
    ("why i build", "Why I Build", "note.svg"),
    ("latest obsessions", "Latest Obsessions", "projects.svg"),
    ("news & commits", "News & Commits", "news.svg"),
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

MANIFESTO_MOBILE = [
    "I build software people",
    "can keep: native, offline-first",
    "desktop apps, privacy tools,",
    "and e-commerce built to sell.",
    "No bloat, no dark patterns —",
    "just fast tools, gold finish.",
]

# News items: (repo, date, msg_desktop<=80ch, msg_m1, msg_m2, url, fname).
# Verified against the GitHub API; refresh before regenerating.
NEWS: list[tuple[str, str, str, str, str, str, str]] = [
    ("MuseCodeIcon", "Dec 13",
     "v5.5.3 stable: the newest desktop build is out now.",
     "v5.5.3 stable: the newest", "desktop build is out now.",
     "https://github.com/yourbossdonpely/musecodeicon/releases/tag/v5.5.3",
     "news-musecodeicon.svg"),
    ("ISDM", "Dec 12",
     "v10.2.0: frameless dialogs, live theme, curved list card.",
     "v10.2.0: frameless dialogs,", "live theme, curved list card.",
     "https://github.com/yourbossdonpely/isdm/releases/tag/v10.2.0-isdm",
     "news-isdm.svg"),
    ("TaskManagerOG", "Dec 12",
     "v0.3.2 pre-release: the native monitor keeps climbing.",
     "v0.3.2 pre-release: the native", "monitor keeps climbing.",
     "https://github.com/yourbossdonpely/tmog-taskmanager/releases/tag/v0.3.2",
     "news-tmog.svg"),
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
    (ASSETS / "hero-animated.svg").write_text(hero_animated_svg(), encoding="utf-8")
    (ASSETS / "hero-static.svg").write_text(hero_svg(), encoding="utf-8")
    for kicker, title, fname in HEADINGS_DATA:
        (HEADINGS / fname).write_text(heading_svg(kicker, title), encoding="utf-8")
        (HEADINGS / mobile_name(fname)).write_text(
            heading_mobile_svg(kicker, title), encoding="utf-8"
        )
    for badge, name, handle, fname in SOCIALS:
        (CARDS / fname).write_text(social_card_svg(badge, name, handle), encoding="utf-8")
        (CARDS / mobile_name(fname)).write_text(
            social_card_mobile_svg(badge, name, handle), encoding="utf-8"
        )
    (CARDS / "manifesto.svg").write_text(manifesto_svg(MANIFESTO), encoding="utf-8")
    (CARDS / "manifesto-mobile.svg").write_text(
        manifesto_mobile_svg(MANIFESTO_MOBILE), encoding="utf-8"
    )
    for name, l1, l2, lang, ver, fname in PROJECTS:
        (CARDS / fname).write_text(project_card_svg(name, l1, l2, lang, ver), encoding="utf-8")
        (CARDS / mobile_name(fname)).write_text(
            project_card_mobile_svg(name, l1, l2, lang, ver), encoding="utf-8"
        )
    for name, ver, status, date, fname in RELEASES:
        (CARDS / fname).write_text(release_card_svg(name, ver, status, date), encoding="utf-8")
        (CARDS / mobile_name(fname)).write_text(
            release_card_mobile_svg(name, ver, status, date), encoding="utf-8"
        )
    for repo, date, msg, m1, m2, _url, fname in NEWS:
        (CARDS / fname).write_text(news_card_svg(repo, date, msg), encoding="utf-8")
        (CARDS / mobile_name(fname)).write_text(
            news_card_mobile_svg(repo, date, m1, m2), encoding="utf-8"
        )
    count = (
        2
        + 2 * len(HEADINGS_DATA)
        + 2 * len(SOCIALS)
        + 2
        + 2 * len(PROJECTS)
        + 2 * len(RELEASES)
        + 2 * len(NEWS)
    )
    print(f"wrote {count} assets to {ASSETS}")


if __name__ == "__main__":
    main()
