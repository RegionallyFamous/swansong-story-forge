# WonderSwan VN Lab

This folder contains original WSC VN Studio project files that can be opened
with the upstream WonderSwan Color Visual Novel Creator:

https://github.com/maskofsin/Visual-Novel-Creator-for-Wonderswan

## Projects

- `projects/signal-before-dawn.wscvn.json` - a tiny branching, asset-free
  WonderSwan Color visual novel proof using title, dialogue, choices, flags,
  conditional choices, and multiple endings.
- `projects/signal-before-dawn-slice.wscvn.json` - an asset-backed vertical
  slice with WSC-safe PNG backgrounds, transparent character sprites, WAV SFX,
  UI blips, and a simple legacy tracker loop.

## One-Command Slice Build

Use this command for the hardened path:

```bash
python3 /Users/nick/Documents/GitHub/wonderswan-vn-lab/scripts/build_signal_before_dawn_slice.py
```

It performs the full loop:

1. Regenerates PNG/WAV assets and project JSON.
2. Validates source art, generated assets, project references, story graph,
   tracker data, and WAV formats.
3. Runs the reusable WonderSwan graphics contract for dimensions, palette,
   transparency, minimum portrait/face detail, animation-family stability,
   scene animation wiring, scene sprite/background readability, textbox-safe
   portrait framing, sprite audition approval coverage, and provenance.
4. Runs the reusable text/font contract for supported glyphs, typed control
   tags, dialogue wrapping, choice copy, title/menu copy, and proof sheets.
5. Runs the reusable visual contract for required moods, expression
   distinctness, staging balance, storyboard/audition evidence, scene contrast,
   text pressure, choice labels, and ranked visual-review focus lists.
6. Runs the starter light-novel readiness gate for enough scenes, backgrounds,
   expression bodies, animation coverage, source/audition evidence, and fresh
   contact/storyboard/text preview sheets.
7. Runs the upstream WSC VN converter.
8. Cleans and rebuilds the WonderSwan Color ROM.
9. Re-runs validation.
10. Smoke-tests the ROM in Mednafen with isolated temporary config and dummy
   SDL drivers, then checks that Mednafen reports `wswan(WonderSwan)` and
   matching recorded/real checksums.
11. Writes build evidence.
12. Audits that the current project, source art, generated assets, graphics
    contract, text contract, visual contract, runtime source files, generated
    runtime files, QA report, emulator smoke report, light-novel readiness
    report, generated header counts, toolchain facts, and ROM hash all agree.

Reports:

