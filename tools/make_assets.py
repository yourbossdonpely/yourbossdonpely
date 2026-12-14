"""Generate Don PELY's profile assets in the BunsDev card system.

Redesigned 2026-12-14 from the saved reference page in inspiration/
(github.com/BunsDev/BunsDev/blob/main/README.md.html plus its asset files).
Same filenames, canvases and layout slots as the reference; flat warm-dark
panels, hairline strokes, mono kickers, gold instead of lavender. All words
and the right-hand hero artwork are Don PELY's own.

Usage:  python tools/make_assets.py
"""
from __future__ import annotations

import html
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
ASSETS = ROOT / "assets"
HEADINGS = ASSETS / "profile-headings"
NOW = ASSETS / "profile-now"
BENTO = ASSETS / "profile-bento"
RELEASES = ASSETS / "profile-releases"

PANEL = "#1E1C17"
PANEL_ALT = "#1B1915"
STROKE = "#453D28"
CHIP = "#2A2517"
ACCENT = "#C9A227"
ACCENT_LT = "#E3C766"
TITLE_C = "#F5F0E1"
BODY = "#CFC8B4"
MONO = "monospace"
SANS = "system-ui, sans-serif"


def esc(s: str) -> str:
    return html.escape(s, quote=True)


def svg_open(w: int, h: int, title: str, desc: str = "") -> str:
    ids = 'aria-labelledby="t d"' if desc else 'aria-labelledby="t"'
    d = f'<desc id="d">{esc(desc)}</desc>' if desc else ""
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" '
            f'viewBox="0 0 {w} {h}" role="img" {ids}><title id="t">{esc(title)}</title>{d}')


ARROW = ('<path d="M615 142h12v12m0-12-13 13" fill="none" stroke="{lt}" '
         'stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/>')


