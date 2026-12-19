---
name: local-threejs-turntable
description: Fast headless 3D turntables, 3D title scenes, and diagram-style 3D for the video pipeline using pinned three.js 0.180.0 in Playwright Chromium (SwiftShader). Use when a segment needs a rotating product/object, a 3D title, or simple 3D motion graphics and Blender Cycles realism is not required; ~1.3 s/frame at 1280x720 vs ~22 s/frame for Cycles on this VM. Blender stays for hero product realism.
---

# Three.js turntable (local, pinned)

Kept tool in Robert's video pipeline alongside ffmpeg assembly (and
HyperFrames, trialed as an alternative assembly layer). Proven
2026-12-19: 48 frames at 1280×720 in 67 s from
`~/workspace/threejs-test/`, visually verified as a clean stylized
product shot.

## When to use which

| Need | Tool |
|---|---|
| Fast turntable, 3D title scene, diagram-style 3D, motion-graphics segment | **Three.js (this skill)** — ~1.26 s/frame steady state at 1280×720; a 10 s / 24 fps turntable ≈ 5 min, full frame rate, no minterpolate/ping-pong |
| Hero product realism, textured materials, soft GI bounce, DOF, floor reflections | **Blender Cycles** (`blender-*` skills) — ~22 s/frame at 854×480 on this no-GPU VM; the same 10 s turntable ≈ 88 min |
| Segment assembly, captions, chips, audio | ffmpeg dynamic edit (`local-explain-video`); HyperFrames is the trialed alternative |

Honest quality limits (verified, not hypothetical): stylized/toy-like
next to Cycles — flat untextured materials (no leather grain/bump),
weak blobby shadows, hard floor horizon, no depth of field, no floor
reflection, no global-illumination bounce. Clean antialiasing,
believable metal reflections from the environment map, good rim
separation. If the shot must impress as realism, use Blender; if it
must move and read clearly, use this.

## Pinned build (do not re-download, do not float)

three.js **0.180.0** (REVISION 180), MIT (`LICENSE` in this folder),
vendored under `vendor/` so projects never fetch it again:

| File | Source | SHA-256 |
|---|---|---|
| `vendor/three.module.js` (589 KB) | `https://cdn.jsdelivr.net/npm/three@0.180.0/build/three.module.js` | `c8211c69345d2e9949dc7a8ac969380497aa0600a5a8ac6a459c8cd02dd9cb8a` |
| `vendor/three.core.js` (1.4 MB) | `https://cdn.jsdelivr.net/npm/three@0.180.0/build/three.core.js` | `eb077d2417f61d3e6d9264c317cabc4ea35769ed6b0ab533067292a550784c20` |
| `vendor/RoundedBoxGeometry.js` | `https://cdn.jsdelivr.net/npm/three@0.180.0/examples/jsm/geometries/RoundedBoxGeometry.js` | `c1b7c9bd2cddff2e3f3a0723f618a3d364a47450e3d25771d21faed88410bec8` |
| `vendor/RoomEnvironment.js` | `https://cdn.jsdelivr.net/npm/three@0.180.0/examples/jsm/environments/RoomEnvironment.js` | `c20f0b4677f6128a138d7152b85cbef9091f4f45cdfa05adca04d40c1697c7ae` |

Note: `three.module.js` imports `./three.core.js` — both files are
required, side by side. Addons import the bare specifier `three`,
resolved by the template's import map. No npm project, no CDN at
render time. Upgrade policy in `UPSTREAM.md` (re-audit diff, never
blind-update).

## Scene contract

A scene is one HTML file (start from `templates/turntable.html`):

- `window.setTime(t)` with `t` in `[0, 1)` renders exactly one frame.
  Pure function of `t`: no clocks, no `requestAnimationFrame` loop, no
  randomness at draw time — same `t`, same frame, any order.
- `window.ready = true` once the scene can be stepped.
- Optional `window.glInfo()` for renderer diagnostics.
- Resolution via `?w=&h=` query params (default 1280×720); the render
  script passes them and sizes the viewport to match.
- Imports only from `./vendor/` (import map: `three` →
  `./vendor/three.module.js`). The render script stages the HTML next
  to a symlink of this skill's `vendor/`, so a copied template works
  from any project folder without copying the library.

## Rendering

ES modules are CORS-blocked from `file://`, so frames must be served
over local HTTP — `scripts/render_frames.py` handles staging, the
127.0.0.1 server, and Playwright stepping:

```sh
~/workspace/presentations/.venv/bin/python \
  ~/workspace/custom-skills/local-threejs-turntable/scripts/render_frames.py \
  --html <scene.html> --frames 240 --fps 24 \
  --width 1280 --height 720 --out <frames-dir> --mp4 <turntable.mp4>
```

- Defaults: template scene, 48 frames, 24 fps, 1280×720, `./frames`.
- Chromium flags: `--use-angle=swiftshader --enable-unsafe-swiftshader
  --no-sandbox` (no GPU on this VM; WebGL 2.0 via SwiftShader,
  verified `ANGLE (Google, Vulkan 1.3.0 (SwiftShader Device))`, no
  console errors).
- Timing expectations: startup+load ~1.6 s, first frame ~8 s (shader
  compilation), then ~1.26 s/frame at 1280×720 including PNG capture.
  Budget `frames × 1.3 s + 10 s`.
- `--mp4` assembles with ffmpeg (`libx264`, `yuv420p`, crf 18) at
  `--fps`; or assemble manually:
  `ffmpeg -framerate 24 -i frame_%03d.png -c:v libx264 -pix_fmt yuv420p -crf 18 out.mp4`.
  The MP4 then drops into the ffmpeg dynamic edit as a segment visual
  (cut/loop/slow to the segment's measured TTS duration).

## Lighting recipe (what made the test look good)

From `templates/turntable.html` — keep this scaffolding, swap the
product group:

- `RoomEnvironment` via `PMREMGenerator` as `scene.environment`
  (`environmentIntensity 0.55`) — the single biggest quality lever for
  `MeshStandardMaterial`/`MeshPhysicalMaterial` metals.
- ACES filmic tone mapping, exposure 1.15; antialias on,
  `preserveDrawingBuffer` on, pixel ratio 1.
- 3-point directional lights: warm key (0xfff1dd, 3.2, casts PCF soft
  shadow, 2048 shadow map, radius 6), blue rim (0x6fb7ff, 2.6), warm
  fill (0xffd9c0, 0.7), plus faint ambient. Dark studio background
  (0x0a0d14) with matching fog and a large floor disc.
- Materials: clearcoat physical material for shells, roughness ~0.9
  for leather/fabric, full metalness + roughness ~0.3 for aluminium /
  copper accents, emissive for LED dots.
- Camera: 38° FOV, orbit radius ~5.1, gentle height bob, `lookAt` the
  product center — pair with `local-motion-prompt` camera moves
  (e.g. whip pan, dolly) by shaping the `t` → camera mapping, keeping
  it a pure function of `t`.

## Local rules (Muse VM)

- Vendored pin only: never `npm install three`, never a CDN script
  tag, never a floating version. New addons get the same treatment as
  the two vendored ones: pinned 0.180.0 file, hash recorded in
  `UPSTREAM.md` before use.
- Verify visually: view a mid-frame PNG before assembling a segment
  into a video; check the subject is framed at orbit extremes, not
  just frame 0.
- State the stylization honestly when delivering; offer the Blender
  version when the shot is a hero moment.