```text
/Users/nick/Documents/GitHub/wonderswan-vn-lab/assets/signal-before-dawn-slice/qa-report.json
/Users/nick/Documents/GitHub/wonderswan-vn-lab/assets/signal-before-dawn-slice/emulator-smoke-report.json
/Users/nick/Documents/GitHub/wonderswan-vn-lab/assets/signal-before-dawn-slice/build-report.json
/Users/nick/Documents/GitHub/wonderswan-vn-lab/assets/signal-before-dawn-slice/system-audit-report.json
/Users/nick/Documents/GitHub/wonderswan-vn-lab/assets/signal-before-dawn-slice/audit-guard-report.json
/Users/nick/Documents/GitHub/wonderswan-vn-lab/assets/signal-before-dawn-slice/graphics-contract-report.json
/Users/nick/Documents/GitHub/wonderswan-vn-lab/assets/signal-before-dawn-slice/graphics-contract-guard-report.json
/Users/nick/Documents/GitHub/wonderswan-vn-lab/assets/signal-before-dawn-slice/text-contract-report.json
/Users/nick/Documents/GitHub/wonderswan-vn-lab/assets/signal-before-dawn-slice/text-contract-guard-report.json
/Users/nick/Documents/GitHub/wonderswan-vn-lab/assets/signal-before-dawn-slice/visual-contract.json
/Users/nick/Documents/GitHub/wonderswan-vn-lab/assets/signal-before-dawn-slice/visual-contract-report.json
/Users/nick/Documents/GitHub/wonderswan-vn-lab/assets/signal-before-dawn-slice/visual-contract-guard-report.json
/Users/nick/Documents/GitHub/wonderswan-vn-lab/assets/signal-before-dawn-slice/visual-review-report.json
/Users/nick/Documents/GitHub/wonderswan-vn-lab/assets/signal-before-dawn-slice/visual-review-guard-report.json
/Users/nick/Documents/GitHub/wonderswan-vn-lab/assets/signal-before-dawn-slice/light-novel-readiness-report.json
/Users/nick/Documents/GitHub/wonderswan-vn-lab/assets/signal-before-dawn-slice/light-novel-readiness-guard-report.json
/Users/nick/Documents/GitHub/wonderswan-vn-lab/assets/signal-before-dawn-slice/polish-report.json
/Users/nick/Documents/GitHub/wonderswan-vn-lab/assets/signal-before-dawn-slice/asset-provenance.json
/Users/nick/Documents/GitHub/wonderswan-vn-lab/assets/signal-before-dawn-slice/source-tree-report.json
/Users/nick/Documents/GitHub/wonderswan-vn-lab/assets/signal-before-dawn-slice/source-tree-guard-report.json
/Users/nick/Documents/GitHub/wonderswan-vn-lab/assets/signal-before-dawn-slice/sprite-approval-guard-report.json
/Users/nick/Documents/GitHub/wonderswan-vn-lab/assets/signal-before-dawn-slice/repro-report.json
/Users/nick/Documents/GitHub/wonderswan-vn-lab/assets/signal-before-dawn-slice/doctor-report.json
/Users/nick/Documents/GitHub/wonderswan-vn-lab/assets/signal-before-dawn-slice/release-report.json
/Users/nick/Documents/GitHub/wonderswan-vn-lab/assets/signal-before-dawn-slice/release-verify-report.json
/Users/nick/Documents/GitHub/wonderswan-vn-lab/assets/signal-before-dawn-slice/guard-selftest-report.json
```

Default built ROM:

```text
/Users/nick/Documents/GitHub/Visual-Novel-Creator-for-Wonderswan/runtime/signal-before-dawn-slice.wsc
```

When `WSC_VN_RUNTIME` is set, the ROM is written under that runtime instead.

If Codex is running in a restricted workspace sandbox that can read but not
write the upstream runtime checkout, make a workspace-local runtime copy and
build against that copy:

```bash
mkdir -p /Users/nick/Documents/GitHub/wonderswan-vn-lab/runtime-local
cp -R /Users/nick/Documents/GitHub/Visual-Novel-Creator-for-Wonderswan/runtime/. \
  /Users/nick/Documents/GitHub/wonderswan-vn-lab/runtime-local/
WSC_VN_RUNTIME=/Users/nick/Documents/GitHub/wonderswan-vn-lab/runtime-local \
  python3 /Users/nick/Documents/GitHub/wonderswan-vn-lab/scripts/build_signal_before_dawn_slice.py
```

The local runtime copy is ignored by `wonderswan-vn-lab/.gitignore`; it is a
rebuild worktree, not source art or project data.

If a ROM has already been built and the runtime checkout is read-only, use the
existing-artifact evidence path after running validation and emulator smoke:

```bash
python3 /Users/nick/Documents/GitHub/wonderswan-vn-lab/scripts/build_signal_before_dawn_slice.py --report-existing
```

That mode does not claim to rebuild the ROM. It records
`build_mode: "existing-artifact-report"` and audits the already-built ROM
against the current reports.

Full build reports record `build_mode: "full"` plus hashes for the runtime
source files and generated `src/game_data.c` / `src/game_data.h`; they also
embed the current reusable graphics, text, visual contract, and light-novel
readiness reports. The system audit fails if any of those files or the embedded
contracts/readiness evidence drift after the build report is written.

## Generate Slice Assets Only

The slice assets and project JSON are generated by:

```bash
python3 /Users/nick/Documents/GitHub/wonderswan-vn-lab/scripts/make_signal_before_dawn_slice.py
```