def hero_svg(animated: bool) -> str:
    rows = [
        ("01", "NAME", "Philip Pely"),
        ("02", "BUILD", "Desktop apps &amp; dev tools"),
        ("03", "FOCUS", "Native · Offline-first · Gold"),
    ]
    rows_svg = "\n    ".join(
        f'<text x="56" y="{y}" font-family="{MONO}" font-size="30" fill="{ACCENT_LT}">{n}</text>'
        f'<text x="140" y="{y}" font-family="{MONO}" font-size="30" fill="#8A8271">{k}</text>'
        f'<text x="330" y="{y}" font-family="{MONO}" font-size="36" fill="{TITLE_C}">{v}</text>'
        for (n, k, v), y in zip(rows, (492, 572, 652))
    )
    # Original right-hand art: dotted gold arcs fanning from a node, like a
    # signal/compass rose made of fine points. No copied artwork.
    dots = []
    import math
    for ring, (radius, count, op) in enumerate([(120, 26, .9), (200, 40, .55), (285, 56, .3)]):
        for i in range(count):
            a = math.radians(-115 + i * (170 / max(count - 1, 1)))
            x = 1400 + radius * math.cos(a)
            y = 610 + radius * math.sin(a) * 0.72 - ring * 6
            r = 3.4 if ring == 0 else 2.6
            dots.append(f'<circle cx="{x:.0f}" cy="{y:.0f}" r="{r}" fill="{ACCENT_LT}" opacity="{op}"/>')
    dots_svg = "\n    ".join(dots)
    clips = ""
    if animated:
        clips = """
  <clipPath id="c1"><rect x="52" y="150" width="1200" height="52"><animate attributeName="width" values="0;0;1200" keyTimes="0;0.05;0.3" dur="2.8s" fill="freeze"/></rect></clipPath>
  <clipPath id="c2"><rect x="52" y="210" width="1100" height="170"><animate attributeName="width" values="0;0;1100" keyTimes="0;0.3;0.58" dur="2.8s" fill="freeze"/></rect></clipPath>
  <clipPath id="c3"><rect x="52" y="380" width="1000" height="480"><animate attributeName="width" values="0;0;1000" keyTimes="0;0.58;0.86" dur="2.8s" fill="freeze"/></rect></clipPath>"""
        wrap = lambda body, cid: f'<g clip-path="url(#{cid})">{body}</g>'
    else:
        wrap = lambda body, cid: body
    kicker = f'<text x="56" y="192" font-family="{MONO}" font-size="33" letter-spacing="3" fill="{ACCENT_LT}">DESKTOP APPS  /  OPEN SOURCE</text>'
    wordmark = (f'<text x="52" y="340" font-family="{SANS}" font-size="148" font-weight="800" letter-spacing="1" fill="{TITLE_C}">DON '
                f'<tspan fill="{ACCENT_LT}">PELY</tspan><tspan fill="{ACCENT}">.</tspan></text>')
    prompt = (f'<text x="56" y="432" font-family="{MONO}" font-size="35" fill="{ACCENT_LT}">donpely@work:~$</text>'
              f'<text x="420" y="432" font-family="{MONO}" font-size="35" fill="{TITLE_C}"> ./profile</text>')
    tagline = f'<text x="56" y="812" font-family="{MONO}" font-size="46" fill="{ACCENT_LT}">Own your tools.</text>'
    cursor = (f'<rect x="92" y="886" width="22" height="38" fill="{ACCENT_LT}">'
              + ('<animate attributeName="opacity" values="1;1;0;0;1" keyTimes="0;0.45;0.5;0.95;1" dur="1.1s" repeatCount="indefinite"/>' if animated else "")
              + "</rect>")
    return f"""{svg_open(1800, 980, "Don PELY — desktop apps, dev tools, stores you can buy from. Own your tools.")}
  <rect x="1" y="1" width="1798" height="978" rx="22" fill="#14120E" stroke="{STROKE}"/>
{clips}
  <circle cx="62" cy="52" r="11" fill="{ACCENT}"/><circle cx="102" cy="52" r="11" fill="{ACCENT_LT}" opacity=".75"/><circle cx="142" cy="52" r="11" fill="#6E6444"/>
  <text x="188" y="64" font-family="{MONO}" font-size="34" fill="{TITLE_C}">donpely <tspan fill="#8A8271">/ profile</tspan></text>
  <text x="1744" y="64" text-anchor="end" font-family="{MONO}" font-size="30" fill="#8A8271">TTY 01</text>
  <path d="M1612 40v34" stroke="{STROKE}"/>
  <text x="1596" y="66" text-anchor="end" font-family="{SANS}" font-size="36" font-weight="700" fill="{TITLE_C}">DON PELY</text>
  <path d="M176 30l18 26h-36z" fill="none" stroke="{ACCENT_LT}" stroke-width="3" transform="translate(1392 14) scale(.8)"/>
  <path d="M0 96H1800" stroke="{STROKE}"/>
  {wrap(kicker, "c1")}
  {wrap(wordmark, "c2")}
  {wrap(prompt + rows_svg, "c3")}
  {wrap(tagline, "c3")}
    {dots_svg}
  <circle cx="1400" cy="610" r="9" fill="{ACCENT_LT}"/>
  <path d="M0 884H1800" stroke="{STROKE}"/>
  <text x="56" y="914" font-family="{MONO}" font-size="30" fill="#8A8271">donpely@work:~$</text>
  {cursor}
  <text x="1696" y="914" text-anchor="end" font-family="{MONO}" font-size="28" letter-spacing="2" fill="{BODY}">PROFILE LOADED</text>
  <text x="1716" y="914" font-family="{MONO}" font-size="28" fill="{ACCENT_LT}">◆</text>
</svg>
"""


