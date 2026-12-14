# tools/

Everything the portfolio manager uses to build and maintain Don PELY's profile lives here. Nothing else in this repo is a tool.

## One-to-one rule

`../README.md` is a one-to-one copy of `../inspiration/README.md` — the live profile README of [BunsDev](https://github.com/BunsDev), fetched and checked 2026-12-14. Same 38 lines, same blocks in the same order, same tags and widths. Only the write-up differs: links, alt text, and the words baked into the SVG cards are Don PELY's. `inspiration/` is the local reference only and is never committed.

## Tools

- [`apply_writeup.py`](./apply_writeup.py) — copies every asset referenced by `../inspiration/README.md` from BunsDev/BunsDev into [`../assets/`](../assets/) byte-for-byte at the same paths (including the animated dragon hero `coven-terminal.webp`/`.png`), then swaps only the text strings inside the SVGs to Don PELY's write-up (name as **YourBossDonPely**, matching the GitHub username). No coordinates, colors or paths change. Needs network on a clean machine; uses the `.local/ref/` cache when present.
- [`verify_one_to_one.py`](./verify_one_to_one.py) — proves the copy: line-for-line structure parity with `inspiration/README.md`, no BunsDev/OpenCoven/Val text in visible README text, every referenced asset exists. Run before every push; it must print `PASS`.
- [`preview.py`](./preview.py) — renders `README.md` to `.local/preview.html`; screenshot that file (100x shots or a headless browser) at desktop and phone widths before pushing.
- [`recreate_hero.py`](./recreate_hero.py) — regenerates the animated hero from the backup copies with new baked text (see Hero note below); the dragon animation, frame count and timing are preserved.
- [`commit_pulse.py`](./commit_pulse.py) — Commit Pulse section only: replaces the decorative line-art in the 8 `pulse-*.svg` cards with a dot-pulse graph inspired by the old build's pulse cards. Texts/panels/geometry unchanged; idempotent.
- [`earn_achievements.py`](./earn_achievements.py) — earns the GitHub profile achievements that are earnable solo, in the dedicated public test repo `yourbossdonpely/achievements`: Quickdraw (fast issue close), YOLO + Pull Shark (self-merged PRs, no review), and a Galaxy Brain attempt (Q&A discussions with accepted answers; run `python tools/earn_achievements.py galaxy-only` for just that part). Earned 2026-12-14: Quickdraw, YOLO, Pull Shark x2.

Regenerate and check after any content change:

```powershell
python tools/apply_writeup.py
python tools/verify_one_to_one.py
python tools/preview.py
```

Facts embedded in the swap table (repo names, versions, dates, counts) are verified against the GitHub API. Latest check 2026-12-14: 15 public repos, 10 shipped desktop apps (release-bearing desktop repos incl. IP Camera Home v0.1.0 and Web Analytics Dev v0.1.5); MuseCodeIcon v5.5.4 (stable, Dec 14), ISDM v10.2.0-isdm (Dec 12), DriverRadar v2.1.4 (Dec 10), TaskManagerOG v0.3.2 (pre-release, Dec 12). Re-verify with `gh release list --repo yourbossdonpely/<name>` before bumping versions. Hero: after the exact-copy backup (tag `backup/pre-hero-edit-20261214`), [`recreate_hero.py`](./recreate_hero.py) regenerated `coven-terminal.png/.webp` frame-by-frame from the backup copies — same 287 frames, same 12000ms loop, dragon region never painted into — changing only the baked text: YourBossDonPely / profile, Direct Software Dev, FULL-STACK DEV kicker, DIRSDEV. dot-grid wordmark, yourbossdonpely@direct prompt (typing animation remapped by measured fraction), NAME/BUILD/FOCUS rows, and Own your tools. tagline. Re-run it from the backup copies in `.local/backup-pre-hero/assets/` so edits stay idempotent.

## Repos

- `yourbossdonpely/yourbossdonpely` (**public**) — the profile repo. GitHub only renders a profile README from a public repo named exactly like the username, which is why this design sits above the pins on <https://github.com/yourbossdonpely>.
- `yourbossdonpely/donpely` (**private**) — mirror of this folder (`C:\dev\donpely`) with the same `main` history, created 2026-12-14. Push `main` to both `origin` (profile) and `private` (mirror).

## External services

None. The profile README uses only local SVG assets (news cards use absolute `raw.githubusercontent.com` URLs pointing at `yourbossdonpely/yourbossdonpely`, same pattern as the reference).

## Sources of truth

- GitHub: <https://github.com/yourbossdonpely> (profile, repos, releases)
- DEV: <https://dev.to/yourbossdonpely> (articles, bio)
- Instagram: <https://www.instagram.com/yourbossdonpely> (photos/video for the upcoming website)
- X: <https://x.com/YourBossDonPely>

## Roadmap

- Personal website build (template TBD) pulls photos/video from Instagram.
