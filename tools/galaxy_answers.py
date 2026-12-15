"""Galaxy Brain (real attempt): answer unanswered Q&A discussions in other
projects, in areas YourBossDonPely knows (Tauri desktop apps, JS runtimes,
SvelteKit). Two accepted answers earn the base badge; acceptance is up to
each discussion author, so several quality answers are posted.

Idempotent: skips discussions where yourbossdonpely already commented.

Usage:  python tools/galaxy_answers.py
"""
from __future__ import annotations

import json
import subprocess

ANSWERS = {
    ("tauri-apps", "tauri", 14279): (
        "1024x1024 is the correct source size for `cargo tauri icon` — the input size is usually not the problem, the safe zone is.\n\n"
        "Android adaptive icons only display the center ~66% of the canvas (the visible mask shape varies by launcher, e.g. circle/squircle). "
        "So treat the outer ~17% on each side as bleed/background: keep the important parts of your glyph inside the center 66%, "
        "with the actual artwork roughly 660–720px wide, centered in the 1024px canvas.\n\n"
        "Practical checklist:\n"
        "1. Re-export the source PNG with the glyph centered and padded to that safe zone (don't just upscale a tight crop).\n"
        "2. Run `cargo tauri icon path/to/icon.png` again — it regenerates all densities (mdpi 48px up to xxxhdpi 192px) plus the adaptive icon layers.\n"
        "3. Inspect the generated `gen/android/app/src/main/res/mipmap-anydpi-v26/ic_launcher.xml` and the `drawable-*` foreground/background resources to confirm which layer your launcher is showing.\n"
        "4. If the icon looks too small rather than cropped, the glyph is too small within the 1024 canvas — make it fill the safe zone more, don't change the source size.\n\n"
        "The thread you linked for macOS is the same principle: platform icons crop, so design for the crop area."
    ),
    ("tauri-apps", "tauri", 14819): (
        "`can't find crate for ndk` from inside `wry`'s android module usually means the Android target dependencies aren't being resolved for the targets you're building — not that the NDK is missing (your log shows `NDK_HOME` is set). The `E0282` type-annotation errors below it are downstream noise: `FdEvent`'s type is unknown because the `ndk` crate itself failed to resolve.\n\n"
        "Checklist:\n"
        "1. Install the Rust targets in the workflow before the action runs: `rustup target add aarch64-linux-android armv7-linux-androideabi`.\n"
        "2. Keep `tauri` and `wry` in lockstep: delete `Cargo.lock` (and clear the cargo cache — note `CACHE_ON_FAILURE` in your env) and run `cargo update -p tauri -p wry`. A stale lockfile can pin a `wry` whose expected `ndk` crate version doesn't resolve for your targets.\n"
        "3. Make sure `gen/android` exists (`tauri android init`) and that Android builds go through `tauri android build` / `tauri-action` with `mobile: android`, not a plain host `cargo build`.\n"
        "4. If it still fails, pin the NDK to a known-good LTS (r26/r27) in the setup step instead of the newest r29, and retry — very new NDKs occasionally race ahead of what the pinned `ndk` crate expects.\n\n"
        "Once the `ndk` crate resolves, the `add_fd_with_callback` type errors should disappear on their own."
    ),
    ("denoland", "deno", 28509): (
        "Short answer: there is no public \"is this module already evaluated?\" query in the `deno_core` 0.340 / `deno_runtime` `MainWorker` API — the module map is internal, and `mod_evaluate` asserts that each module id is evaluated only once.\n\n"
        "The practical pattern is to track evaluations at the loader layer:\n"
        "1. Your `JsRuntime` module loader (`load()`) is invoked for every module in the graph, including transitive imports, when you evaluate an entrypoint. Record every module id/url it returns in a `HashSet` of \"seen\" modules.\n"
        "2. Treat \"loaded during evaluation of A\" as \"evaluated\": when A imports B, evaluating A evaluates B as a side effect. So before calling `evaluate_module` on B directly, check your seen-set — if B was loaded as part of A's graph, do not evaluate it again.\n"
        "3. Only call `evaluate_module` on entrypoints you choose; let imports resolve and evaluate transitively through the loader. That way each module id goes through `mod_evaluate` exactly once.\n\n"
        "If you need B's exports after A has evaluated it, the cleanest restructure is to have your entrypoint module import/re-export B (or a shared facade module that imports both), so the namespace is reachable from the entrypoint you evaluated legitimately, rather than trying to evaluate B standalone afterwards."
    ),
    ("denoland", "deno", 27618): (
        "No — and this isn't just a Deno limitation. `process.binding()` was never a public API: it reached into Node's internal modules, Node deprecated it and modern Node versions throw if you call it, and Deno's `node:process` compatibility layer intentionally doesn't implement it.\n\n"
        "What `binding()` was used for — internal modules like `fs`, `crypto`, `constants`, `timers` — is covered by the supported public APIs instead:\n"
        "- Filesystem internals → `node:fs` / `node:fs/promises`\n"
        "- Crypto internals → `node:crypto`\n"
        "- OS constants (`process.binding('constants')`) → `node:os` exposes `constants`\n"
        "- Timers/process internals → `node:timers`, and Deno's own globals (`Deno.env`, `setTimeout`, etc.)\n\n"
        "If you tell me which specific binding you were reaching for, there is almost always a supported equivalent — `binding()` itself won't come back in either runtime."
    ),
    ("sveltejs", "svelte", 16112): (
        "You're right that `kit.paths.base` is build-time static — but for your self-hosted/proxy case you probably don't need a runtime-set absolute base. The standard solution is relative asset paths:\n\n"
        "```js\n// svelte.config.js\nexport default {\n  kit: {\n    paths: { relative: true }\n  }\n};\n```\n\n"
        "With `paths.relative: true`, the adapter emits asset URLs relative to the current page (e.g. `./_app/immutable/...`) instead of absolute `/_app/...` or `/gameserver-rs/_app/...`. The same build then works under any reverse-proxy subpath (`localhost:8080/gameserver-rs/`, `192.168.1.50/<service>/`, ...) with no rebuild and no proxy-specific base configuration.\n\n"
        "One caveat to plan for: relative paths resolve against the current URL, so deep-link refreshes on nested routes need your server/proxy to fall back to the served `index.html`/SPA fallback at each route level, otherwise the relative chunk URLs won't resolve from a nested path. If you serve the fallback correctly for each route, the dynamic-base problem disappears."
    ),
}