def heading_svg(num: str, title: str, mobile: bool) -> str:
    if mobile:
        w, h, rx = 480, 70, 12
        chip = (16, 21, 32, 28)
        tsize, tx = 28, 61
        line = (317, 35, 359)
        icon_t = "translate(370 17) scale(.92)"
    else:
        w, h, rx = 1000, 72, 15
        chip = (24, 22, 42, 28)
        tsize, tx = 31, 85
        line = (676, 36, 837)
        icon_t = "translate(864 17) scale(1.04)"
    cx, cy, cw, chh = chip
    return f"""{svg_open(w, h, title)}
  <rect x=".5" y=".5" width="{w-1}" height="{h-1}" rx="{rx}" fill="{PANEL_ALT}" stroke="{STROKE}"/>
  <path d="M2 19v{h-38}" fill="none" stroke="{ACCENT}" stroke-width="2" stroke-linecap="round"/>
  <rect x="{cx}" y="{cy}" width="{cw}" height="{chh}" rx="7" fill="{CHIP}"/>
  <text x="{cx+cw//2}" y="{cy+19}" text-anchor="middle" font-family="{MONO}" font-size="13" font-weight="650" fill="{ACCENT_LT}" letter-spacing=".7">{num}</text>
  <text x="{tx}" y="{h//2+11}" font-family="{SANS}" font-size="{tsize}" font-weight="650" letter-spacing="-.45" fill="{TITLE_C}">{esc(title)}</text>
  <path d="M{line[0]} {line[1]}h{line[2]-line[0]}" fill="none" stroke="{ACCENT}" stroke-opacity=".30" stroke-width="1" stroke-dasharray="2 4" stroke-linecap="round"/>
  <g transform="{icon_t}" fill="none" stroke="{ACCENT}" stroke-width="1.3" stroke-opacity=".80" stroke-linecap="round" stroke-linejoin="round"><circle cx="52" cy="18" r="5"/><ellipse cx="52" cy="18" rx="22" ry="10" transform="rotate(-25 52 18)"/><ellipse cx="52" cy="18" rx="22" ry="10" transform="rotate(25 52 18)"/><path d="M26 18H8m70 0h18"/><circle cx="8" cy="18" r="2"/><circle cx="96" cy="18" r="2"/></g>
</svg>
"""


SOCIAL_GLYPHS = {
    "IG": '<rect x="3" y="3" width="18" height="18" rx="5"/><circle cx="12" cy="12" r="4"/><circle cx="17.5" cy="6.5" r=".6" fill="{lt}"/>',
    "GH": '<circle cx="6" cy="6" r="2.5"/><circle cx="6" cy="18" r="2.5"/><circle cx="18" cy="8" r="2.5"/><path d="M6 8.5v7M18 10.5c0 4-6 3-9 5"/>',
    "X": '<path d="M5 5l14 14M19 5L5 19"/>',
    "DEV": '<path d="M4 7l5 5-5 5M12 17h8"/>',
}


def social_svg(badge: str, kicker: str, name: str, mobile: bool) -> str:
    glyph = SOCIAL_GLYPHS[badge].replace("{lt}", ACCENT_LT)
    if mobile:
        return f"""{svg_open(176, 59, f"{kicker} · {name}")}
  <rect x=".5" y="2.5" width="175" height="54" rx="12" fill="{PANEL}" stroke="{STROKE}"/>
  <rect x="10" y="14" width="30" height="31" rx="8" fill="{CHIP}"/>
  <g transform="translate(15 20)" fill="none" stroke="{ACCENT_LT}" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round">{glyph}</g>
  <text x="48" y="24" fill="{ACCENT_LT}" font-size="9" letter-spacing="1" font-family="{MONO}">{esc(kicker)}</text>
  <text x="48" y="42" fill="{TITLE_C}" font-size="14" font-weight="650" font-family="{SANS}">{esc(name)}</text>
</svg>
"""
    return f"""{svg_open(360, 66, f"{kicker} · {name}")}
  <rect x="3.5" y="3.5" width="353" height="59" rx="12" fill="{PANEL}" stroke="{STROKE}"/>
  <rect x="16" y="16" width="34" height="34" rx="8" fill="{CHIP}"/>
  <g transform="translate(23 24)" fill="none" stroke="{ACCENT_LT}" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round">{glyph}</g>
  <text x="62" y="27" fill="{ACCENT_LT}" font-size="10" letter-spacing="1" font-family="{MONO}">{esc(kicker)}</text>
  <text x="62" y="47" fill="{TITLE_C}" font-size="16" font-weight="650" font-family="{SANS}">{esc(name)}</text>
  <path d="M324 28h10v10m0-10-11 11" fill="none" stroke="{ACCENT}" stroke-width="1.3" stroke-linecap="round" stroke-linejoin="round"/>
</svg>
"""


