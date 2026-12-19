# Upstream pin

- Repo: https://github.com/masonmosen/muse-video-prompt-skill
- Pinned commit: e184502501b0c2599117d5b6d1540797922c9792 (2026-12-02)
- Installed: 2026-12-19, audited before install (SKILL.md + bin/extract_frames.py read in full)
- Local changes: removed author's personal defaults (Taiwan-accent Mandarin
  dialogue default, reply-in-Simplified-Chinese rule) and references to
  uninstalled upstream/downstream skills (cinematic-shot-design,
  ai-director-video-review). Case library kept as-is (historical examples).
  .git removed.
- Update rule: diff new upstream against this commit, re-audit, then move the pin.
- Rollback: delete this directory.
