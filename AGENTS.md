## Project Playbook

- Treat `skills/forge-light-novels` as the narrative source framework for new
  stories and major rewrites. Create a stable `novel.json`, pass its `concept`
  and `outline` gates before production art, and pass its `revision` gate before
  calling a WonderSwan adaptation finished. A standalone prose release also
  requires the `release` gate and explicit human approval bound to the exact
  manuscript and approved-art hashes. Schema v3 also requires genre pleasures,
  a series/standalone contract, scene delivery, typed continuity, chemistry,
  signature moments, reader synthesis, a rights lane, optional soundtrack
  motifs, an ImageGen illustration bible with full-set review, publication
  configuration, and a current project lockfile.
- Never bulk-expand a short story by rotating stock observations, shuffled
  callbacks, generic quiet beats, or paraphrased filler. Every planned scene
  needs a goal, pressure, turn, decision, consequence, and meaningfully changed
  exit state connected to an earlier scene through `because_of` causality.
  Draft validation must reject duplicate sentences, repeated long phrases,
  duplicated paragraphs, unfinished scene markers, and known stock filler.
- Keep character voice contracts, setup/payoff IDs, motif evolution, delight
  and rhythm maps, genre/series continuity, revision evidence, unprimed general
  and target-reader findings, publication proofs, and remaining risks in the
  novel manifest. Run voice, prose, momentum, scene-delivery, continuity,
  reader-synthesis, rights, and applicable soundtrack reports; bind report
  bytes and editorial responses to the exact manuscript.
  Numeric checks expose omissions; they do not prove artistry. Never invent a
  human reader, reviewer, or release approval.
- Use ImageGen for every new or replacement production illustration, including
  characters, backgrounds, title art, cinematic inserts, covers, and cartridge
  labels. Do not substitute scripted, procedural, vector-primitive, or
  code-painted scene art. Scripts may only post-process an ImageGen or
  user-supplied master: chroma-key, crop, resize, quantize, snap to RGB444,
  assemble layouts, add exact lettering/UI, derive localized talk/blink frames,
  and produce proof sheets. If ImageGen is unavailable, stop the art pass and
  report the blocker instead of shipping fallback programmer art.
- Preserve a high-resolution ImageGen master with a versioned filename and
  record its provenance before accepting any derived runtime asset. Existing
  user-supplied art may be preserved and reused, but newly created pictorial
  artwork must still follow the ImageGen-first rule.
- For prose releases, build both EPUB and PDF with
  `scripts/build_novel_release.py`, inspect the rendered all-page PDF contact sheet, and
  generate the cross-volume catalog with `scripts/build_series_bible.py` when
  the project is part of a series.
- Generate one master per pose and derive animation locally. Human blinks use
  compact one-pixel eyelids inside actual eye apertures with explicit skin
  sample points; mechanical blinks use per-character authored camera/sensor
  masks with explicit sensor/socket samples. Mechanical talk frames use the
  same locked neutral and tight authored sensor masks, but pulse only the
  connected sensor component toward an existing sampled palette color. Never
  ImageGen a separate blink face, invert fixed face rectangles, draw broad
  face/visor bars, move glasses, or change pixels outside the approved
  eye/sensor band. Visually approve the exact runtime-ready neutral/talk/blink
  PNG strip and bind its hashes before integration.
- Treat fades as compiled-raster behavior. The runtime must traverse all 15
  RGB444 levels, hide display layers during scene VRAM/palette work, restore
  the known `SCR1|SCR2` layer state without trusting display-register readback,
  restore black before fade-in, and hold black for at least two frames.
  SwanSong proof must reject a bright scene-swap spike, a black-screen fade-in,
  or a short hard cut.
- Do not release ten-node story prototypes as finished games. Each complete
  ending route should have at least 25 scene beats and roughly 1,800-3,000
  words (about 15-25 minutes), with meaningful escalation, callbacks, choices,
  and ending payoff unless a documented pacing plan justifies an exception.
  The word floor is subordinate to the novel framework's anti-filler and causal
  scene gates.
- Treat text as a 26-column by 4-line runtime surface, never a 32-column tile
  map. Every game builder must losslessly repaginate at word boundaries with
  `scripts/wscvn_text_layout.py`; readiness must prove no page or choice is
  clipped and no dialogue word is dropped or joined across `{pause}`.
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
- Use SwanSong, not Mesen, as the primary compiled progression gate. Preflight
  and record the installed engine ABI before route evidence. Treat
  ABI/session startup as a harness failure and overwrite stale green reports
  with explicit failure evidence. Run every graph-derived route, validate
  accepted input, native audio, exact save-state
  replay, in-game save/load across an engine restart, persisted player options,
  fade-in recovery, and route captures. Before a complete rerun, move only
  exact old `route-N-{ending,audio,stall}` captures into the timestamped
  `reports/runtime-stale/` quarantine; never delete route evidence in place.
  Map mailbox node indices through the converter's stable compiled node order,
  never raw JSON list order. Distinct final scene nodes
  must end on distinct terminal payoff pages and produce distinct captures;
  readiness must reject matching terminal text/visual signatures before build.
  Mesen/Mednafen remain independent visual/boot/audio proof.
- Use `ship_wscvn_game.py` for releases; its required order is build,
  exhaustive SwanSong playthrough, package, then verification. Never package a
  partial `--route` report.
- Keep the runtime's Auto, Skip Read, Text Speed, music/SFX volume, continue
  indicator, and schema-5 read/settings persistence functional. Treat a schema
  bump as an SRAM migration that invalidates older saves.

## Done When

- `python3 scripts/check_forge_light_novels_skill.py
  --require-installed-match` and
  `python3 scripts/selftest_light_novel_framework.py` pass after novel
  framework changes.
- `python3 scripts/check_build_wonderswan_vn_skill.py --require-installed-match`
  passes after skill changes.
- `python3 scripts/doctor_story_forge.py --build-games` passes after workflow,
  game, art, or release changes.
- `python3 scripts/status_story_forge.py --check-index CURRENT_RELEASES.md
  --no-write` passes after release evidence changes.
- `git diff --check` passes.