def manifesto_svg(mobile: bool) -> str:
    if mobile:
        body = ["I build software people", "can keep: native, offline-first", "desktop apps, privacy tools,",
                "and stores built to sell.", "", "No bloat. No dark patterns —", "just fast tools, gold finish."]
        tspans = "".join(
            f'<tspan x="24" dy="{0 if i == 0 else (30 if t == "" else 24)}">{esc(t)}</tspan>' for i, t in enumerate(body))
        return f"""{svg_open(480, 377, "Software you can keep.", "I build software people can keep: native, offline-first desktop apps, privacy-respecting tools, and e-commerce stores engineered to sell. No bloat, no dark patterns — just fast tools that do the job and look like gold doing it. Own your tools.")}
  <rect x=".5" y=".5" width="479" height="376" rx="16" fill="{PANEL}" stroke="{STROKE}"/>
  <path d="M0 34h26V9m0 25h29v23h19M26 34v40h20" transform="translate(378 18)" fill="none" stroke="{ACCENT}" stroke-opacity=".24" stroke-width="1.25"/>
  <text x="24" y="31" fill="{ACCENT_LT}" font-family="{MONO}" font-size="12" letter-spacing="1.7">DON PELY  /  MY NOTE</text>
  <text x="23" y="73" fill="{TITLE_C}" font-family="{SANS}" font-size="34" font-weight="650"><tspan x="24">Software you</tspan><tspan x="24" dy="36">can keep.</tspan></text>
  <text x="24" y="138" fill="{BODY}" font-family="{SANS}" font-size="18">{tspans}</text>
  <path d="M24 302H456" stroke="{STROKE}"/>
  <text x="24" y="327" fill="{ACCENT_LT}" font-family="{SANS}" font-size="17" font-style="italic">Own your tools.</text>
  <text x="456" y="353" text-anchor="end" fill="{ACCENT_LT}" font-family="{MONO}" font-size="13" letter-spacing=".45">Explore MuseCodeIcon</text>
</svg>
"""
    return f"""{svg_open(1000, 251, "Software you can keep.", "I build software people can keep: native, offline-first desktop apps, privacy-respecting tools, and e-commerce stores engineered to sell. No bloat, no dark patterns — just fast tools that do the job and look like gold doing it. Own your tools.")}
  <rect x=".5" y=".5" width="999" height="250" rx="16" fill="{PANEL}" stroke="{STROKE}"/>
  <path d="M0 34h26V9m0 25h29v23h19M26 34v40h20" transform="translate(888 18)" fill="none" stroke="{ACCENT}" stroke-opacity=".24" stroke-width="1.25"/>
  <text x="29" y="31" fill="{ACCENT_LT}" font-family="{MONO}" font-size="13" letter-spacing="1.7">DON PELY  /  MY NOTE</text>
  <text x="28" y="79" fill="{TITLE_C}" font-family="{SANS}" font-size="37" font-weight="650">Software you can keep.</text>
  <text x="29" y="112" fill="{BODY}" font-family="{SANS}" font-size="19"><tspan x="29" dy="0">I build software people can keep: native, offline-first desktop apps, privacy-respecting</tspan><tspan x="29" dy="26">tools, and e-commerce stores engineered to sell. No bloat, no dark patterns — just fast</tspan><tspan x="29" dy="26">tools that do the job and look like gold doing it.</tspan></text>
  <path d="M29 194H971" stroke="{STROKE}"/>
  <text x="29" y="219" fill="{ACCENT_LT}" font-family="{SANS}" font-size="17" font-style="italic">Own your tools.</text>
  <text x="971" y="219" text-anchor="end" fill="{ACCENT_LT}" font-family="{MONO}" font-size="13" letter-spacing=".45">Explore MuseCodeIcon ↗</text>
</svg>
"""