Generated assets are written under:

```text
/Users/nick/Documents/GitHub/wonderswan-vn-lab/assets/signal-before-dawn-slice/
```

Character sprites are generated from imagegen source PNGs saved in:

```text
/Users/nick/Documents/GitHub/wonderswan-vn-lab/assets/signal-before-dawn-slice/sources/
```

The generator chroma-keys those sources, crops them to portrait sprites,
quantizes them to WSC-safe colors, and derives neutral/talk/blink frames.

## Build A Game Project

For projects under `games/<slug>`, use the generic game builder so the game
build happens in `games/<slug>/runtime-local` and cannot overwrite the Signal
slice runtime evidence:

```bash
python3 /Users/nick/Documents/GitHub/wonderswan-vn-lab/scripts/build_wscvn_game.py soft-click-sunday
```

The builder runs `games/<slug>/build_<slug>.py` when present, copies the shared
runtime template without generated ROM/object files, runs the generic game
readiness gate, converts the project, builds the ROM, smoke-tests it with
`smoke_wscvn_rom.py`, audits the game-local evidence chain, and writes:

Only the lightweight game source wrappers should be visible to normal git
review: `games/<slug>/README.md` and `games/<slug>/build_<slug>.py`. Generated
game payloads stay ignored under `assets/`, `projects/`, `reports/`,
`releases/`, and `runtime-local/`; package verification binds those ignored
payloads by hash. Do not restore a blanket `games/` ignore rule.

```text
/Users/nick/Documents/GitHub/wonderswan-vn-lab/games/<slug>/reports/build-report.json
/Users/nick/Documents/GitHub/wonderswan-vn-lab/games/<slug>/reports/emulator-smoke-report.json
/Users/nick/Documents/GitHub/wonderswan-vn-lab/games/<slug>/reports/game-readiness-report.json
/Users/nick/Documents/GitHub/wonderswan-vn-lab/games/<slug>/reports/game-audit-report.json
```

The readiness report is the starter-quality gate for new games. It checks
reachable story shape, dialogue block limits, choice count/label pressure,
embedded PNGs against local generated assets, WSC-safe dimensions/palette
limits, source art presence, contact-sheet presence, staged/animated scene
coverage, and optional game QA agreement. It is deliberately lighter than the
Signal-specific visual contract, but stronger than "the ROM compiled."

Package a game after the builder passes:

```bash
python3 /Users/nick/Documents/GitHub/wonderswan-vn-lab/scripts/package_wscvn_game.py soft-click-sunday
python3 /Users/nick/Documents/GitHub/wonderswan-vn-lab/scripts/verify_wscvn_game_release.py soft-click-sunday
```

For the normal shareable path, prefer the one-command ship runner:

```bash
python3 /Users/nick/Documents/GitHub/wonderswan-vn-lab/scripts/ship_wscvn_game.py soft-click-sunday
```

It rebuilds the game, packages the fresh release, verifies the zip against the
current game tree, and writes `games/<slug>/reports/ship-report.json`.

The package step rechecks the game audit, copies the ROM/project/assets/source
art/previews/reports into `games/<slug>/releases/<release-id>/`, writes a
manifest with hashes, zips the release, and records:

```text
/Users/nick/Documents/GitHub/wonderswan-vn-lab/games/<slug>/reports/release-report.json
/Users/nick/Documents/GitHub/wonderswan-vn-lab/games/<slug>/reports/release-verify-report.json
```

## Check The Whole Lab

For a fast read-only answer to "what can ship right now?", run the status
reporter:

```bash
python3 /Users/nick/Documents/GitHub/wonderswan-vn-lab/scripts/status_wscvn_lab.py \
  --report /private/tmp/wscvn-lab-status-report.json
```

Add `--index` when you also want to update the human-facing Markdown index of
current ROMs, release zips, checksums, contact sheets, and visual evidence.
The index includes a status fingerprint so stale edits can be caught:

