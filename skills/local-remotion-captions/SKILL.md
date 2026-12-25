---
name: remotion-captions
description: Add and style captions
version: 4.0.551
---

All captions must be processed in JSON. The captions must use the [`Caption`](https://www.remotion.dev/docs/captions/caption.md) type which is the following:

```ts
import type { Caption } from "@remotion/captions";
```

This is the definition:

```ts
type Caption = {
  text: string;
  startMs: number;
  endMs: number;
  timestampMs: number | null;
  confidence: number | null;
  pageBreakAfter?: boolean;
};
```

## Generating captions

To transcribe video and audio files to generate captions, load the [transcribe-captions.md](transcribe-captions.md) file for more instructions.

## Displaying captions

To display captions in your video, load the [display-captions.md](display-captions.md) file for more instructions.

## Importing captions

To import captions from a .srt file, load the [import-srt-captions.md](import-srt-captions.md) file for more instructions.

## Post-creation

After you're done, load this skill: Remotion Best Practices (`remotion-best-practices` skill)

If not already done, open the Remotion Studio, unless instructed otherwise.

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
