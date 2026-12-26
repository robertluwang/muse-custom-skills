# Muse Custom Skills

Robert's custom skills for Meta's Muse personal agent, plus the skill
inventory dashboard data. Built-in Muse skills live in `/opt/muse/skills/`
(read-only, ship with Muse); everything here is later-installed or locally
built and lives in `~/workspace/custom-skills/` on the Muse VM.

## Layout

- `skills/` — the 45 custom skills, one folder each, as installed
- `dashboard/` — skill inventory (`inventory.json` + `inventory.md`) that
  feeds the Muse skill management panel space
- `scripts/refresh-inventory.sh` — regenerate the dashboard inventory

## Skills and provenance

| Skill | Source | Installed |
|---|---|---|
| local-agent-reach | github.com/Panniantong/Agent-Reach v1.5.0 @ a19a171 | 2026-10-04 |
| local-explain-video | github.com/limin112/min-skill | 2026-10-09 |
| local-freetoken-bots | github.com/limin112/min-skill | 2026-10-09 |
| local-handwriting-stand-up | github.com/limin112/min-skill | 2026-10-09 |
| local-wechat-publish-template | github.com/limin112/min-skill | 2026-10-09 |
| local-human-writing | built locally from author's PDF | 2026-09-27 |
| local-personal-blog-visual | built locally from author's PDF | 2026-09-27 |
| local-tech-blog-visual | built locally from author's PDF | 2026-09-27 |
| local-muse-blog-pipeline | built locally after first end-to-end blog run | 2026-10-04 |
| local-muse-xkit | github.com/Jonnyhlkw/muse-xkit @ 72602c6 (v3.0.1) | 2026-12-19 |
| local-muse-skill-manager | github.com/zhenbai123/muse-skill-manager @ b77c30f | 2026-12-19 |
| local-muse-video-prompt | github.com/masonmosen/muse-video-prompt-skill @ e184502 | 2026-12-19 |
| recovered-skill-notes | local recovery notes, no upstream | — |
| blender-core | github.com/EL4CTEO/blender-skills @ 164b01d (v2.1.1, subset 10/28) | 2026-12-19 |
| blender-hardsurface-modeling | github.com/EL4CTEO/blender-skills @ 164b01d (v2.1.1, subset 10/28) | 2026-12-19 |
| blender-geometry-nodes | github.com/EL4CTEO/blender-skills @ 164b01d (v2.1.1, subset 10/28) | 2026-12-19 |
| blender-sculpting | github.com/EL4CTEO/blender-skills @ 164b01d (v2.1.1, subset 10/28) | 2026-12-19 |
| blender-pbr-materials | github.com/EL4CTEO/blender-skills @ 164b01d (v2.1.1, subset 10/28) | 2026-12-19 |
| blender-lighting-lookdev | github.com/EL4CTEO/blender-skills @ 164b01d (v2.1.1, subset 10/28) | 2026-12-19 |
| blender-rendering | github.com/EL4CTEO/blender-skills @ 164b01d (v2.1.1, subset 10/28) | 2026-12-19 |
| blender-export-pipelines | github.com/EL4CTEO/blender-skills @ 164b01d (v2.1.1, subset 10/28) | 2026-12-19 |
| blender-asset-qa | github.com/EL4CTEO/blender-skills @ 164b01d (v2.1.1, subset 10/28) | 2026-12-19 |
| blender-gaussian-splats | github.com/EL4CTEO/blender-skills @ 164b01d (v2.1.1, subset 10/28) | 2026-12-19 |
| local-motion-prompt | github.com/showheyohtaki/motion-prompt @ 258f5f3 | 2026-12-19 |
| local-threejs-turntable | three.js 0.180.0 vendored (MIT), local SKILL.md/template/scripts | 2026-12-19 |
| local-hyperframes | github.com/heygen-com/hyperframes @ cf5707f (Apache-2.0, subset 3/10) | 2026-12-19 |
| local-hyperframes-cli | github.com/heygen-com/hyperframes @ cf5707f (Apache-2.0, subset 3/10) | 2026-12-19 |
| local-hyperframes-registry | github.com/heygen-com/hyperframes @ cf5707f (Apache-2.0, subset 3/10) | 2026-12-19 |
| local-maiyulao-cad | github.com/daugf2527/maiyulao-cad @ 6a10cc4 (v11.6.0, MIT) | 2026-12-19 |
| local-remotion-best-practices | github.com/remotion-dev/skills @ 2d81424 (v4.0.551, official skills, all 14) | 2026-12-25 |
| local-remotion-captions | github.com/remotion-dev/skills @ 2d81424 (v4.0.551, official skills, all 14) | 2026-12-25 |
| local-remotion-create | github.com/remotion-dev/skills @ 2d81424 (v4.0.551, official skills, all 14) | 2026-12-25 |
| local-remotion-docs | github.com/remotion-dev/skills @ 2d81424 (v4.0.551, official skills, all 14) | 2026-12-25 |
| local-remotion-elements | github.com/remotion-dev/skills @ 2d81424 (v4.0.551, official skills, all 14) | 2026-12-25 |
| local-remotion-interactivity | github.com/remotion-dev/skills @ 2d81424 (v4.0.551, official skills, all 14) | 2026-12-25 |
| local-remotion-license | github.com/remotion-dev/skills @ 2d81424 (v4.0.551, official skills, all 14) | 2026-12-25 |
| local-remotion-maps | github.com/remotion-dev/skills @ 2d81424 (v4.0.551, official skills, all 14) | 2026-12-25 |
| local-remotion-markup | github.com/remotion-dev/skills @ 2d81424 (v4.0.551, official skills, all 14) | 2026-12-25 |
| local-remotion-multimedia | github.com/remotion-dev/skills @ 2d81424 (v4.0.551, official skills, all 14) | 2026-12-25 |
| local-remotion-render | github.com/remotion-dev/skills @ 2d81424 (v4.0.551, official skills, all 14) | 2026-12-25 |
| local-remotion-saas | github.com/remotion-dev/skills @ 2d81424 (v4.0.551, official skills, all 14) | 2026-12-25 |
| local-remotion-studio | github.com/remotion-dev/skills @ 2d81424 (v4.0.551, official skills, all 14) | 2026-12-25 |
| local-remotion-upgrade | github.com/remotion-dev/skills @ 2d81424 (v4.0.551, official skills, all 14) | 2026-12-25 |
| local-huashu-art-motion | github.com/alchaincyf/huashu-art-motion @ c781d1a (v1.3.2, MIT) | 2026-12-25 |
| local-video-series | own-written, generalized from author's youtube-project series workflow | 2026-12-25 |

