"""Copy BunsDev's profile assets exactly, then swap only the words to Don PELY's.

Method (owner-directed 2026-12-14, copy one-to-one):
1. Download every asset referenced by inspiration/README.md from
   BunsDev/BunsDev main into assets/ at the same paths, byte-for-byte
   (including the animated dragon hero coven-terminal.webp/.png).
2. In each SVG, replace TEXT strings only (title/desc/text nodes) with
   Don PELY equivalents. No coordinate, color, font or path changes.
3. Rewrite README.md from inspiration/README.md replacing only href/alt
   values (links to Don PELY's own profiles/repos, yourbossdonpely raw URLs).

Usage:  python tools/apply_writeup.py
Requires network on first run (downloads from raw.githubusercontent.com).
"""
from __future__ import annotations

import re
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
ASSETS = ROOT / "assets"
BASE = "https://raw.githubusercontent.com/BunsDev/BunsDev/main/"
INSPIRATION = ROOT / "inspiration" / "README.md"

# Per-file text swaps. Keys match by suffix stem; applied longest-first.
# Value: list of (old, new) exact substrings from the reference file.
P = "assets/profile-bento/"
N = "assets/profile-now/"
R = "assets/profile-releases/"

SWAPS: dict[str, list[tuple[str, str]]] = {
    N + "social-portfolio-wide.svg": [
        ("BunsDev.com · PORTFOLIO", "Instagram · PORTFOLIO"),
        (">BunsDev.com<", ">@yourbossdonpely<"),
    ],
    N + "social-portfolio.svg": [
        ("BunsDev.com · PORTFOLIO", "Instagram · PORTFOLIO"),
        (">BunsDev.com<", ">Instagram<"),
    ],
    N + "social-coven-wide.svg": [
        ("OpenCoven · OPEN SOURCE", "GitHub · OPEN SOURCE"),
        (">OpenCoven<", ">GitHub<"),
    ],
    N + "social-coven.svg": [
        ("OpenCoven · OPEN SOURCE", "GitHub · OPEN SOURCE"),
        (">OpenCoven<", ">GitHub<"),
    ],
    N + "social-x-wide.svg": [("@BunsDev", "@YourBossDonPely")],
    N + "social-x.svg": [("@BunsDev", "YourBossDonPely")],
    N + "social-discord-wide.svg": [
        ("Discord · COMMUNITY", "DEV · COMMUNITY"),
        (">Discord<", ">DEV<"),
    ],
    N + "social-discord.svg": [
        ("Discord · COMMUNITY", "DEV · COMMUNITY"),
        (">Discord<", ">DEV<"),
    ],
    P + "manifesto.svg": [
        ("The future is not given — it is made.", "Software you can keep."),
        ("OPENCOVEN  /  FOUNDER'S NOTE", "YOURBOSSDONPELY  /  MY NOTE"),
        ("Summon Dolls, not Marionnettes.", "Own your tools."),
        ("Explore OpenCoven ↗", "Explore MuseCodeIcon ↗"),
        ("I build OpenCoven for people who want AI they can keep: familiars with a durable identity, work you can inspect, and permissions you control. I care about what happens after the demo: can you pick up the work tomorrow, see what changed, and decide what happens next? Summon Dolls, not Marionnettes.",
         "I build software people can keep: native, offline-first desktop apps, privacy-respecting tools, and e-commerce stores engineered to sell. No bloat, no dark patterns — just fast tools that do the job and look like gold doing it. Own your tools."),
        ("I build OpenCoven for people who want AI they can keep: familiars with a durable identity,",
         "I build software people can keep: native, offline-first desktop apps, privacy-respecting"),
        ("work you can inspect, and permissions you control. I care about what happens after the demo:",
         "tools, and e-commerce stores engineered to sell. No bloat, no dark patterns — just fast"),
        ("can you pick up the work tomorrow, see what changed, and decide what happens next?",
         "tools that do the job and look like gold doing it."),
    ],
    P + "manifesto-mobile.svg": [
        ("The future is not given —", "Software you"),
        ("it is made.", "can keep."),
        ("OPENCOVEN  /  FOUNDER'S NOTE", "YOURBOSSDONPELY  /  MY NOTE"),
        ("Summon Dolls, not Marionnettes.", "Own your tools."),
        ("Explore OpenCoven", "Explore MuseCodeIcon"),
        ("I build OpenCoven for people who want AI they can keep: familiars with a durable identity, work you can inspect, and permissions you control. I care about what happens after the demo: can you pick up the work tomorrow, see what changed, and decide what happens next? Summon Dolls, not Marionnettes.",
         "I build software people can keep: native, offline-first desktop apps, privacy-respecting tools, and e-commerce stores engineered to sell. No bloat, no dark patterns — just fast tools that do the job and look like gold doing it. Own your tools."),
        ("I build OpenCoven for people who want AI", "I build software people"),
        ("they can keep: familiars with a durable", "can keep: native, offline-first"),
        ("identity, work you can inspect, and", "desktop apps, privacy tools,"),
        ("permissions you control.", "and stores built to sell."),
        ("I care about what happens after the demo:", "No bloat. No dark patterns —"),
        ("can you pick up the work tomorrow, see", "just fast tools that do"),
        ("what changed, and decide what happens next?", "the job, gold finish."),
    ],
}

