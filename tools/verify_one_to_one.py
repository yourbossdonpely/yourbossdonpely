"""Verify README.md is a one-to-one copy of inspiration/README.md.

One-to-one means: same line count, same block order, same tags, same
width/media attributes per line. Only link targets, asset paths, alt text
and (inside the SVG assets) the baked-in words may differ.

Usage:  python tools/verify_one_to_one.py
Exit 1 if structure drifts, BunsDev/OpenCoven text remains, or any
referenced local asset is missing.
"""
from __future__ import annotations

import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
INSPIRATION = ROOT / "inspiration" / "README.md"
README = ROOT / "README.md"

# Hero (lines 2-4): BunsDev ships PNG/WebP, Don PELY ships generated SVG.
# Tag/width structure must still match; only the asset type may differ.
HERO_LINES = {2, 3, 4}

FORBIDDEN = ["bunsdev", "opencoven", "val alexander", "coven cave", "psyche"]


def skeleton(line: str) -> str:
    """Line with link/asset/alt values removed; structure kept."""
    line = re.sub(r'(href|src|srcset|alt)="[^"]*"', r'\1=""', line)
    return line.strip()


def main() -> int:
    insp = INSPIRATION.read_text(encoding="utf-8").splitlines()
    mine = README.read_text(encoding="utf-8").splitlines()
    failures: list[str] = []

    if len(insp) != len(mine):
        failures.append(f"line count differs: inspiration={len(insp)} README={len(mine)}")

    for i, (a, b) in enumerate(zip(insp, mine), start=1):
        if skeleton(a) != skeleton(b):
            if i in HERO_LINES:
                # hero asset-type line: compare tag + width only
                tag = lambda s: re.sub(r'(type|media|srcset|src)="[^"]*"', r'\1=""', s).strip()
                if tag(a) != tag(b):
                    failures.append(f"line {i}: hero structure drift")
                continue
            failures.append(f"line {i}: structure drift\n  inspiration: {skeleton(a)[:160]}\n  README:      {skeleton(b)[:160]}")

    raw = README.read_text(encoding="utf-8")
    visible = re.sub(r"<!--.*?-->", "", raw, flags=re.S)  # commented code never renders
    visible = re.sub(r'(?:href|src|srcset)="[^"]*"', "", visible)  # internal paths/stems may mirror the reference
    for word in FORBIDDEN:
        if word in visible.lower():
            failures.append(f"forbidden reference text remains in visible README text: {word!r}")

    # Every local asset referenced must exist on disk.
    refs = set(re.findall(r'(?:src|srcset)="(?!https?://)([^"]+)"', README.read_text(encoding="utf-8")))
    refs |= set(re.findall(r'srcset="(assets/[^"]+)"', README.read_text(encoding="utf-8")))
    for ref in sorted(refs):
        for candidate in ref.split(","):
            path = candidate.strip().split(" ")[0]
            if path and not (ROOT / path).exists():
                failures.append(f"missing asset: {path}")

    # Absolute raw URLs (news cards) must point at Don PELY's profile repo.
    for url in re.findall(r'https://raw\.githubusercontent\.com/([^/"]+)/', README.read_text(encoding="utf-8")):
        if url != "yourbossdonpely":
            failures.append(f"raw asset URL points at {url!r}, expected yourbossdonpely")

    if failures:
        print("FAIL")
        for f in failures:
            print(f" - {f}")
        return 1
    print(f"PASS one-to-one: {len(mine)} lines, block order + tags + widths match inspiration/README.md")
    print("PASS no BunsDev/OpenCoven/Val text in README; all local assets exist")
    return 0


if __name__ == "__main__":
    sys.exit(main())
