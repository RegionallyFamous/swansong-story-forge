# Light Novel Project Format

## Files

```text
novels/<slug>/
├── novel.json
├── manuscript/
│   └── chapter-01.md
├── art/
├── editorial/
│   ├── reader-test.md
│   ├── imagegen-illustration-briefs.json
│   └── imagegen-illustration-briefs.md
├── reports/
│   ├── character-voice-report.json
│   ├── prose-polish-report.json
│   ├── chapter-momentum-report.json
│   └── publication-proof/
└── output/
    ├── epub/
    └── pdf/
```

`novel.json` is the dependency-free canonical manifest. YAML is accepted when
PyYAML is available to the active interpreter or another discovered standard
local Python. Project paths must remain under the project root.

## Schema version 2

Top-level fields:

- `schema_version`: `2`.
- `stage`: `concept`, `outline`, `draft`, `revision`, or `release`.
- `identity`: title, format, audience, genre labels, POV, tense, target length,
  and the one-sentence reader promise.
- `development`: premise slate, selection, selection reason, and research
  questions that could change the work.
- `creative_contract`: hook, emotional question, thematic argument, story
  engine, ending aftertaste, signature question, boundaries, and non-goals.
- `genre_profile`: built-in or custom genre module, reader expectations,
  pleasures, freshness move, forbidden shortcuts, and payoff-scene checks.
- `series`: standalone/series mode, stable series ID, volume number, promises,
  character-arc position, continuity, canon, protected mysteries, and hooks.
- `cast`, `relationships`, `chapters`, `scenes`, `setups`, and `motifs`.
- `delight`: signature moments and per-scene emotional rhythm.
- `illustration_bible`: visual contract, design continuity, and ImageGen moments.
- `manuscript`: directory, scene marker, and voice-sample marker.
- `publication`: metadata, typography, cover, front/back matter, and placements.
- `quality`: thresholds and narrow deliberate-language waivers.
- `editorial`: passes, hash-bound reports, revision ledger, scorecard, reader
  tests, and release approval.

All stable IDs use lowercase letters, digits, and hyphens. Do not use array
positions as durable identity when an item may move.

## Genre and series

`genre_profile.module` is one of the bundled profiles in
`assets/genre-profiles.json` or `custom`. Built-in modules require their exact
pleasure IDs in `module_checks`; custom profiles require at least three checks.
Every check names an expectation, dramatized delivery, and known payoff scene.

`series.canon` may contain stable `{id, statement}` records. The series-bible
builder compares matching IDs across volumes and reports conflicting statements.
A standalone still records its volume promise and a deliberate series promise,
which may state that the work is complete and self-contained.

## Scene, chemistry, and delight maps

Every scene contains:

- identity, POV, participants, location, and time;
- goal, pressure, turn, decision, and consequence;
- meaningfully different entering and exit states;
- `because_of`: `opening` or an earlier scene ID;
- setup/payoff IDs, sensory anchor, specific image, tonal move, and word target;
- `chemistry_move`: a change in status, permission, intimacy, trust, or distance;
- `reader_question`: the appetite carried out of the scene.

Every chapter adds `opening_hook` and `closing_pull`. Every relationship adds a
status game, friction, shared joke, secret tenderness, conversation game, and
scene-bound status flips.

`delight.signature_moments` use stable IDs and point to a chapter and scene.
They record type, setup, delivery, desired reader effect, and why the moment
could exist only in this story. `delight.rhythm` covers every scene exactly once
in manifest order and scores tension, warmth, humor, and wonder from 0–5. The
scores expose accidental sameness; they are not an ideal waveform or joke quota.

## Manuscript markers

Start each drafted scene with:

```markdown
<!-- scene: scene-01 -->
```

Add at least the configured number of representative samples for every major
character:

```markdown
<!-- voice: protagonist -->
The character's paragraph or dialogue sample follows here.
```

The markers are hidden comments and are removed from publication output. The
validator joins Markdown files in lexical order and hashes filename plus bytes.

## Illustration and publication

Every `illustration_bible.moments` entry records scene, role, purpose, emotional
beat, composition, must-show/must-avoid lists, continuity references,
`source_method: imagegen`, prompt status, asset path/hash, approval, and reviewer.
The outline gate accepts draft prompts. The release gate requires approved
prompts and assets with matching hashes.

`publication.cover` must reference a cover moment and repeat its exact asset
path/hash. Every non-cover moment must have one matching
`publication.illustration_placements` entry with scene, path, hash, and alt text.
Publication metadata and front/back matter must be free of placeholders.

## Editorial evidence

`editorial.reviewed_manuscript_sha256` binds revision evidence to the exact
draft. Required analysis reports are:

- `character-voice`;
- `prose-polish`;
- `chapter-momentum`.

Each entry stores a safe project-relative path, exact report SHA-256, manuscript
SHA-256, and a substantial reviewer response. The report must identify the
expected tool, pass, and bind itself to the current manuscript.

Every pass records a stable ID, `complete` status, reviewer, two scene-specific
evidence items, and at least one change. Scorecard items use an integer 1–5,
scene-specific evidence, and a remaining risk. Reader tests require an unprimed
reader role (`general`, `target`, or `genre`) and the exact manuscript hash.

## Stages

- `concept`: promise, genre, series contract, cast, and relationship engines.
- `outline`: causal chapters/scenes plus genre, chemistry, delight, rhythm, and
  illustration plans.
- `draft`: complete scene-marked manuscript and repetition checks.
- `revision`: completed passes, reports, ledger, scorecard, and reader evidence.
- `release`: human approval, approved ImageGen assets, publication configuration,
  and no unresolved critical issue.

Validation includes every earlier stage. A manifest stage never bypasses prior
evidence.

## Commands

```bash
python3 scripts/check_light_novel_project.py novels/<slug>/novel.json --stage revision
python3 scripts/report_character_voice.py novels/<slug>/novel.json
python3 scripts/report_prose_polish.py novels/<slug>/novel.json
python3 scripts/report_chapter_momentum.py novels/<slug>/novel.json
python3 scripts/make_imagegen_illustration_briefs.py novels/<slug>/novel.json
python3 scripts/build_series_bible.py novels/
python3 scripts/build_novel_release.py novels/<slug>/novel.json
```

Any nonzero exit means the requested evidence or artifact is not ready.