def bento_svg(kicker: str, name: str, l1: str, l2: str, w: int, mobile: bool, desc: str) -> str:
    arrow = "" if mobile else f'<path d="M{w-57} 142h12v12m0-12-13 13" fill="none" stroke="{ACCENT_LT}" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/>'
    tx = 22 if w > 400 else 27
    return f"""{svg_open(w, 178, name, desc)}
  <rect x="5.5" y="5.5" width="{w-11}" height="167" rx="16" fill="{PANEL}" stroke="{STROKE}"/>
  <path d="M0 8H58V48H99M32 8V74H99M58 48V99H122M99 48V23H138" transform="translate({w-167} 24)" fill="none" stroke="{ACCENT}" stroke-opacity=".20" stroke-width="1.25"/>
  <text x="{tx}" y="35" fill="{ACCENT_LT}" font-family="{MONO}" font-size="12" letter-spacing="1.2">{esc(kicker)}</text>
  <text x="{tx}" y="76" fill="{TITLE_C}" font-family="{SANS}" font-weight="650" font-size="35">{esc(name)}</text>
  <text x="{tx}" y="106" fill="{BODY}" font-family="{SANS}" font-size="17"><tspan x="{tx}">{esc(l1)}</tspan><tspan x="{tx}" dy="22">{esc(l2)}</tspan></text>
  {arrow}
  <path d="M{tx} 152h20" stroke="{ACCENT}" stroke-width="2" stroke-linecap="round"/>
</svg>
"""


def field_svg(repo: str, date: str, title: str, sub: str, sub2: str, tag: str, mobile: bool, desc: str) -> str:
    icon = ('<g transform="translate(850 20) scale(1.12)" fill="none" stroke="{a}" stroke-opacity=".55" stroke-width="1.25" stroke-linecap="round" stroke-linejoin="round">'
            '<path d="M0 14h21l9 16h21l10-20h19m-50 20v17h42"/><circle cx="0" cy="14" r="2.5"/><circle cx="30" cy="30" r="3"/><circle cx="80" cy="10" r="2.5"/><circle cx="72" cy="47" r="2.5"/></g>').format(a=ACCENT)
    if mobile:
        icon = icon.replace("translate(850 20) scale(1.12)", "translate(393 16) scale(.79)")
        return f"""{svg_open(480, 139, title, desc)}
  <rect x=".5" y="3.5" width="479" height="132" rx="13" fill="#211E16" stroke="{STROKE}"/>
  <path d="M25 13V126" stroke="{ACCENT}" stroke-opacity=".45"/>
  <circle cx="25" cy="34" r="4" fill="{ACCENT}"/>
  {icon}
  <text x="44" y="32" font-family="{MONO}" font-size="14" font-weight="600" fill="{ACCENT_LT}" letter-spacing="1.5">{esc(repo.upper())} / {esc(date.upper())}</text>
  <text x="44" y="66" font-family="{SANS}" font-size="27" font-weight="600" fill="{TITLE_C}">{esc(title)}</text>
  <text x="44" y="94" font-family="{SANS}" font-size="18" fill="{BODY}">{esc(sub)}</text>
  <text x="44" y="116" font-family="{SANS}" font-size="18" fill="{BODY}">{esc(sub2)}</text>
</svg>
"""
    return f"""{svg_open(1000, 116, title, desc)}
  <rect x=".5" y="3.5" width="999" height="109" rx="15" fill="#211E16" stroke="{STROKE}"/>
  <path d="M31 13V103" stroke="{ACCENT}" stroke-opacity=".45"/>
  <circle cx="31" cy="35" r="5" fill="{ACCENT}"/>
  {icon}
  <text x="65" y="31" font-family="{MONO}" font-size="13" font-weight="600" fill="{ACCENT_LT}" letter-spacing="1.5">{esc(repo.upper())} / {esc(date.upper())}</text>
  <text x="65" y="66" font-family="{SANS}" font-size="30" font-weight="600" fill="{TITLE_C}">{esc(title)}</text>
  <text x="65" y="94" font-family="{SANS}" font-size="17" fill="{BODY}">{esc(sub)}</text>
  <text x="851" y="98" font-family="{MONO}" font-size="11" font-weight="600" fill="{ACCENT_LT}" letter-spacing=".35">{esc(tag)}</text>
</svg>
"""


