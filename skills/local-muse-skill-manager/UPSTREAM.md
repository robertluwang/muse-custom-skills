# Upstream pin

- Repo: https://github.com/zhenbai123/muse-skill-manager
- Pinned commit: b77c30f6a88bf6382039d47be3e20cb746cfe526 (2026-12-15)
- Installed: 2026-12-19, audited before install (SKILL.md + scripts/inventory.py read in full)
- Local changes: none to upstream files; .git removed. Inventory output goes to
  ~/workspace/skill-manager/ (local only, contains skill names/paths/descriptions).
- Update rule: diff new upstream against this commit, re-audit, then move the pin.
- Rollback: delete this directory and ~/workspace/skill-manager/.