BENTO_SWAPS = {
    "psyche": [
        ("An experimental protocol for tasks, approvals, and receipts across restarts.",
         "Desktop GUI for Meta's Muse Code CLI. Threads, approvals, diffs, skills, MCP."),
        ("01 / ORCHESTRATION", "01 / DESKTOP GUI"),
        ("An experimental protocol for tasks,", "Desktop GUI for Meta's Muse Code CLI:"),
        ("approvals, and receipts across restarts.", "threads, approvals, diffs, skills, MCP."),
        (">Psyche<", ">MuseCodeIcon<"),
    ],
    "psyche-build": [
        ("Parallel coding agents. Separate Git worktrees.",
         "Windows driver scanner verified against the Microsoft Update Catalog."),
        ("02 / DESKTOP", "02 / WINDOWS"),
        ("Parallel coding agents.", "Windows drivers, verified"),
        ("Separate Git worktrees.", "against Microsoft's catalog."),
        (">Psyche Build<", ">Driver Radar<"),
    ],
    "coven": [
        ("Run local coding agents. Reconnect to the work.",
         "56,000+ agent skills harvested into local SKILL.md folders."),
        ("03 / RUNTIME", "03 / AGENT SKILLS"),
        ("Run local coding agents.", "56,000+ agent skills,"),
        ("Reconnect to the work.", "one click to install."),
        (">Coven<", ">SkillGet<"),
    ],
    "cave": [
        ("One desktop workspace for projects, local agent sessions, and familiar chats.",
         "Segmented, resumable download manager. Fast, gold, and relentless."),
        ("04 / WORKSPACE", "04 / DOWNLOADS"),
        ("One desktop workspace for projects,", "Segmented, resumable download manager."),
        ("local agent sessions, and familiar chats.", "Fast, gold, and relentless."),
        (">Coven Cave<", ">ISDM<"),
    ],
    "chat": [
        ("One ongoing conversation for each familiar.",
         "Native, privacy-first system monitor for Windows, macOS and Linux."),
        ("05 / CONVERSATION", "05 / SYSTEM MONITOR"),
        ("One ongoing conversation", "Native, privacy-first system monitor"),
        ("for each familiar.", "for Windows, macOS and Linux."),
        (">Coven Chat<", ">TaskManagerOG<"),
    ],
    "code": [
        ("Branch conversations and review diffs in a Rust terminal.",
         "Cross-platform system cleaner and disk analyzer. Tauri 2 + React."),
        ("06 / TERMINAL", "06 / SYSTEM CLEANER"),
        ("Branch conversations and", "Cross-platform cleaner and disk"),
        ("review diffs in a Rust terminal.", "analyzer. Tauri 2 + React."),
        (">Coven Code<", ">OS Cleaner<"),
    ],
}
for stem, swaps in BENTO_SWAPS.items():
    SWAPS[P + stem + ".svg"] = swaps
    SWAPS[P + stem + "-mobile.svg"] = swaps