```bash
python3 /Users/nick/Documents/GitHub/wonderswan-vn-lab/scripts/status_wscvn_lab.py \
  --report /private/tmp/wscvn-lab-status-report.json \
  --index /Users/nick/Documents/GitHub/wonderswan-vn-lab/CURRENT_RELEASES.md
```

To check the index without rewriting it:

```bash
python3 /Users/nick/Documents/GitHub/wonderswan-vn-lab/scripts/status_wscvn_lab.py \
  --no-write \
  --check-index /Users/nick/Documents/GitHub/wonderswan-vn-lab/CURRENT_RELEASES.md
```

Use the lab doctor when you want one answer about the workflow instead of
checking Signal and each game by hand:

```bash
python3 /Users/nick/Documents/GitHub/wonderswan-vn-lab/scripts/doctor_wscvn_lab.py
```

The default mode checks the Wonderful/Mednafen/Pillow environment, reusable
guard scripts, the installed `build-wonderswan-vn` skill against the workspace
mirror, the Signal vertical slice doctor, and every discovered `games/<slug>`
project without rewriting game audit reports. For stronger proof before
sharing a build, ship every game through the one-command game runner. The
doctor also refreshes `CURRENT_RELEASES.md` during the lab-status step.

```bash
python3 /Users/nick/Documents/GitHub/wonderswan-vn-lab/scripts/doctor_wscvn_lab.py --build-games
```

`--build-games` runs `ship_wscvn_game.py` for every discovered game, so each
game gets a fresh ROM, package, release verification, and
`games/<slug>/reports/ship-report.json`.

It writes:

```text
/Users/nick/Documents/GitHub/wonderswan-vn-lab/assets/signal-before-dawn-slice/lab-doctor-report.json
```

## Visual Polish Pipeline

Start with the sprite art target, not the build target:

```text
/Users/nick/Documents/GitHub/wonderswan-vn-lab/docs/sprite-art-direction.md
```

That file is the working house style for readable, expressive WonderSwan VN
portraits, including imagegen prompt contracts, hardware limits, contact-sheet
review, storyboard review, and common failure modes.

Research basis:

- Wonderful Toolchain documents `wswan` as the WonderSwan/WonderWitch target:
  https://wonderful.asie.pl/wiki/doku.php?id=wswan%3Aindex
- Wonderful's platform overview gives the practical art envelope: 224x144
  display, two overlapping 32x32 tile layers, 128 8x8 sprites total, 32 sprites
  per scanline, 75.47 Hz refresh, 2bpp default tile storage, WSC 4bpp modes,
  four wavetable sound channels, and optional WSC PCM/Hyper Voice paths:
  https://wonderful.asie.pl/wiki/doku.php?id=wswan%3Aplatform_overview
- WSdev documents the tile formats, tile maps, sprite table, scanline limits,
  and palette/transparency behavior:
  https://ws.nesdev.org/wiki/Display
  https://ws.nesdev.org/wiki/Display/Palette
  https://ws.nesdev.org/wiki/Display/Tile_Data
  https://ws.nesdev.org/wiki/Display/Sprites

The current slice uses versioned `*_v4.png` base character sprite sheets,
`*_expression_sheet_source_v5.png` expression sheets, and `*_v2.png`
background sources in `sources/`, while keeping earlier generated sources in
place as fallback/reference material.
The source prompts and post-processing are tuned for the actual WonderSwan
Color target: 224x144 backgrounds, 12-bit RGB palette snapping, 16-color
backgrounds, and 15 visible sprite colors plus transparency.

The deterministic polish pass also:

1. Grades source art for tiny-screen contrast before quantizing.
2. Keeps the lower third darker and quieter for the runtime textbox overlay.
3. Blurs and darkens protected left/right portrait lanes on busy backgrounds
   so either staging side stays readable after 16-color quantization.
4. Adds a protected one-pixel portrait outline/drop shadow before sprite
   quantization so faces survive dark scenes.
