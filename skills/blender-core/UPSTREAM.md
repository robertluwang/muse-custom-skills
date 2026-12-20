# Upstream

- Source: https://github.com/EL4CTEO/blender-skills (skills/blender-core)
- Pinned commit: 164b01d081a3a45920402b527c0dddb4b02a3b14 (2026-12-16, Release Blender Agent Skills 2.1.1)
- License: MIT (LICENSE in this folder)
- Installed: 2026-12-19, subset of 10 of 28 skills, after read-only audit
  (no network imports in skills/*.py; subprocess only in the headless runner
  launching Blender itself; no MCP/live-session bridge installed or used).
- Folder name kept as upstream `blender-core` (not local-*) because
  blender-core/scripts/run_in_blender.py discovers sibling tools via
  `blender-*/scripts/*.py` glob.
- Blender: 5.3.1 official Linux tarball at
  ~/workspace/tools/blender-5.3.1-linux-x64/ (SHA-256 verified against
  blender-5.3.1.sha256 from the same mirror; tarball deleted after extract),
  symlinked as ~/.local/bin/blender. Headless/background only on this VM
  (no GPU; Cycles CPU; BAS_SKIP_GPU=1 for GPU-dependent checks).
- Local changes: none to upstream files except blender-core/SKILL.md
  (appended local rules section) and the added local file
  references/local-modeling-checklist.md (2026-12-19, modeling-discipline
  gates adapted from Semichenko's Claude+Blender and Movez's GPT/Codex 3D
  X articles — workflow only, Muse remains the 3D route; paraphrased, no
  MCP/generator added). Upgrade = diff + re-audit, no
  blind pulls.
- Rollback: delete this folder (and sibling blender-* folders + Blender dir).
