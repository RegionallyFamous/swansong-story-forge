# Series-summary visual novels

This lane adapts a complete television series into a concise visual novel while
preserving chronology, causality, tone, and uncertainty. The first reference is
`games/mobile-suit-gundam-summary`.

## Workflow

1. The **Canon Cartographer** declares one continuity and produces an
   authoritative episode ledger. Every episode receives an explicit
   KEEP/MERGE/NOD decision.
2. The **Causal Summary Storysmith** chooses a repeatable framing situation,
   then writes a complete causal route before adding lens choices. Choices may
   change attention and interpretation, but not canon outcomes.
3. The **Showrunner** creates all production masters with ImageGen, derives
   runtime-safe sprites from locked neutrals, gives every music cue a dramatic
   job, reserves a PCM lane when needed, and compiles the cartridge.
4. The exact ROM runs through every graph-derived choice combination in
   SwanSong. Story Proof binds key turns to observed nodes, fades, input,
   native audio when declared, and ending captures. A scored project also runs
   a long soak that rejects accidental silence, clipping, and stuck PCM state.
5. Research, prompt records, source hashes, readable story map, agent drafts,
   build instructions, and honest approval status stay in the repository.

## Quality contract

- One declared edition; no continuity soup.
- At least 25 experienced scene beats and roughly 1,800–3,000 words per ending
  route, unless a documented pacing plan justifies a different length.
- A causal sentence for every major transition: because X changed, Y can or
  must happen next.
- A framing cast with its own goal, pressure, comic engine, and final payoff.
- At least two canon-safe interpretive choices for a four-route test matrix.
- ImageGen-only production art, preserved high-resolution masters, native-size
  review, and hash-bound provenance.
- Audio must serve reading and place. Music is optional, but the default scored
  pattern is a shared motif across long, low-density cues with internal A/B
  contrast and changes only at story pivots. Intentional silence can punctuate
  a scene. Short exhibit effects belong on a reserved PCM lane so they do not
  tear the score.
- Visible story text stays inside the fiction. Rights notices, adaptation
  language, episode-count promises, and production-method disclaimers belong in
  package documentation, never in docent dialogue or choice labels.
- Full fades and black holds; no hard scene-swap blink.
- Locked mechanical faces: if a localized talk mechanism is not convincing,
  use blink-only staging. A blink may alter only authored eye/sensor pixels,
  with the body and socket geometry byte-locked to neutral. The sensor must
  compress into a distinct 3-8 pixel, one-pixel-high shutter slit; making it
  disappear is a power-off effect, not a blink. At the current 75 Hz runtime,
  use an eight-frame closed dwell and roughly 210 open frames between blinks.
- Exhaustive SwanSong progression, route time, native audio, accepted input,
  exact save/load replay, settings persistence, fade recovery, distinct ending
  captures, and a project-declared long audio soak that matches the score or
  SFX architecture.
- No claim that automation proves literary quality or grants franchise rights.

## Reference commands

```sh
python3 scripts/build_wscvn_game.py mobile-suit-gundam-summary
python3 scripts/playtest_wscvn_swansong.py mobile-suit-gundam-summary --route all
python3 scripts/ship_wscvn_game.py mobile-suit-gundam-summary
```

Shipping remains a separate decision from building and testing. A private fan
summary can be technically complete while public distribution still requires a
deliberate rights review.
