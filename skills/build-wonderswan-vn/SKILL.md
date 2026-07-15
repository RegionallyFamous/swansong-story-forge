---
name: build-wonderswan-vn
description: Create, edit, convert, build, run, score, and visually polish WonderSwan Color visual novels using maskofsin/Visual-Novel-Creator-for-Wonderswan, .wscvn.json project files, Wonderful Toolchain, image-generated WSC-safe assets, tracker music, and Mesen or Mednafen. Use when the user asks to make an original WonderSwan/WSC visual novel, generate or modify a .wscvn.json project, create better VN sprites/backgrounds, compose or integrate music, validate neutral/talk/blink character families, install or verify Wonderful Toolchain for VN builds, compile a .wsc ROM, or open a generated WonderSwan VN in an emulator.
---

# Build WonderSwan VN

## Overview

Use the upstream WSC VN Studio project format with the Story Forge's repo-local,
polished `runtime-local/` to create original WonderSwan Color visual novels,
convert `.wscvn.json` projects into generated C data, build `.wsc` ROMs with
Wonderful Toolchain, and launch them in an emulator for testing.

For exact local paths, visual-polish commands, install checks, command
snippets, and the proven `Signal Before Dawn` sample workflow, read
`references/local-workflow.md` before running visual, install, build, or
emulator actions.

Before imagegen/source-art, sprite, background, font, text-preview, or
visual-audit work, also read `references/graphics-quality.md`. That reference
is the reusable art-quality contract; the build path is secondary once the ROM
pipeline is known-good.

Before composing, wiring, auditioning, or validating music, read
`references/audio-quality.md`. It documents the proven legacy tracker limits,
story-cue strategy, WAV audition path, and real-emulator audio proof workflow.

## Workflow

1. Confirm the user wants a homebrew/original VN project, a build of an
   existing `.wscvn.json`, or emulator testing of an existing `.wsc`.
2. For new original VNs, prioritize good-looking content over toolchain
   tinkering once the build path is known. Start with one excellent character
   family and one polished background before expanding the story.
3. Keep dialogue blocks under the runtime limit: each text block split by
   `{pause}` must be 100 characters or fewer. Choices are limited to 4. For
   polished scenes, prove that dialogue wraps to three lines or fewer using the
   reusable text/font contract.
4. Use flags, choice `flagOps`, branch nodes, and conditional choices for
   small branching stories. Keep node IDs stable and descriptive.
5. Generate or polish assets as source art first, then convert them into
   WSC-safe backgrounds and neutral/talk/blink sprite families. Validate the
   pixels, font proof, text preview, and project wiring before compiling.
   Generate one excellent master per pose, quantize it once, and derive talk
   and blink locally from that locked master. Give alternate poses their own
   eye/mouth geometry and audition them at the same x/y offset used at runtime;
   do not ask imagegen to redraw animation frames independently.
6. Give a release candidate a small authored score instead of one placeholder
   loop. Reuse a motif across title, investigation, reveal, quiet aftermath,
   and branch-specific endings; audition every tracker cue as WAV before ROM
   integration, then record at least one cue from the compiled ROM.
7. Convert and build from the repo-local polished `runtime-local/`: use its
   `tools/convert_json.py` through `make convert`, then `make NAME=<slug>`.
   Game builders may mirror it into `games/<slug>/runtime-local`; never build
   or release from an unrelated external upstream runtime checkout.
8. Launch the resulting `.wsc` in Mesen or Mednafen. Verify that the emulator
   detected the WonderSwan module and that recorded and real checksums match
   when using Mednafen.
9. For system health, prefer the Story Forge doctor over ad hoc checks:
   `doctor_story_forge.py` for quick confidence, and
   `doctor_story_forge.py --build-games` before sharing game builds.
10. For `games/<slug>` builds, expect `game-readiness-report.json` to pass
   before compile; it is the portable starter-quality gate between raw assets
   and a ROM.
11. For shareable `games/<slug>` builds, prefer `ship_wscvn_game.py`, which
    rebuilds, packages, and verifies the fresh zip against the current game
    tree. If running steps manually, use `package_wscvn_game.py` followed by
    `verify_wscvn_game_release.py`; the zip manifest must bind the ROM,
    editable project, assets/previews, source art, review sheets, and reports
    by hash.

## Audio Quality Gates

- The proven legacy backend is a 32-step, 16th-note grid with up to four
  wavetable channels per track. Use `square`, `triangle`, `sawtooth`, or
  `sine`; the current runtime maps editor `noise` to square rather than true
  hardware noise.
- Verify the runtime uses the WonderSwan's default ~75.472 Hz frame timing,
  not a 60 Hz assumption. The Story Forge patch under
  `runtime-patches/visual-novel-creator-story-forge-runtime.patch` fixes tracker and
  4 kHz PCM timing and prevents PCM text ticks from repeatedly stealing the
  score's channel 2 voice.
