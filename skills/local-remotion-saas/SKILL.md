---
name: remotion-saas
description: Build an app with Remotion
version: 4.0.551
---

One can build apps with Remotion.  
It is possible to have a simple form and hook it up to a render, or have a complex video editor.

## Choosing a template or a framework

We have several templates for SaaS which can be cloned or used as a reference.
See [Choosing a framework](framework.md) for help choosing a template or framework.

## The `<Player>`

This component allows embedding a Remotion preview in a React app. See [Player](player.md) for more information about the Player.

## Rendering

There are client-side and server-side rendering options available. See [Rendering](rendering.md) for advice on how to choose, and about the Lambda, Vercel, Node.js and Cloudflare options.

## With Vue

See https://www.remotion.dev/docs/vue.md for how to use Remotion with Vue.

## Angular

See https://www.remotion.dev/docs/angular.md for how to use Remotion with Angular.

## Svelte

See https://www.remotion.dev/docs/svelte.md for how to use Remotion with Svelte.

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
