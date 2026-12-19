# Muse Custom Skills

Robert's custom skills for Meta's Muse personal agent, plus the skill
inventory dashboard data. Built-in Muse skills live in `/opt/muse/skills/`
(read-only, ship with Muse); everything here is later-installed or locally
built and lives in `~/workspace/custom-skills/` on the Muse VM.

## Layout

- `skills/` — the 13 custom skills, one folder each, as installed
- `dashboard/` — skill inventory (`inventory.json` + `inventory.md`) that
  feeds the Muse skill management panel space
- `scripts/refresh-inventory.sh` — regenerate the dashboard inventory

## Skills and provenance

| Skill | Source | Installed |
|---|---|---|
| local-agent-reach | github.com/Panniantong/Agent-Reach v1.5.0 @ a19a171 | 2026-10-04 |
| local-explain-video | github.com/limin112/min-skill | 2026-10-09 |
| local-freetoken-bots | github.com/limin112/min-skill | 2026-10-09 |
| local-handwriting-stand-up | github.com/limin112/min-skill | 2026-10-09 |
| local-wechat-publish-template | github.com/limin112/min-skill | 2026-10-09 |
| local-human-writing | built locally from author's PDF | 2026-09-27 |
| local-personal-blog-visual | built locally from author's PDF | 2026-09-27 |
| local-tech-blog-visual | built locally from author's PDF | 2026-09-27 |
| local-muse-blog-pipeline | built locally after first end-to-end blog run | 2026-10-04 |
| local-muse-xkit | github.com/Jonnyhlkw/muse-xkit @ 72602c6 (v3.0.1) | 2026-12-19 |
| local-muse-skill-manager | github.com/zhenbai123/muse-skill-manager @ b77c30f | 2026-12-19 |
| local-muse-video-prompt | github.com/masonmosen/muse-video-prompt-skill @ e184502 | 2026-12-19 |
| recovered-skill-notes | local recovery notes, no upstream | — |

Third-party skills keep their upstream `LICENSE` files in their folders.
Skills with an `UPSTREAM.md` are pinned to the audited commit recorded
there; upgrades require a diff and re-audit, never a blind pull.

Local adaptations worth knowing:

- `local-muse-xkit/bin/xkit` wraps the upstream script and forces the
  optional paid/keyed channels off (free read-only X channels only).
- `local-muse-video-prompt` has the author's personal defaults removed
  (dialogue accent default, reply-language rule, uninstalled companion
  skill references).
- `local-explain-video` carries a local amendment (2026-12-19, first
  blog→video→YouTube run): preflight permission manifest, VM toolchain
  setup, PNG-overlay captions by default in `compose.sh`, stage timing,
  standard output bundle, review gate, and YouTube Studio publishing.

## Dashboard

The management panel is a Muse space (slug `ji-neng-guan-li-mian-ban`)
seeded from `dashboard/inventory.json`: 72 skills at first inventory
(59 built-in + 13 custom), health 70 green / 2 yellow. The panel supports
search, category/source/health filters, stars and notes that persist
across inventory refreshes. It is read-only toward skill files and has
no auto-refresh schedule.

Refresh flow after installing or removing a skill:

```bash
bash scripts/refresh-inventory.sh   # reruns the read-only inventory
# then ask Muse to update the panel from dashboard/inventory.json
# (replaceInventory action; stars/notes are preserved)
```

## Install a skill from this repo

```bash
cp -R skills/<skill-folder> ~/workspace/custom-skills/
chmod +x ~/workspace/custom-skills/<skill-folder>/bin/* 2>/dev/null || true
```

(The GitHub API push route does not preserve executable bits, so scripts
in this repo arrive as 100644; the chmod above restores them.)

Read the skill's `SKILL.md` (and `UPSTREAM.md` when present) before use.
Skills are instructions plus sometimes code; audit before running.
