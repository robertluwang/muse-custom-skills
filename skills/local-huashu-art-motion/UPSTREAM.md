# Upstream

- Source: https://github.com/alchaincyf/huashu-art-motion
- Pinned commit: c781d1ab5357ff3e9031151f000c1cf9099262e1
  (2026-12-22, "README: name the only source to install from")
- Version: 1.3.2 (SKILL.md frontmatter), author 花叔
- License: MIT (LICENSE in this folder)
- Installed: 2026-12-25 at Robert's explicit approval, after he was told
  the audit clone tripped an execution-risk check. Install was files +
  verification only; no upstream scripts/engine were run.

## Audit summary (2026-12-25)

- 521 files, 76,164,778 bytes (~74 MB) excluding .git: 206 JS, 106 MD,
  61 PNG, 45 WOFF fonts, 39 PY, 22 JPG, 9 GIF (approx. by extension).
- No symlinks, no executable files. Secret-pattern scan: 0 hits.
  Telemetry/analytics grep: 0 hits.
- Content: 36 implemented art styles + 16-17 research recipes
  (cards 01-55), 9 explainer grammars, copyable canvas/Playwright
  engine, parametric JSON clips, bundled fonts, QA/delivery gates.
- Risks fenced locally (see SKILL.md local rules): floating
  `uv run --with playwright` + `playwright install chromium`; 30-day
  version check suggesting `git pull`; optional ByteDance voice-clone
  API and AI image frame generation; Wikimedia fetch / possible LXGW
  WenKai download. Chinese-first docs; 74 MB weight.

## Local changes

- Folder renamed huashu-art-motion -> local-huashu-art-motion.
  Frontmatter name unchanged (`huashu-art-motion`).
- Appended "Local rules (Muse VM, Robert)" to SKILL.md (pinning, no
  floating installs, version-check off, voice-clone/AI-image off by
  default, explicit downloads, no telemetry/sign-in/purchase,
  artistic-presentation lane, explain-video/HyperFrames/Remotion
  roles unchanged, first-person published content).
- This UPSTREAM.md added. All other files byte-identical to the
  pinned commit.

## Upgrade / rollback

Upgrade = fetch new commit, diff, re-audit, then replace. Never
blind-pull. Rollback = delete this folder; nothing else on the VM
depends on it.

## Repo copy exclusion (muse-custom-skills)

This repo copy includes the text/code tree only: 385 files
(SKILL.md, UPSTREAM.md, references, scripts/engine code, tests,
schemas, defaults, READMEs, LICENSE). Excluded as binary bulk:
137 files (45 WOFF fonts, 61 PNG, 22 JPG, 9 GIF, ~71 MB),
restorable byte-for-byte from the pinned commit above
(alchaincyf/huashu-art-motion @ c781d1a). The installed VM copy is
complete (522 files); a fresh install from this repo alone needs the
excluded assets restored from upstream at the pin before the engine
can render with its bundled fonts/images.
