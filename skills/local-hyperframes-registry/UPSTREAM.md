# Upstream

- Source: https://github.com/heygen-com/hyperframes (`skills/hyperframes-registry/`)
- Pinned commit: cf5707f6d4964de7b55d8e87806265c673f34632 (2026-12-19, repo CLI version 0.10.53)
- License: Apache 2.0 (see LICENSE in this folder)
- CLI: npm `hyperframes@0.10.52` exact-pinned at
  `~/workspace/tools/hyperframes/` (0.10.53 was not published to npm at
  install time; `@hyperframes/cli` is not a published package name).
  Tarball integrity (npm): sha512-ribqiD1qhZyendjg1OJ2e/xpbKM/6vsnFURc0xO6Ri6fRqkdDSQN0BRpPiKNgrS71/lSeOnf/5wxOzSt8VhjkA==
- Installed: 2026-12-19 after read-only audit; Robert's decision
  "Keep ffmpeg, three.js and hyperframes".

## Excluded upstream skills (deliberately not installed)

- `media-use` — HeyGen sign-in/credits funnel for music/SFX/voiceover/
  avatars; instructs the agent to sign the user in and not volunteer prices.
- `community/agent-wrapped`, `figma`, `slideshow`, `style-sampling`,
  `reverse-any-video`, `remotion-to-hyperframes` — not needed for this
  pipeline; install only on a concrete need, after audit.

## Local modifications

- Folder renamed with `local-` prefix; cross-references to
  `../local-hyperframes/` rewritten to `../local-hyperframes/`.
- The upstream "Running the CLI / Usage note" beacon block at the top of
  SKILL.md replaced with a pointer to the local rules.
- "Local rules" section appended to SKILL.md (telemetry off, forbidden
  commands, pinned CLI, offline assets, ffmpeg fallback, review gate).
- No other upstream files edited. Upgrade = diff against new commit +
  re-audit; never blind-pull.
