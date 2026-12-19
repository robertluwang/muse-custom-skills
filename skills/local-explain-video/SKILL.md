

# Explain Video Pipeline

Turns a concept into a finished narrated video. No digital human, no avatar — an
HTML deck is the source of truth, and everything else is generated from it.

The whole point of doing it this way: an HTML deck is code. It diffs, it takes a
scripted screenshot, it re-renders identically, and one file drives both the
visuals and the narration text. Drag-and-drop slide tools cannot do that.

## 本地补充 (Robert, 2026-12-19 first + second blog→video→YouTube runs)

Upstream skill from limin112/min-skill (installed 2026-10-09); the sections
below the pipeline diagram are upstream. This amendment records what the
first end-to-end run on this VM actually needed — blog post to published
YouTube video (https://youtu.be/mNltEhZTYIY, project
`~/workspace/presentations/audited-six-muse-skills/`). Where this amendment
and upstream disagree, this amendment wins on this VM.

### Preflight permission manifest — explain before prompting

Before building, tell the user which external connections/downloads the run
needs and why, so permission prompts are never a surprise. On 2026-12-19 the
first build stalled because two prompts (playwright.dev,
speech.platform.bing.com) were declined as unrecognized; after explanation
both were approved. The manifest:

- **playwright.dev** — one-time download of headless Chromium. Playwright is
  Microsoft's open-source browser automation; here it only opens the local
  HTML deck and records its slide animations. Nothing is uploaded, no
  account involved. Downloaded once, reused every run.
- **speech.platform.bing.com** — Microsoft Edge TTS, connected per narration
  render (not a download). Only the narration text goes out.
- Anything else the run will touch (package installs, fonts) named the same
  way, before the first prompt fires.

### VM environment — check first, install only what's missing

- Toolchain lives in `~/workspace/presentations/.venv` (playwright, pillow,
  edge-tts); Chromium binary in `~/.cache/ms-playwright`. Pass
  `--python ~/workspace/presentations/.venv/bin/python` to `build_video.sh`
  explicitly — its default `.venv` lookup does not find this path.
- Edge TTS on this VM needs two fixes, both confined to that venv:
  `SSL_CERT_FILE` set to the system CA bundle (the egress proxy MITMs TLS
  and edge-tts pins certifi, which rejects the proxy CA), and a one-line
  aiohttp patch accepting the proxy stripping `Connection: upgrade` on the
  101 websocket response. If edge-tts fails with TLS or websocket-upgrade
  errors, check these two before debugging anything else.
- ffmpeg is system-wide. Do not reinstall what already works; first-run
  setup was most of the 2026-12-19 generation time (request 08:32 ET →
  delivered 09:09 ET, including the approval pause).

### Captions — PNG overlay is the default path

`scripts/compose.sh` now defaults to Pillow-rendered caption PNGs overlaid
on the video. The libass `subtitles=` path rendered captions huge and
covering slide content at FontSize=28 on this VM's ffmpeg (observed
2026-12-19); it is opt-in only via `CAPTION_MODE=libass`. This reverses the
upstream "libass if present" preference below.

Verification must include a caption-text check, not just timing: the first
render shipped an SRT spacing bug ("green,two") that only frame inspection
caught. Grep the SRT for missing spaces after punctuation before burning.

Cue timing is character-weighted estimation, so a caption can land a beat
before/after the spoken word. Per-slide TTS (one render per slide, exact
boundaries) is the known fix — proposed, not yet implemented.

### Stage timing — measure, don't feel

Record start/end timestamps per stage (framework/deck, TTS, record,
compose, verify, upload) in the project directory, e.g. `timings.log`, and
report them with the deliverable. Generation time was the user's main
complaint on the first run and nobody could say which stage ate it.

### Standard output bundle

Every finished video ships as a bundle, copied to `~/workspace/your_files/`:

- Final MP4, 1920×1080, burned-in captions, no background music by default
  (copyright-safe; add BGM only from a clearly royalty-free source).
- Standalone `.srt` for YouTube subtitle upload.
- 1280×720 thumbnail PNG. Reuse the source blog's banner when one exists
  (already text-audited); otherwise generate and audit every string/number
  in the image word by word before use.
- `youtube-metadata.md`: primary title (+ alternatives), description with
  source links (blog, repo, original post), chapters derived from the real
  recorded timeline (not authored estimates), tags.

Author the deck from the source's local files when available (e.g. the blog
repo's `index.md`) so every number on screen matches the source exactly.

### Review gate before any upload

Deliver the MP4 in chat for the user's quality review first. No channel
setup, no upload, until the user explicitly says upload — even if the
original request said "for YouTube". Approval gates in Steps 1–2 may be
waived by a terse direct instruction; this one is not.

### Publishing to YouTube

- There is no direct YouTube connector; upload via YouTube Studio
  (https://studio.youtube.com/) in the browser.
- Verify the signed-in channel handle matches the target channel before
  uploading; if a different channel is signed in and cannot be switched,
  stop and report instead of uploading to the wrong channel. Channel on
  file: `@dreamcloudca`.
- Sign-in may need the account email confirmed by the user plus a texted
  one-time code. Relay codes to the sign-in page only; never store codes or
  phone numbers in files, skills, or memory.
- Custom thumbnails require a one-time phone verification (text code) —
  ask before starting it. Clickable external links in descriptions require
  the separate advanced-features verification: 6-second face video,
  government ID, or build channel history (~2 months of active use, then
  auto-unlock). The user chooses; face/ID steps are done by the user
  personally via browser takeover, never by the agent. As of 2026-12-19
  @dreamcloudca chose build-history; unlock check scheduled 2027-02-19.
- Set exactly what the metadata bundle says: title, description (with
  chapters), thumbnail, audience (not made for kids unless told otherwise),
  category, tags, language, English subtitles from the SRT. Visibility as
  the user specified; do not silently change content if a check flags
  something — report what it says.
- After publishing, verify the live page: URL, channel, title, visibility,
  thumbnail, and whether description links are clickable yet.

### Frame verification checklist

Before calling a video done: ffprobe the final MP4 (resolution, duration,
audio+video streams); extract frames at start/middle/end and actually view
them — text fits the frame, no empty right side, captions readable in the
bottom band and not covering content, on-screen numbers match the source,
end slide URL correct; `volumedetect` the audio; confirm caption timing
against the measured voice track with the Playwright lead-in trimmed.

### Dynamic edit mode — second run amendment (2026-12-19, Blender video)

The second video (https://youtu.be/wUyMpAx7RUU, project
`~/workspace/presentations/blender-skills-video/`) was built as a dynamic
edit, not a deck, at Robert's explicit direction ("don't just like text
based ppt slides"). He judged it much better than the first. Default to
this mode for blog→video work unless he asks for slides. The deck
pipeline below remains for concept explainers.

Structure that worked: 10 segments, each with one visual source, one
lower-third chip, and its own narration paragraph. Segment visuals are
cut/looped/slowed to the segment's measured TTS duration + 0.35 s pad,
then concatenated; chips and captions are burned in one final encode.

- **Per-segment TTS is implemented now** (the fix proposed after run 1):
  one edge-tts render per segment, ffprobe each, visuals fit the audio.
  Caption cues split segment text into sentences, char-weighted inside
  the segment; segment boundaries are exact, so drift cannot accumulate.
  Edge TTS on this VM needs BOTH: `proxy=os.environ['https_proxy']` in
  `edge_tts.Communicate(...)` and certifi pointed at the egress bundle
  (`certifi.where = lambda: '/run/hatch/egress-tls/ca-bundle.pem'`
  before importing edge_tts). Setting SSL_CERT_FILE to the system bundle
  breaks it (no proxy CA). Delete empty mp3s from failed runs before
  retrying or the skip-if-exists logic feeds ffprobe a zero-byte file.
- **Scroll captures**: Playwright record_video at 1920×1080, ~1.5 s hold,
  7 s eased rAF scroll (~3400 px), 1 s hold, trim load head, convert
  webm→H.264 crf18. Chromium's CONNECT is rejected by the egress proxy
  (curl works, Chromium does not): run a small local relay on
  127.0.0.1 that adds proxy auth preemptively, kill it after. GitHub
  pages may need one retry on networkidle timeout. Slow captures with
  setpts to fill a segment; a reversed capture reads as a distinct shot.
  Check on-screen content against narration before composing: fast
  repos move (Bob showed v0.1.6, 497x claim, 30-seconds-ago commit
  during capture) and can contradict the blog's numbers.
- **Internet clips**: official source + license verified on an official
  page before download, attribution recorded in the project
  (CLIP-LICENSE.md) and the YouTube description. Blender open movies
  are CC BY; download.blender.org 403s this VM, use an official mirror
  (mirrors.dotsrc.org worked). Prefer trailers/short files; delete the
  big source after extracting 6–8 s clips; visually check mid-frames.
- **Blender turntables**: orbit the camera in the existing .blend
  (look_at via to_track_quat, update view layer before/after setting
  rotation, explicit target point — scene bbox center is skewed by the
  floor). Cost on this VM: ~22 s/frame at 854×480, 12 samples, adaptive
  threshold 0.08, denoise on, persistent data. 20 frames at 12 fps +
  ffmpeg minterpolate to 30 + ping-pong loop fills a segment; pull the
  camera back ~1.15–1.3× for 16:9 or the subject crops. Render in
  background while other assets are collected; CPU is the bottleneck
  for everything, so parallel subagents for downloads/captures help.
- **Animated terminal**: PIL frame sequence (typewriter commands, lines
  timed to narration beats) → ffmpeg. Replay real command output from
  the work being described, not invented output.
- **Captions**: ASS with explicit PlayResX 1920 / PlayResY 1080 and
  Fontsize 46 rendered correctly via libass in run 2 (the run-1 huge
  captions were a missing-PlayRes problem). PNG overlay remains the
  deck pipeline default; ASS is fine for the dynamic edit. Keep chips
  above the caption band (chip bottom at H-158, captions MarginV 36).
- **Audio**: pad each segment mp3 to segment duration, concat,
  loudnorm I=-16 (run 2 measured mean -16.5 dB, max -1.3 dB).
- **Verify**: ffprobe duration/streams; extract frames at segment
  midpoints and view them (chip vs caption overlap, on-screen numbers,
  scroll content); volumedetect; after publish, YouTube oEmbed
  (youtube.com/oembed?url=...&format=json) confirms title/author when
  the watch page itself will not fetch.
- **Still open / improve next**: BGM (none yet, copyright-safe default),
  chip fade in/out (currently hard enable windows), scroll capture
  zoom/highlight on key lines, turntable frame count vs render time,
  thumbnail A/B variants, end screen / pinned comment with blog link
  once description links unlock.

## Pipeline

```
concept ──discuss──▶ framework.json ──▶ index.html + narration.{txt,json,md}
                                              │
                    ┌─────────────────────────┴──────────────────────┐
                    ▼                                                ▼
           TTS (voicebox/edge/say)                        Playwright records
              audio/voice.wav                             the animated deck
                    │                                                │
              build_srt.py                                    trim the lead-in
              audio/voice.srt ─────────▶ caption PNGs ────▶ overlay + mux ────▶ final/*.mp4
                    │                                                ▲
              mix_bgm.sh ──────────────────────────────────────────┘
```

Steps 1–2 are authoring (do them with the user). Steps 3–7 are mechanical and
`scripts/build_video.sh` runs them.

## Step 1 — Agree on the framework before writing anything

Do not open an editor yet. Talk the concept through with the user, then write
`framework.json`:

```json
{
  "concept": "...", "audience": "...", "one_liner": "...",
  "total_pages": 8, "target_duration_sec": 94,
  "structure": [{ "page": 1, "role": "钩子", "point": "..." }]
}
```

Rules that hold up: 8 pages ≈ 90–110 seconds. One point per page. Give every
page a *role* (hook / context / why / overview / method / method / method /
close), not just a title. Show the framework and get a yes before drafting.

## Step 2 — Deck and narration together

Copy `references/deck-template.html` to `presentations/<slug>/index.html` and
rewrite the slides. Write the narration **into** the slides as
`data-narration`, with `data-duration` in seconds — that markup is the single
source, and everything downstream reads it.

Narration voice: spoken, not written. Short sentences. No academic register. One
to two sentences per page. Read it out loud; if you stumble, so will the TTS.

Then emit four sibling files:

| file | what | consumed by |
|---|---|---|
| `index.html` | the deck | recording |
| `narration.json` | per-slide title / narration / duration_sec | timeline |
| `narration.txt` | continuous script, **one blank-line-separated paragraph per slide, same order** | TTS + SRT |
| `narration.md` | human-readable script + page/time table | the user |

`narration.txt`'s paragraph-per-slide structure is load-bearing — `build_srt.py`
uses paragraph boundaries to place the pauses between slides. Pressing `E` in
the deck exports `narration.json` directly from the markup.

Let the user read `narration.md` and approve before spending TTS time.

## Steps 3–7 — Assemble

```bash
S=~/.claude/skills/minli-skill/skills/explain-video/scripts
bash $S/build_video.sh presentations/<slug> --bgm audio/music.mp3
```

`--tts auto` (the default) uses the local Voicebox daemon if it answers, else
`edge-tts` if installed, else macOS `say`. Nothing downstream cares which one
ran, so a first pass on `say` is a legitimate way to see the whole pipeline
work before setting up a real voice:

```bash
bash $S/build_video.sh presentations/<slug> --tts say                       # zero install
bash $S/build_video.sh presentations/<slug> --tts edge --voice zh-CN-YunxiNeural
bash $S/build_video.sh presentations/<slug> --tts voicebox --voice <profile>  # cloned voice
python3 $S/tts.py --engine edge --list                                       # what voices exist
```

Each step skips if its output exists, so iterating is cheap:

```bash
bash $S/build_video.sh presentations/<slug> --only mix,compose --bgm-volume 0.12   # BGM too loud
bash $S/build_video.sh presentations/<slug> --from record                          # deck changed
bash $S/build_video.sh presentations/<slug> --only srt,compose                      # captions off
bash $S/build_video.sh presentations/<slug> --force                                 # rebuild all
```

Scripts, if you need one on its own:

- `tts.py` — narration → `audio/voice.wav` on whichever engine is available.
- `tts_voicebox.py` — the Voicebox backend on its own. `--list` shows profiles.
- `build_srt.py` — narration + measured audio duration → `audio/voice.srt`.
- `deck_capture.py timeline|slides|video` — timeline scaled to real audio; static PNGs; animated webm.
- `render_captions.py` — SRT → transparent PNGs + `record/burn_caps.sh`.
- `mix_bgm.sh` — voice + music → `audio/voice_with_bgm.wav`.
- `compose.sh` — align, burn captions, mux → `final/<slug>.mp4`.

Use `.venv/bin/python` if the project has one (Playwright and Pillow live
there); `build_video.sh` finds it automatically.

## Things that will bite you

**Audio duration is the master clock.** Authored `data-duration` values are
estimates. TTS decides the real length. Everything — slide timeline, captions,
recording — gets scaled to the measured `voice.wav` duration, never the other
way round. Never hardcode a duration; always `ffprobe` it.

**Playwright's webm is longer than the sum of the waits.** Browser startup
happens before the first `deckAPI.go()`, and that surplus sits at the *head* of
the file. `compose.sh` trims `vid_dur - audio_dur` off the front before burning
captions. Skip that and every caption lands late by ~2–3 seconds. This was the
"字幕和音频不同步" bug.

**`subtitles=` may not exist.** Homebrew ffmpeg is frequently built without
libass. Check with `ffmpeg -filters | grep subtitles`. `compose.sh` falls back
to Pillow-rendered transparent PNGs overlaid with
`enable='between(t,start,end)'` — which also gives better CJK font control.
Caption PNG chains scale fine to ~50 cues; past a few hundred, split the video.

**`amix` normalizes by default.** It divides each input's gain by the input
count, so the BGM disappears and raising `volume=` does nothing. Always
`normalize=0` and set levels explicitly. Voice at `loudnorm=I=-16`, BGM at
`volume=0.20`, `alimiter=limit=0.97` on the sum. Verify with `volumedetect`
rather than trusting the graph.

**Synthesized sine pads sound like tinnitus.** The "滋滋声" complaint. Use a real
music file. `--bgm synth` is only a no-network fallback.

**Voicebox hangs need clearing.** `/generate/{id}/status` is a blocking SSE
stream — poll `/history/{id}` with `Accept: application/json` instead. A crashed
worker leaves jobs stuck in `generating` forever and blocks new ones;
`tts_voicebox.py --cancel-stuck` clears them. If the daemon itself is
unresponsive, `kill` the orphaned `voicebox-server` and reopen the app.

**Don't ASR your own script for subtitles.** The text is already known exactly;
Whisper only adds transcription errors. What's missing is *timing*, and
distributing known text across the measured duration by character weight lands
within ~0.3s per cue. (Voicebox's `/transcribe` also failed on every model tier
in practice.)

**A deck sized for the preview looks empty at 1920×1080.** The "右边太空了"
problem. Two causes, both fixed in the template's `body.record-mode` block:
`max-width` on slide children strands the right third, and `rem`-capped
`clamp()` font sizes tuned for the ~1120px preview stage stay small when the
stage grows to full frame. Record mode drops the ceilings and sizes type in
`vw`, and reserves `padding-bottom: 16vh` so vertically-centred content sits
above the caption band instead of behind it. Always eyeball a real frame
(`ffmpeg -ss <t> -i final.mp4 -frames:v 1 f.png`) before calling it done.

## Output layout

```
presentations/<slug>/
  framework.json  index.html  narration.{json,txt,md}
  audio/   voice.wav  voice.srt  bgm_loop.wav  voice_with_bgm.{wav,mp3}
  record/  timeline.json  animated_capture.webm  aligned.mp4
           caps/  caps_meta.json  burn_caps.sh  captioned.mp4
  final/   <slug>.mp4
```

## Requirements

Required: `ffmpeg` + `ffprobe`; Python 3.9+ with `playwright` (then
`python -m playwright install chromium`) and `pillow`.

```bash
pip install playwright pillow && python -m playwright install chromium
brew install ffmpeg            # macOS; any recent ffmpeg works
```

For the voice, one of: Voicebox on `127.0.0.1:17493` (cloned voice, best),
`pip install edge-tts` (free neural voices, cross-platform), or macOS `say`
(already there). A CJK font is needed for Chinese captions — `render_captions.py`
probes for `Arial Unicode.ttf`, Hiragino Sans GB, or STHeiti.

Developed and run on macOS (Apple Silicon). The Python and ffmpeg steps are
portable; `--tts say` is the only macOS-only piece.

## Reference

- `references/deck-template.html` — working deck with the full `deckAPI` recording
  contract, staggered enter animations, and `[data-step]` progressive highlights.
## Available connectors

Use `muse.connector_search` to find the current connector docs before following
recovered instructions.
