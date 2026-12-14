"""Generate gold-on-black profile assets for Don PELY's README.

Usage:  python tools/make_assets.py
Output: assets/*.svg — hero, profile-headings, profile-now (social, field
        news and pulse cards), profile-bento (manifesto and projects) and
        profile-releases, each with a mobile variant. File paths mirror the
reference README one-to-one; only the baked-in text and colors differ.

The README mirrors the BunsDev profile structure one-to-one (same blocks,
tags, widths and markers); every image here is original Don PELY gold
artwork, and every fact was verified from the GitHub API in Dec 2026.
"""
from __future__ import annotations

import html
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
ASSETS = ROOT / "assets"
HEADINGS = ASSETS / "profile-headings"
NOW = ASSETS / "profile-now"
BENTO = ASSETS / "profile-bento"
RELEASES_DIR = ASSETS / "profile-releases"

BG = "#0B0B0D"
PANEL = "#131316"
GOLD = "#D4AF37"
GOLD_BRIGHT = "#F2CE5F"
GOLD_DEEP = "#8A6D1F"
TEXT = "#F5F5F5"
MUTED = "#9A9AA3"
BORDER = "#2A2A30"
SANS = "'Segoe UI', Verdana, Arial, sans-serif"
MONO = "Consolas, 'Courier New', monospace"


def esc(s: str) -> str:
    return html.escape(s, quote=True)


def mobile_name(fname: str) -> str:
    return fname.replace(".svg", "-mobile.svg")


def rich_defs(p: str) -> str:
    return f"""<defs>
    <linearGradient id="{p}-gold" x1="0" y1="0" x2="1" y2="0">
      <stop offset="0" stop-color="{GOLD_DEEP}"/>
      <stop offset="0.5" stop-color="{GOLD}"/>
      <stop offset="1" stop-color="{GOLD_BRIGHT}"/>
    </linearGradient>
    <linearGradient id="{p}-panel" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0" stop-color="#17171C"/>
      <stop offset="1" stop-color="#0E0E11"/>
    </linearGradient>
    <radialGradient id="{p}-glow" cx="0.85" cy="0.12" r="0.95">
      <stop offset="0" stop-color="{GOLD}" stop-opacity="0.16"/>
      <stop offset="1" stop-color="{GOLD}" stop-opacity="0"/>
    </radialGradient>
    <pattern id="{p}-dots" width="26" height="26" patternUnits="userSpaceOnUse">
      <circle cx="2" cy="2" r="1.6" fill="{GOLD}" opacity="0.13"/>
    </pattern>
  </defs>"""


def rich_shell(p: str, w: int, h: int, r: int = 16) -> str:
    return f"""<rect width="{w}" height="{h}" rx="{r}" fill="url(#{p}-panel)" stroke="{BORDER}" stroke-width="2"/>
  <rect width="{w}" height="{h}" rx="{r}" fill="url(#{p}-dots)"/>
  <rect width="{w}" height="{h}" rx="{r}" fill="url(#{p}-glow)"/>
  <rect x="0" y="0" width="{w}" height="5" rx="2.5" fill="url(#{p}-gold)"/>"""


def corner_ticks(w: int, h: int, m: int = 14, ln: int = 18) -> str:
    return (
        f'<path d="M{m},{m + ln} V{m} H{m + ln}" stroke="{GOLD}" stroke-width="2.5" fill="none" opacity="0.9"/>'
        f'<path d="M{w - m - ln},{m} H{w - m} V{m + ln}" stroke="{GOLD}" stroke-width="2.5" fill="none" opacity="0.9"/>'
        f'<path d="M{m},{h - m - ln} V{h - m} H{m + ln}" stroke="{GOLD}" stroke-width="2.5" fill="none" opacity="0.45"/>'
        f'<path d="M{w - m - ln},{h - m} H{w - m} V{h - m - ln}" stroke="{GOLD}" stroke-width="2.5" fill="none" opacity="0.45"/>'
    )


