---
name: remotion-upgrade
description: Upgrade Remotion and skills
version: 4.0.551
---

# Upgrade Remotion

Only upgrade packages when the user requests an upgrade. Explain that this updates the project's dependency manifests and lockfile. Leave agent skills, plugins, marketplaces and hooks unchanged. Users manage those separately through their original installer.

1. Inspect the project manifests and lockfile to identify the package manager and workspaces. Preserve unrelated changes.
2. If the project has `@remotion/cli` version 4.0.503 or later, run:

   ```bash
   npx remotion upgrade --skip-skills
   ```

   Keep `--skip-skills` to limit the upgrade to packages. Skip the manual upgrade below.

3. If the CLI is absent, older or lacks `--skip-skills`, upgrade packages manually:
   - Get the latest stable Remotion version with `npm view remotion version`.
   - Find every installed `remotion` and `@remotion/*` dependency across the project and upgrade them all to that exact version. Preserve their dependency sections and the project's workspace or catalog conventions.
   - Read the `@remotion/studio` dependencies for the target Remotion version using `npm view @remotion/studio@<version> dependencies --json`. Align installed auxiliary packages such as `zod`, `mediabunny`, and `@huggingface/transformers` with the versions listed there. Use the `mediabunny` version for installed `@mediabunny/*` packages.
   - Run the project's package manager to update its lockfile.
4. Review the manifest and lockfile diff. Ensure all Remotion packages use one version and installed auxiliary packages use their recommended versions. If the CLI is available, run `npx remotion versions` as an additional check.

The [Remotion releases](https://github.com/remotion-dev/remotion/releases) contain the changelog and may be useful for summarizing relevant changes after the upgrade.

## Local rules (Muse install, 2026-12-25)

These rules override upstream instructions where they conflict.

- Installed pinned from remotion-dev/skills @ 2d81424 (skill version
  4.0.551) as `~/workspace/custom-skills/local-remotion-*/`; upstream
  slash names (e.g. `/remotion-create`) map to the `local-` folders.
  Upgrade = diff against the new commit + re-audit; never blind-pull,
  and never run `npx skills add` / `gh skill install` to update in place.
- No floating installs: do not use `create-video@latest` or other
  `@latest`/`npx` scaffolding as written upstream. Pin exact Remotion
  package versions in any project, and ask Robert before adding
  dependencies or creating a project.
- Never buy a Remotion license, start a Stripe checkout, sign in,
  create a license project, or invite team members without Robert's
  explicit approval in that conversation. Remotion is free for
  individuals and organizations with up to 3 people, which covers
  Robert's use; the license skill is reference-only unless he asks.
- No telemetry opt-ins. If a render asks for a license key / telemetry
  choice, use the free-license path and tell Robert what was sent.
- Render only when Robert explicitly asks for the output file.
- HyperFrames + ffmpeg remain Robert's existing video pipeline.
  Remotion is an additional option for React/frame-accurate work;
  do not switch existing projects to it unasked.