def pulse_svg(num: str, repo: str, desc: str, mobile: bool) -> str:
    if mobile:
        return f"""{svg_open(220, 84, repo, f"{desc} Open GitHub commit history.")}
  <rect x="0.5" y="3.5" width="215.5" height="77" rx="11" fill="{PANEL_ALT}" stroke="{STROKE}"/>
  <path d="M164 21h29m-10 0v13h15" fill="none" stroke="{ACCENT}" stroke-opacity=".48" stroke-width="1.2" stroke-linecap="round"/>
  <circle cx="164" cy="21" r="2.7" fill="{ACCENT}"/><circle cx="198" cy="34" r="2.7" fill="{ACCENT}"/>
  <text x="14" y="22" font-family="{MONO}" font-size="10.5" font-weight="600" fill="{ACCENT_LT}" letter-spacing="1">{num} / HISTORY</text>
  <text x="14" y="48" font-family="{SANS}" font-size="20" font-weight="600" fill="{TITLE_C}">{esc(repo)}</text>
  <text x="14" y="69" font-family="{SANS}" font-size="12" fill="{BODY}">{esc(desc)}</text>
</svg>
"""
    return f"""{svg_open(500, 89, repo, f"{desc} Open GitHub commit history.")}
  <rect x="0.5" y="3.5" width="495.5" height="82" rx="13" fill="{PANEL_ALT}" stroke="{STROKE}"/>
  <path d="M356 48h30l15-20h28l18 20h19m-65-20v31h32" fill="none" stroke="{ACCENT}" stroke-opacity=".48" stroke-width="1.2" stroke-linecap="round"/>
  <circle cx="356" cy="48" r="2.7" fill="{ACCENT}"/><circle cx="466" cy="48" r="2.7" fill="{ACCENT}"/>
  <text x="22" y="24" font-family="{MONO}" font-size="12" font-weight="600" fill="{ACCENT_LT}" letter-spacing="1">{num} / HISTORY</text>
  <text x="22" y="53" font-family="{SANS}" font-size="25" font-weight="600" fill="{TITLE_C}">{esc(repo)}</text>
  <text x="22" y="74" font-family="{SANS}" font-size="14" fill="{BODY}">{esc(desc)}</text>
</svg>
"""


def release_svg(name: str, version: str, status: str, date: str, mobile: bool) -> str:
    tag_icon = ('<g transform="translate({x} 17) scale({s})" fill="none" stroke="{a}" stroke-width="1.2" stroke-opacity=".67" stroke-linecap="round" stroke-linejoin="round">'
                '<path d="M2 9h28l6-6h25v22H36l-6-6H2"/><circle cx="2" cy="9" r="1.8"/><circle cx="2" cy="19" r="1.8"/><circle cx="50" cy="14" r="2.5"/></g>')
    if mobile:
        return f"""{svg_open(240, 101, f"{name} · {version} · {status.upper()} · {date}")}
  <rect x="0.5" y="3.5" width="235.5" height="94" rx="11" fill="{PANEL_ALT}" stroke="{STROKE}"/>
  {tag_icon.format(x=184, s="0.68", a=ACCENT)}
  <text x="16" y="25" font-family="{MONO}" font-size="13" font-weight="650" fill="{ACCENT_LT}">{esc(name.upper())}</text>
  <text x="16" y="59" font-family="{SANS}" font-size="25" font-weight="650" fill="{TITLE_C}">{esc(version)}</text>
  <text x="16" y="83" font-family="{MONO}" font-size="12" fill="{ACCENT_LT}">{esc(status.upper())} · {esc(date.upper())}</text>
</svg>
"""
    return f"""{svg_open(500, 95, f"{name} · {version} · {status.upper()} · {date}")}
  <rect x="0.5" y="3.5" width="495.5" height="88" rx="13" fill="{PANEL_ALT}" stroke="{STROKE}"/>
  {tag_icon.format(x=406, s="1", a=ACCENT)}
  <text x="22" y="25" font-family="{MONO}" font-size="12" font-weight="650" fill="{ACCENT_LT}">{esc(name.upper())}</text>
  <text x="22" y="56" font-family="{SANS}" font-size="28" font-weight="650" fill="{TITLE_C}">{esc(version)}</text>
  <text x="22" y="76" font-family="{MONO}" font-size="12" fill="{ACCENT_LT}">{esc(status.upper())} · {esc(date.upper())}</text>
</svg>
"""


