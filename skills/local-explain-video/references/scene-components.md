# Scene components + quality gates (added 2026-12-21)

Borrowed concepts from the OpenMontage review (2026-12-21, AGPL-3.0):
scene-component library, pre-compose slideshow-risk check,
post-render self-review, offline Piper fallback. **All code and text
here are implemented independently — nothing copied from upstream.**
Demo evidence behind this: their zero-key output was polished
typography but sparse/slide-like, captions faded in nearly
unreadable, render ~17 s per output second at 1.5 GB install. We
take the ideas, keep our faster dynamic-edit pipeline.

## Scene components

CSS lives in `references/scene-components.css` — paste it into the
deck `<style>` or link it. It uses the deck template variables and
animates on `.slide.active` / `.in`, same contract as `.anim`.
Sizes are in `vw`/`vh` so record mode (1920×1080) fills the frame;
keep components above the caption band (slide `padding-bottom:16vh`
already reserves it).

Comparison (before/after, floating vs pinned, old vs new):

```html
<div class="cmp">
  <div class="cmp-panel bad">
    <div class="cmp-label">Floating</div>
    <div class="cmp-value">latest</div>
    <div class="cmp-note">Whatever Tuesday resolves to.</div>
  </div>
  <div class="cmp-panel good">
    <div class="cmp-label">Pinned</div>
    <div class="cmp-value">0.10.52</div>
    <div class="cmp-note">Recorded, sourced, reversible.</div>
  </div>
</div>
```

KPI / stat reveal (author the real number in markup; count-up is
enhancement only, never the sole source of the value):

```html
<div class="kpi-row">
  <div class="kpi"><div class="kpi-num" data-count="124">124</div>
    <div class="kpi-label">MB pinned CLI</div></div>
  <div class="kpi"><div class="kpi-num" data-count="1.5" data-decimals="1">1.5<span class="kpi-unit"> GB</span></div>
    <div class="kpi-label">demo install</div></div>
  <div class="kpi"><div class="kpi-num" data-count="17">17<span class="kpi-unit"> s/s</span></div>
    <div class="kpi-label">render cost</div></div>
</div>
```

Optional count-up JS (run once when the slide activates; respects
the authored text if JS never runs):

```html
<script>
document.querySelectorAll('.kpi-num[data-count]').forEach(el => {
  const target = parseFloat(el.dataset.count);
  const dec = parseInt(el.dataset.decimals || '0', 10);
  const suffix = el.querySelector('.kpi-unit')?.outerHTML || '';
  const t0 = performance.now(), dur = 900;
  (function tick(now) {
    const p = Math.min(1, (now - t0) / dur);
    el.innerHTML = (target * (1 - Math.pow(1 - p, 3))).toFixed(dec) + suffix;
    if (p < 1) requestAnimationFrame(tick);
  })(t0);
});
</script>
```

Bar chart (pure CSS; `--w` is percent of the largest value; always
show the source line — numbers must match the source document):

```html
<div class="bars">
  <div class="bar-row"><div class="bar-name">HyperFrames pinned</div>
    <div class="bar-track"><div class="bar-fill alt" style="--w:8%"></div></div>
    <div class="bar-val">124 MB</div></div>
  <div class="bar-row"><div class="bar-name">OpenMontage demo</div>
    <div class="bar-track"><div class="bar-fill" style="--w:100%"></div></div>
    <div class="bar-val">1.5 GB</div></div>
  <div class="bars-source">measured on this VM, 2026-12-21</div>
</div>
```

Use components sparingly: one component per segment/slide, as the
visual anchor while narration carries the detail. A deck of nothing
but KPI rows is the slideshow failure mode below.

## Pre-compose slideshow-risk checklist

Run before composing (dynamic-edit segments or deck slides). Any
"no" gets fixed or consciously accepted in the project notes:

1. **Motion source per segment** — each segment names its motion:
   scroll capture, clip, turntable, terminal replay, component
   animation, camera move. "Static image + narration" needs a
   reason (e.g. a document the viewer must read).
2. **Still ratio** — still-image segments ≤ ~1/3 of total duration.
   Above that it reads as animated PowerPoint regardless of polish.
3. **Repetition** — no two adjacent segments with the same visual
   grammar (two KPI rows, two scroll captures of similar pages)
   without a deliberate pattern break.
4. **Density** — frame is filled at 1920×1080 (no empty right
   third, no tiny centered card in a void — the OpenMontage demo's
   main weakness). Check a real frame, not the preview.
5. **Narration-visual match** — on-screen numbers/text match what
   the narration says at that moment; fast-moving sources (repos,
   dashboards) re-checked at compose time.
6. **Caption band clear** — chips/components end above the caption
   band; caption cues ≤2 lines so they cannot grow into the chip.

## Post-render self-review gate

After compose, before the review gate with Robert:

```bash
python3 ~/workspace/custom-skills/local-explain-video/scripts/self_review.py \
  final/<slug>.mp4 --srt audio/voice.srt --frames-dir record/review
```

It checks streams/resolution, audio levels, sampled black frames,
SRT cue timing/spacing, and extracts frames including one at the
first caption cue start. Exit 1 = do not present; fix first.
Then **view the extracted frames** — the script cannot judge
layout, overlap, or whether on-screen content matches narration.

Caption rule learned from the demo: captions must be **fully
opaque and readable at cue start**. No fade-in on caption text
(their word-caption pages started nearly invisible). Word-level
highlight (current word accented, rest full-opacity white) is
welcome in HyperFrames assembly; dimming the not-yet-spoken words
below readable contrast is not. The cue-start frame is the check.

## Piper offline TTS fallback

Edge TTS (en-US-AndrewNeural) stays default — better voice, exact
per-segment timing. Piper is the no-network fallback only:

```bash
PIPER_BIN=<piper> PIPER_VOICE=<voice.onnx> \
  python3 scripts/tts_piper.py narration.txt audio/voice.wav
```

`scripts/tts_piper.py` never downloads; binary and voice must
already exist, and it errors clearly when they don't. Installing
piper-tts into `~/workspace/presentations/.venv` and downloading a
voice model are separate, deliberate steps for Robert to approve
(pin the version, record voice source/size) — not done as part of
this amendment. Per-segment use mirrors Edge: one render per
segment, ffprobe each, visuals fit measured duration.

## Deliberately not borrowed

Remotion as a second assembly runtime (HyperFrames + ffmpeg
already cover it; demo render was slower and the install 12×
larger), provider-scoring/budget machinery (our $0/approval rules
are stricter and simpler), Backlot board (localhost, invisible on
Robert's phone; in-chat contact sheet + review gate instead),
their pipeline manifests/skill files (AGPL text, and our
dynamic-edit playbook already encodes our workflow).
