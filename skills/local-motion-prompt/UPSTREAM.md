# Upstream

- Source: https://github.com/showheyohtaki/motion-prompt
- Pinned commit: 258f5f35016d1e2104aac9201f24df7a521cbe52 (2026-11-25, "Add the lp3 pack")
- License: MIT (LICENSE in this folder)
- Installed: 2026-12-19 at Robert's approval, after read-only audit.

## Audit notes (2026-12-19)

- Skill folder is 3 files: SKILL.md, references/porting.md,
  scripts/motion-prompt.mjs (664 lines, Node 18+, zero dependencies).
- Script network: fetch only to showheyohtaki.github.io/motion-prompt/api/v1
  with raw.githubusercontent.com fallback; cache under ~/.cache/motion-prompt.
- spawn used only to open the default browser for `pick`
  (open / cmd start / xdg-open). Pick server binds 127.0.0.1, random
  token, Host header check against DNS rebinding, GET only.
- No eval, no shell commands, no credential access, no telemetry seen.
- Upstream install routes (npx skills add, Claude plugin) NOT used;
  folder copied by hand from the pinned clone.

## Local changes

- Bundled the pinned `api/v1` snapshot (5.6 MB, 264 elements) into this
  folder so the CLI runs offline against audited data via
  MOTION_PROMPT_BASE. Upstream skill normally fetches live data.
- Appended "Local rules (Muse VM)" to SKILL.md: offline base, pick
  flow adaptation (gallery URL + copy-picks paste, no waiting server),
  porting targets (explain-video dynamic edit, Blender, Canvas decks),
  attribution line requirement.
- Folder renamed motion-prompt -> local-motion-prompt to match the
  other locally installed skills. Frontmatter name unchanged.

## Upgrade / rollback

Upgrade = fetch new commit, diff SKILL.md + script + api snapshot,
re-audit, then replace. Never blind-pull, never npx. Rollback = delete
this folder; nothing else on the VM depends on it.
- The muse-custom-skills repo copy excludes the `api/` snapshot
  (1,075 files); restore it from the pinned commit's `api/v1` folder.
  The installed VM copy includes it.