5. Uses flat chroma-key sprite sheets with base neutral/talk/blink frames, then
   derives mood variants as deterministic pixel-acting paint-overs of the
   stable base sprite. Expression sheets are kept as references instead of
   being trusted when they introduce face drift.
6. Snaps generated colors to WSC-like 12-bit RGB channel steps.
7. Writes an unclipped contact sheet for asset QA.
8. Writes `expression_audition_sheet.png`, a focused sprite acting review with
   neutral/talk/blink frames and zoomed face bands for every mood.
9. Writes a scene preview sheet with background, character, and textbox
   together so composition issues are visible before opening the ROM.
10. Writes `storyboard_sheet.png`, an all-scene visual storyboard built from
   the generated project nodes, so expression choices, character positions,
   speaker colors, and text framing can be reviewed in one place.
11. Writes `visual-contract.json`, the reusable project art-direction contract:
    required moods per character, base portraits that must not ship in polished
    scenes, left/right staging rules, dialogue/choice pressure, storyboard
    shape, and expression-audition evidence.
12. Writes `visual-contract-report.json`, a story-portable visual gate that
    proves required moods appear in scenes, mood faces differ from base and one
    another, staging is balanced, no side repeats too long, storyboard and
    audition evidence are current, all neutral sprites work in both portrait
    lanes on every background, and the weakest contrast/text/expression cases
    are ranked for human review.
13. Writes `visual-review-report.json` with Signal-specific VN-directed checks
    for expression variety, non-centered staging, runtime textbox wrapping,
    storyboard coverage, sprite/background contrast with a handheld readability
    floor, sprite-lane clutter with a tightened 62.0 ceiling, face-region acting
    deltas between mood sprites, all-background left/right portrait-lane matrix
    checks, staging balance, maximum same-side storyboard runs, animation
    stability, three-line text pressure, and ranked focus lists of the scenes
    and sprite pairs most worth checking by eye.
14. Writes `polish-report.json` with hardware-oriented checks for color counts,
   12-bit snapping, textbox-zone brightness, portrait coverage, visible
   portrait area above the runtime textbox, and outline darkness.
15. Writes `light-novel-readiness-report.json`, the reusable starter-content
    gate that answers whether the current graphics/content set is ready for a
    small light novel: enough scenes, backgrounds, speakers, expression bodies,
    staged/animated scenes, source PNGs, audition approvals, endings, and fresh
    contact/storyboard/scene/text proof sheets.
15. Writes `asset-provenance.json` mapping each generated background and
   character PNG to the active source-art filename plus source/output hashes,
   source-sheet metrics, and output pixel metrics such as dimensions, tile
   count, visible colors, alpha coverage, textbox-safe visibility, and WSC
   12-bit snap status.
16. Validates sprite audition approvals as source, audition PNG/report, and
   runtime-output SHA contracts. Each approved character sheet must list the
   exact generated `characters/*.png` files it covers, and validation joins
   those hashes to `asset-provenance.json` and the project-embedded PNG bytes.
17. Writes `font-proof-sheet.png` and `text-preview-sheet.png`, using the
    runtime `src/font.h` glyphs and textbox geometry, so font readability,
    dialogue pressure, choices, and title copy are checked as part of visual
    polish instead of after the ROM feels crowded.

Both preview sheets use the runtime tile grid: speaker tag at 96px, textbox at
`[0,104,224,40]`, and character pixels cleared behind the textbox.

The system audit parses the runtime's screen and textbox `#define` values from
`src/main.c` and fails if the polish report or scene preview sheet drift from
that runtime layout. It also compares the current `visual-contract.json` path,
SHA-256, and schema version to `visual-contract-report.json`, so the reusable
art-direction rules cannot be relaxed after the visual gate has passed.

