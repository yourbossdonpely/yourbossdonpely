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
    ("tauri-apps", "tauri", 14818): (
        "The failing piece is the JS CLI's napi-rs native binding — a per-platform optional npm dependency — not your Rust code or the NDK. `Cannot find native binding` means Node loaded `@tauri-apps/cli/index.js` but the matching `@tauri-apps/cli-win32-arm64-*` package isn't in `node_modules`.\n\n"
        "Prime suspect: bun's installer, which has a history of skipping platform `optionalDependencies`. Check `node_modules/@tauri-apps/cli-*` in CI and confirm a win32-arm64 package is actually there.\n\n"
        "Fixes, easiest first:\n"
        "1. Install with npm or pnpm in the CI job instead of bun for this step, so optional deps resolve normally.\n"
        "2. Or bypass the JS wrapper entirely: `cargo install tauri-cli` and call `tauri build` directly.\n"
        "3. If you stay on bun, try `bun install --os='*' --cpu='*'` (or the equivalent force-optional flag for your bun version) and verify the binding directory exists before the build step.\n\n"
        "Note the stack shows plain Node loading `index.js` even though you launch via bun — the binding still has to match Node's platform/arch ABI, so `win32-arm64` is exactly the package to look for."
    ),
    ("tauri-apps", "tauri", 14145): (
        "Short answer: there is no zero-copy path through `emit`/`emitTo`/`invoke` — everything crosses the webview boundary as JSON. A 1M Float64Array (~8 MB of doubles) becomes roughly 20 MB of JSON number text plus parse/GC churn on the receiving window, so event payloads are the wrong vehicle for MB-scale typed arrays.\n\n"
        "Practical alternatives, ranked:\n"
        "1. Hold the buffer in Rust and serve the raw bytes over a custom protocol or the asset protocol, then `fetch()` it as an `ArrayBuffer` in each window. One cheap binary copy, no JSON inflation, and both windows read from the same source.\n"
        "2. Per-window slice commands: keep the data in Rust state and add a command each window calls to pull only the range it needs.\n"
        "3. If the windows are truly separate processes in your setup, a localhost HTTP endpoint (e.g. tauri-plugin-localhost) serving the bytes works the same way.\n\n"
        "Rule of thumb: events are for notifications and small state — the moment a payload is measured in megabytes, move the bytes out-of-band and send only a reference (URL, id, version) through the event."
    ),
    ("tauri-apps", "tauri", 14139): (
        "Works-in-dev, broken-after-build is a classic signature with two crisp suspects — both about the production webview differing from dev:\n\n"
        "1. Production CSP. Tauri applies `security.csp` from `tauri.conf.json` to built bundles (the `devUrl` session is far more permissive). The default `connect-src` does not include `wss://api.instantdb.com`, so the socket dies immediately. Add your endpoints to `connect-src` in the Tauri config, rebuild, and retest.\n"
        "2. Custom-scheme origin. The built app runs on `tauri://localhost` (or your configured scheme), and InstantDB's dashboard may reject that origin if only `http://localhost` is allowlisted. Check the authorized origins in the Instant dashboard; alternatively serve over plain `http://localhost` via tauri-plugin-localhost.\n\n"
        "How to tell which one: open devtools in the BUILT app (temporarily enable devtools for the release build). A CSP refusal prints as a blocked-connection error naming the directive; a server-side origin rejection shows as the WebSocket handshake failing. The `white screen` plus `suspension` message is consistent with either, so let the console decide."
    ),
    ("tauri-apps", "tauri", 14084): (
        "One decisive fact first: a fullscreen-exclusive (DXGI flip-model) game minimizes on ANY new top-level window appearing — that is the OS/driver design, and no combination of `WS_EX_NOACTIVATE` / `SW_SHOWNOACTIVATE` overrides it. Tools like WeGame only work because the game runs borderless/windowed. So step zero is: require borderless mode (most competitive players already use it).\n\n"
        "Once the game is borderless, the no-focus-steal recipe in Tauri 2.0 is:\n"
        "1. Create the overlay with `.focused(false)`, `.always_on_top(true)`, `.skip_taskbar(true)` — and never call `set_focus()` on it afterwards.\n"
        "2. Keep your `NOACTIVATE`/`SHOWNOACTIVATE` handling so showing the window never activates it.\n"
        "3. Drive show/hide entirely from the global-shortcut plugin, which needs no window focus at all.\n"
        "4. If the overlay should be click-through (stats display), add `set_ignore_cursor_events(true)` and toggle it off only when an interactive element is hovered.\n\n"
        "Test matrix: borderless game + shortcut toggle should show/hide the overlay with the game untouched; if the game still minimizes, it is still in exclusive fullscreen."
    ),
    ("denoland", "deno", 30231): (
        "Two layers to this: the emergency brake, and the design that means you rarely need it.\n\n"
        "Emergency brake (watchdog thread): run the `JsRuntime` on a dedicated thread and keep a cloneable `v8::IsolateHandle` from the isolate (`thread_safe_handle()`). On timeout, call `terminate_execution()` on that handle from the watchdog, then pump the event loop once so the `execution terminated` exception surfaces in JS, unwinds the stuck stack, and lets you shut the runtime down and drop it. Verify the exact method names against your `deno_core`/`v8` versions — the handle API is stable but the surrounding runtime API shifts between releases.\n\n"
        "Primary mechanism (design): build cancellation into your ops instead — abort signals / cancel handles that long-running ops poll, so normal shutdown is cooperative and clean. Termination is the last resort for genuinely wedged JS, not the control-flow mechanism.\n\n"
        "One caveat: isolate termination only unwinds JavaScript. If the thread is stuck inside synchronous native code (a blocking syscall in an op), no V8 API can safely kill that — that's exactly what the cancellable-op design is for."
    ),
    ("sveltejs", "svelte", 17073): (
        "Agree with the short answer — there is no official/supported API for this — but there is a practical path that works today, e.g. inside an endpoint:\n\n"
        "1. Compile the source string with `svelte/compiler`: `compile(src, { generate: 'server' })`. The output is SSR-flavored ESM.\n"
        "2. Write that ESM to a temp `.js` file (inside the project so resolution works) and load it with `vite.createServer().ssrLoadModule(path)`. Going through Vite matters: it resolves `svelte/internal` plus any local `.svelte` imports through vite-plugin-svelte, which a bare `import()` cannot do.\n"
        "3. Call `render()` from `svelte/server` on the default export and return the `body` string.\n\n"
        "Two caveats to plan for: this needs a Node module-loader context, so it runs in endpoints/server code, not in the browser. And compiling arbitrary source strings is arbitrary code execution — fine for your own templates, but sandbox (workerjailed VM, separate service) if the strings come from users."
    ),
    ("sveltejs", "kit", 13930): (
        "Yes — that is the designed behavior. SvelteKit's client router only intercepts plain same-document anchor clicks; the click handler in `packages/kit/src/runtime/client/client.js` bails out on any link carrying a `target` attribute, even `target=\"_self\"`. `_blank` and friends must keep native behavior, so the guard is deliberately blanket rather than checking the value.\n\n"
        "Fix: just drop `target=\"_self\"` — `_self` is the default navigation behavior anyway, so removing it changes nothing except re-enabling client-side routing. If you need programmatic navigation, `goto()` from `$app/navigation` is the equivalent.\n\n"
        "Worth a docs note on your side if it bit you: any component library that spreads `target` onto links will silently downgrade the whole app to full reloads."
    ),
    ("sveltejs", "svelte", 16261): (
        "The symptom matrix is the diagnosis: broken in normal Chrome, clean in incognito, clean in production preview builds. That combination points away from Svelte and at your dev-time browser environment — almost always a Chrome extension content script (or poisoned localhost site data / stale HMR cache in that profile). `Cannot read properties of undefined (reading 'call')` deep in a promise is exactly what an injected script breaking an assumption looks like.\n\n"
        "Diagnostic ladder:\n"
        "1. Retry with extensions disabled (`chrome --disable-extensions`) or in a fresh Chrome profile. If it passes, bisect extensions — start with ad blockers, React DevTools, and password managers, which all inject into pages.\n"
        "2. If it still fails with extensions off, clear site data for `localhost` specifically (DevTools > Application > Storage > Clear site data), not just the normal cache clear.\n"
        "3. Wipe `node_modules/.vite` and restart the dev server to rule out a poisoned pre-bundle cache.\n\n"
        "If the failure follows the Chrome profile through all three steps, export the extension list — one of them is the culprit."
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
