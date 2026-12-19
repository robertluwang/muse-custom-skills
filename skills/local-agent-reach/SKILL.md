

# Agent Reach — internet capability router

Upstream: https://github.com/Panniantong/Agent-Reach (v1.5.0, installed 2026-10-04).
16 platforms, multiple backends each. **When this skill applies, use it for
these platforms — do not invent your own approach.** Where Muse already has a
dedicated skill for a platform (Instagram, Facebook, Threads, GitHub, Spotify),
prefer the dedicated skill; Agent Reach is the fallback and the router for
platforms without one (Twitter/X reading, Reddit, Bilibili, XiaoHongShu, V2EX,
Xueqiu, Xiaoyuzhou, Boss直聘).

## Tooling on this VM

- CLI is installed in an isolated venv, **not on PATH** and **not conda**
  (ignore any conda references in upstream docs/references):
  `~/.agent-reach-venv/bin/agent-reach`
- Wrapper that sets PATH correctly (the venv also provides `yt-dlp`, which
  doctor and the YouTube channel need on PATH):
  `~/workspace/custom-skills/local-agent-reach/bin/agent-reach doctor --json`
- mcporter (for Exa search) is installed **user-locally**, not globally:
  `npm install -g --prefix ~/.local mcporter` → `~/.local/bin/mcporter`
  (the default npm prefix `/usr` is outside home and would not survive a VM
  replacement). Exa is configured with
  `mcporter config add exa https://mcp.exa.ai/mcp --scope home`
  in `~/.mcporter/mcporter.json`. The wrapper above adds `~/.local/bin` to
  PATH; there is also a `bin/mcporter` wrapper in this skill.
- Config & tokens live in `~/.agent-reach/` (0600). Temp output goes to `/tmp/`.
  The only workspace files for this skill are this `SKILL.md`, `references/`,
  and `bin/` — that is Muse's skill-registration convention, not working data.
- This VM is a server environment (auto-detected): no desktop Chrome, so
  OpenCLI/browser-session channels (Reddit/Facebook/Instagram/XiaoHongShu
  desktop route) do not work here unless a channel's server route is installed.

## Standing rules (apply for the whole session)

1. **Health-check before acting**: for multi-backend/login-backed platforms (XiaoHongShu /
   Reddit / Bilibili / Twitter / Facebook / Instagram), run `agent-reach doctor --json` first.
   Use a populated `active_backend`; `active_backend: null` means Doctor deliberately skipped a
   live probe to avoid browser-cookie reads or remote writes, not that no backend exists. Only when
   the user's task requires that platform, run the reference's read-only command to verify it.
2. **Announce what you use**: say "using agent-reach, platform X via backend Y"
   before starting.
