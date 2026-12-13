# tools/

Everything the portfolio manager (Muse Code) uses to build and maintain this profile lives here.

## Asset generator

- [`make_assets.py`](./make_assets.py) — generates every SVG in [`../assets/`](../assets/) (hero, headings, social/manifesto/project/release cards) in the gold-on-black Don PELY brand.
- Regenerate after any content change: `python tools/make_assets.py`
- Facts embedded in the generator (repo names, versions, dates, counts) are verified against the GitHub API and dev.to. Re-verify with `gh release list --repo yourbossdonpely/<name>` before bumping versions.

## Live badges and stats (external services)

- [shields.io](https://shields.io) — stack badges in `README.md`.
- [github-readme-stats](https://github.com/anuraghazra/github-readme-stats) — stats + top-languages cards.
- [streak-stats](https://github.com/DenverCoder1/github-readme-streak-stats) — contribution streak card.

## Sources of truth

- GitHub: <https://github.com/yourbossdonpely> (profile, repos, releases)
- DEV: <https://dev.to/yourbossdonpely> (articles, bio)
- Instagram: <https://www.instagram.com/yourbossdonpely> (photos/video for the upcoming website)
- X: <https://x.com/YourBossDonPely>

## Roadmap

- Personal website build (template TBD) pulls photos/video from Instagram.
- To show this design above the GitHub pins, publish it to a **public** repo named `yourbossdonpely` (GitHub only renders profile READMEs from a public username-named repo). This `donpely` repo stays the private staging ground.
