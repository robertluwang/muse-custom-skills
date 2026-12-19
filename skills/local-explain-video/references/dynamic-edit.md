# Dynamic edit mode — second run amendment (2026-12-19, Blender video)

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
- **Three.js turntables (fast option, added 2026-12-19)**:
  `local-threejs-turntable` (pinned three.js 0.180.0, vendored, MIT)
  renders deterministic `window.setTime(t)` frames in headless
  Chromium (SwiftShader) at ~1.3 s/frame at 1280×720 vs ~22 s/frame
  for Blender Cycles at 854×480 — a 10 s / 24 fps turntable in ~5 min
  at full frame rate, no minterpolate/ping-pong. Use it for fast
  turntables, 3D title scenes, and diagram-style 3D; keep Blender for
  hero realism (Three.js output is clean but stylized: flat materials,
  weak shadows, no DOF/GI). The MP4 drops in as a segment visual like
  any other, in either assembly layer below.
- **Assembly split — ffmpeg vs HyperFrames (kept both, 2026-12-19)**:
  Robert's call after the trial: keep ffmpeg, Three.js, and
  HyperFrames. HyperFrames (`local-hyperframes` + `-cli` +
  `-registry`, pinned @ cf5707f, Apache-2.0; CLI `hyperframes@0.10.52`
  at `~/workspace/tools/hyperframes`, never floating npx) when motion
  design matters — crossfades/transitions, animated GSAP chips,
  word-level captions; ffmpeg for fast turnaround and as fallback
  (segment concat + ASS burn is minutes, not a browser render).
  Trial evidence (Blender video rebuilt as a composition): 133.77 s
  at 1920×1080 rendered in 12m04s via the screenshot capture path
  (BeginFrame did not engage with our Chromium); 3 crossfades and
  animated chips worked. Gotchas: set a short `TMPDIR` (`~/.hf-tmp`) —
  `/tmp` here is a 512 MB tmpfs and refuses; localize GSAP and fonts
  into the project (CDN by default, no CDN at render); always
  `HYPERFRAMES_NO_TELEMETRY=1 DO_NOT_TRACK=1`; never auth/cloud/share/
  media-use (HeyGen funnel, excluded from install). Fixes still owed
  from the trial: 3-line caption cues can overlap the chip (cap cue
  lines / move chip up), and output measured −13.2 LUFS — loudnorm
  to −16 after render or set levels in the composition.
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
  chip fade in/out on the ffmpeg path (hard enable windows; solved in
  HyperFrames), HyperFrames caption-overlap + loudness fixes above,
  scroll capture zoom/highlight on key lines, turntable frame count vs
  render time, thumbnail A/B variants, end screen / pinned comment
  with blog link once description links unlock.

## Motion vocabulary (added 2026-12-19)

`local-motion-prompt` (showheyohtaki/motion-prompt @ 258f5f3, MIT,
offline api snapshot) is the named-move library for this pipeline:
`motion`/`motion2` for chip/title entrances and transitions,
`camera`/`camera2` for camera moves and cuts. Use it for the open
gaps above (segment transitions instead of hard cuts, chip animation
instead of hard enable windows): `search` per scene, `get` only the
elements being ported, keep spec durations/easing, carry the MIT
attribution line into ported code. Robert can also pick from the
gallery (https://showheyohtaki.github.io/motion-prompt/) and paste
picks or give numbers like #005 / #043; picks are final, do not swap.