HEADINGS = [
    ("01", "Find me", "social"),
    ("02", "Why I build", "note"),
    ("03", "Latest Obsessions", "projects"),
    ("04", "News & Commits", "news"),
    ("05", "Commit Pulse", "history"),
    ("06", "Latest Releases", "latest"),
]

SOCIALS = [
    ("IG", "PORTFOLIO", "@yourbossdonpely", "social-portfolio"),
    ("GH", "OPEN SOURCE", "@yourbossdonpely", "social-coven"),
    ("X", "ON X", "@YourBossDonPely", "social-x"),
    ("DEV", "COMMUNITY", "@yourbossdonpely", "social-discord"),
]

# kicker, name, line1, line2, canvas width, stem, description
BENTO = [
    ("01 / DESKTOP GUI", "MuseCodeIcon", "Desktop GUI for Meta's Muse Code CLI:", "threads, approvals, diffs, skills, MCP.", 660, "psyche",
     "Desktop GUI for Meta's Muse Code CLI. Threads, approvals, diffs, skills, MCP."),
    ("02 / WINDOWS", "Driver Radar", "Windows drivers, verified", "against Microsoft's catalog.", 340, "psyche-build",
     "Windows driver scanner verified against the Microsoft Update Catalog."),
    ("03 / AGENT SKILLS", "SkillGet", "56,000+ agent skills,", "one click to install.", 340, "coven",
     "56,000+ open-source agent skills harvested into local SKILL.md folders."),
    ("04 / DOWNLOADS", "ISDM", "Segmented, resumable download manager.", "Fast, gold, and relentless.", 660, "cave",
     "Segmented, resumable download manager. Fast, gold, and relentless."),
    ("05 / SYSTEM MONITOR", "TaskManagerOG", "Native, privacy-first system monitor", "for Windows, macOS and Linux.", 500, "chat",
     "Native, privacy-first system monitor for Windows, macOS and Linux."),
    ("06 / SYSTEM CLEANER", "OS Cleaner", "Cross-platform cleaner and disk", "analyzer. Tauri 2 + React.", 500, "code",
     "Cross-platform system cleaner and disk analyzer. Tauri 2 + React."),
]

NEWS = [
    ("MuseCodeIcon", "Dec 14", "v5.5.4 stable", "The newest desktop build is out now.", "The newest desktop build", "is out now.", "LATEST RELEASE", "field-psyche-stop",
     "MuseCodeIcon, Dec 14. v5.5.4 stable: the newest desktop build is out now."),
    ("ISDM", "Dec 12", "v10.2.0", "Frameless dialogs, live theme, curved list card.", "Frameless dialogs,", "live theme, curved list card.", "STABLE", "field-cave-antigravity",
     "ISDM, Dec 12. v10.2.0: frameless dialogs, live theme, curved list card."),
    ("TaskManagerOG", "Dec 12", "v0.3.2 pre-release", "The native monitor keeps climbing.", "The native monitor", "keeps climbing.", "PRE-RELEASE", "field-chat-preview",
     "TaskManagerOG, Dec 12. v0.3.2 pre-release: the native monitor keeps climbing."),
]