```text
/Users/nick/Documents/GitHub/wonderswan-vn-lab/assets/signal-before-dawn-slice/contact_sheet.png
/Users/nick/Documents/GitHub/wonderswan-vn-lab/assets/signal-before-dawn-slice/expression_audition_sheet.png
/Users/nick/Documents/GitHub/wonderswan-vn-lab/assets/signal-before-dawn-slice/scene_preview_sheet.png
/Users/nick/Documents/GitHub/wonderswan-vn-lab/assets/signal-before-dawn-slice/storyboard_sheet.png
/Users/nick/Documents/GitHub/wonderswan-vn-lab/assets/signal-before-dawn-slice/visual-contract.json
/Users/nick/Documents/GitHub/wonderswan-vn-lab/assets/signal-before-dawn-slice/visual-contract-report.json
/Users/nick/Documents/GitHub/wonderswan-vn-lab/assets/signal-before-dawn-slice/visual-review-report.json
/Users/nick/Documents/GitHub/wonderswan-vn-lab/assets/signal-before-dawn-slice/polish-report.json
/Users/nick/Documents/GitHub/wonderswan-vn-lab/assets/signal-before-dawn-slice/asset-provenance.json
/Users/nick/Documents/GitHub/wonderswan-vn-lab/assets/signal-before-dawn-slice/font-proof-sheet.png
/Users/nick/Documents/GitHub/wonderswan-vn-lab/assets/signal-before-dawn-slice/text-preview-sheet.png
/Users/nick/Documents/GitHub/wonderswan-vn-lab/assets/signal-before-dawn-slice/text-contract-report.json
```

## Text And Font Polish

Readable VNs need readable text art. The current rule is to keep the 8x8
fixed-width font as the baseline, prove it with a 16-column glyph sheet, and
preview the highest-pressure dialogue/choice screens at the real 224x144 WSC
resolution before calling a story slice shippable.

```bash
python3 /Users/nick/Documents/GitHub/wonderswan-vn-lab/scripts/check_wscvn_text_contract.py \
  --project /Users/nick/Documents/GitHub/wonderswan-vn-lab/projects/signal-before-dawn-slice.wscvn.json \
  --font /Users/nick/Documents/GitHub/wonderswan-vn-lab/runtime-local/src/font.h \
  --runtime-main /Users/nick/Documents/GitHub/wonderswan-vn-lab/runtime-local/src/main.c
```

The text contract enforces printable ASCII text glyphs, known control tags,
100 visible characters per `{pause}` block, a three-line quality ceiling, short
choice prompts/labels, and textbox geometry from the same runtime used to build
the ROM. It writes:

```text
/Users/nick/Documents/GitHub/wonderswan-vn-lab/assets/signal-before-dawn-slice/font-proof-sheet.png
/Users/nick/Documents/GitHub/wonderswan-vn-lab/assets/signal-before-dawn-slice/text-preview-sheet.png
/Users/nick/Documents/GitHub/wonderswan-vn-lab/assets/signal-before-dawn-slice/text-contract-report.json
```

The cross-console research note is:

```text
/Users/nick/Documents/GitHub/wonderswan-vn-lab/docs/cross-console-text-tooling-research.md
```

To validate without building:

```bash
python3 /Users/nick/Documents/GitHub/wonderswan-vn-lab/scripts/validate_signal_before_dawn_slice.py
```

To check the lab source tree directly, including files that are not tracked by
git yet:

```bash
python3 /Users/nick/Documents/GitHub/wonderswan-vn-lab/scripts/check_signal_before_dawn_tree.py
```

This verifies UTF-8 text hygiene, JSON/Python parseability, required
`.gitignore` entries for build artifacts, expected visual assets, and the
policy that generated image assets are preserved. The only allowed cleanup path
is `scripts/__pycache__`.

To prove the source-tree checker catches bad edits, run:

```bash
python3 /Users/nick/Documents/GitHub/wonderswan-vn-lab/scripts/selftest_signal_before_dawn_tree_guards.py
```

The source-tree guard self-test checks the real tree, then runs temporary
negative fixtures for missing final newlines, malformed JSON, risky Python
delete calls, and shell delete strings.

To smoke-test any already-built WonderSwan ROM in Mednafen and write a
project-local report:

```bash
python3 /Users/nick/Documents/GitHub/wonderswan-vn-lab/scripts/smoke_wscvn_rom.py \
  /path/to/game.wsc \
  --report /path/to/emulator-smoke-report.json
```