- Change music at narrative pivots, not every node. Title, search, discovery,
  home/aftermath, and materially different endings are useful cue boundaries.
- Keep a shared melodic or harmonic motif across cues. Variation sounds like a
  score; unrelated loops sound like an asset pack.
- Run `scripts/render_wscvn_music_preview.py` and listen through two loops of
  every cue. Reject silence, clipped mixes, ugly loop seams, accidental minor
  seconds, and high square-wave parts that fight the dialogue.
- Compile and confirm `NUM_TRACKS` plus scene `musicTrack` wiring. Then record
  at least one cue from the real ROM with Mednafen `-soundrecord` and validate
  it with `scripts/check_wscvn_audio_proof.py`.
- Require the emulator proof's measured loop period to match the editable BPM;
  trimming a WAV to the expected duration alone does not prove correct timing.
- Use `scripts/mesen_capture_wscvn.lua` through Mesen's headless `--testRunner`
  for clean console-frame evidence. Pass that screenshot to
  `ship_wscvn_game.py --screenshot` so the one-command release retains visual
  proof instead of replacing it with an unbound smoke report. The script can
  schedule A/B/Start and both the primary and secondary directional pads.

## Visual Quality Gates

- Treat the target as a tiny readable VN, not a generic downscaled anime image:
  `224x144` screen, `96x128` character sprites, WSC 12-bit color, tile limits,
  hard palette ceilings, and textbox-safe framing.
- Ground art choices in the official Wonderful/WSdev hardware model: two
  32x32 tile screens, up to 128 8x8 sprites with 32 per scanline, screen
  palettes separate from sprite palettes, and WSC 4bpp transparency rules. A
  pretty source image that ignores those facts is still unfinished VN art.
- Prefer imagegen/source sheets for art exploration, but make final runtime
  assets deterministic: chroma-key, crop, quantize, snap channels, and write
  transparent PNGs under the asset tree.
- Reserve a few RGB444 palette anchors before quantizing when tiny critical
  accents such as signal lights or key highlights must survive; adaptive
  quantization can discard colors that occupy very few pixels.
- Compose titles and major backgrounds independently at the final 14:9 shape.
  Give the title a dedicated composition with an intentional quiet title field,
  not a generic plaque pasted over a reused scene. Do not center-crop scene
  rows from one panoramic sheet or bake a lower-third darkness treatment when
  the runtime textbox is already opaque.
- Make branching visible. Use cinematic branch-specific object inserts, empty
  establishing frames, and reaction shots to break repeated alternating
  portraits. Let the insert own the frame when appropriate, and keep its
  discovery or ending focal point in the upper 224x88 stage so the opaque
  textbox cannot hide the payoff.
- Require complete `*_neutral.png`, `*_talk.png`, and `*_blink.png` families.
  Quantize one 96x128 master once, lock its palette and binary alpha, then edit
  only the mouth or eye band with existing palette colors. Talk and blink must
  read at 1x without redrawing the face, hair, clothing, prop, or silhouette.
  For alternate poses, use pose-specific mouth/eye coordinates and apply the
  same tested sprite offset in both production conversion and audition proof.
  For Story Forge game builders, use `scripts/wscvn_sprite_family.py` to enforce that
  locked-master conversion instead of quantizing expression cells separately.
- When validating a project JSON, pass both `--asset-root` and `--project` to
  the reusable graphics contract. It should catch missing references, wrong
  same-family talk/blink wiring, non-hidden alternate-frame slots, and
  `charAnim` modes that would prevent the intended animation from playing. It
  should also catch actual staged scenes where the sprite lacks enough luma
  contrast against the background or sits on a too-busy background lane.
- For strict real asset roots, require every shipped character PNG to be
  covered by current `auditions/*_approval.json` records. Approvals should bind
  the audition PNG/report, source art hash, and each generated runtime sprite
  hash so a future game cannot skip art review by only passing pixel metrics.
- Add a reusable `visual-contract.json` for polished projects and run
  `check_wscvn_visual_contract.py`. This is the story-level art-direction gate:
  required moods, speaker-to-character mapping, no base placeholder portraits,
  left/right staging balance, maximum same-side runs, storyboard freshness,
  expression-audition evidence, all-background lane checks, choice-label
  pressure, and ranked weakest visual cases. The system audit should bind the
  current contract source path, SHA-256, and schema version to
  `visual-contract-report.json`, so reusable art rules cannot drift after the
  report passes.
- Add a reusable starter-light-novel readiness pass and run
  `check_wscvn_light_novel_readiness.py` after graphics/text/visual reports.
  This gate answers the user's practical question: whether the current content
  is ready to become a small light novel, not merely whether it can compile.
  It should require enough scenes, backgrounds, speaking characters, expression
  bodies, animated staged scenes, valid source PNGs covering both background
  and character art at practical source dimensions, audition approvals,
  endings, and fresh contact/storyboard/scene/text proof sheets. Linear
  kinetic novels are allowed; choices are recorded but not required.