SWAPS[N + "field-psyche-stop.svg"] = [
    ("Psyche, Dec 11. Stop between workers: the verifier never entered after Stop. The tested Apple Silicon pair passed 14 installed cases.",
     "MuseCodeIcon, Dec 14. v5.5.4 stable: the newest desktop build is out now."),
    ("PSYCHE / DEC 11", "MUSECODEICON / DEC 14"),
    ("The pending verifier stayed blocked in installed Apple Silicon tests.", "The newest desktop build is out now."),
    ("TEST RECORD", "LATEST RELEASE"),
    (">Stop between workers<", ">v5.5.4 stable<"),
]
SWAPS[N + "field-psyche-stop-mobile.svg"] = [
    ("Psyche, Dec 11. Stop between workers: the verifier never entered after Stop. The tested Apple Silicon pair passed 14 installed cases.",
     "MuseCodeIcon, Dec 14. v5.5.4 stable: the newest desktop build is out now."),
    ("PSYCHE / DEC 11", "MUSECODEICON / DEC 14"),
    ("A pending verifier never started.", "The newest desktop build"),
    ("14 installed checks on Apple Silicon.", "is out now."),
    (">Stop between workers<", ">v5.5.4 stable<"),
]
SWAPS[N + "field-cave-antigravity.svg"] = [
    ("Coven Cave, Dec 10. Local Antigravity board tasks route through Chat. Merged source, not a release.",
     "ISDM, Dec 12. v10.2.0: frameless dialogs, live theme, curved list card."),
    ("COVEN CAVE / DEC 10", "ISDM / DEC 12"),
    ("Local Antigravity board tasks route through Chat. Merged; not a release.", "Frameless dialogs, live theme, curved list card."),
    ("MERGED PR", "STABLE"),
    (">Antigravity, locally<", ">v10.2.0<"),
]
SWAPS[N + "field-cave-antigravity-mobile.svg"] = [
    ("Coven Cave, Dec 10. Local Antigravity board tasks route through Chat. Merged source, not a release.",
     "ISDM, Dec 12. v10.2.0: frameless dialogs, live theme, curved list card."),
    ("COVEN CAVE / DEC 10", "ISDM / DEC 12"),
    ("Local board tasks route through Chat.", "Frameless dialogs,"),
    ("Merged; not a release.", "live theme, curved list card."),
    (">Antigravity, locally<", ">v10.2.0<"),
]
SWAPS[N + "field-chat-preview.svg"] = [
    ("Coven Chat, Dec 10. The v0.1.7 preview adds a rounded chat card and a collapsible familiar rail.",
     "TaskManagerOG, Dec 12. v0.3.2 pre-release: the native monitor keeps climbing."),
    ("COVEN CHAT / DEC 10", "TASKMANAGEROG / DEC 12"),
    ("A rounded chat card and a collapsible familiar rail in the v0.1.7 preview.", "The native monitor keeps climbing."),
    ("PREVIEW NOTES", "PRE-RELEASE"),
    (">A calmer Chat window<", ">v0.3.2 pre-release<"),
]
SWAPS[N + "field-chat-preview-mobile.svg"] = [
    ("Coven Chat, Dec 10. The v0.1.7 preview adds a rounded chat card and a collapsible familiar rail.",
     "TaskManagerOG, Dec 12. v0.3.2 pre-release: the native monitor keeps climbing."),
    ("COVEN CHAT / DEC 10", "TASKMANAGEROG / DEC 12"),
    ("Avatar rail, one rounded chat card.", "The native monitor"),
    ("Available in the v0.1.7 preview.", "keeps climbing."),
    (">A calmer Chat window<", ">v0.3.2 pre-release<"),
]

