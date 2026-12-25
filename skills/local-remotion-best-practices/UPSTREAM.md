# Upstream

- Source: https://github.com/remotion-dev/skills (`skills/remotion-best-practices/`)
- Pinned commit: 2d814248b8204fd4ee081ec67a8d334f020a3b88 (2026-12-21, "Update template")
- Skill version: 4.0.551 (frontmatter `version:`)
- License: no LICENSE file in the skills repo at the pinned commit.
  Remotion's own license terms apply (https://www.remotion.dev/docs/license):
  free for individuals and organizations with a headcount of up to 3 people;
  larger organizations need a Company License. Skill text is upstream
  Remotion material, kept for Robert's local agent use.
- Installed: 2026-12-25, all 14 Remotion sub-skills, after Robert reviewed
  https://www.youtube.com/watch?v=XHzQsdIqZNc (Remotion vs HyperFrames
  official skills) and approved "install all Remotion sub-skills, pinned"
  following an execution-risk notice on the audit clone. HyperFrames was
  already installed (local-hyperframes/-cli/-registry @ cf5707f) and was
  not touched. No Remotion npm packages installed, no project created.
- Skill panel space and muse-custom-skills repo NOT synced — awaiting
  Robert's word.

## Audit summary (2026-12-25, pre-copy)

- 257 files across the 14 skills: 167 md, 29 yaml (agents/openai.yaml),
  29 svg icons, 8 tsx + 8 ts + 4 mjs example/asset code (Cesium/MapTiler
  map techniques, incl. a local GeoJSON camera-path script), 8 json,
  4 geojson. No executables, no symlinks, no binaries.
- No secret values found. One embedded Algolia search-only API key in
  remotion-docs (public docs-search key, upstream-published); map
  techniques reference user-supplied Mapbox/MapTiler/Cesium tokens by
  placeholder only.
- Purchase/sign-in funnel: remotion-license documents buying a Company
  License via Remotion MCP / Stripe Checkout and team-member management
  — fenced by local rules (reference-only, explicit approval required).
- Floating installs upstream: `create-video@latest` in remotion-create
  and ~110 `npx remotion ...` command examples — fenced by local rules
  (pin exact versions, ask before adding dependencies).
- Telemetry: no beacon/usage-reporting instructions in the skill text;
  remotion-render/remotion-saas link Remotion's telemetry docs and the
  licenseKey render parameter — local rules require the free-license
  path and disclosure.
- Network defaults: docs search/fetch (Algolia + remotion.dev .md pages),
  Elements library fetch/install (upstream itself requires user-supplied
  or trusted library URLs), Google Fonts package, and a MapLibre worker
  import from unpkg pinned to the installed maplibre-gl version in the
  map technique examples. No curl|bash, no CDN script defaults in the
  core skills.

## Excluded upstream skills

- None — all 14 sub-skills installed at Robert's direction.

## Local modifications

- Folder renamed with `local-` prefix (`local-remotion-best-practices/`); frontmatter
  `name:` kept upstream (`remotion-best-practices`), matching the local-hyperframes
  convention. No sibling-folder path references existed outside
  remotion-best-practices' embedded copies, so no cross-reference
  rewriting was needed; embedded references resolve inside their folders.
- "Local rules" section appended to SKILL.md (pinned commit, no floating
  npx/@latest, no license purchase/sign-in/team invites without explicit
  approval, free ≤3 people, no telemetry opt-ins, render only on explicit
  request, HyperFrames/ffmpeg pipeline unchanged).
- This UPSTREAM.md added. No other upstream files edited.

## Rollback / upgrade

- Rollback: delete `~/workspace/custom-skills/local-remotion-*/`.
- Upgrade = diff against new commit + re-audit; never blind-pull.
