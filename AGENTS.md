## Project Playbook

- Treat graphics quality as the primary product goal. Do not expand build
  tooling while the source art, sprites, backgrounds, font, or real 224x144
  previews are still weak.
- Preserve generated image assets and source sheets. Never add cleanup logic
  that deletes them; superseded art remains comparison and fallback material.
- Keep the canonical Codex skill in `skills/build-wonderswan-vn` and the
  installed copy in `~/.codex/skills/build-wonderswan-vn` synchronized.
- Keep `runtime-local/`, ROMs, release archives, and stale runtime snapshots out
  of Git. Authored projects, approved source art, runtime-ready art, and current
  proof reports belong in Git.

## Done When

- `python3 scripts/check_build_wonderswan_vn_skill.py --require-installed-match`
  passes after skill changes.
- `python3 scripts/doctor_story_forge.py --build-games` passes after workflow,
  game, art, or release changes.
- `python3 scripts/status_story_forge.py --check-index CURRENT_RELEASES.md
  --no-write` passes after release evidence changes.
- `git diff --check` passes.