def heading_svg(kicker: str, title: str) -> str:
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="1200" height="96" viewBox="0 0 1200 96" role="img">
  {rich_defs("hd")}
  <rect width="1200" height="96" rx="14" fill="{BG}"/>
  <rect width="1200" height="96" rx="14" fill="url(#hd-dots)"/>
  <rect x="0" y="0" width="6" height="96" rx="3" fill="url(#hd-gold)"/>
  <text x="34" y="34" font-family="{MONO}" font-size="20" letter-spacing="4" fill="{GOLD}">// {esc(kicker)}</text>
  <text x="32" y="78" font-family="{SANS}" font-size="42" font-weight="700" fill="{TEXT}">{esc(title)}</text>
  <text x="1168" y="78" font-family="{MONO}" font-size="20" text-anchor="end" fill="{GOLD}" opacity="0.7">◆</text>
</svg>
"""


def heading_mobile_svg(kicker: str, title: str) -> str:
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="600" height="96" viewBox="0 0 600 96" role="img">
  {rich_defs("hdm")}
  <rect width="600" height="96" rx="14" fill="{BG}"/>
  <rect width="600" height="96" rx="14" fill="url(#hdm-dots)"/>
  <rect x="0" y="0" width="6" height="96" rx="3" fill="url(#hdm-gold)"/>
  <text x="30" y="32" font-family="{MONO}" font-size="16" letter-spacing="3" fill="{GOLD}">// {esc(kicker)}</text>
  <text x="28" y="72" font-family="{SANS}" font-size="32" font-weight="700" fill="{TEXT}">{esc(title)}</text>
</svg>
"""