PULSE = [
    ("01", "MuseCodeIcon", "Threads, diffs, skills.", "pulse-compass"),
    ("02", "ISDM", "Segmented and resumable.", "pulse-code"),
    ("03", "TaskManagerOG", "Native system monitor.", "pulse-psyche"),
    ("04", "Don PELY", "Profile & portfolio.", "pulse-profile"),
]

RELEASES = [
    ("MuseCodeIcon", "v5.5.4", "stable", "DEC 14, 2026", "coven"),
    ("ISDM", "v10.2.0-isdm", "stable", "DEC 12, 2026", "cave"),
    ("DriverRadar", "v2.1.4", "stable", "DEC 10, 2026", "chat"),
    ("TaskManagerOG", "v0.3.2", "pre-release", "DEC 12, 2026", "code"),
]

LEGACY = [
    ("NetMonitor", "v0.2.6", "Floating traffic monitor.", "psyche"),
    ("SSD Cloner", "v1.2.0", "Backup, imaging, migration.", "river"),
    ("SkillGet", "v0.5.0", "56,000 agent skills, one click.", "chat"),
]


def main() -> None:
    for d in (ASSETS / "profile-headings", NOW, ASSETS / "profile-bento", ASSETS / "profile-releases"):
        d.mkdir(parents=True, exist_ok=True)
    headings_dir = ASSETS / "profile-headings"
    bento_dir = ASSETS / "profile-bento"
    releases_dir = ASSETS / "profile-releases"
    (ASSETS / "coven-terminal-animated.svg").write_text(hero_svg(True), encoding="utf-8")
    (ASSETS / "coven-terminal.svg").write_text(hero_svg(False), encoding="utf-8")
    for num, title, stem in HEADINGS:
        (headings_dir / f"{stem}.svg").write_text(heading_svg(num, title, False), encoding="utf-8")
        (headings_dir / f"{stem}-mobile.svg").write_text(heading_svg(num, title, True), encoding="utf-8")
    for badge, kicker, name, stem in SOCIALS:
        (NOW / f"{stem}-wide.svg").write_text(social_svg(badge, kicker, name, False), encoding="utf-8")
        (NOW / f"{stem}.svg").write_text(social_svg(badge, kicker, name, True), encoding="utf-8")
    (bento_dir / "manifesto.svg").write_text(manifesto_svg(False), encoding="utf-8")
    (bento_dir / "manifesto-mobile.svg").write_text(manifesto_svg(True), encoding="utf-8")
    for kicker, name, l1, l2, w, stem, desc in BENTO:
        (bento_dir / f"{stem}.svg").write_text(bento_svg(kicker, name, l1, l2, w, False, desc), encoding="utf-8")
        (bento_dir / f"{stem}-mobile.svg").write_text(bento_svg(kicker, name, l1, l2, w, True, desc), encoding="utf-8")
    for repo, date, title, sub, m1, m2, tag, stem, desc in NEWS:
        (NOW / f"{stem}.svg").write_text(field_svg(repo, date, title, sub, m1, tag, False, desc), encoding="utf-8")
        (NOW / f"{stem}-mobile.svg").write_text(field_svg(repo, date, title, m1, m2, tag, True, desc), encoding="utf-8")
    for num, repo, desc, stem in PULSE:
        (NOW / f"{stem}.svg").write_text(pulse_svg(num, repo, desc, False), encoding="utf-8")
        (NOW / f"{stem}-mobile.svg").write_text(pulse_svg(num, repo, desc, True), encoding="utf-8")
    for name, ver, status, date, stem in RELEASES:
        (releases_dir / f"{stem}.svg").write_text(release_svg(name, ver, status, date, False), encoding="utf-8")
        (releases_dir / f"{stem}-mobile.svg").write_text(release_svg(name, ver, status, date, True), encoding="utf-8")
    for name, ver, desc, stem in LEGACY:
        (NOW / f"{stem}.svg").write_text(release_svg(name, ver, "stable", "", False).replace("STABLE · ", ""), encoding="utf-8")
    print("wrote assets (hero, headings, social, manifesto, bento, field, pulse, releases, legacy)")


if __name__ == "__main__":
    main()