PULSE_SWAPS = {
    "pulse-compass": [
        ("Mission briefs &amp; evidence. Open GitHub commit history.", "Threads, diffs, skills. Open GitHub commit history."),
        ("Mission briefs &amp; evidence", "Threads, diffs, skills."),
        (">Compass<", ">MuseCodeIcon<"),
    ],
    "pulse-code": [
        ("Terminal workflow. Open GitHub commit history.", "Segmented and resumable. Open GitHub commit history."),
        (">Terminal workflow<", ">Segmented and resumable.<"),
        (">Coven Code<", ">ISDM<"),
    ],
    "pulse-psyche": [
        ("Orchestration protocol. Open GitHub commit history.", "Native system monitor. Open GitHub commit history."),
        (">Orchestration protocol<", ">Native system monitor.<"),
        (">Psyche<", ">TaskManagerOG<"),
    ],
    "pulse-profile": [
        (">BunsDev<", ">YourBossDonPely<"),
    ],
}
for stem, swaps in PULSE_SWAPS.items():
    SWAPS[N + stem + ".svg"] = swaps
    SWAPS[N + stem + "-mobile.svg"] = swaps

RELEASE_SWAPS = {
    "coven": [
        ("Coven · v0.5.3 · STABLE · DEC 12, 2026", "MuseCodeIcon · v5.5.4 · STABLE · DEC 14, 2026"),
        (">COVEN<", ">MUSECODEICON<"),
        ("v0.5.3", "v5.5.4"),
        ("STABLE · DEC 12, 2026", "STABLE · DEC 14, 2026"),
    ],
    "cave": [
        ("Coven Cave · v0.5.25 · STABLE · DEC 14, 2026", "ISDM · v10.2.0-isdm · STABLE · DEC 12, 2026"),
        (">COVEN CAVE<", ">ISDM<"),
        ("v0.5.25", "v10.2.0-isdm"),
        ("STABLE · DEC 14, 2026", "STABLE · DEC 12, 2026"),
    ],
    "chat": [
        ("Coven Chat · v0.1.10 · PREVIEW · DEC 14, 2026", "DriverRadar · v2.1.4 · STABLE · DEC 10, 2026"),
        (">COVEN CHAT<", ">DRIVERRADAR<"),
        ("v0.1.10", "v2.1.4"),
        ("PREVIEW · DEC 14, 2026", "STABLE · DEC 10, 2026"),
    ],
    "code": [
        ("Coven Code · v0.9.4 · STABLE · DEC 03, 2026", "TaskManagerOG · v0.3.2 · PRE-RELEASE · DEC 12, 2026"),
        (">COVEN CODE<", ">TASKMANAGEROG<"),
        ("v0.9.4", "v0.3.2"),
        ("STABLE · DEC 03, 2026", "PRE-RELEASE · DEC 12, 2026"),
    ],
}
for stem, swaps in RELEASE_SWAPS.items():
    SWAPS[R + stem + ".svg"] = swaps
    SWAPS[R + stem + "-mobile.svg"] = swaps

SWAPS[N + "psyche.svg"] = [
    ("Psyche: RUN THE DEMO", "NetMonitor: FLOATING MONITOR"),
    ("RUN THE DEMO", "FLOATING MONITOR"),
    ("Follow a work receipt", "Floating traffic monitor"),
    ("through a restart.", "for the desktop."),
    (">Psyche<", ">NetMonitor<"),
]
SWAPS[N + "river.svg"] = [
    ("River Oaks: EXPLORE THE WORLD", "SSD Cloner: BACKUP AND MIGRATION"),
    ("EXPLORE THE WORLD", "BACKUP AND MIGRATION"),
    ("A multiplayer Pink Jet-Age", "Backup, imaging and"),
    ("take on Houston.", "migration."),
    (">River Oaks<", ">SSD Cloner<"),
]
SWAPS[N + "chat.svg"] = [
    ("Coven Chat: TRY THE APP", "SkillGet: TRY THE APP"),
    ("One ongoing chat", "56,000 agent skills,"),
    ("per familiar.", "one click to install."),
    (">Coven Chat<", ">SkillGet<"),
]

