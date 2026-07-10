# Swanlight Ledger

Short original WonderSwan Color light novel about Emi and Kai rescuing a
donated WonderSwan cart, finding the missing manual page, and deciding how a
collection should remember the people who touched it.

The graphics are built as WonderSwan-safe pixel art from the start:
224x144 backgrounds, 96x128 portrait sprites, 16-color WSC-style palettes,
and neutral/talk/blink character families.

## Build Assets And Project

```bash
python3 /Users/nick/Documents/GitHub/wonderswan-vn-lab/games/swanlight-ledger/build_swanlight_ledger.py
```

## Build ROM

Use the generic game builder. It runs this game's asset/project generator,
copies the shared runtime into a game-local runtime, builds the ROM, and writes
the smoke/audit reports without overwriting Signal's generated evidence.

```bash
python3 /Users/nick/Documents/GitHub/wonderswan-vn-lab/scripts/build_wscvn_game.py swanlight-ledger
```

The build is considered good only after the readiness, smoke, build, and audit
reports are `ok: true`:

```text
/Users/nick/Documents/GitHub/wonderswan-vn-lab/games/swanlight-ledger/reports/build-report.json
/Users/nick/Documents/GitHub/wonderswan-vn-lab/games/swanlight-ledger/reports/emulator-smoke-report.json
/Users/nick/Documents/GitHub/wonderswan-vn-lab/games/swanlight-ledger/reports/game-readiness-report.json
/Users/nick/Documents/GitHub/wonderswan-vn-lab/games/swanlight-ledger/reports/game-audit-report.json
```

## Open In Emulator

```bash
open -a /Applications/Mesen.app /Users/nick/Documents/GitHub/wonderswan-vn-lab/games/swanlight-ledger/runtime-local/swanlight-ledger.wsc
```

## Package / Share Release

```bash
python3 /Users/nick/Documents/GitHub/wonderswan-vn-lab/scripts/ship_wscvn_game.py swanlight-ledger
```
