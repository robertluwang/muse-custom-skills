---
name: local-video-series
description: Produce a narrated explainer-video series as code — roadmap, per-episode script/storyboard/fact-pack/metadata docs, per-segment TTS, hold-frame rendering (Remotion/HyperFrames/ffmpeg), burned captions plus SRT, thumbnail, review gate, YouTube publish checklist, and correction re-uploads. Use when asked to start a video series, make the next episode, redo or correct a published episode, or file episode docs. Series layer only; rendering mechanics belong to your video-production skill.
---

# Video Series

A series is a promise repeated: same structure, same look, same honesty rules,
one new topic per episode. Everything is text and code — script, storyboard,
scenes, captions, metadata — so a wrong number is a one-line fix and a
re-render, never a re-shoot.

Configure once in `CONFIG.yaml` (see `CONFIG.example.yaml` in the template
repo): author name, channel handle, series title, palette, narration voice,
default renderer, docs repository. Never hard-code a person's name, channel,
or credentials into episode files; placeholders only for keys and tokens,
in scripts, scenes, descriptions, and screenshots alike.

## Repository layout

```
<series>/
  README.md            # roadmap + status table (the chronological index)
  brand-style.md       # palette, type, motion grammar, thumbnail rules
  workflow.md          # how an episode is made, with measured timings
  templates/           # script, storyboard, metadata, fact-pack, commands
  episodes/
    01-<slug>/         # README, script, storyboard, fact-pack,
                       # commands, metadata, captions.srt, thumbnail.png
  previous/            # pre-series videos, same per-video doc set
```

Naming rule: folders keep a stable number-plus-slug name. The number is
series order and the name never changes on publish or re-upload. Timestamps
live in each `metadata.md` YAML front matter instead:

```yaml
kind: episode        # episode | previous
number: "01"
slug: <slug>
status: draft        # draft | published | unpublished
published_at: null   # YYYY-MM-DD, set on upload
updated_at: null     # bump on re-upload or correction
update_note: null    # what changed, when updated_at moves after publish
video_id: null
url: null
duration: null       # "M:SS"
```

Video files stay out of git. The published link is the archive copy; the
repository holds everything needed to rebuild or correct the episode.

## Episode workflow

### 1. Roadmap first

Each episode maps to a source the author already stands behind — a written
guide, a tested setup, a measured result. The roadmap table records episode,
source, companion post, angle, and status. An episode with no source is a
research task first, not a script.

### 2. Fact-pack before script

Collect the claims the episode will make, each with its source and the date
it was verified: prices, limits, versions, what is free and what is not.
Rules that keep a series trustworthy:

- No number on screen that was not measured or read in the tool's own docs.
- If a "free" route bills anyway, that becomes part of the episode.
- State the author's actual setup, not the generic one. If the desktop app
  runs natively on one OS and the terminal inside a VM/WSL, say exactly that.
- Free plan first, paid fallback named with its price and date checked.

### 3. Script

First person, as the author. No assistant-side narration, no review-gate or
process notes in anything public-facing. Cut the source down to what only
video shows: the result, the one surprising step, the cost, the verdict.
About 150 words per minute; write numbers as words for the voice, digits for
the screen. One idea per segment. Template: `templates/episode-script.md` in this skill folder.

### 4. Storyboard

One row per scene before any animation: background, object/diagram, action,
camera, on-screen text (eight words or fewer). One focus per scene, display
type at least 3:1 over supporting type, palette locked. If the storyboard
reads clearly as a table, the episode will read clearly as a film.
Template: `templates/storyboard.md`. Look and motion rules:
`references/brand-style.md`.

### 5. Narration and captions

Generate TTS per segment (voice from config; credit synthetic narration in
the description and set the platform's AI-content disclosure). Narration
duration is the master clock: scene lengths come from the audio, never the
other way round. Caption cues are split from the same text, weighted inside
each segment's exact duration, burned in low (white on dark) and shipped as
a matching SRT. Nothing important lives in the caption band.

### 6. Scenes: hold-frame hybrid

Pick the renderer per segment: Remotion for precision diagrams and kinetic
type, HyperFrames for motion-design scenes, Blender headless for a real 3D
hero, Three.js for a fast stylized turntable, ffmpeg for cutting, holding,
mixing, encoding.

Render only each scene's build-up frames (the 0.3–0.4 s where type enters
and the camera moves) and let ffmpeg hold the finished frame under the
narration. Most of a scene is a still page being read; rendering every held
frame pays full price for a photograph. On a CPU-only machine this is the
difference between ~6 minutes and ~40 for a 75–95 second episode. Record
stage timings per episode; plan from measured numbers, not hope.

Audit, pin, demo, then adopt: any tool or skill entering the pipeline is
read first, pinned to the version checked, and proven in a demo before it
becomes part of how episodes are made. No telemetry, no cloud render, no
`@latest` in production commands.

### 7. Assembly and verification

1920×1080 H.264/AAC, loudness-normalized to about −16 LUFS. Before the
review gate, verify and report:

- Frames at scene starts/midpoints viewed at full size; text fits, captions
  readable and not covering content.
- Every number on screen matches the fact-pack.
- Grep the script, captions, and metadata for stale claims and for anything
  that looks like a real credential — placeholders only.
- Duration, chapters, and SRT cue timing agree with the assembled cut.

### 8. Review gate, then publish

The author reviews the assembled cut before anything uploads. Publish only
on the author's explicit word, with the metadata file as the single source:
title, description (source-guide and companion links, narration credit),
chapters, tags, custom thumbnail (1280×720, legible at 10% zoom), SRT
subtitles published, category, audience, language, AI-content disclosure.

After publishing: verify on the watch page (visibility, duration, thumbnail,
chapters clickable, subtitles present, copyright check result), then fill
the metadata front matter (`published_at`, `video_id`, `url`, `duration`,
`status: published`), update the roadmap/status table, and push the episode
docs. Note platform limits honestly — e.g. external description links may
stay non-clickable until a channel verification the author has chosen to
defer; never start identity verification without the author.

### 9. Corrections

Video files cannot be swapped in place, so a material error means a
re-upload. Prefer the smallest redo that carries the full correction — one
scene re-voiced and re-rendered, everything else untouched — and say so in
the review. Sequence:

1. Fix the source docs first (guide, blog, episode script/storyboard/
   captions/metadata), so nothing downstream re-teaches the error.
2. Re-render only the affected scene(s); shift later chapters if duration
   moves; re-verify frames, captions, and grep for the old claim (zero hits).
3. Author reviews the corrected cut.
4. Upload the new version public and verify it fully.
5. Only then delete or unlist the old video — distinguished by video ID and
   duration, since titles usually match. Never delete the old one before
   the replacement is verified live.
6. Update front matter (`updated_at`, `update_note`, new `video_id`/`url`),
   roadmap links, and any social post that pointed at the old video —
   delete the old post and re-post the correction rather than quote-posting
   the wrong claim.

## What this skill does not do

- It does not invent a brand. Palette, type, motif, and voice come from the
  author's config; `references/brand-style.md` is a worked example to adapt.
- It does not publish, upload, delete, or widen any credential scope without
  the author's explicit word for that exact action.
- It does not put internal process (gates, audits, commit details) into
  public-facing titles, descriptions, or narration.