README_SWAPS: list[tuple[str, str]] = [
    ("raw.githubusercontent.com/BunsDev/BunsDev", "raw.githubusercontent.com/yourbossdonpely/yourbossdonpely"),
    ('alt="Val Alexander, founder of OpenCoven, builds agent systems, developer tools, and worlds you can explore. OpenCoven’s dragon breathes rainbow fire over a terminal banner reading AI that can stay."',
     'alt="YourBossDonPely, full-stack software engineer, builds desktop apps, developer tools, and stores you can buy from. A dragon breathes rainbow fire over a terminal banner reading Own your tools."'),
    ('href="https://bunsdev.com"', 'href="https://www.instagram.com/yourbossdonpely"'),
    ('alt="BunsDev.com · PORTFOLIO"', 'alt="Instagram · PORTFOLIO"'),
    ('href="https://opencoven.ai"><picture><source media="(max-width: 600px)" srcset="assets/profile-now/social-coven.svg"',
     'href="https://github.com/yourbossdonpely"><picture><source media="(max-width: 600px)" srcset="assets/profile-now/social-coven.svg"'),
    ('alt="OpenCoven · OPEN SOURCE"', 'alt="GitHub · OPEN SOURCE"'),
    ('href="https://x.com/BunsDev"', 'href="https://x.com/YourBossDonPely"'),
    ('alt="@BunsDev · ON X"', 'alt="@YourBossDonPely · ON X"'),
    ('href="https://discord.gg/opencoven"', 'href="https://dev.to/yourbossdonpely"'),
    ('alt="Discord · COMMUNITY"', 'alt="DEV · COMMUNITY"'),
    ('<a href="https://opencoven.ai">', '<a href="https://github.com/yourbossdonpely/musecodeicon">'),
    ('alt="The future is not given — it is made. I build OpenCoven for people who want AI they can keep: familiars with a durable identity, work you can inspect, and permissions you control. I care about what happens after the demo: can you pick up the work tomorrow, see what changed, and decide what happens next? Summon Dolls, not Marionnettes. Explore OpenCoven."',
     'alt="Software you can keep. I build software people can keep: native, offline-first desktop apps, privacy-respecting tools, and e-commerce stores engineered to sell. No bloat, no dark patterns — just fast tools that do the job and look like gold doing it. Own your tools. Explore MuseCodeIcon."'),
    ('href="https://github.com/OpenCoven/psyche"', 'href="https://github.com/yourbossdonpely/musecodeicon"'),
    ('alt="Psyche: An experimental protocol for tasks, approvals, and receipts across restarts."',
     'alt="MuseCodeIcon: Desktop GUI for Meta\'s Muse Code CLI. Threads, approvals, diffs, skills, MCP."'),
    ('href="https://github.com/OpenCoven/psyche-build"', 'href="https://github.com/yourbossdonpely/driver-radar"'),
    ('alt="Psyche Build: Parallel coding agents. Separate Git worktrees."',
     'alt="Driver Radar: Windows driver scanner verified against the Microsoft Update Catalog."'),
    ('href="https://github.com/OpenCoven/coven"', 'href="https://github.com/yourbossdonpely/skillget"'),
    ('alt="Coven: Run local coding agents. Reconnect to the work."',
     'alt="SkillGet: 56,000+ open-source agent skills harvested into local SKILL.md folders."'),
    ('href="https://github.com/OpenCoven/coven-cave"', 'href="https://github.com/yourbossdonpely/isdm"'),
    ('alt="Coven Cave: One desktop workspace for projects, local agent sessions, and familiar chats."',
     'alt="ISDM: Segmented, resumable download manager. Fast, gold, and relentless."'),
    ('href="https://github.com/OpenCoven/chat"', 'href="https://github.com/yourbossdonpely/tmog-taskmanager"'),
    ('alt="Coven Chat: One ongoing conversation for each familiar."',
     'alt="TaskManagerOG: Native, privacy-first system monitor for Windows, macOS and Linux."'),
    ('href="https://github.com/OpenCoven/coven-code"', 'href="https://github.com/yourbossdonpely/oscleaner"'),
    ('alt="Coven Code: Branch conversations and review diffs in a Rust terminal."',
     'alt="OS Cleaner: Cross-platform system cleaner and disk analyzer. Tauri 2 + React."'),
    ('href="https://github.com/OpenCoven/psyche/blob/070f8c74357c1d78bfbcc59745034c1b48b028ec/profiles/operator-demo/README.md"',
     'href="https://github.com/yourbossdonpely/netmonitor/releases"'),
    ('alt="Psyche: Follow a work receipt through a restart."', 'alt="NetMonitor: Floating traffic monitor for the desktop."'),
    ('href="https://github.com/BunsDev/river-oaks"', 'href="https://github.com/yourbossdonpely/ssdcloner/releases"'),
    ('alt="River Oaks: A multiplayer Pink Jet-Age take on Houston."', 'alt="SSD Cloner: Backup, imaging and migration."'),
    ('href="https://github.com/OpenCoven/chat/releases"', 'href="https://github.com/yourbossdonpely/skillget/releases"'),
    ('alt="Coven Chat: One ongoing chat per familiar."', 'alt="SkillGet: 56,000 agent skills in one click."'),
    ('href="https://github.com/OpenCoven/psyche/pull/156"', 'href="https://github.com/yourbossdonpely/musecodeicon/releases/tag/v5.5.4"'),
    ('alt="Psyche, Dec 11. Stop between workers: the verifier never entered after Stop. The tested Apple Silicon pair passed 14 installed cases."',
     'alt="MuseCodeIcon, Dec 14. v5.5.4 stable: the newest desktop build is out now."'),
    ('href="https://github.com/OpenCoven/coven-cave/pull/6888"', 'href="https://github.com/yourbossdonpely/isdm/releases/tag/v10.2.0-isdm"'),
    ('alt="Coven Cave, Dec 10. Local Antigravity board tasks route through Chat. Merged source, not a release."',
     'alt="ISDM, Dec 12. v10.2.0: frameless dialogs, live theme, curved list card."'),
    ('href="https://github.com/OpenCoven/chat/releases/tag/v0.1.7"', 'href="https://github.com/yourbossdonpely/tmog-taskmanager/releases/tag/v0.3.2"'),
    ('alt="Coven Chat, Dec 10. The v0.1.7 preview adds a rounded chat card and a collapsible familiar rail."',
     'alt="TaskManagerOG, Dec 12. v0.3.2 pre-release: the native monitor keeps climbing."'),
    ('href="https://github.com/OpenCoven/coven-compass/commits/main"', 'href="https://github.com/yourbossdonpely/musecodeicon/commits/main"'),
    ('alt="Compass GitHub commit history. Mission briefs &amp; evidence."', 'alt="MuseCodeIcon GitHub commit history. Threads, diffs, skills."'),
    ('href="https://github.com/OpenCoven/coven-code/commits/main"', 'href="https://github.com/yourbossdonpely/isdm/commits/main"'),
    ('alt="Coven Code GitHub commit history. Terminal workflow."', 'alt="ISDM GitHub commit history. Segmented and resumable."'),
    ('href="https://github.com/OpenCoven/psyche/commits/main"', 'href="https://github.com/yourbossdonpely/tmog-taskmanager/commits/main"'),
    ('alt="Psyche GitHub commit history. Orchestration protocol."', 'alt="TaskManagerOG GitHub commit history. Native system monitor."'),
    ('href="https://github.com/BunsDev/BunsDev/commits/main"', 'href="https://github.com/yourbossdonpely/yourbossdonpely/commits/main"'),
    ('alt="BunsDev GitHub commit history. Profile &amp; portfolio."', 'alt="YourBossDonPely GitHub commit history. Profile &amp; portfolio."'),
    ('href="https://github.com/OpenCoven/coven/releases/tag/v0.5.3"', 'href="https://github.com/yourbossdonpely/musecodeicon/releases/tag/v5.5.4"'),
    ('alt="Coven: v0.5.3, stable, published 2026-12-12."', 'alt="MuseCodeIcon: v5.5.4, stable, published 2026-12-14."'),
    ('href="https://github.com/OpenCoven/coven-cave/releases/tag/v0.5.25"', 'href="https://github.com/yourbossdonpely/isdm/releases/tag/v10.2.0-isdm"'),
    ('alt="Coven Cave: v0.5.25, stable, published 2026-12-14."', 'alt="ISDM: v10.2.0, stable, published 2026-12-12."'),
    ('href="https://github.com/OpenCoven/chat/releases/tag/v0.1.10"', 'href="https://github.com/yourbossdonpely/driver-radar/releases/tag/v2.1.4"'),
    ('alt="Coven Chat: v0.1.10, public preview, published 2026-12-14."', 'alt="DriverRadar: v2.1.4, stable, published 2026-12-10."'),
    ('href="https://github.com/OpenCoven/coven-code/releases/tag/v0.9.4"', 'href="https://github.com/yourbossdonpely/tmog-taskmanager/releases/tag/v0.3.2"'),
    ('alt="Coven Code: v0.9.4, stable, published 2026-12-03."', 'alt="TaskManagerOG: v0.3.2, pre-release, published 2026-12-12."'),
]


