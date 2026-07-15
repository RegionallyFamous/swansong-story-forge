# SwanSong Story Forge

> Tiny screens. Big stories. Real cartridges.

SwanSong Story Forge is a graphics-first workshop for making original visual
novels for the WonderSwan Color. It takes a story from source art and branching
dialogue to a tested `.wsc` ROM—without letting “it compiled” become the finish
line.

<p align="center">
  <img src="assets/signal-before-dawn-slice/release/release-art-preview.png" alt="Signal Before Dawn cover and WonderSwan Color cartridge-label artwork" width="900">
</p>

<p align="center">
  <a href="#make-a-rom">Make a ROM</a> ·
  <a href="CURRENT_RELEASES.md">See What Ships</a> ·
  <a href="https://github.com/RegionallyFamous/swansong-story-forge/wiki">Read the Technical Wiki</a> ·
  <a href="https://github.com/RegionallyFamous/SwanSong-Desktop">Meet SwanSong Desktop</a>
</p>

## What comes out of the Forge?

- Original branching and kinetic visual novels in WSC VN Studio’s editable
  `.wscvn.json` format.
- WonderSwan-safe backgrounds, sprites, fonts, sound effects, and tracker music.
- Locked neutral/talk/blink character families that animate without palette
  shimmer or face drift.
- Real 224×144 scene previews, storyboards, text proofs, and emulator captures.
- Reproducible ROM builds, checksums, release manifests, and evidence that the
  thing in the zip is the thing that was actually tested.

In short: not a pile of scripts that happens to emit a ROM. A small production
line for tiny, good-looking games.

## The graphics-first promise

The WonderSwan Color screen is 224×144. Every pixel has a job.

Story Forge prioritizes the player-facing work—source art, readable sprites,
quiet portrait lanes, expressive animation, composed text, and visible branch
payoff—before adding more machinery. If a character’s face turns to oatmeal at
native size, the answer is better art direction, not another build flag.

The workflow preserves source sheets and older art passes on purpose. They are
comparison material, fallback material, and part of the creative record.

## Make a ROM

You will need Python 3, Pillow, the
[Wonderful Toolchain](https://wonderful.asie.pl/), and a WonderSwan-capable
emulator. The [Getting Started wiki page](https://github.com/RegionallyFamous/swansong-story-forge/wiki/Getting-Started)
has the complete setup.

```bash
git clone https://github.com/RegionallyFamous/swansong-story-forge.git
cd swansong-story-forge
python3 scripts/doctor_story_forge.py
```

Build one of the included games:

```bash
python3 scripts/build_wscvn_game.py soft-click-sunday
```

Turn a passing game into a verified release:

```bash
python3 scripts/ship_wscvn_game.py soft-click-sunday
```

Or rebuild the flagship `Signal Before Dawn` vertical slice:

```bash
python3 scripts/build_signal_before_dawn_slice.py
```

Want the blunt answer to “what can ship right now?”

```bash
python3 scripts/status_story_forge.py --no-write --check-index CURRENT_RELEASES.md
```

Then open [CURRENT_RELEASES.md](CURRENT_RELEASES.md) for the ROMs, packages,
checksums, visual evidence, and remaining hardware gates.

## A five-beat production loop

| Beat | What happens | What proves it |
| --- | --- | --- |
| **Imagine** | Write the premise, nodes, choices, flags, and endings. | Reachable graph and bounded dialogue. |
| **Draw** | Make source art for the real handheld composition. | Contact sheets and native-size auditions. |
| **Act** | Derive stable neutral/talk/blink families and stage scenes. | Graphics, text, and visual contracts. |
| **Play** | Compile the ROM and run it in an emulator. | Smoke reports, captures, audio proof, and ending playthroughs. |
| **Ship** | Package the editable project, art, reports, and ROM together. | Hash-bound manifest and release verification. |

## Games already in the kiln

The repository includes a range of small original projects—from the lighthouse
mystery `Signal Before Dawn` to bookstore, catalog, harbor, and cartridge-shop
stories. They are examples, test fixtures, visual benchmarks, and starting
points for your own work.

[Browse the current release shelf →](CURRENT_RELEASES.md)

## Story Forge + SwanSong Desktop

[SwanSong Desktop](https://github.com/RegionallyFamous/SwanSong-Desktop) is the
native macOS companion: a focused WonderSwan-family player with a private game
library, deterministic capture tools, and a deeper technical workbench.

The coordinated release lane keeps three claims separate:

1. the ROM is internally valid and passes Story Forge’s build evidence;
2. the exact ROM reaches meaningful video and audio in the exact SwanSong app
   candidate;
3. full-game compatibility has actually been reviewed.

One does not magically prove the next. Public releases never bundle commercial
ROMs or System Startup Files; SwanSong uses an authorized local startup file
provided by the player.

[Read the cross-product release workflow →](https://github.com/RegionallyFamous/swansong-story-forge/wiki/SwanSong-Desktop-Release-Lane)

## The technical shelves

The README is the marquee. The wiki is the workshop manual:

- [Getting Started](https://github.com/RegionallyFamous/swansong-story-forge/wiki/Getting-Started)
- [Repository Map](https://github.com/RegionallyFamous/swansong-story-forge/wiki/Repository-Map)
- [Story and Project Format](https://github.com/RegionallyFamous/swansong-story-forge/wiki/Story-and-Project-Format)
- [Graphics Pipeline](https://github.com/RegionallyFamous/swansong-story-forge/wiki/Graphics-Pipeline)
- [Audio and Timing](https://github.com/RegionallyFamous/swansong-story-forge/wiki/Audio-and-Timing)
- [Build, Test, and Release](https://github.com/RegionallyFamous/swansong-story-forge/wiki/Build-Test-and-Release)
- [Troubleshooting](https://github.com/RegionallyFamous/swansong-story-forge/wiki/Troubleshooting)

## Bring a story. Leave with evidence.

Story Forge is for original and homebrew work. It does not distribute
commercial ROM content, firmware, or startup files. Physical-hardware testing
remains a separate manual gate: emulator success is useful evidence, not a
claim that somebody tested the cartridge on a real WonderSwan Color.

Make something small. Make it readable. Make the branch change the picture.
Then make the ROM prove it.
