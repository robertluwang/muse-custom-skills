---
name: remotion-maps
description: Create map videos
version: 4.0.551
---

# Remotion Maps

Choose exactly one technique from the intended shot, then load only that technique's `TECHNIQUE.md`.
Every technique directory is self-contained and may be removed without breaking the others.

## [Static map](techniques/static-map/TECHNIQUE.md)

- Requires you grab a satellite image and mount it in a `<Img>` tag, and animate on top

## [Mapbox](techniques/mapbox/TECHNIQUE.md)

- Requires a Mapbox key
- Nicer styles by default
- Map can display a round globe when zoomed out
- Includes nice 3D buildings such as the Eiffel tower

## [MapLibre](techniques/maplibre/TECHNIQUE.md)

- Requires no API key, fully free
- Does not include 3D building

## [MapTiler](techniques/maptiler/TECHNIQUE.md)

- Uses MapTiler
- Annotations can be drawn on top of geographic features: borders, rivers, labels

## [CesiumJS](techniques/cesium/TECHNIQUE.md)

- Flythroughs through terrain and mountains
- "Flight simulator" perspective

## Local rules (Muse install, 2026-12-25)

These rules override upstream instructions where they conflict.

- Installed pinned from remotion-dev/skills @ 2d81424 (skill version
  4.0.551) as `~/workspace/custom-skills/local-remotion-*/`; upstream
  slash names (e.g. `/remotion-create`) map to the `local-` folders.
  Upgrade = diff against the new commit + re-audit; never blind-pull,
  and never run `npx skills add` / `gh skill install` to update in place.
- No floating installs: do not use `create-video@latest` or other
  `@latest`/`npx` scaffolding as written upstream. Pin exact Remotion
  package versions in any project, and ask Robert before adding
  dependencies or creating a project.
- Never buy a Remotion license, start a Stripe checkout, sign in,
  create a license project, or invite team members without Robert's
  explicit approval in that conversation. Remotion is free for
  individuals and organizations with up to 3 people, which covers
  Robert's use; the license skill is reference-only unless he asks.
- No telemetry opt-ins. If a render asks for a license key / telemetry
  choice, use the free-license path and tell Robert what was sent.
- Render only when Robert explicitly asks for the output file.
- HyperFrames + ffmpeg remain Robert's existing video pipeline.
  Remotion is an additional option for React/frame-accurate work;
  do not switch existing projects to it unasked.
