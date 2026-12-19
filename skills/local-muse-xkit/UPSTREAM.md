# Upstream pin

- Repo: https://github.com/Jonnyhlkw/muse-xkit
- Pinned commit: 72602c6dbecf3ae7927119e6e5e00788a8701705 (v3.0.1, 2026-12-18)
- Installed: 2026-12-19, audited before install (SKILL.md + scripts/xkit.py scan)
- Local changes: added bin/xkit wrapper (free read-only channels only:
  XKIT_EXA=0, XKIT_KEENABLE=0, XKIT_SEARXNG_AUTOSTART=0, XKIT_TOR_AUTOPROBE=0,
  paid/helper channel env vars unset) and a local-rules section in SKILL.md.
  Upstream code itself unmodified. .git/.github removed.
- Update rule: do not pull blindly. Diff new upstream against this commit,
  re-audit, then move the pin.
- Rollback: delete this directory (and ~/.xkit_state.json if trends/watch ran).