- For `games/<slug>` projects, refresh `scene_preview_sheet.png` and
  `storyboard_sheet.png` with `make_wscvn_game_review_sheets.py` before
  readiness. The renderer must match runtime portrait placement, opaque
  textbox geometry, title layout, and choice rows; choice nodes need their real
  background and character state too. These are the fast human graphics review
  artifacts for current game-local projects, and release verification binds
  them by hash.
- Treat font and dialogue layout as visual polish. Run the text contract before
  packaging: it should parse the runtime font, render proof sheets, reject
  unsupported glyphs/control tags, cap dialogue pressure, and prove choices fit
  the handheld textbox. Always pass the same runtime `src/font.h` and
  `src/main.c` that will compile the ROM, and keep proof-sheet PNG hashes bound
  to `text-contract-report.json`.
- Record font provenance instead of inventing a typeface name. The upstream
  runtime's default `src/font.h` is a fixed 8x8 ASCII bitmap table described by
  its author as public domain and "derived from a minimal bitmap font"; no more
  specific source is documented. Preserve its source path and hash in proof
  reports. New fonts need an explicit source and license.
- Treat font conversion as renderer-specific. The VN runtime's 1bpp 8x8 table
  may be repacked for another game, but it is not a drop-in replacement for a
  12x12, variable-width, planar, or custom-coded translation renderer. Use the
  WonderSwan ROM translation workflow to prove the target codec in-emulator.
- Treat the packaged `.wscvn.json` as source evidence. Release verification
  should bind it to the project hash recorded in `build-report.json`, so the
  editable project cannot drift from the ROM evidence.
- Treat the packaged `visual-contract.json` as source evidence too. Release
  verification should bind it to `visual-contract-report.json` and the embedded
  build report so visual rules cannot be relaxed after art review.
- Borrow proven retro text-tooling ideas before inventing new ones: fixed 8x8
  font first, stable glyph IDs, typed control tags, overflow checks, proof
  sheets, and real 224x144 textbox previews. Save variable-width text,
  compression, and dynamic glyph uploads for games that truly need them.
- Do not spend time hardening build tooling while the graphics are ugly unless
  the current graphics workflow is blocked. The next useful step is usually a
  better source sheet, contact sheet, audition, text preview, or in-emulator
  visual check.
- Keep boot/checksum proof and visual proof separate. After reviewing a real
  emulator capture, pass it to the generic builder with `--screenshot`; the
  smoke report may bind the image while still stating that automated pixel
  review was not performed.
- Verify animation semantics, not only file presence: blink-only nodes use the
  blink frame in `char2Id`; talk-blink nodes use neutral/talk/blink in order;
  `{pause}` waits should blink instead of freezing the portrait.

## Public Release Gates

- Exercise every materially different ending in the compiled ROM, not only in
  graph simulation. Keep the input schedules, final ROM hash, and distinct
  nonblank emulator captures in a playthrough report.
- Render every scene once at native `224x144` in an all-scene review sheet.
  Labels belong outside the frame; bind every cell to the current project and
  storyboard hashes and reject blank or duplicate renders.
- Make cover and cartridge-label art as separate high-resolution compositions.
  Generate the illustration without text, then add exact title/platform copy
  deterministically with a documented font so release lettering cannot drift
  or contain image-generation errors.
- Ship concise controls, credits, asset/tool provenance, and licensing notes.
  Do not invent a license or a more specific attribution than the source gives.
- Treat physical hardware as a separate manual gate. If nobody has tested the
  ROM on a real WonderSwan Color, say `pending` in structured release evidence;
  never promote emulator results into a hardware claim. Check boot, controls,
  save/load, LCD contrast and ghosting, all endings, and audio balance when a
  device and flashcart are available.
- Package cover/label masters, native review evidence, playthrough captures,
  public-release docs, and the hardware status by hash alongside the ROM.

## Guardrails

- Work with original/homebrew projects by default. Do not distribute commercial
  ROM contents.
- Preserve user-provided assets. Do not delete generated image assets unless
  the user explicitly asks.
- Treat generated `runtime-local/src/game_data.c` and `game_data.h` (including
  game-local mirrors) as build outputs, not hand-authored source.
- Keep external upstream checkouts reference/bootstrap-only. The repo-local
  polished runtime is the source of truth for direct builds, game runtime
  mirrors, packaging, and release verification.
- If installing or updating Wonderful Toolchain, verify current official docs
  first because package/bootstrap commands may change.
- In the standalone VN lab, keep the canonical skill under
  `skills/build-wonderswan-vn`, synchronize the installed copy, and follow the
  repository `AGENTS.md` checks, including `git diff --check`.