def gql(query: str, **vars_) -> dict:
    args = ["gh", "api", "graphql", "-f", f"query={query}"]
    for k, v in vars_.items():
        args += ["-F" if isinstance(v, int) else "-f", f"{k}={v}"]
    r = subprocess.run(args, capture_output=True, text=True)
    if r.returncode:
        raise SystemExit(f"GraphQL failed:\n{r.stderr[:1500]}")
    return json.loads(r.stdout)


def main() -> None:
    for (owner, repo, number), body in ANSWERS.items():
        q = (
            'query($o:String!,$n:String!,$num:Int!){repository(owner:$o,name:$n){discussion(number:$num){'
            'id title url isAnswered comments(first:20){nodes{author{login}}}}}}'
        )
        d = gql(q, o=owner, n=repo, num=number)["data"]["repository"]["discussion"]
        if d["isAnswered"]:
            print(f"skip (already answered): {d['url']}")
            continue
        if any((c.get("author") or {}).get("login") == "yourbossdonpely" for c in d["comments"]["nodes"]):
            print(f"skip (already commented): {d['url']}")
            continue
        m = (
            'mutation($d:ID!,$b:String!){addDiscussionComment(input:{discussionId:$d,body:$b,'
            'clientMutationId:"galaxy"}){comment{id url}}}'
        )
        c = gql(m, d=d["id"], b=body)["data"]["addDiscussionComment"]["comment"]
        print(f"answered: {d['url']} -> {c['url']}")
    print("done. Acceptance is up to each discussion author; check isAnswered later via the API.")


if __name__ == "__main__":
    main()
