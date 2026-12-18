"""Pull Shark x3 grind: merge authored PRs 17..128 in the dedicated public
test repo (yourbossdonpely/achievements), transparently.

State: 16 merged authored PRs total (1 pre-existing elsewhere + 15 from
tools/earn_achievements.py) -> Pull Shark x2. This script merges 112 more
-> 128 total -> Pull Shark x3. Self-merged, no review (YOLO already owned).

Resumable: on start it lists merged PRs and continues after the highest
ach/x3-NNN branch already merged. Safe to re-run.

Usage:  python tools/earn_pullshark_x3.py
"""
from __future__ import annotations

import json
import re
import subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
REPO = "yourbossdonpely/achievements"
WORK = ROOT / ".local" / "ach-repo"
TOTAL = 112  # PRs 17..128
PREFIX = "ach/x3-"


def run(cmd, cwd=None, check=True):
    r = subprocess.run(cmd, cwd=cwd, capture_output=True, text=True)
    if check and r.returncode != 0:
        raise SystemExit(f"FAILED: {' '.join(cmd)}\n{r.stdout}\n{r.stderr}")
    return r


def gh(*args, cwd=None, check=True):
    return run(["gh", *args], cwd=cwd, check=check)


def main() -> None:
    if not (WORK / ".git").exists():
        run(["gh", "repo", "clone", REPO, str(WORK)])
    run(["git", "checkout", "-f", "main"], cwd=WORK)
    run(["git", "reset", "--hard", "origin/main"], cwd=WORK)
    run(["git", "clean", "-fd"], cwd=WORK)
    run(["git", "pull", "--ff-only", "origin", "main"], cwd=WORK)
    uid = gh("api", "user", "--jq", ".id").stdout.strip()
    run(["git", "config", "user.name", "YourBossDonPely"], cwd=WORK)
    run(["git", "config", "user.email", f"{uid}+yourbossdonpely@users.noreply.github.com"], cwd=WORK)

    merged = gh("pr", "list", "--repo", REPO, "--state", "merged",
               "--limit", "200", "--json", "headRefName").stdout
    done = set()
    for pr in json.loads(merged):
        m = re.fullmatch(re.escape(PREFIX) + r"(\d+)", pr.get("headRefName", ""))
        if m:
            done.add(int(m.group(1)))
    start = max(done) + 1 if done else 1
    print(f"x3 progress: {len(done)}/{TOTAL} already merged, resuming at #{start}")

    for i in range(start, TOTAL + 1):
        branch = f"{PREFIX}{i:03d}"
        run(["git", "checkout", "main"], cwd=WORK)
        run(["git", "checkout", "-B", branch], cwd=WORK)
        notes = WORK / "notes"
        notes.mkdir(exist_ok=True)
        (notes / f"x3-{i:03d}.md").write_text(
            f"# Pull Shark x3 test PR {i} of {TOTAL}\n\nOpened and self-merged "
            f"without review by YourBossDonPely (Pull Shark 128 grind).\n",
            encoding="utf-8")
        run(["git", "add", "-A"], cwd=WORK)
        run(["git", "commit", "-m", f"Pull Shark x3 test PR {i}"], cwd=WORK)
        run(["git", "push", "-u", "origin", branch], cwd=WORK)
        pr_url = gh("pr", "create", "--repo", REPO, "--head", branch,
                    "--title", f"Pull Shark x3 test PR {i}",
                    "--body", "Self-merged without review: Pull Shark x3 (128) grind.").stdout.strip()
        gh("pr", "merge", pr_url, "--repo", REPO, "--merge", "--delete-branch")
        state = gh("pr", "view", pr_url, "--repo", REPO, "--json", "state",
                   "--jq", ".state").stdout.strip()
        print(f"x3 PR {i}/{TOTAL}: {pr_url} -> {state}", flush=True)

    print("done. 128 merged authored PRs total. Badge can take hours to days.")


if __name__ == "__main__":
    main()