3. **On failure, follow the retry chains in references/** — never guess
   commands.
4. **For broad research tasks**: combine platforms (Exa for web search +
   Twitter/Reddit for discussions + XiaoHongShu/Bilibili for Chinese
   perspectives), collect in parallel, then synthesize.
5. **Watch versions for the user**: after finishing a substantial
   multi-platform task, run `agent-reach check-update` (fast, one API call).
   If a new version exists, append one line to your wrap-up: "Agent Reach
   vX.Y.Z is available — paste this to me to update: 帮我更新 Agent Reach：
   https://raw.githubusercontent.com/Panniantong/agent-reach/main/docs/update.md".
   Never interrupt the current task to update; never nag about the same version twice.

## Operating rules for this user

- **No `--system`, no sudo, no global installs without the user's explicit
  approval first.** `agent-reach install --env=auto` (safe check) and
  `agent-reach doctor` are always fine. `--system` installs global tools
  (e.g. `npm install -g mcporter`) and writes external configs.
- **Read-only posture for social platforms.** This skill fetches content.
  Never post, comment, or like on the user's behalf via these backends.
  For X/Twitter specifically: read, search, and draft only — never post.
- **Cookies are credentials.** Do not ask the user to paste cookie strings
  into chat. Cookie-backed channels use `agent-reach configure ...` hidden
  input or a Secure Vault flow, arranged with the user first. Upstream
  recommends a dedicated secondary account for cookie platforms (ban and
  exposure risk) — pass that warning on before configuring any of them.
- **GitHub**: `gh` on this VM is deliberately logged out; the user's repos
  (life, artark-ai) go through the `github` workspace skill with the vault
  PAT. Agent Reach's GitHub channel is effectively unusable here (gh
  refuses every command with "run gh auth login") — doctor showing GitHub
  as ⚠️ is expected, not a fault to fix by logging in.

## Routing table

| User intent | Category | Details |
|---------|------|---------|
| Web / code search | search | [references/search.md](references/search.md) |
| XiaoHongShu / Twitter / Bilibili / V2EX / Reddit / Facebook / Instagram | social | [references/social.md](references/social.md) |
| Jobs / LinkedIn | career | [references/career.md](references/career.md) |
| GitHub / code | dev | [references/dev.md](references/dev.md) |
| Web pages / articles / RSS | web | [references/web.md](references/web.md) |
| YouTube / Bilibili / podcast transcripts | video | [references/video.md](references/video.md) |
| Xueqiu / stock quotes | finance | [references/finance.md](references/finance.md) |

## Zero-config quick commands

Prefix with the venv PATH so `yt-dlp` resolves:
`export PATH="$HOME/.agent-reach-venv/bin:$PATH"`

```bash
# Exa web search (mcporter installed user-locally; keep ~/.local/bin on PATH)
mcporter call exa.web_search_exa query="query" numResults=5

# Read any web page — use Exa fetch on this VM (Jina anonymous queries
# return 401 from this VM's egress network; see Status below)
mcporter call exa.web_fetch_exa --args '{"urls":["URL"]}'

# GitHub: gh refuses all commands without auth on this VM (logged out by
# design) — use the `github` workspace skill, or Exa search/fetch for
# public repos

# YouTube subtitles (never use yt-dlp for Bilibili; retry chain in video.md)
yt-dlp --write-sub --write-auto-sub --skip-download -o "/tmp/%(id)s" "URL"

# V2EX hot topics
curl -s "https://www.v2ex.com/api/topics/hot.json" -H "User-Agent: agent-reach/1.0"

# Bilibili search (bili-cli not installed yet; the search API backend works)
bili search "query" --type video -n 5
```

## Login-backed platforms (pick by doctor's active_backend)

None are configured yet on this VM. Twitter boundary: cookies saved by
`agent-reach configure twitter-cookies` are used only by `doctor` to check
whether explicit credentials are present. `doctor` does not run
`twitter status` or configure the current shell. Before calling `twitter`
directly, explicitly provide `TWITTER_AUTH_TOKEN` and `TWITTER_CT0` in the
child-process environment without logging their values.

XiaoHongShu boundary: Agent Reach must not log the user in or read browser
cookies. OpenCLI may use only an existing Chrome session explicitly controlled
by the user. If none exists, do not automate login; use a manual Cookie-Editor
export with xiaohongshu-mcp or a legacy tool instead.

```bash
# Twitter search (twitter-cli preferred; retry chain in social.md)
twitter search "query" -n 10

# Reddit (NO zero-config path — OpenCLI or rdt-cli, login required)
opencli reddit search "query" -f yaml   # desktop
rdt search "query" --limit 10            # legacy/server

# XiaoHongShu (desktop prefers OpenCLI)
opencli xiaohongshu search "query" -f yaml

# Facebook / Instagram (desktop OpenCLI, browser session)
opencli facebook search "query" -f yaml
opencli facebook groups -f yaml
opencli instagram search "query" -f yaml       # user search
opencli instagram user USERNAME -f yaml        # recent posts from one user
```

## Environment check

```bash
# Channel availability + which backend serves each platform
~/workspace/custom-skills/local-agent-reach/bin/agent-reach doctor --json
```

Live-verified status (2026-10-04): ✅ Exa search and Exa page fetch
(mcporter 0.14.2 user-local at `~/.local/bin/mcporter`, Exa MCP configured
in `~/.mcporter/mcporter.json`; doctor always shows Exa as ⚠️ by design —
it only reads the config and never probes the remote service; trust a
live `mcporter call exa.web_search_exa ...` over doctor), ✅ V2EX
(public API), ✅ RSS (feedparser).
⚠️ YouTube: yt-dlp runs (JS runtime = node in `~/.config/yt-dlp/config`;
TLS through the egress proxy fixed by `pip-system-certs` in the venv),
but YouTube bot-checks this server IP ("Sign in to confirm you're not a
bot") — needs YouTube cookies, not configured.
⚠️ Web via Jina Reader: doctor says ok, but live anonymous queries
return 401 (egress network reputation) — use Exa fetch for page reads.
⚠️ Bilibili: search API only and intermittent (risk control — worked at
install time, returned an HTML error page later); bili-cli not installed.
⚠️ GitHub: gh present but logged out by design and refuses commands
without auth. ❌ Twitter, Reddit, Facebook, Instagram, XiaoHongShu,
LinkedIn, Boss直聘, Xiaoyuzhou, Xueqiu (optional channels, not installed).
Full detail with real outputs: `/home/hatch/pdata/doc/agent-reach-user-guide.md`.

When the user asks "help me configure Boss Zhipin" / "帮我配 Boss直聘", read the
Boss section in `references/career.md`. Note it is desktop-only — this VM is a
server, so it cannot be completed here. After explicit install approval, run
`agent-reach install --env=local --system --channels=boss`, launch the dedicated
loopback-only Chrome profile for their OS, then **pause and have the user visually
confirm** the window is logged in (avatar in the top-right); if not, have them log
in manually. Then verify with `boss --cdp-url http://localhost:9222 login --cdp`
and `agent-reach doctor`. Do not make the user assemble CDP flags.
Keep reusing the dedicated Chrome profile; do not recreate it for every run or
switch to the user's daily profile by default. Search with
`boss --browser-source existing-browser --cdp-url http://localhost:9222 search ...`.
On `ENVIRONMENT_RISK`, stop without refreshing, relogging, or retrying.

**Do not trust `boss status` for CDP browser login state** — it only validates the
local `~/.boss-agent/auth/session.enc` store, which does not represent the
dedicated Chrome profile's cookies that `existing-browser` searches actually use. Use
the browser `wt2` cookie probe in `agent-reach doctor` plus the user's visual
confirmation. Never judge login state from the page URL: `security-check` /
`zhipin-security` / `_security_check` pages are anti-bot challenges that appear
even when logged in. `AUTH_EXPIRED` from a search is the ground truth for a
logged-out browser — go straight to the login flow + `login --cdp` instead of
interpreting it as a security check.

## Discovering OpenCLI adapters

When the routing table lacks a needed platform or command, run `opencli list`,
then inspect `opencli <platform> --help`. Discovery proves only that an adapter
exists, not that authentication or target content works. Run read-only commands
only when the user's task requires that platform, and require non-empty content.

## Detailed references

Read the matching file when you need specifics (commands above cover the
common cases; references hold per-backend command groups, caveats, retry
chains — note: reference docs are written in Chinese, commands are universal):

- [Search](references/search.md) — Exa AI search
- [Social](references/social.md) — XiaoHongShu, Twitter, Bilibili, V2EX, Reddit, Facebook, Instagram (multi-backend/login-backed groups)
- [Career](references/career.md) — LinkedIn, Boss直聘
- [Dev](references/dev.md) — GitHub CLI
- [Web](references/web.md) — Jina Reader, RSS
- [Video](references/video.md) — YouTube, Bilibili, Xiaoyuzhou
- [Finance](references/finance.md) — Xueqiu quotes, search and market content

## Configure a channel

If a channel needs setup, fetch the install guide:
https://raw.githubusercontent.com/Panniantong/agent-reach/main/docs/install.md

Channel installs use `agent-reach install --env=auto --system --channels=<name>`
and require the user's explicit approval first (see Operating rules).
Updating: re-install the package into the venv from the GitHub archive and
re-run doctor; upstream update guide:
https://raw.githubusercontent.com/Panniantong/agent-reach/main/docs/update.md
## Available connectors

Use `muse.connector_search` to find the current connector docs before following
recovered instructions.
