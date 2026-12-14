# tools/

Everything the portfolio manager (Muse Code) uses to build and maintain this profile lives here.

## Asset generator

- [`make_assets.py`](./make_assets.py) — generates every SVG in [`../assets/`](../assets/) (terminal hero, `profile-headings`, `profile-now` social/field/pulse cards, `profile-bento` manifesto/projects, `profile-releases`) in the gold-on-black Don PELY brand.
- Regenerate after any content change: `python tools/make_assets.py`
- Facts embedded in the generator (repo names, versions, dates, counts) are verified against the GitHub API and dev.to. Re-verify with `gh release list --repo yourbossdonpely/<name>` before bumping versions.

## External services

None. The profile README is a byte-mirror of the BunsDev layout using only local SVG assets (news cards use absolute `raw.githubusercontent.com` URLs, same as the reference).

## Sources of truth

- GitHub: <https://github.com/yourbossdonpely> (profile, repos, releases)
- DEV: <https://dev.to/yourbossdonpely> (articles, bio)
- Instagram: <https://www.instagram.com/yourbossdonpely> (photos/video for the upcoming website)
- X: <https://x.com/YourBossDonPely>

## Roadmap

- Personal website build (template TBD) pulls photos/video from Instagram.
- This repo (`yourbossdonpely/yourbossdonpely`) is **public**, so this README renders above the GitHub pins. That is the whole trick: GitHub only renders profile READMEs from a public username-named repo.
