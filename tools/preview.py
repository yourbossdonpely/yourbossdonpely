"""Render README.md into a local preview page (.local/preview.html).

GitHub renders this README above the pins on a dark profile page; this
preview puts the same markup in a 900px column on the same near-black
background so the page can be eyeballed/screenshotted before pushing.

Usage:  python tools/preview.py   ->   .local/preview.html
"""
from __future__ import annotations

import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / ".local" / "preview.html"


def main() -> None:
    body = (ROOT / "README.md").read_text(encoding="utf-8")
    body = re.sub(r"<!--.*?-->", "", body, flags=re.S)
    # preview.html lives in .local/, assets live in ../assets/
    body = body.replace('src="assets/', 'src="../assets/').replace('srcset="assets/', 'srcset="../assets/')
    body = body.replace('src="./assets/', 'src="../assets/').replace('srcset="./assets/', 'srcset="../assets/')
    # News cards use absolute raw.githubusercontent URLs (as on GitHub);
    # locally they would show the last pushed copy, not this build.
    body = body.replace(
        "https://raw.githubusercontent.com/yourbossdonpely/yourbossdonpely/refs/heads/main/",
        "../",
    )
    page = f"""<!doctype html>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Don PELY profile preview</title>
<style>
  body {{ margin:0; background:#0d1117; font-family:-apple-system,'Segoe UI',sans-serif; }}
  main {{ max-width:900px; margin:0 auto; padding:24px 16px 64px; }}
  img {{ max-width:100%; height:auto; }}
</style>
<main>
{body}
</main>
"""
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(page, encoding="utf-8")
    print(f"wrote {OUT}")


if __name__ == "__main__":
    main()
