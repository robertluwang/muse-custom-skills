---
name: local-maiyulao-cad
description: Directly render, inspect, query, measure, audit, diff and annotate AutoCAD DWG/DXF drawings (and .dst sheet sets) on this VM with pinned maiyulao-cad v11.6.0, a pure-Rust local tool — no AutoCAD/ODA, drawings never upload. Use when Robert shares a .dwg/.dxf/.dst/.dwt/.dws file or asks to view/render/convert a CAD drawing to PNG/JPG/PDF/SVG, count blocks, measure lengths/areas, check faked dimensions, compare revisions, split sheets, or create/edit a drawing. Not for STEP/STL/3D CAD (use blender-* skills).
---

# Maiyulao CAD (local, pinned v11.6.0)

Proven 2026-12-19 on this VM: a 25,123-entity canteen DWG rendered to a
clean 1200×724 JPG (facades + floor plan + furniture + schedule) in ~2 s,
and a small architectural DWG inspected/audited with zero degradation.
Audit + provenance: [UPSTREAM.md](UPSTREAM.md).

## Invocation

Always go through the wrapper (verifies the pinned binary's SHA-256
before exec; never a floating install, never `curl | sh`, never
npm/pip):

```bash
~/workspace/custom-skills/local-maiyulao-cad/bin/maiyulao-cad <verb> ... --json
```

Binary: `~/workspace/tools/maiyulao-cad/v11.6.0/maiyulao-cad` (24 MB,
checksum-verified release asset). No MCP registration — CLI only,
unless Robert explicitly asks for MCP. Discover flags with
`maiyulao-cad schema [verb]` instead of guessing.

## Core rules

1. **Inspect before rendering.** `inspect <file> --json` (summary mode
   by default) gives entities, layers, layouts, title block, units and
   degradation warnings for zero image tokens. Check layout scope
   (`--layout Model`, paper layouts) before claiming content is missing.
2. **Always `--json`**; failures return structured
   `{ok:false, error_code, message, hint}`. Exit codes: 0 ok,
   1 runtime/parse, 2 usage.
3. **Bounded queries.** Never dump a whole drawing into context; use
   `--fields`, `--budget-tokens`, `--bbox`, `--layer`, and respect the
   `total`/`returned`/`truncated` flags.
4. **Never overwrite the original.** Copy the user's file into a work
   folder first; annotate/create/diff always write a fresh output path.
5. **XREF sandbox stays on.** Default policy only resolves XREFs inside
   the drawing's directory tree. Do not pass `--allow-external-xrefs`
   (or set `CADPEEK_XREF_*` / sidecar env vars like
   `CADPEEK_OCR_SIDECAR`, `MAIYULAO_ACCORE_BIN`) without Robert's
   explicit approval for that drawing.
6. **Units/scale caution.** Before quoting lengths, areas or quantities
   as real-world numbers, check `insunits`, `scale_source`,
   `unit_mismatch_warning`, `scale_zones` and degradation warnings.
   `total_net_area_m2` is null when scale is unverified — never invent
   a conversion. Critical quantities deserve independent review.
7. **Render budgets.** Overview first:
   `render <file> -o overview.jpg --grid --max-px 1200 --max-kb 300 --json`
   (`--grid` overlays world-coordinate rulers; drop it for a clean
   picture). Keep `--max-px <= 1200` for images fed to vision. Crop
   with `--bbox xmin,ymin,xmax,ymax` or `--norm u0,v0,u1,v1`
   (0..1 fractions) for detail. Output format follows the `-o`
   extension: `.jpg/.png` raster, `.pdf` searchable vector PDF with
   toggleable CAD layers, `.svg` layer-grouped vector.
8. **Report degradation honestly.** `degraded`, `unsupported_kinds`,
   `missing_shx_fonts`, `needs_oda_fallback` and warning counts go in
   the report, not under the rug. Missing SHX fonts fall back to
   built-in single-line fonts; CJK uses system Noto Sans CJK.
9. **Tiles/GeoJSON caution.** `--tiles` output HTML references
   OpenStreetMap/Leaflet CDNs — treat generated tile viewers as
   external-facing; don't open/share them with drawing coordinates
   without Robert's say-so.

## The 7 verbs

| Verb | Use |
|---|---|
| `inspect <path>` | Overview: metadata, title block, tables, frames, layouts; directory/`.dst` → batch catalog |
| `query <path>` | Find targets: `--text`, `--instances` (block takeoff), `--like-bbox` |
| `measure <file>` | BOM block counts, per-layer lengths, closed-loop/net areas, `--csv-dir` |
| `render <file> -o <out>` | JPG/PNG/PDF/SVG, `--split-frames`, `--tiles`, `--layout all` |
| `audit <file>` | Health score, faked-dimension checks, `--domain aec\|mcad`, `--standards <.dws/.dwt/.toml>` |
| `diff <old> <new>` | Revision diff, `--auto-align`, redline JPG/PDF |
| `annotate <file> -o <out>` | Revision clouds/notes, `--create plan.json` new drawing, `--edit` entity ops — always a new file; verify `readback_verified` and render a preview |

Plus `doctor --json` (environment check) and `schema [verb]`.

## Upgrade / rollback

Pinned: do not auto-update. Upgrade = fetch new release, diff audit
(network/subprocess/deps), verify SHA256SUMS, re-render the sample in
`~/workspace/cad-work/maiyulao-sample/`, update UPSTREAM.md + wrapper
hash. Rollback = delete this skill dir and
`~/workspace/tools/maiyulao-cad/`.