def referenced_assets() -> list[str]:
    text = INSPIRATION.read_text(encoding="utf-8")
    refs = set(re.findall(r'(?:src|srcset)="(?:\./)?(assets/[^"]+)"', text))
    refs |= set(re.findall(r'(?:src|srcset)="https://raw\.githubusercontent\.com/BunsDev/BunsDev/refs/heads/main/(assets/[^"]+)"', text))
    return sorted(refs)


def main() -> None:
    failures: list[str] = []
    for rel in referenced_assets():
        dest = ASSETS / rel.removeprefix("assets/")
        dest.parent.mkdir(parents=True, exist_ok=True)
        cache = ROOT / ".local" / "ref" / rel
        if cache.exists() and cache.stat().st_size > 0:
            dest.write_bytes(cache.read_bytes())
        else:
            urllib.request.urlretrieve(BASE + rel, dest)
        text = dest.read_text(encoding="utf-8") if rel.endswith(".svg") else None
        swaps = SWAPS.get(rel, [])
        # headings are generic words already; they need no swap
        for old, new in sorted(swaps, key=lambda p: -len(p[0])):
            if text is None or old not in text:
                failures.append(f"{rel}: swap source not found: {old[:70]!r}")
            else:
                text = text.replace(old, new)
        if text is not None:
            dest.write_text(text, encoding="utf-8")
        print(f"copied {rel}")

    readme = INSPIRATION.read_text(encoding="utf-8")
    for old, new in README_SWAPS:
        if old not in readme:
            failures.append(f"README swap source not found: {old[:70]!r}")
        readme = readme.replace(old, new)
    (ROOT / "README.md").write_text(readme, encoding="utf-8")

    if failures:
        print("FAIL")
        for f in failures:
            print(f" - {f}")
        raise SystemExit(1)
    print("done: assets copied byte-for-byte, text swapped, README rewritten from inspiration")


if __name__ == "__main__":
    main()
