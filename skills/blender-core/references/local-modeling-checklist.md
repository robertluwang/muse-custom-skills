# Local modeling checklist (Muse VM, added 2026-12-19)

Local amendment to the pinned upstream blender-core skill. It closes four
gaps found by comparing the installed 10-skill subset against the workflow
in Semichenko's X article "How to Make 3D in Blender With Claude"
(https://x.com/semichenkko/status/2125607927939551327, 2026-11-25):
measurable reference intake, numbers-before-geometry, quantitative
render-vs-reference scoring, and builder/critic separation. Extended the
same day with three workflow ideas from Movez's X article on GPT/Codex 3D
studios (https://x.com/0xMovez/status/2133949526553567667, 2026-12-18):
a critique-loop cap, an early blockout director check, and a `QA.md` log.
Rules below are paraphrased and adapted to this VM (headless Blender
5.3.1, Cycles CPU, no MCP bridge, no 3D generator installed, Muse is the
3D route — Claude/Codex posts are workflow references only). No new
installs, no paid services.

Use this checklist for every new modeled asset or scene. Skip a gate only
by recording why in the project notes.

## Gate 0 — Route by object

- [ ] Measurable with a ruler (props, products, furniture, vehicles,
      buildings, mechanical parts): build in code (`bpy` script, rerunnable).
- [ ] Must be sculpted (characters, creatures, faces, organic forms): do
      not promise a convincing result from primitives. Options, in order:
      user-supplied mesh/scan, a generator mesh the user approves paying
      for or running, or a deliberately stylized low-poly/toy look the user
      accepts up front. Blender then does cleanup, rig, materials, render.
- [ ] State the route, expected render time, and any cost before building.

## Gate 1 — Reference Claude/Muse can measure

- [ ] Orthographic front, side, and back views, one view per file; a
      three-quarter or perspective image may set the look but is never the
      measurement source.
- [ ] At least one known real dimension recorded (with units); scene unit
      scale confirmed before assuming meters.
- [ ] Missing dimensions are asked for, or recorded as explicit assumptions
      in the project notes — never silently guessed.
- [ ] Reference proportions measured and written down as ratios (e.g.
      head length / total length) before any geometry exists.

## Gate 2 — Numbers before geometry

Write `parts.json` in the project folder before the build script. One entry
per part; totals must agree with Gate 1.

```json
{
  "asset": "example-prop",
  "units": "m",
  "bbox_m": [0.40, 0.25, 0.60],
  "tri_budget": 20000,
  "parts": [
    {
      "name": "Body",
      "parent": null,
      "dims_m": [0.40, 0.25, 0.45],
      "position_m": [0, 0, 0.225],
      "material": "painted_metal",
      "contact": "floor",
      "gap_target_mm": 0
    }
  ]
}
```

- [ ] Every part has dims, position, parent, material, and a contact/gap
      target; part dims sum to the bounding box where they stack.
- [ ] Triangle budget set for the destination (render still, web, game,
      print) before detail work starts.
- [ ] A wrong number is fixed here, where it costs one line — not after
      modeling, where it costs a rebuild.

## Gate 3 — Build one part at a time, render loop

- [ ] Passes in order: blockout (proportions/silhouette) → shapes →
      bevels/edges → materials → lighting. Preview render after each pass;
      fix before moving on.
- [ ] Blockout director check: at the blockout milestone — before shapes,
      bevels, or materials spend — show front/side/three-quarter previews
      for director notes. For a scene or hero asset, pause for the user's
      direction; for a small repeat prop, the Gate 5 critic may approve.
      Proportions are cheap to change here and expensive later.
- [ ] Loop cap agreed at Gate 0 and written in `QA.md`: default at most
      3 critique rounds per part and 6 per asset/scene, or a stated
      time-box, whichever comes first. Stop earlier if the Gate 4 score
      does not improve for 2 consecutive rounds. At the cap, stop and ask
      the user with the score sheet — never silently keep looping,
      restart from scratch, or raise the cap unilaterally.
- [ ] Complex parts get a fresh context (subagent or new session) so the
      whole asset is not re-rendered and re-described on every fix.
- [ ] Assembly check after joining parts: gap between each part and its
      parent/contact in mm (target from `parts.json`, usually 0), total
      triangles vs budget, bounding size vs `parts.json`.
- [ ] Front, side, and three-quarter review shots inspected
      (`review_shots` via blender-asset-qa) plus `qa_check --require-pass`
      for floating parts, z-fighting, normals, and holes.
- [ ] Work on a copy of any `.blend` that matters; checkpoint before each
      big change. If an import/build "times out", inspect the scene before
      retrying — a retry on a finished step creates duplicates.
- [ ] No API keys or credentials in scenes, scripts, or logs.

## Gate 4 — Measure, don't eyeball

Score the preview render against the reference with numbers, and record
the score sheet in the project notes:

| Metric | Reference | Render | Verdict |
|---|---|---|---|
| Key proportion ratios (Gate 1) | | | |
| Silhouette bbox aspect (w/h) | | | |
| Occupancy: dark/object pixels inside bbox | | | |
| Part gaps (mm) vs target | | | |
| Triangles vs budget | | | |

- [ ] Occupancy ratio (render ÷ reference) below ~0.8 is a flag to
      investigate, not an automatic fail — lighting and background differ.
- [ ] Every fix is stated as a sentence with a number ("jaw ratio 0.52 →
      0.37", "handle gap 6 mm → 0"), then re-measured after the fix.
- [ ] Self-grading is not evidence: "looks great" without the score sheet
      does not pass this gate.

## Gate 5 — Separate critic, approval before the expensive render

- [ ] A fresh critic (subagent or the user) who did not build the asset
      sees only the reference and the preview renders, and returns at most
      5 problems, each with a numeric fix. The builder does not grade its
      own final.
- [ ] Before the final Cycles render: state resolution, samples, and the
      measured seconds-per-image from the proof render; get the user's
      go-ahead for long CPU renders.
- [ ] Final delivery reopens the saved scene/export and verifies it
      (dimensions, materials, frame count) instead of trusting the build log.

## Gate 6 — QA.md log, compound the rules

Keep `QA.md` in the project folder from Gate 0 onward. Append one row per
critique round; never rewrite earlier rows.

| Round | Render files | Score (Gate 4) | Critic problems (≤5) | Fixes applied | Time |
|---|---|---|---|---|---|
| 0 (blockout) | | | | | |

- [ ] `QA.md` header records the route (Gate 0), loop cap/time-box,
      reference files, and known dimensions, so any later session can
      resume without re-asking.
- [ ] Mistakes and fixes from this build are appended to `QA.md` /
      project notes so the next build does not repeat them.
- [ ] A lesson that recurs across projects is proposed as an amendment to
      this checklist (user approves; pinned upstream files stay untouched
      except the marked local sections).
