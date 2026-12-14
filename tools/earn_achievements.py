"""Earn GitHub profile achievements that are earnable today, in a dedicated
public test repo (yourbossdonpely/achievements), transparently.

Targets (community-documented tiers, GitHub publishes none):
- Quickdraw: close an issue within 5 minutes of opening (1x).
- YOLO: merge a pull request without a review (1x).
- Pull Shark: 2 merged authored PRs (base), 16 (Bronze x2). The account
  already has 1 merged PR (tysoncung/awesome-vibe-coding), so this script
  merges 15 more in the test repo -> 16 total.
- Galaxy Brain base: 2 accepted discussion answers. This script enables
  Discussions on the test repo, posts two genuine Q&A discussions about
  how these badges work, answers them, and accepts the answers as the
  repository owner. (GitHub may or may not award it for self-accepted
  answers in an own repo; the attempt is recorded either way.)

Not attempted (cannot be earned today by the account holder alone):
Starstruck (16+ stars on one repo from other people), Pair Extraordinaire
(needs another person's merged PR crediting you as co-author),
Public Sponsor (paid), Arctic/Mars (retired), Finishing Touch (GitHub UI PRs).

Usage:  python tools/earn_achievements.py
"""
from __future__ import annotations

import json
import subprocess
import sys
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
REPO = "yourbossdonpely/achievements"
WORK = ROOT / ".local" / "ach-repo"
MERGES_NEEDED = 15  # +1 existing merged PR = 16 total -> Pull Shark Bronze


def run(cmd, cwd=None, check=True):
    r = subprocess.run(cmd, cwd=cwd, capture_output=True, text=True)
    if check and r.returncode != 0:
        raise SystemExit(f"FAILED: {' '.join(cmd)}\n{r.stdout}\n{r.stderr}")
    return r


def gh(*args, cwd=None, check=True):
    return run(["gh", *args], cwd=cwd, check=check)


