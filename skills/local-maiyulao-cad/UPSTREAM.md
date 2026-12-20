# Upstream

- Source: https://github.com/daugf2527/maiyulao-cad (Maiyulao CAD / 卖鱼佬看图王)
- Audited commit: 6a10cc41affe1dcbccfb04ac82fcbc9f16c76405 (2026-12-20)
- Version: 11.6.0 (Cargo.toml / pyproject / package.json agree; the
  bundled upstream `skills/maiyulao-cad/SKILL.md` still says v11.4.0 —
  stale, not copied)
- License: MIT (LICENSE in this folder)
- Installed: 2026-12-19 at Robert's explicit approval, after the
  fetched content failed Muse's execution-risk check and he was told.

## Install route (no installer scripts run)

- Release asset `maiyulao-cad-v11.6.0-linux-x86_64.tar.gz`
  (11,243,266 bytes) from the official v11.6.0 GitHub Release,
  verified against the release's published `SHA256SUMS.txt`:
  tarball SHA-256
  `f735458bb5c5b9f8b88a8459936a29c6e70169a58fc261aad55842a547e4f4e3` — OK.
- Extracted binary `~/workspace/tools/maiyulao-cad/v11.6.0/maiyulao-cad`
  (24 MB, stripped ELF x86-64), SHA-256
  `80d3eae69431f4a213e22706ae17ab5519f6d75d93a0a3eab22c64b9120888da`.
  The wrapper re-verifies this hash on every run.
- Provenance gap, stated plainly: the release binary reports
  `build_id nogit-d68df442454a69ac` (built without git metadata), so it
  cannot be tied byte-for-byte to audited commit 6a10cc4; the link is
  version 11.6.0 + published checksums. No cargo on this VM, so no
  from-source build was attempted. `install.sh`, npm postinstall and
  pip routes were read as text only, never run. No MCP registration,
  no PATH/global changes.

## Audit notes (2026-12-19, read-only before execution)

- Pure Rust workspace (`rust/cadpeek_rs` + 5 sibling crates); DWG/DXF
  parsing via `acadrust` pinned by git rev
  0406cd75a39848dc2103e307049cd75e29f04b55. Cargo.lock: 300 packages.
  Direct deps are graphics/geometry/text (tiny-skia, image, krilla,
  lopdf, i_overlay, geo, rayon, serde, clap…); python feature = pyo3.
- **No network**: no reqwest/ureq/hyper/tokio/curl/openssl/rustls in
  Cargo.lock; no TcpStream/UdpSocket/TcpListener in Rust source. Only
  URLs in source are XML namespace strings and the OSM/Leaflet CDN
  references embedded in generated `--tiles` viewer HTML.
- **No telemetry**: no analytics SDKs; "telemetry" in source is
  internal rule-hit counters reported in JSON output.
- **Subprocess**: `fc-match` for Linux CJK font discovery (2 s
  timeout, fixed args); OCR/accoreconsole sidecars only when
  `CADPEEK_OCR_SIDECAR` / `MAIYULAO_ACCORE_BIN` env vars are set
  (skill rules forbid setting them without approval); build.rs runs
  `git rev-parse` at build time only.
- **Env access**: own `CADPEEK_*`/`MAIYULAO_*` knobs, HOME/XDG for font
  dirs; no credential/token access seen.
- **Unsafe**: 26 `unsafe` mentions across src+crates (mostly Windows
  process-tree FFI in cad-sidecar, plugin API).
- XREF resolution defaults to a same-directory sandbox
  (`xref_policy: strict_dir` in doctor); writeback canonicalizes
  paths and refuses to overwrite the input.
- Installers (text only): install.sh and npm postinstall both verify
  SHA-256 against built-in/published checksums and refuse unverified
  installs by default — better than most, still not used here.
- Test suite: 184 test files (Python + Rust), extensive fixtures
  including public DWGs. README carries a sponsored ad and honest
  accuracy limits (units/scale verification; some area comparisons
  exceeded tolerance in their validation).

## Local changes

- SKILL.md rewritten for Muse on this VM (not a verbatim upstream
  copy): wrapper-only invocation, no curl|sh / npm / pip, CLI-only
  (no MCP), inspect-before-render, bounded JSON, never overwrite,
  XREF sandbox default, units/scale caution, render budgets,
  degradation reporting, tiles-HTML caution.
- `bin/maiyulao-cad` wrapper verifies binary SHA-256 before exec.

## Verification (2026-12-19)

- `doctor --json`: ok, v11.6.0-pure-rust-acadrust-0.6.9, CJK font
  detected, xref_policy strict_dir.
- Sample renders in `~/workspace/cad-work/maiyulao-sample/`:
  architectural_example-imperial.dwg (48 entities, AC1024, inches,
  degraded=false) → 1200×890 JPG; canteen.dwg (25,123 entities,
  12 layers, 295 texts; degraded=true only for 3 WIPEOUT warnings +
  2 missing SHX fonts) → 1200×724 JPG in ~2 s, visually verified
  (facades, floor plan, furniture, schedule table, dimensions).
  circle.dxf → 800×800 PNG. Audit on the architectural sample:
  health clean, 0 findings, 14 dims, no anomalies.
- Smoke test through the wrapper after skill creation (doctor +
  re-render) — see session report.

## Rollback

Delete `~/workspace/custom-skills/local-maiyulao-cad/` and
`~/workspace/tools/maiyulao-cad/`. Nothing else was changed: no MCP
config, no PATH, no global installs. Skill panel / muse-custom-skills
repo sync deliberately deferred until Robert sees the render.
