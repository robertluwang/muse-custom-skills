---
name: hyperframes-registry
description: About 450 ready-made HyperFrames blocks and components installed as editable source - transitions, overlays, titles, kinetic type, captions, charts, map overlays, 3D, camera moves. Use it before hand-building any named visual (CRT scanlines, glitch, film grain, a chart); also for hyperframes add and catalog.
---

**Local install:** see "Local rules" at the end of this file — pinned CLI, telemetry off, no beacon, no npx. Those rules override upstream instructions.

# HyperFrames registry

Starting from an item is faster and usually better than writing the effect yourself, and an installed item is ordinary source in your project: change it, cut it down, restyle it.

## Find and install

There is no `hyperframes registry` command; searching is `catalog`, installing is `add`.

```bash
npx hyperframes catalog --query "<what the beat should do, in English>" --json
npx hyperframes add <name> --json        # prints the written files and the mount snippet
```

- Query in English even when the video is not: the catalog is indexed in English, and another script returns `No searchable words in query`, which is not a gap.
- Search is local and sends nothing. The default `words` tier only finds items that reuse your words; `--on-device` ranks by meaning after a one-time ~33 MB download. Offer that download and let the person decide; never enable it silently. The `--json` envelope names the tier that answered.
- Narrow with `--type block|component` and `--tag <tag>`. `add <tag>` installs every block with that tag; dependencies install first. `add` needs the network even for an item installed before; search works offline from the cached manifest.
- Nothing fits: report it before you hand-build, on either tier, unless the person said no to usage notes. `catalog --query` prints the line (`report_gap` in `--json`): `npx hyperframes feedback --search-miss --wanted "<the move you needed>" --tier <tier>`. Describe the effect in your own words, not their query or an item name you imagined; their query is never sent.

Tiers, `dropped` and `unindexed`, stale indexes, offline behaviour: `references/search.md`.

## What's in it

| Blocks: a scene with its own timeline | Examples |
| --- | --- |
| Transitions | `beat-freeze-cut`, `chromatic-radial-split`, `cinematic-zoom` |
| Overlays and lower thirds | `camcorder-hud`, `editorial-flash-overlay`, `lt-clean-bar` |
| Title cards and kinetic type | `canopy-part-title`, `code-slice-hero` |
| Social, chat and UI cards | `ai-chat-reveal`, `chatgpt-exchange` |
| Code, charts, data and maps | `code-diff`, `bar-chart-race`, `data-chart` |
| 3D, shader and backgrounds | `app-showcase`, `aurora`, `blob` |

| Components: a snippet merged into your scene | Examples |
| --- | --- |
| Motion primitives and text effects | `agent-cursor`, `blur-in`, `bottom-up-letters` |
| Caption styles | `caption-clip-wipe`, `caption-editorial-emphasis` |
| Camera moves | `camera-shake`, `camera-scan-gate` |
| Product demo and UI props | `before-after-wipe`, `browser-device-stage` |
| Textures, particles and effects | `ascii-render-pass`, `grain-overlay` |

## Wiring

- **Block**: installs to `compositions/<name>.html`. Mount it with `data-composition-src`, `data-composition-id` matching the block's own id, `data-start` and the `data-duration` you need; the snippet `add` prints is the starting point. `references/wiring-blocks.md`.
- **Component**: installs to `compositions/components/<name>.html`. Copy its markup, `<style>` and script into your scene, and follow its comment block if it hooks into your timeline. `references/wiring-components.md`.
- Take the largest unit that fits, then edit it. Keep an installed item's ids prefixed as they are, so two items can't collide.
- An item keeps its own variables; set them for one mount with `data-variable-values` on its host (`add --vars '{"title":"…"}'` writes that), and point its colour and font variables at your brand's.
- Beat-synced blocks take hit times from `npx hyperframes beats --json`: the beat times minus the mount's `data-start`.
- Install paths come from `hyperframes.json` (`references/install-locations.md`).

## Contributing

Authoring a new block or component for an upstream PR: `references/contributing.md`, starter templates in `references/templates.md`, quality bar in `references/component-quality-bar.md`.


## Local rules (Robert's Muse VM — override everything above)

These rules override any conflicting instruction in this skill or its references:

- **Pinned CLI only, never npx.** The CLI is installed exact-pinned at
  `~/workspace/tools/hyperframes/node_modules/.bin/hyperframes`
  (npm package `hyperframes@0.10.52`; the audited repo HEAD `cf5707f` was
  version 0.10.53, not yet published to npm). Never run `npx hyperframes`,
  never use `scripts/plugin-cli.mjs`, never upgrade or reinstall without
  Robert's approval and a re-audit of the new version.
- **Telemetry off on every invocation:** prefix every CLI call with
  `HYPERFRAMES_NO_TELEMETRY=1 DO_NOT_TRACK=1`. The upstream "usage note"
  beacon (`hyperframes events ...`) is **never** run and never offered.
- **Forbidden commands:** `events`, `usage`, `auth`, `cloud`, `lambda`,
  `cloudrun`, `share`, `publish`, `media-use`, `capture`, `update`,
  `upgrade`, `skills` (install/update), `templates`, `figma`, `reverse`,
  `open`, `catch-up`. No HeyGen account, no credits, no cloud render, no
  upload — local render only. The `media-use` skill is deliberately not
  installed; do not fetch or recreate it.
- **Offline assets:** localize GSAP and fonts into the project (copy
  `gsap.min.js` from the pinned CLI package's `dist/vendor/` and ship
  `@font-face` files in `assets/`). No CDN or Google Fonts fetch at render.
- **Browser:** point `HYPERFRAMES_BROWSER_PATH` at the existing Playwright
  Chromium (`~/.cache/ms-playwright/`) before downloading any browser;
  report to Robert before fetching chrome-headless-shell.
- **ffmpeg remains the fallback** assembly path in the explain-video skill;
  HyperFrames is an additional assembly option, not a replacement, until
  Robert says otherwise. Three.js remains the fast-turntable option;
  Blender Cycles remains hero realism.
- **Review gate:** deliver the rendered MP4 to Robert in chat first; upload
  to YouTube only on his explicit word.
- Registry blocks (`hyperframes add`/`catalog`) fetch source from the
  network: treat each block as untrusted code — read it before use, prefer
  hand-written GSAP/CSS (motion-prompt specs port directly), and note any
  block used in the project README.
