# Upstream

- Project: three.js (https://github.com/mrdoob/three.js)
- Pinned version: **0.180.0** (REVISION 180)
- License: MIT (`LICENSE` in this folder, fetched from the same pinned
  npm package; each vendored file also carries the MIT SPDX header)
- Installed: 2026-12-19 at Robert's approval ("Keep ffmpeg, three.js
  and hyperframes"), after the headless turntable test in
  `~/workspace/threejs-test/` passed (48 frames, 1280×720, 67 s,
  ~1.26 s/frame vs Blender Cycles ~22 s/frame at 854×480).

## Vendored files (no npm, no CDN at render time)

Downloaded once via curl from jsDelivr's npm mirror, hashes computed
from the files on disk and re-verified after copying into `vendor/`:

| File | Source URL | SHA-256 |
|---|---|---|
| `vendor/three.module.js` | `https://cdn.jsdelivr.net/npm/three@0.180.0/build/three.module.js` | `c8211c69345d2e9949dc7a8ac969380497aa0600a5a8ac6a459c8cd02dd9cb8a` |
| `vendor/three.core.js` | `https://cdn.jsdelivr.net/npm/three@0.180.0/build/three.core.js` | `eb077d2417f61d3e6d9264c317cabc4ea35769ed6b0ab533067292a550784c20` |
| `vendor/RoundedBoxGeometry.js` | `https://cdn.jsdelivr.net/npm/three@0.180.0/examples/jsm/geometries/RoundedBoxGeometry.js` | `c1b7c9bd2cddff2e3f3a0723f618a3d364a47450e3d25771d21faed88410bec8` |
| `vendor/RoomEnvironment.js` | `https://cdn.jsdelivr.net/npm/three@0.180.0/examples/jsm/environments/RoomEnvironment.js` | `c20f0b4677f6128a138d7152b85cbef9091f4f45cdfa05adca04d40c1697c7ae` |
| `LICENSE` | `https://cdn.jsdelivr.net/npm/three@0.180.0/LICENSE` | `bfe119ea4fd413f5f7ca3fcd63adb0c4a073ed39daa2fe7d3e6b769e21272601` |

`three.module.js` imports `./three.core.js`; the two addons import the
bare specifier `three` (import map in the template). The library is
self-contained browser JS: no network calls, no telemetry, no eval of
remote code in the vendored files.

## Local files (not upstream)

- `SKILL.md` — written locally for Robert's video pipeline.
- `templates/turntable.html` — cleaned from the test scene
  (`~/workspace/threejs-test/index.html`): vendor-relative imports,
  `?w=&h=` resolution params, dead code removed.
- `scripts/render_frames.py` — generalized from the test script: CLI
  args (html/frames/fps/width/height/out/mp4), stages the scene next
  to a `vendor/` symlink, serves 127.0.0.1 HTTP, steps
  `window.setTime(t)` in Playwright Chromium (SwiftShader).

## Upgrade / rollback

Upgrade = download the new version's files to a scratch folder, diff
against `vendor/` (API changes that touch the template: renderer,
materials, RoomEnvironment, RoundedBoxGeometry), re-run the smoke
test (12 frames + visual check), record new hashes here and in
SKILL.md, then replace. Never blind-update, never npm-install,
never load from CDN. Adding a new addon = same pin + hash recording
before first use. Rollback = delete this folder; the explain-video
playbook reference is the only other place that mentions it.