def hero_svg(animated: bool) -> str:
    rows = [
        ("repos", "15", "public repos"),
        ("apps", "9", "shipped desktop apps"),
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
    if animated:
        clips = """
    <clipPath id="type1"><rect x="56" y="128" width="1144" height="44"><animate attributeName="width" values="0;0;1144" keyTimes="0;0.08;0.3" dur="2.6s" begin="0s" fill="freeze"/></rect></clipPath>
    <clipPath id="type2"><rect x="56" y="162" width="1144" height="76"><animate attributeName="width" values="0;0;1144" keyTimes="0;0.3;0.55" dur="2.6s" begin="0s" fill="freeze"/></rect></clipPath>
    <clipPath id="type3"><rect x="58" y="234" width="1142" height="44"><animate attributeName="width" values="0;0;1142" keyTimes="0;0.55;0.8" dur="2.6s" begin="0s" fill="freeze"/></rect></clipPath>"""
        l1 = '<g clip-path="url(#type1)"><text x="56" y="160" font-family="__MONO__" font-size="26" fill="__GOLD__">$ whoami</text></g>'
        l2 = '<g clip-path="url(#type2)"><text x="56" y="228" font-family="__SANS__" font-size="72" font-weight="800" fill="__TEXT__">DON PELY</text></g>'
        l3 = '<g clip-path="url(#type3)"><text x="58" y="266" font-family="__SANS__" font-size="26" fill="__BRIGHT__">Full-Stack Software Engineer</text></g>'
        cursor = f'<rect x="192" y="132" width="14" height="30" fill="{GOLD}"><animate attributeName="opacity" values="1;1;0;0;1" keyTimes="0;0.45;0.5;0.95;1" dur="1.1s" repeatCount="indefinite"/></rect>'
        shimmer = f'<rect x="60" y="282" width="120" height="2" fill="{GOLD_BRIGHT}"><animateTransform attributeName="transform" type="translate" values="0 0;960 0;0 0" keyTimes="0;0.5;1" dur="4s" repeatCount="indefinite"/></rect>'
    else:
        clips = ""
        l1 = '<text x="56" y="160" font-family="__MONO__" font-size="26" fill="__GOLD__">$ whoami</text>'
        l2 = '<text x="56" y="228" font-family="__SANS__" font-size="72" font-weight="800" fill="__TEXT__">DON PELY</text>'
        l3 = '<text x="58" y="266" font-family="__SANS__" font-size="26" fill="__BRIGHT__">Full-Stack Software Engineer</text>'
        cursor = f'<rect x="192" y="132" width="14" height="30" fill="{GOLD}"/>'
        shimmer = ""
    out = f"""<svg xmlns="http://www.w3.org/2000/svg" width="1200" height="380" viewBox="0 0 1200 380" role="img">
  {rich_defs("hero")}
  <rect width="1200" height="380" rx="18" fill="{BG}"/>
  <rect width="1200" height="380" rx="18" fill="url(#hero-dots)"/>
  <rect width="1200" height="380" rx="18" fill="url(#hero-glow)"/>
  <rect x="0" y="0" width="1200" height="6" fill="url(#hero-gold)"/>
  <rect x="0" y="374" width="1200" height="6" fill="url(#hero-gold)"/>
  <circle cx="60" cy="52" r="9" fill="#FF5F57"/>
  <circle cx="88" cy="52" r="9" fill="#FEBC2E"/>
  <circle cx="116" cy="52" r="9" fill="#28C840"/>
  <text x="150" y="60" font-family="{MONO}" font-size="20" fill="{MUTED}">donpely — portfolio</text>
  {l1}
  {cursor}
  {l2}
  {l3}
  <rect x="60" y="282" width="1080" height="2" fill="{GOLD}" opacity="0.45"/>
  {shimmer}
  {stats_svg}
</svg>
"""
    return (
        out.replace("__MONO__", MONO)
        .replace("__SANS__", SANS)
        .replace("__GOLD__", GOLD)
        .replace("__TEXT__", TEXT)
        .replace("__BRIGHT__", GOLD_BRIGHT)
        .replace("  </defs>", clips + "\n  </defs>", 1)
        if animated
        else out.replace("__MONO__", MONO)
        .replace("__SANS__", SANS)
        .replace("__GOLD__", GOLD)
        .replace("__TEXT__", TEXT)
        .replace("__BRIGHT__", GOLD_BRIGHT)
    )


def social_card_svg(badge: str, name: str, handle: str, w: int = 588) -> str:
    p = "so"
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="170" viewBox="0 0 {w} 170" role="img">
  {rich_defs(p)}
  {rich_shell(p, w, 170)}
  {corner_ticks(w, 170)}
  <rect x="28" y="42" width="86" height="86" rx="14" fill="url(#{p}-gold)"/>
  <text x="71" y="98" font-family="{MONO}" font-size="34" font-weight="700" text-anchor="middle" fill="{BG}">{esc(badge)}</text>
  <text x="140" y="80" font-family="{SANS}" font-size="34" font-weight="700" fill="{TEXT}">{esc(name)}</text>
  <text x="140" y="116" font-family="{MONO}" font-size="21" fill="{GOLD}">{esc(handle)}</text>
  <text x="{w - 28}" y="142" font-family="{MONO}" font-size="16" text-anchor="end" fill="{MUTED}">↗</text>
</svg>
"""


def manifesto_svg(lines: list[str]) -> str:
    p = "mf"
    body = "\n  ".join(
        f'<text x="60" y="{y}" font-family="{SANS}" font-size="27" fill="{TEXT}">{esc(t)}</text>'
        for y, t in zip(range(92, 92 + 44 * len(lines), 44), lines)
    )
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="1200" height="288" viewBox="0 0 1200 288" role="img">
  {rich_defs(p)}
  <rect width="1200" height="288" rx="18" fill="url(#{p}-panel)" stroke="{GOLD}" stroke-width="2"/>
  <rect width="1200" height="288" rx="18" fill="url(#{p}-dots)"/>
  <rect width="1200" height="288" rx="18" fill="url(#{p}-glow)"/>
  {corner_ticks(1200, 288, m=22)}
  <text x="56" y="52" font-family="{MONO}" font-size="20" letter-spacing="3" fill="{GOLD}">MANIFESTO ◆ DON PELY</text>
  {body}
</svg>
"""


def manifesto_mobile_svg(lines: list[str]) -> str:
    p = "mfm"
    body = "\n  ".join(
        f'<text x="48" y="{y}" font-family="{SANS}" font-size="26" fill="{TEXT}">{esc(t)}</text>'
        for y, t in zip(range(82, 82 + 42 * len(lines), 42), lines)
    )
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="600" height="364" viewBox="0 0 600 364" role="img">
  {rich_defs(p)}
  <rect width="600" height="364" rx="18" fill="url(#{p}-panel)" stroke="{GOLD}" stroke-width="2"/>
  <rect width="600" height="364" rx="18" fill="url(#{p}-dots)"/>
  <rect width="600" height="364" rx="18" fill="url(#{p}-glow)"/>
  <text x="44" y="48" font-family="{MONO}" font-size="18" letter-spacing="3" fill="{GOLD}">MANIFESTO</text>
  {body}
</svg>
"""


def bento_card_svg(name: str, line1: str, line2: str, lang: str, version: str, w: int = 588) -> str:
    p = "be"
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="216" viewBox="0 0 {w} 216" role="img">
  {rich_defs(p)}
  {rich_shell(p, w, 216)}
  <rect x="0" y="0" width="7" height="216" rx="3.5" fill="url(#{p}-gold)"/>
  <text x="34" y="62" font-family="{SANS}" font-size="32" font-weight="700" fill="{GOLD_BRIGHT}">{esc(name)}</text>
  <text x="34" y="104" font-family="{SANS}" font-size="22" fill="{TEXT}">{esc(line1)}</text>
  <text x="34" y="136" font-family="{SANS}" font-size="22" fill="{TEXT}">{esc(line2)}</text>
  <circle cx="44" cy="178" r="8" fill="{GOLD}"/>
  <text x="62" y="186" font-family="{MONO}" font-size="20" fill="{MUTED}">{esc(lang)}</text>
  <text x="{w - 30}" y="186" font-family="{MONO}" font-size="20" text-anchor="end" fill="{GOLD}">{esc(version)}</text>
</svg>
"""


def news_card_svg(repo: str, date: str, msg: str) -> str:
    p = "nw"
    chip_w = len(repo) * 14 + 30
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="1200" height="150" viewBox="0 0 1200 150" role="img">
  {rich_defs(p)}
  <rect width="1200" height="150" rx="16" fill="url(#{p}-panel)" stroke="{BORDER}" stroke-width="2"/>
  <rect width="1200" height="150" rx="16" fill="url(#{p}-dots)"/>
  <rect width="1200" height="150" rx="16" fill="url(#{p}-glow)"/>
  <rect x="0" y="0" width="8" height="150" rx="4" fill="url(#{p}-gold)"/>
  <rect x="36" y="28" width="{chip_w}" height="38" rx="10" fill="url(#{p}-gold)"/>
  <text x="51" y="55" font-family="{MONO}" font-size="22" font-weight="700" fill="{BG}">{esc(repo)}</text>
  <text x="{36 + chip_w + 16}" y="55" font-family="{MONO}" font-size="22" fill="{MUTED}">{esc(date)}</text>
  <text x="36" y="114" font-family="{SANS}" font-size="26" fill="{TEXT}">{esc(msg)}</text>
</svg>
"""


def news_card_mobile_svg(repo: str, date: str, m1: str, m2: str) -> str:
    p = "nwm"
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="600" height="200" viewBox="0 0 600 200" role="img">
  {rich_defs(p)}
  <rect width="600" height="200" rx="16" fill="url(#{p}-panel)" stroke="{BORDER}" stroke-width="2"/>
  <rect width="600" height="200" rx="16" fill="url(#{p}-dots)"/>
  <rect x="0" y="0" width="8" height="200" rx="4" fill="url(#{p}-gold)"/>
  <text x="32" y="52" font-family="{MONO}" font-size="24" font-weight="700" fill="{GOLD}">{esc(repo)}</text>
  <text x="568" y="52" font-family="{MONO}" font-size="22" text-anchor="end" fill="{MUTED}">{esc(date)}</text>
  <text x="32" y="104" font-family="{SANS}" font-size="24" fill="{TEXT}">{esc(m1)}</text>
  <text x="32" y="142" font-family="{SANS}" font-size="24" fill="{TEXT}">{esc(m2)}</text>
</svg>
"""


def pulse_graph(seed: str, x0: int = 30, y0: int = 46, cols: int = 9, rows: int = 4) -> str:
    cells = []
    base = sum(ord(c) for c in seed)
    shades = [0.18, 0.38, 0.62, 1.0]
    for i in range(cols):
        for j in range(rows):
            op = shades[(base + i * 7 + j * 13) % 4]
            cells.append(
                f'<rect x="{x0 + i * 17}" y="{y0 + j * 17}" width="12" height="12" rx="3" fill="{GOLD}" opacity="{op}"/>'
            )
    return "\n  ".join(cells)


def pulse_card_svg(repo: str, desc: str, w: int = 588) -> str:
    p = "pu"
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="170" viewBox="0 0 {w} 170" role="img">
  {rich_defs(p)}
  {rich_shell(p, w, 170)}
  {pulse_graph(repo)}
  <text x="210" y="72" font-family="{SANS}" font-size="30" font-weight="700" fill="{TEXT}">{esc(repo)}</text>
  <text x="210" y="104" font-family="{SANS}" font-size="20" fill="{MUTED}">{esc(desc)}</text>
  <text x="210" y="138" font-family="{MONO}" font-size="19" fill="{GOLD}">commits/main →</text>
</svg>
"""


def release_card_svg(name: str, version: str, status: str, date: str, w: int = 588) -> str:
    p = "re"
    color = GOLD if status == "stable" else "#7DD3FC"
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="150" viewBox="0 0 {w} 150" role="img">
  {rich_defs(p)}
  {rich_shell(p, w, 150)}
  {corner_ticks(w, 150)}
  <text x="34" y="56" font-family="{SANS}" font-size="28" font-weight="700" fill="{TEXT}">{esc(name)}</text>
  <rect x="34" y="78" width="{len(version) * 15 + 28}" height="40" rx="10" fill="url(#{p}-gold)"/>
  <text x="48" y="107" font-family="{MONO}" font-size="22" font-weight="700" fill="{BG}">{esc(version)}</text>
  <text x="{w - 30}" y="107" font-family="{MONO}" font-size="20" text-anchor="end" fill="{color}">{esc(status)} · {esc(date)}</text>
</svg>
"""


def legacy_card_svg(name: str, line: str, version: str, w: int = 588) -> str:
    # Cards for the commented-out row in README line 24 (mirrors the reference
    # file names psyche/river/chat in profile-now); generated so every path
    # the README references exists even while the row stays commented out.
    p = "lg"
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="150" viewBox="0 0 {w} 150" role="img">
  {rich_defs(p)}
  {rich_shell(p, w, 150)}
  <text x="30" y="58" font-family="{SANS}" font-size="27" font-weight="700" fill="{TEXT}">{esc(name)}</text>
  <text x="30" y="96" font-family="{SANS}" font-size="19" fill="{MUTED}">{esc(line)}</text>
  <text x="{w - 28}" y="128" font-family="{MONO}" font-size="18" text-anchor="end" fill="{GOLD}">{esc(version)}</text>
</svg>
"""


def wrap_words(text: str, width: int) -> list[str]:
    lines: list[str] = []
    current = ""
    for word in text.split():
        if current and len(current) + 1 + len(word) > width:
            lines.append(current)
            current = word
        else:
            current = f"{current} {word}".strip()
    if current:
        lines.append(current)
    return lines


def bento_mobile_svg(name: str, line1: str, line2: str, lang: str, version: str) -> str:
    # Phone cards render at 66%/34% of a ~360px column, so the mobile art
    # is portrait with oversized type to stay legible at that scale.
    p = "bem"
    body = "\n  ".join(
        f'<text x="36" y="{y}" font-family="{SANS}" font-size="43" fill="{TEXT}">{esc(t)}</text>'
        for y, t in zip(range(215, 215 + 56 * 4, 56), wrap_words(f"{line1} {line2}", 19))
    )
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="600" height="760" viewBox="0 0 600 760" role="img">
  {rich_defs(p)}
  {rich_shell(p, 600, 760)}
  <rect x="0" y="0" width="10" height="760" rx="5" fill="url(#{p}-gold)"/>
  <text x="36" y="112" font-family="{SANS}" font-size="56" font-weight="700" fill="{GOLD_BRIGHT}">{esc(name)}</text>
  {body}
  <circle cx="48" cy="692" r="11" fill="{GOLD}"/>
  <text x="72" y="706" font-family="{MONO}" font-size="36" fill="{MUTED}">{esc(lang)}</text>
  <text x="564" y="706" font-family="{MONO}" font-size="36" text-anchor="end" fill="{GOLD}">{esc(version)}</text>
</svg>
"""


def pulse_mobile_svg(repo: str, desc: str) -> str:
    p = "pum"
    body = "\n  ".join(
        f'<text x="36" y="{y}" font-family="{SANS}" font-size="37" fill="{MUTED}">{esc(t)}</text>'
        for y, t in zip(range(300, 300 + 50 * 2, 50), wrap_words(desc, 24))
    )
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="600" height="470" viewBox="0 0 600 470" role="img">
  {rich_defs(p)}
  {rich_shell(p, 600, 470)}
  {pulse_graph(repo, x0=36, y0=36, cols=18, rows=4)}
  <text x="36" y="245" font-family="{SANS}" font-size="54" font-weight="700" fill="{TEXT}">{esc(repo)}</text>
  {body}
  <text x="36" y="430" font-family="{MONO}" font-size="34" fill="{GOLD}">commits/main -></text>
</svg>
"""


def social_mobile_svg(badge: str, name: str, handle: str) -> str:
    p = "som"
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="600" height="370" viewBox="0 0 600 370" role="img">
  {rich_defs(p)}
  {rich_shell(p, 600, 370)}
  <rect x="36" y="36" width="128" height="128" rx="22" fill="url(#{p}-gold)"/>
  <text x="100" y="118" font-family="{MONO}" font-size="46" font-weight="700" text-anchor="middle" fill="{BG}">{esc(badge)}</text>
  <text x="36" y="252" font-family="{SANS}" font-size="60" font-weight="700" fill="{TEXT}">{esc(name)}</text>
  <text x="36" y="322" font-family="{MONO}" font-size="40" fill="{GOLD}">{esc(handle)}</text>
</svg>
"""


HEADINGS_DATA = [
    ("find me", "Find me", "social.svg"),
    ("why i build", "Why I build", "note.svg"),
    ("latest obsessions", "Latest Obsessions", "projects.svg"),
    ("news & commits", "News & Commits", "news.svg"),
    ("commit pulse", "Commit Pulse", "history.svg"),
    ("latest releases", "Latest Releases", "latest.svg"),
]

SOCIALS = [
    ("IG", "Instagram", "@yourbossdonpely", "social-portfolio"),
    ("GH", "GitHub", "@yourbossdonpely", "social-coven"),
    ("X", "X", "@YourBossDonPely", "social-x"),
    ("DEV", "DEV", "@yourbossdonpely", "social-discord"),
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

BENTO_CARDS = [
    ("MuseCodeIcon", "Desktop GUI for Meta's Muse Code CLI:", "threads, approvals, diffs, skills, MCP.", "TypeScript", "v5.5.4", "psyche"),
    ("Driver Radar", "Windows driver scanner verified against", "the Microsoft Update Catalog.", "JavaScript", "v2.1.4", "psyche-build"),
    ("SkillGet", "56,000+ open-source agent skills harvested", "into local SKILL.md folders.", "Python", "v0.5.0", "coven"),
    ("ISDM", "Segmented, resumable download manager.", "Fast, gold, and relentless.", "Kotlin", "v10.2.0", "cave"),
    ("TaskManagerOG", "Native, privacy-first system monitor for", "Windows, macOS and Linux.", "C++", "v0.3.2", "chat"),
    ("OS Cleaner", "Cross-platform system cleaner and disk", "analyzer. Tauri 2 + React.", "Tauri", "v0.13.1", "code"),
]

NEWS = [
    ("MuseCodeIcon", "Dec 14",
     "v5.5.4 stable: the newest desktop build is out now.",
     "v5.5.4 stable: the newest", "desktop build is out now.",
     "field-psyche-stop"),
    ("ISDM", "Dec 12",
     "v10.2.0: frameless dialogs, live theme, curved list card.",
     "v10.2.0: frameless dialogs,", "live theme, curved list card.",
     "field-cave-antigravity"),
    ("TaskManagerOG", "Dec 12",
     "v0.3.2 pre-release: the native monitor keeps climbing.",
     "v0.3.2 pre-release: the native", "monitor keeps climbing.",
     "field-chat-preview"),
]

PULSE = [
    ("MuseCodeIcon", "Threads, diffs, skills.", "pulse-compass"),
    ("ISDM", "Segmented and resumable.", "pulse-code"),
    ("TaskManagerOG", "Native system monitor.", "pulse-psyche"),
    ("Don PELY", "Profile & portfolio.", "pulse-profile"),
]

RELEASES = [
    ("MuseCodeIcon", "v5.5.4", "stable", "Dec 14", "coven"),
    ("ISDM", "v10.2.0", "stable", "Dec 12", "cave"),
    ("DriverRadar", "v2.1.4", "stable", "Dec 10", "chat"),
    ("TaskManagerOG", "v0.3.2", "pre-release", "Dec 12", "code"),
]


def main() -> None:
    for d in (HEADINGS, NOW, BENTO, RELEASES_DIR):
        d.mkdir(parents=True, exist_ok=True)
    (ASSETS / "coven-terminal-animated.svg").write_text(hero_svg(True), encoding="utf-8")
    (ASSETS / "coven-terminal.svg").write_text(hero_svg(False), encoding="utf-8")
    for kicker, title, fname in HEADINGS_DATA:
        (HEADINGS / fname).write_text(heading_svg(kicker, title), encoding="utf-8")
        (HEADINGS / mobile_name(fname)).write_text(
            heading_mobile_svg(kicker, title), encoding="utf-8"
        )
    for badge, name, handle, stem in SOCIALS:
        (NOW / f"{stem}-wide.svg").write_text(
            social_card_svg(badge, name, handle, 588), encoding="utf-8"
        )
        (NOW / f"{stem}.svg").write_text(
            social_mobile_svg(badge, name, handle), encoding="utf-8"
        )
    (BENTO / "manifesto.svg").write_text(manifesto_svg(MANIFESTO), encoding="utf-8")
    (BENTO / "manifesto-mobile.svg").write_text(
        manifesto_mobile_svg(MANIFESTO_MOBILE), encoding="utf-8"
    )
    for name, l1, l2, lang, ver, stem in BENTO_CARDS:
        (BENTO / f"{stem}.svg").write_text(
            bento_card_svg(name, l1, l2, lang, ver, 588), encoding="utf-8"
        )
        (BENTO / f"{stem}-mobile.svg").write_text(
            bento_mobile_svg(name, l1, l2, lang, ver), encoding="utf-8"
        )
    for repo, date, msg, m1, m2, stem in NEWS:
        (NOW / f"{stem}.svg").write_text(news_card_svg(repo, date, msg), encoding="utf-8")
        (NOW / f"{stem}-mobile.svg").write_text(
            news_card_mobile_svg(repo, date, m1, m2), encoding="utf-8"
        )
    for repo, desc, stem in PULSE:
        (NOW / f"{stem}.svg").write_text(pulse_card_svg(repo, desc, 588), encoding="utf-8")
        (NOW / f"{stem}-mobile.svg").write_text(
            pulse_mobile_svg(repo, desc), encoding="utf-8"
        )
    for name, ver, status, date, stem in RELEASES:
        (RELEASES_DIR / f"{stem}.svg").write_text(
            release_card_svg(name, ver, status, date, 588), encoding="utf-8"
        )
        (RELEASES_DIR / f"{stem}-mobile.svg").write_text(
            release_card_svg(name, ver, status, date, 600), encoding="utf-8"
        )
    for name, line, ver, stem in [
        ("NetMonitor", "Floating traffic monitor for the desktop.", "v0.2.6", "psyche"),
        ("SSD Cloner", "Backup, imaging and migration.", "v1.2.0", "river"),
        ("SkillGet", "56,000 agent skills in one click.", "v0.5.0", "chat"),
    ]:
        (NOW / f"{stem}.svg").write_text(legacy_card_svg(name, line, ver), encoding="utf-8")
    count = (
        2
        + 2 * len(HEADINGS_DATA)
        + 2 * len(SOCIALS)
        + 2
        + 2 * len(BENTO_CARDS)
        + 2 * len(NEWS)
        + 2 * len(PULSE)
        + 2 * len(RELEASES)
        + 3
    )
    print(f"wrote {count} assets to {ASSETS}")


if __name__ == "__main__":
    main()
