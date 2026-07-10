# WonderSwan VN Music Quality

Use this after the graphics are coherent enough to support a real story. Music
should improve scene rhythm and emotional continuity; it is not a reason to
replace the known-good ROM pipeline.

## Proven Runtime Envelope

The current legacy VN runtime accepts:

- 32 tracker steps per cue on a 16th-note grid.
- BPM clamped to 30 through 300.
- Up to four channels.
- One fixed wave and base volume per channel.
- Note events shaped as `{ "note": "E4", "len": 2 }`.
- `square`, `triangle`, `sawtooth`, and `sine` wave tables.

The editor may call channel four `noise`, but the current converter maps that
label to `WAVE_SQUARE`. Do not write a drum part that depends on true noise.
PCM sound effects temporarily use channel two voice mode; the runtime restores
the current tracker step after the effect ends.

## Compose For Story

Start with a four-note motif and a small harmonic world. Reuse them in several
arrangements:

1. Title: sparse statement with room around the notes.
2. Investigation or travel: clearer pulse and forward motion.
3. Discovery: lift the register or harmony without simply playing louder.
4. Quiet aftermath: slower, warmer version of the motif.
5. Endings: change orchestration or cadence to reflect the player's choice.

Change cues at those pivots and use `musicAction: "keep"` between them. A
five-minute VN does not need new music every dialogue box, but materially
different endings should not all inherit the same loop.

Prefer triangle for bass, sine for soft melody or glints, and low-volume square
for definition. Sawtooth is useful sparingly. Keep sustained notes from
overlapping later events in the same channel because the converter fills every
step in the event duration.

## Audition Before ROM Build

Render every legacy track from the editable project:

```bash
python3 scripts/render_wscvn_music_preview.py \
  --project games/<slug>/projects/<slug>.wscvn.json \
  --out-dir games/<slug>/audio \
  --report games/<slug>/reports/soundtrack-preview-report.json
```

Listen through the midpoint of each WAV: two loops are rendered by default so
the midpoint exposes the real loop seam. Also inspect levels. A practical
emulator proof should be clearly non-silent, remain below clipping, and usually
land near `-36..-18 dBFS` RMS and `-18..-3 dBFS` peak. These ranges are review
guidance, not automatic mastering targets.

Check harmony step by step. Sparse retro voices make accidental semitone
collisions unusually obvious. Major sevenths and suspensions may be deliberate;
unresolved clashes at a loop boundary usually are not.

## Clean Emulator Frames

Mesen 2 exposes a headless Lua test runner. The lab script can capture a clean
224x144 console framebuffer without desktop chrome or macOS file dialogs:

```bash
cp games/<slug>/runtime-local/<slug>.wsc /private/tmp/<slug>.wsc
env WSCVN_SCREENSHOT=/private/tmp/<slug>-title.png \
    WSCVN_CAPTURE_FRAME=120 \
  /Applications/Mesen.app/Contents/MacOS/Mesen \
    --testRunner scripts/mesen_capture_wscvn.lua /private/tmp/<slug>.wsc \
    --debug.scriptWindow.allowIoOsAccess=true --timeout=10
```

To advance from a title screen before capture, add a comma-separated frame
schedule such as `WSCVN_PRESS_A_FRAMES=120,340`. The first press starts the
game; later presses can clear `{pause}` waits.

Save approved captures under the game's asset tree and bind one through:

```bash
python3 scripts/ship_wscvn_game.py <slug> \
  --screenshot games/<slug>/assets/emulator-scene-proof.png
```

## Record The Compiled ROM

Mednafen can record the emulated WonderSwan mix directly:

```bash
HOME=/private/tmp/wscvn-mednafen-home \
MEDNAFEN_ALLOWMULTI=1 SDL_VIDEODRIVER=dummy SDL_AUDIODRIVER=dummy \
  mednafen -soundrecord /private/tmp/<slug>-emulated.wav \
  games/<slug>/runtime-local/<slug>.wsc
```

Stop Mednafen with `Ctrl+C`, trim a whole-number loop excerpt, and validate it:

```bash
python3 scripts/check_wscvn_audio_proof.py \
  --wav games/<slug>/audio/title-emulator-proof.wav \
  --project games/<slug>/projects/<slug>.wscvn.json \
  --rom games/<slug>/runtime-local/<slug>.wsc \
  --track <title-track-id> --loops 2 \
  --report games/<slug>/reports/emulator-audio-proof-report.json
```

This binds the WAV, editable project, compiled ROM, cue ID, duration, hashes,
peak, RMS, DC offset, and silence share. It proves that the compiled title cue
reaches an emulator audio stream. Human listening is still required to decide
whether the composition is good.