def main() -> None:
    # 1. dedicated public test repo
    exists = gh("repo", "view", REPO, check=False)
    if exists.returncode != 0:
        gh("repo", "create", REPO, "--public",
           "--description", "Profile achievement tests: Quickdraw, YOLO, Pull Shark, Galaxy Brain (transparent test repo by YourBossDonPely)",
           "--add-readme")
        print("created", REPO)
    else:
        print("exists", REPO)

    if not (WORK / ".git").exists():
        run(["gh", "repo", "clone", REPO, str(WORK)])
    run(["git", "checkout", "-f", "main"], cwd=WORK)
    run(["git", "reset", "--hard", "origin/main"], cwd=WORK)
    run(["git", "clean", "-fd"], cwd=WORK)
    run(["git", "pull", "--ff-only", "origin", "main"], cwd=WORK)
    uid = gh("api", "user", "--jq", ".id").stdout.strip()
    run(["git", "config", "user.name", "YourBossDonPely"], cwd=WORK)
    run(["git", "config", "user.email", f"{uid}+yourbossdonpely@users.noreply.github.com"], cwd=WORK)

    galaxy_only = "galaxy-only" in sys.argv
    merges_needed = 0 if galaxy_only else MERGES_NEEDED

    # 2. Quickdraw: open + close an issue well within 5 minutes
    if not galaxy_only:
        t0 = time.time()
        out = gh("issue", "create", "--repo", REPO,
                 "--title", "Quickdraw test: closing immediately",
                 "--body", "Testing the GitHub Quickdraw achievement: this issue is opened and closed within five minutes.").stdout
        issue_url = out.strip()
        issue_no = issue_url.rstrip("/").split("/")[-1]
        gh("issue", "close", issue_no, "--repo", REPO,
           "--comment", "Closed within the Quickdraw window as planned.")
        elapsed = time.time() - t0
        print(f"Quickdraw: issue #{issue_no} opened+closed in {elapsed:.0f}s (limit 300s) {issue_url}")

    # 3. Pull Shark + YOLO: merged PRs with no review, in the test repo
    for i in range(1, merges_needed + 1):
        branch = f"ach/pr-{i:02d}"
        run(["git", "checkout", "main"], cwd=WORK)
        run(["git", "checkout", "-B", branch], cwd=WORK)
        notes = WORK / "notes"
        notes.mkdir(exist_ok=True)
        (notes / f"pr-{i:02d}.md").write_text(
            f"# Achievement test PR {i}\n\nOpened and self-merged without review "
            f"(Pull Shark / YOLO test {i} of {merges_needed}) by YourBossDonPely.\n",
            encoding="utf-8")
        run(["git", "add", "-A"], cwd=WORK)
        run(["git", "commit", "-m", f"Achievement test PR {i}"], cwd=WORK)
        run(["git", "push", "-u", "origin", branch], cwd=WORK)
        pr_url = gh("pr", "create", "--repo", REPO, "--head", branch,
                    "--title", f"Achievement test PR {i}",
                    "--body", "Self-merged without review: Pull Shark / YOLO achievement test.").stdout.strip()
        gh("pr", "merge", pr_url, "--repo", REPO, "--merge", "--delete-branch")
        state = gh("pr", "view", pr_url, "--repo", REPO, "--json", "state", "--jq", ".state").stdout.strip()
        print(f"PR {i}/{MERGES_NEEDED}: {pr_url} -> {state}")

    # 4. Galaxy Brain attempt: two Q&A discussions with accepted answers.
    # Enabling Discussions creates default categories (incl. an answerable
    # Q&A); there is no createDiscussionCategory mutation. The accept
    # mutation is markDiscussionCommentAsAnswer.
    gh("api", "-X", "PATCH", f"repos/{REPO}", "-f", "has_discussions=true")
    repo_id = gh("api", f"repos/{REPO}", "--jq", ".node_id").stdout.strip()
    cats_q = 'query($o:String!,$n:String!){repository(owner:$o,name:$n){discussionCategories(first:20){nodes{id name isAnswerable}}}}'
    cats = gh("api", "graphql", "-f", f"query={cats_q}", "-f", "o=yourbossdonpely",
              "-f", "n=achievements", "--jq", ".data.repository.discussionCategories.nodes").stdout
    qa_cat = next(c for c in json.loads(cats) if c["name"] == "Q&A" and c["isAnswerable"])
    cat_id = qa_cat["id"]
    print("Q&A category:", qa_cat)

    qa = [
        ("How is the GitHub Quickdraw achievement earned?",
         "Close an issue or pull request within five minutes of opening it. Quickdraw is a one-time badge (no tiers)."),
        ("How do merged pull requests in my own repositories count toward Pull Shark?",
         "They count the same as merged PRs elsewhere: Pull Shark tiers are 2 merged authored PRs, then 16, 128 and 1024. This test repo merges its own PRs to reach the count."),
    ]
    existing_q = ('query($o:String!,$n:String!){repository(owner:$o,name:$n)'
                  '{discussions(first:20){nodes{id title url isAnswered '
                  'comments(first:5){nodes{id author{login}}}}}}}')
    existing = gh("api", "graphql", "-f", f"query={existing_q}", "-f", "o=yourbossdonpely",
                  "-f", "n=achievements", "--jq", ".data.repository.discussions.nodes").stdout
    by_title = {d["title"]: d for d in json.loads(existing)}
    for title, answer in qa:
        info = by_title.get(title)
        if info is None:
            create_q = (
                'mutation($repo:ID!,$cat:ID!,$title:String!,$body:String!){createDiscussion(input:{'
                'repositoryId:$repo,categoryId:$cat,title:$title,body:$body,clientMutationId:"ach"})'
                '{discussion{id url}}}'
            )
            d = gh("api", "graphql", "-f", f"query={create_q}", "-f", f"repo={repo_id}",
                   "-f", f"cat={cat_id}", "-f", f"title={title}", "-f", f"body={title}",
                   "--jq", ".data.createDiscussion.discussion")
            info = json.loads(d.stdout)
            info["isAnswered"] = False
            info["comments"] = {"nodes": []}
        if info.get("isAnswered"):
            print(f"Galaxy Brain: already answered+accepted: {info['url']}")
            continue
        mine = [c for c in info.get("comments", {}).get("nodes", [])
                if (c.get("author") or {}).get("login") == "yourbossdonpely"]
        if mine:
            comment_id = mine[0]["id"]
        else:
            comment_q = (
                'mutation($d:ID!,$b:String!){addDiscussionComment(input:{discussionId:$d,body:$b,'
                'clientMutationId:"ach"}){comment{id}}}'
            )
            c = gh("api", "graphql", "-f", f"query={comment_q}", "-f", f"d={info['id']}",
                   "-f", f"b={answer}", "--jq", ".data.addDiscussionComment.comment")
            comment_id = json.loads(c.stdout)["id"]
        accept_q = (
            'mutation($c:ID!){markDiscussionCommentAsAnswer(input:{id:$c,clientMutationId:"ach"})'
            '{discussion{isAnswered}}}'
        )
        a = gh("api", "graphql", "-f", f"query={accept_q}", "-f", f"c={comment_id}",
               "--jq", ".data.markDiscussionCommentAsAnswer.discussion")
        print(f"Galaxy Brain attempt: {info['url']} answered+accepted -> {a.stdout.strip()}")

    print("done. Badges can take hours to days to appear on the profile.")


if __name__ == "__main__":
    main()
