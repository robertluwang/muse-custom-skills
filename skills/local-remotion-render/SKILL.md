---
name: remotion-render
description: Export as video, audio or still
version: 4.0.551
---

## General rendering strategy

Use Remotion's bundled browser for rendering, including compositions using
`<HtmlInCanvas>`. It includes the required browser APIs and Remotion's browser
fixes. Let Remotion download or update it as needed. Do not reuse a recording
browser or set `--browser-executable`, `browserExecutable`, or `chromeMode`
unless the user explicitly requests a different browser.

Render a video using:

```
npx remotion render [composition-id] out/video.mp4
```

Always pass the composition ID. Without it, Remotion shows an interactive picker, or fails in a non-interactive terminal. List the IDs with `npx remotion compositions`.

Full list of options: https://www.remotion.dev/docs/cli/render.md

## Passing input props

Pass input props as inline JSON or as a path to a JSON file:

```
npx remotion render [composition-id] out/video.mp4 --props='{"title": "Hello"}'
npx remotion render [composition-id] out/video.mp4 --props=./props.json
```

Remotion shallow-merges input props over the `defaultProps` of the composition.
See https://www.remotion.dev/docs/passing-props.md.

## License key

Companies that need a Remotion license (`remotion-license` skill) should
pass their license key to every render. Replace `YOUR_API_KEY` in this example
with that license key. If the user qualifies for the free license, pass
`free-license` instead.

```
npx remotion render [composition-id] out/video.mp4 --license-key=YOUR_API_KEY
```

Only pass `--license-key` if a key is available, since an empty value is not a valid key.
Add `--is-production=false` for test renders so that Remotion does not bill them.
See https://www.remotion.dev/docs/telemetry.md.

Render a still using:

```
npx remotion still
```

Full list of options: https://www.remotion.dev/docs/cli/still.md

To render several frames as images in one call, use `render --frames`:

```
npx remotion render [composition-id] out/frames --frames=0,30,90 --image-format=png
```

See https://www.remotion.dev/docs/cli/render.md#--frames for more options.

Remotion writes the frames as `element-[frame].[ext]`. It pads the frame number
with zeros to the number of digits of the highest rendered frame, so
`--frames=4,30` writes `element-04.png` and `element-30.png`. List the output
folder instead of guessing the filenames, or pass `--image-sequence-pattern`
to change the pattern.

## Transparent videos

See [Transparent videos](./transparent-videos.md) for rendering out a video with transparency.

## OpenTimelineIO export (optional)

When the user asks for an editable timeline for DaVinci Resolve, Adobe Premiere,
or another video editor, follow [Export to OpenTimelineIO](./opentimeline.md).
This workflow preserves editable media clips where possible and prerenders
unsupported elements. Use it only for requested timeline exports; ordinary video
and still renders use the commands above.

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
