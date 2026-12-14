# tools/

Everything the portfolio manager uses to build and maintain Don PELY's profile lives here. Nothing else in this repo is a tool.

## One-to-one rule

`../README.md` is a one-to-one copy of `../inspiration/README.md` — the live profile README of [BunsDev](https://github.com/BunsDev), fetched and checked 2026-12-14. Same 38 lines, same blocks in the same order, same tags and widths. Only the write-up differs: links, alt text, and the words baked into the SVG cards are Don PELY's. `inspiration/` is the local reference only and is never committed.

## Tools

- [`make_assets.py`](./make_assets.py) — generates every SVG in [`../assets/`](../assets/) (terminal hero, `profile-headings`, `profile-now` social/field/pulse cards, `profile-bento` manifesto/projects, `profile-releases`) in the gold-on-black Don PELY brand.
- [`verify_one_to_one.py`](./verify_one_to_one.py) — proves the copy: line-for-line structure parity with `inspiration/README.md`, no BunsDev/OpenCoven/Val text in visible README text, every referenced asset exists. Run before every push; it must print `PASS`.
- [`preview.py`](./preview.py) — renders `README.md` to `.local/preview.html`; screenshot that file (100x shots or a headless browser) at desktop and phone widths before pushing.

Regenerate and check after any content change:

```powershell
python tools/make_assets.py
python tools/verify_one_to_one.py
python tools/preview.py
```

Facts embedded in the generator (repo names, versions, dates, counts) are verified against the GitHub API. Latest check 2026-12-14: 15 public repos, 10 shipped desktop apps (release-bearing desktop repos incl. IP Camera Home v0.1.0 and Web Analytics Dev v0.1.5); MuseCodeIcon v5.5.4 (stable, Dec 14), ISDM v10.2.0-isdm (Dec 12), DriverRadar v2.1.4 (Dec 10), TaskManagerOG v0.3.2 (pre-release, Dec 12). Re-verify with `gh release list --repo yourbossdonpely/<name>` before bumping versions.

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
