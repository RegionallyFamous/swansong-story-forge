# Reusable Light Novel Framework

Story Forge’s schema-v2 novel framework separates narrative, reader, visual,
and publication quality from console build quality. It can develop a prose-first
book, strengthen an existing VN script, or become the narrative source package
for a WonderSwan adaptation.

## Create a project

```bash
python3 scripts/create_light_novel_project.py tea-at-platform-zero \
  --title "Tea at Platform Zero" \
  --genre-profile cozy-comedy \
  --series-id platform-zero \
  --volume-number 1
```

Scales are `short-light-novel` (12,000 words), `novella` (25,000), and
`volume` (50,000), with `--target-words` for an explicit target. Built-in genre
profiles are `cozy-comedy`, `romance`, `mystery`, `adventure`, `slice-of-life`,
`drama`, `fantasy`, and `science-fiction`; `custom` is the default.

The scaffold contains manuscript, editorial, art, report, EPUB, and PDF lanes.
JSON is canonical. YAML works with `--manifest-format yaml` when PyYAML is
available to the active interpreter or another standard local Python; the tools
negotiate that dependency automatically.

## The five gates

### 1. Concept

Choose from a premise slate and define the reader promise, signature question,
genre pleasures, freshness move, series/standalone promise, cast voices, and
relationship engines. A series records volume number, arc position, continuity,
canon, protected mysteries, and future hooks before drafting.

```bash
python3 scripts/check_light_novel_project.py novels/tea-at-platform-zero/novel.json \
  --stage concept
```

### 2. Outline

Create causal scene cards with goal, pressure, turn, decision, consequence,
changed state, chemistry move, and reader question. Chapters add opening hooks
and closing pulls. Genre expectations point to payoff scenes.

The delight map plans at least one signature moment per chapter and maps
tension, warmth, humor, and wonder across every scene. It catches accidental
flatness; it is not a joke quota or a universal rhythm formula.

The illustration bible locks character, location, prop, acting, composition,
and continuity rules. Every planned production asset uses
`source_method: imagegen`.

### 3. Draft

Mark scenes and representative voice samples:

```markdown
<!-- scene: scene-01 -->
<!-- voice: protagonist -->
```

The gate checks coverage, order, scene length, completion, placeholders,
duplicate paragraphs/sentences, repeated long phrases, banned language, and
known filler patterns. New length must come from pressure, reversal, decision,
reaction, or consequence.

### 4. Revision

Generate the advisory reports:

```bash
python3 scripts/report_character_voice.py novels/tea-at-platform-zero/novel.json
python3 scripts/report_prose_polish.py novels/tea-at-platform-zero/novel.json
python3 scripts/report_chapter_momentum.py novels/tea-at-platform-zero/novel.json
```

Review their warnings; do not auto-delete prose. Record reviewer responses and
exact report/manuscript hashes. Complete nine passes: developmental, causality,
character voice, comedy/tone, chemistry/delight, continuity/payoff, line/prose,
read aloud, and publication polish.

The 15-part scorecard separately covers story, character, delight, momentum,
genre satisfaction, presentation, and series continuity. Every category needs
scene-specific evidence and a release-floor score of four.

Use at least one unprimed general reader and one unprimed intended-audience
reader. Capture their strongest/confusing moments, midpoint expectation,
ending feeling, delight, skim points, favorite line/image, tell-a-friend
description, next-volume appetite, and author response.

### 5. Release

Create the production brief sheet:

```bash
python3 scripts/make_imagegen_illustration_briefs.py \
  novels/tea-at-platform-zero/novel.json
```

Generate or edit every production cover/interior image with ImageGen. Record the
approved prompt, asset path/hash, reviewer, and approval. Publication cover and
placements must repeat the exact approved hashes. No programmer-art fallback is
allowed for production illustration.

After responsible human approval of the exact draft, art set, and publication
configuration, build both editions:

```bash
python3 scripts/build_novel_release.py novels/tea-at-platform-zero/novel.json
```

The builder creates a deterministic EPUB, validates its container and XML,
typesets a PDF, inspects PDF metadata, and renders first/last-page PNG proofs.
The publication-polish pass must inspect those proofs. Automation proves
required evidence and objective checks, never that the book is beautiful.

## Series bible

```bash
python3 scripts/build_series_bible.py novels/ --out novels/series-bible.json
```

The report orders volumes, gathers promises and hooks, and rejects duplicate
volume numbers or conflicting canon records that reuse an ID with a different
statement.

## WonderSwan handoff

Keep `novel.json` and the manuscript as narrative source of truth. Preserve
scene IDs in `.wscvn.json`. Pass outline before ImageGen production art and
revision before calling an adaptation finished. Then use `build-wonderswan-vn`
for pagination, conversion, authored music, SwanSong route testing, and release.

Screen condensation is expected. Preserve scene turns, consequences,
setup/payoff, chemistry changes, signature moments, and ending residue.

## Framework maintenance

The canonical skill lives in `skills/forge-light-novels` and mirrors to
`~/.codex/skills/forge-light-novels`.

```bash
python3 scripts/selftest_light_novel_framework.py
python3 scripts/check_forge_light_novels_skill.py --require-installed-match
python3 scripts/doctor_story_forge.py
git diff --check
```

The self-test covers untouched scaffolds, missing delight, flat rhythm,
non-ImageGen provenance, repeated prose, voice/report binding, reader roles,
stale reports, ImageGen briefs, series aggregation, approved art hashes,
EPUB/PDF builds, rendered proofs, and post-approval manuscript edits.

## Audit an existing visual novel

```bash
python3 scripts/audit_wscvn_story_prose.py \
  games/soft-click-sunday/projects/soft-click-sunday.wscvn.json \
  --advisory
```

Advisory mode exposes duplicated prose without changing an old release status.
A major rewrite should migrate to schema-v2 `novel.json`; only it can prove
causal planning, delight/genre intent, reader testing, ImageGen art provenance,
publication polish, and human approval.