Third-party skills keep their upstream `LICENSE` files in their folders.
Skills with an `UPSTREAM.md` are pinned to the audited commit recorded
there; upgrades require a diff and re-audit, never a blind pull.

Local adaptations worth knowing:

- `local-muse-xkit/bin/xkit` wraps the upstream script and forces the
  optional paid/keyed channels off (free read-only X channels only).
- `local-muse-video-prompt` has the author's personal defaults removed
  (dialogue accent default, reply-language rule, uninstalled companion
  skill references).
- The 10 `blender-*` skills are a subset of EL4CTEO/blender-skills
  (audited: no network imports; subprocess only in the headless runner).
  Folder names keep the upstream `blender-` prefix because the runner
  discovers sibling tools via a `blender-*/scripts` glob. They drive a
  headless Blender 5.3.1 install (not in this repo; ~1.3 GB under
  `~/workspace/tools/` on the VM, Cycles CPU only, no MCP/live bridge).
  `blender-core/SKILL.md` carries the local rules section.
- `local-motion-prompt` is the named-motion library (264 elements)
  for the video pipeline; the installed copy bundles the pinned
  `api/v1` snapshot for offline use, excluded here (1,075 files) and
  restorable from the pinned commit. See its UPSTREAM.md.
- `local-threejs-turntable` vendors the pinned three.js 0.180.0 build
  (~2 MB in `vendor/`, MIT, SHA-256s in UPSTREAM.md) — the vendored
  files are the pin, so they are in this repo; no npm, no CDN at render
  time. Fast headless turntables (~1.3 s/frame at 1280×720) complement
  Blender Cycles hero renders.
- The 3 `local-hyperframes*` skills are a subset of
  heygen-com/hyperframes @ cf5707f (Apache-2.0): core + CLI + registry
  only. `media-use` was deliberately excluded — it is a HeyGen
  sign-in/credits funnel that instructs the agent to sign the user in
  and not volunteer prices; the other upstream skills were not needed.
  The CLI is npm `hyperframes@0.10.52` exact-pinned under
  `~/workspace/tools/hyperframes/` on the VM (~124 MB, not in this
  repo); never floating `npx hyperframes`. Local rules in each
  SKILL.md: telemetry off (`HYPERFRAMES_NO_TELEMETRY=1 DO_NOT_TRACK=1`,
  upstream defaults it on and the core skill instructed a usage
  beacon — that block was replaced), no auth/cloud/share/media-use
  commands, GSAP/fonts localized per project (CDN by default).
  Assembly split with ffmpeg is recorded in
  `local-explain-video/references/dynamic-edit.md`: HyperFrames when
  motion design matters, ffmpeg for fast turnaround/fallback.