The older Signal-specific wrapper still writes the Signal report path:

```bash
python3 /Users/nick/Documents/GitHub/wonderswan-vn-lab/scripts/smoke_signal_before_dawn_rom.py \
  /Users/nick/Documents/GitHub/wonderswan-vn-lab/runtime-local/signal-before-dawn-slice.wsc
```

The smoke parser/report guard can be checked without launching an emulator:

```bash
python3 /Users/nick/Documents/GitHub/wonderswan-vn-lab/scripts/selftest_wscvn_rom_smoke.py
```

To audit the complete evidence chain without rebuilding:

```bash
python3 /Users/nick/Documents/GitHub/wonderswan-vn-lab/scripts/audit_signal_before_dawn_slice.py
```

To prove the audit catches visual contract drift, run:

```bash
python3 /Users/nick/Documents/GitHub/wonderswan-vn-lab/scripts/selftest_signal_before_dawn_audit_guards.py
```

The audit guard self-test checks the real audit, then runs temporary negative
fixtures for textbox drift, speaker-tag drift, preview-sheet size drift,
missing runtime layout constants, and unsafe portrait framing.

To prove the VN art-direction review catches visual regressions, run:

```bash
python3 /Users/nick/Documents/GitHub/wonderswan-vn-lab/scripts/selftest_signal_before_dawn_visual_review_guards.py
```

The visual review guard self-test checks the real visual review, then runs
temporary negative fixtures for missing expression moods, centered staging,
overfull textbox copy, stale storyboard coverage, base-neutral portrait
fallbacks, mismatched talk/blink animation triplets, frozen talk frames, frozen
blink frames, alpha drift, whole-sprite frame drift, low sprite/background
contrast, busy sprite lanes, and overlong choice labels.

To run the fast health check for the full local system:

```bash
python3 /Users/nick/Documents/GitHub/wonderswan-vn-lab/scripts/doctor_signal_before_dawn_slice.py
```

Doctor verifies toolchain/emulator availability, runs the source tree check,
source-tree guard self-test, the workspace skill mirror check and guard
self-test,
graphics/text/visual contracts and their guard self-tests, sprite
audition/approval self-tests, visual review and its guard self-test,
validation, audit, and audit guard self-test, checks the existing
build/smoke/repro reports, and, once a release exists, also verifies the latest
release zip and release guard self-tests. It writes:

```text
/Users/nick/Documents/GitHub/wonderswan-vn-lab/assets/signal-before-dawn-slice/doctor-report.json
```

Packaging uses `doctor_signal_before_dawn_slice.py --deep --skip-release` for
its pre-package health check. That keeps an older release zip from blocking a
new package, while still refreshing the two-build reproducibility evidence
before a release folder or zip is written.

To prove deterministic output across two full workspace-local builds:

```bash
python3 /Users/nick/Documents/GitHub/wonderswan-vn-lab/scripts/repro_signal_before_dawn_slice.py
```

The reproducibility gate compares project JSON, generated asset hashes,
generated runtime hashes, header counts, and the stage1 ELF across both
builds, then requires each produced ROM instance to pass Mednafen module and
checksum validation. The final `wf-wswantool build rom` output can vary
between runs, so the gate records ROM hashes without requiring byte-identical
final ROMs.

To create a verified release package:

```bash
python3 /Users/nick/Documents/GitHub/wonderswan-vn-lab/scripts/package_signal_before_dawn_slice.py
```

The package command runs deep Doctor first, including repro, then writes a
release folder and zip under:

```text
/Users/nick/Documents/GitHub/wonderswan-vn-lab/releases/signal-before-dawn-slice/
```

