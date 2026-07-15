# SwanSong Story Forge

> Tiny screens. Big stories. Real cartridges.

## Put a whole little world in your pocket

SwanSong Story Forge is a workshop for making original visual novels for the
WonderSwan Color.

Write a mystery. Draw a cast. Make a choice matter. Add a song that gets stuck
in somebody's head. Then turn the whole thing into a real game for one of the
most charming handhelds ever made.

<p align="center">
  <img src="assets/signal-before-dawn-slice/release/release-art-preview.png" alt="Signal Before Dawn cover and WonderSwan Color cartridge-label artwork" width="900">
</p>

<p align="center">
  <a href="#welcome-to-the-forge">Meet the Forge</a> ·
  <a href="CURRENT_RELEASES.md">Browse the Game Shelf</a> ·
  <a href="#make-something-tiny">Make Something Tiny</a> ·
  <a href="https://github.com/RegionallyFamous/swansong-story-forge/wiki">Open the Workshop Manual</a>
</p>

## Welcome to the Forge

This is a weirdly serious workshop for delightfully tiny games.

Story Forge helps you:

- turn a good premise into a playable little story;
- give characters expressions, poses, blinks, and something worth saying;
- make choices that actually change what the player sees;
- add crunchy handheld music and sound;
- finish with a WonderSwan Color game you can play, share, and keep improving.

It comes with original games, reusable art workflows, story-building tools, and
enough guardrails to stop your dramatic final scene from turning into scrambled
pixels.

## The tiny-screen rule

The WonderSwan Color screen is small. That is the fun part.

Every face has to read. Every background needs a focal point. Every line of
dialogue has to earn its room. A branch should change the mood, the picture, or
the player's understanding—not merely send them to a differently numbered box.

If a character turns to oatmeal at actual size, we fix the art. We do not ask
the player to squint harder.

## Stories already on the shelf

The Forge already contains a small library of original adventures: a lighthouse
mystery, bookstore stories, strange catalogs, pocket harbors, cartridge shops,
and other quiet places where something is definitely a little off.

They are playable examples, visual references, and excellent things to take
apart while making a story of your own.

[See what is currently on the shelf →](CURRENT_RELEASES.md)

## The five-beat recipe

1. **Imagine** a place, a problem, and somebody who cannot leave it alone.
2. **Draw** the world as it should look on a real tiny screen.
3. **Branch** the story where the choice can change something worth noticing.
4. **Play** it, listen to it, and fix the bits that do not feel right.
5. **Ship** a little cartridge-shaped piece of yourself.

That is the whole philosophy. The machinery exists to protect the story, not
the other way around.

## Make something tiny

If you want to peek inside, clone the Forge and ask it how it is feeling:

```bash
git clone https://github.com/RegionallyFamous/swansong-story-forge.git
cd swansong-story-forge
python3 scripts/doctor_story_forge.py
```

Then try building one of the included games:

```bash
python3 scripts/build_wscvn_game.py soft-click-sunday
```

That is the short version. The
[Getting Started guide](https://github.com/RegionallyFamous/swansong-story-forge/wiki/Getting-Started)
has the toolchain setup, while the rest of the
[technical wiki](https://github.com/RegionallyFamous/swansong-story-forge/wiki)
holds the glorious details about art, audio, story files, testing, and releases.

## Forge it here. Play it there.

[SwanSong Desktop](https://github.com/RegionallyFamous/SwanSong-Desktop) is the
native macOS companion to Story Forge. Make the game here, open it there, keep a
private library, and capture those tiny dramatic moments without turning your
desktop into an emulator junk drawer.

When it is time to release both together, the
[SwanSong Desktop release guide](https://github.com/RegionallyFamous/swansong-story-forge/wiki/SwanSong-Desktop-Release-Lane)
keeps everybody honest about what was played, what was tested, and what still
needs a real human with a real handheld.

## House rules

- Make original and homebrew games. Commercial ROMs do not live here.
- Keep the source art, even the strange early versions. Yesterday's mistake is
  tomorrow's comparison sheet.
- An emulator test is useful. A real WonderSwan test is different. We say which
  one we actually did.
- Graphics are not decoration added after the game works. They are the game.

## Come make something strange

Make it small enough to finish. Make it readable at arm's length. Give it one
image, one choice, or one melody that refuses to leave.

Then put it in somebody's pocket.