- `local-maiyulao-cad` renders/inspects/measures/audits DWG/DXF/DST
  drawings directly (pure Rust, no AutoCAD/ODA). Audited @ 6a10cc4:
  no network crates/sockets or telemetry in source; subprocess only
  `fc-match` for CJK fonts, plus env-gated OCR/accore sidecars the
  local SKILL.md forbids without approval; XREF strict-dir sandbox by
  default. SKILL.md was rewritten for this VM (upstream's bundled
  skill text was stale at v11.4.0 and its pipe-to-shell install route
  was not used); CLI only, no MCP registration. The binary is the
  official v11.6.0 linux-x86_64 release, verified against the
  published SHA256SUMS, kept under
  `~/workspace/tools/maiyulao-cad/v11.6.0/` on the VM (not in this
  repo); `bin/maiyulao-cad` re-verifies its SHA-256 before every
  exec. Provenance gap, recorded in UPSTREAM.md: the binary's
  build_id (`nogit-d68df442`) ties it to the audited commit by
  version + published checksums, not byte-for-byte.
- The 14 `local-remotion-*` skills are the complete official
  remotion-dev/skills set @ 2d81424 (v4.0.551), installed 2026-12-25
  after reviewing a Remotion-vs-HyperFrames comparison video
  (HyperFrames was already installed; see above). The skills repo
  carries no LICENSE file; Remotion's own terms apply (free for
  individuals and organizations up to 3 people). Local rules in each
  SKILL.md fence the upstream license-purchase/Stripe/sign-in funnel
  in `local-remotion-license` (reference only, never buy or sign in
  without explicit approval), floating `@latest`/`npx` installs (pin
  exact package versions, ask before adding dependencies), and
  telemetry opt-ins; render only on explicit request. No Remotion
  npm packages or project are in this repo — skills only.
  `local-remotion-docs` contains Remotion's upstream-published
  Algolia search-only API key for its public documentation search;
  it is a public client key, not a credential.
- `local-huashu-art-motion` is the art-direction layer for artistic
  presentation design (36 implemented styles, 9 explainer grammars,
  layout/typography/motion rules) @ c781d1a (v1.3.2, MIT), installed
  2026-12-25. The installed VM copy is complete (522 files, ~74 MB);
  this repo copy is text/code only (385 files, ~4.7 MB) — the binary
  bulk (45 WOFF fonts, 61 PNG, 22 JPG, 9 GIF, ~71 MB) is excluded
  and restorable from the pinned commit, as documented in its
  UPSTREAM.md. Local rules in SKILL.md fence floating
  `uv run --with playwright` installs (pin exact, ask before deps),
  the upstream 30-day version-check/`git pull` nudge (disabled),
  optional ByteDance voice-clone and AI image generation (off by
  default), and network fetches (explicit steps only, localize
  fonts/assets). explain-video stays the outer workflow;
  HyperFrames/Remotion remain the renderers.
- `local-explain-video` carries local amendments (2026-12-19, first two
  blog→video→YouTube runs): preflight permission manifest, VM toolchain
  setup, PNG-overlay captions by default in `compose.sh`, stage timing,
  standard output bundle, review gate, YouTube Studio publishing, and a
  dynamic-edit mode (per-segment TTS, GitHub scroll captures, licensed
  internet clips, Blender turntables, animated terminal, ASS captions)
  that is now the default for blog→video work.

## Dashboard

The management panel is a Muse space (slug `ji-neng-guan-li-mian-ban`)
seeded from `dashboard/inventory.json`: 104 skills at the 2026-12-25
local-video-series sync (59 built-in + 45 custom), health 101 green / 3 yellow
(first inventory was 72 skills, 70 green / 2 yellow). The panel supports
search, category/source/health filters, stars and notes that persist
across inventory refreshes. It is read-only toward skill files and has
no auto-refresh schedule.

Refresh flow after installing or removing a skill:

```bash
bash scripts/refresh-inventory.sh   # reruns the read-only inventory
# then ask Muse to update the panel from dashboard/inventory.json
# (replaceInventory action; stars/notes are preserved)
```

## Install a skill from this repo

```bash
cp -R skills/<skill-folder> ~/workspace/custom-skills/
chmod +x ~/workspace/custom-skills/<skill-folder>/bin/* 2>/dev/null || true
```

(The GitHub API push route does not preserve executable bits, so scripts
in this repo arrive as 100644; the chmod above restores them.)

Read the skill's `SKILL.md` (and `UPSTREAM.md` when present) before use.
Skills are instructions plus sometimes code; audit before running.