Each package includes the ROM, project JSON, `visual-contract.json`, contact
sheet, expression audition sheet, scene preview sheet, storyboard sheet, font
proof sheet, text preview sheet, README snapshot, sprite art-direction doc,
reusable sprite workflow, cross-console text research, approved audition
evidence, build-stable evidence reports including `visual-review-report.json`,
`visual-review-guard-report.json`, `polish-report.json`,
`asset-provenance.json`, `audit-guard-report.json`,
`graphics-contract-report.json`, `graphics-contract-guard-report.json`,
`text-contract-report.json`, `text-contract-guard-report.json`,
`visual-contract-report.json`, `visual-contract-guard-report.json`,
`source-tree-report.json`, `source-tree-guard-report.json`,
`sprite-approval-guard-report.json`, `skill-mirror-report.json`,
`skill-mirror-guard-report.json`, and `repro-report.json`, and a
`manifest.json` with SHA-256 and byte counts for every packaged file. Dynamic
health reports such as Doctor and release verification stay outside the package
to avoid circular or stale evidence.

Packages also include the workspace skill mirror under
`skill/build-wonderswan-vn/`, so the graphics-first workflow that produced the
release travels with the ROM and visual evidence.

To verify the latest release zip independently:

```bash
python3 /Users/nick/Documents/GitHub/wonderswan-vn-lab/scripts/verify_release_signal_before_dawn_slice.py
```

You can also pass an explicit zip path. The verifier reads `manifest.json`
inside the zip, rejects malformed zips or JSON, unsafe paths plus missing,
duplicate, or unmanifested zip members, rejects duplicate manifest file
entries, checks every packaged file hash/byte count, checks report health, and
cross-checks the ROM SHA-256, ROM MD5, checksum, packaged project JSON hash,
and report-bound text proof sheet PNG hashes against the packaged evidence
reports.

To prove the release verifier catches bad packages, run:

```bash
python3 /Users/nick/Documents/GitHub/wonderswan-vn-lab/scripts/selftest_signal_before_dawn_guards.py
```

The guard self-test creates temporary tampered zips and confirms the verifier
rejects invalid zips, malformed JSON members, missing manifests, modified ROM
bytes, modified manifest hashes, duplicate manifest entries, unsafe paths, and
extra unmanifested or duplicate zip members. It also rejects stale embedded
build-report graphics contracts, proof-sheet PNGs that no longer match
`text-contract-report.json`, project JSON files that no longer match
`build-report.json`, and packages missing the packaged audit-guard,
source-tree-guard, graphics-contract, graphics-contract-guard, or
sprite-approval-guard evidence reports. It also rejects packaged skill mirror
files that no longer match `skill-mirror-report.json`, plus packages missing
`skill-mirror-guard-report.json`.

## Open In The Editor

1. Clone or download the upstream creator.
2. Open `wsc-vn-studio.html` in a browser.
3. Import a current asset-backed project such as
   `projects/signal-before-dawn-slice.wscvn.json` or
   `games/catalog-after-midnight/projects/catalog-after-midnight.wscvn.json`.
4. Use the editor validation panel before exporting changes.

## Convert And Build

The upstream runtime can convert this project to `game_data.c` and
`game_data.h`. A final `.wsc` ROM requires Wonderful Toolchain with the
WonderSwan target installed. Prefer the one-command build above for the
asset-backed slice; use these manual commands for debugging.

```bash
cd /path/to/Visual-Novel-Creator-for-Wonderswan/runtime
make convert JSON=/Users/nick/Documents/GitHub/wonderswan-vn-lab/projects/signal-before-dawn-slice.wscvn.json
make NAME=signal-before-dawn-slice
```

For the asset-backed slice:

```bash
cd /Users/nick/Documents/GitHub/Visual-Novel-Creator-for-Wonderswan/runtime
source /opt/wonderful/bin/wf-env
make convert JSON=/Users/nick/Documents/GitHub/wonderswan-vn-lab/projects/signal-before-dawn-slice.wscvn.json PY=$(which python3)
make clean NAME=signal-before-dawn-slice
make NAME=signal-before-dawn-slice
```

On this machine, the JSON has been smoke-tested with the upstream converter,
and `signal-before-dawn-slice.wsc` has been built successfully with Wonderful
Toolchain.
