# OOO_REFRFix — Lua version

## What this does

Corrects stale NPC/creature positions for alpha testers in OOO cells such as Arondar. This is NOT needed if you are starting a new save file. It is only needed if playing with a save file that was started using an earlier alpha version.

**Root cause**: Steam save files use UE FArchive chunk format (`0x9E2A83C1`) that we have not been able to decode yet. The save's `ChangedForm` data caches NPC spawn positions from before the
OOO ESP shift, overriding the corrected ESP values even on first visit. This mod relocates live
actors at runtime after they spawn.

**Method**: `FindAllOf("Character")` / `FindAllOf("Pawn")` → proximity-snap each sky-stashed actor
to the nearest origin entry in `spawn_deltas.lua` → `K2_SetActorLocation` to absolute geometry
target `(tx, ty, tz)`. Player relocated to XTEL landing on first zone entry. Fallback: per-level
delta when no spawn entry is within 3000 UE5 cm. Active cells detected via `StreamingLevels`
(`bIsVisible`), continuously polled every 500 ms within a 45 s window per zone entry.

## Prerequisites

- UE4SS v3.0+ installed in game directory
- `OOO_PositionFix.esp` + IoStore containers deployed (static statics must already be correct)

## Installation

This UE4SS installation activates mods via `enabled.txt` (not `mods.txt`).
The `enabled.txt` file is already present in this folder.

Copy the `OOO_REFRFix` folder (in the repository: `OOO_REFRFix_Lua`) into your UE4SS `Mods\` directory. The `enabled.txt` file inside it auto-enables the mod at next game launch.

```
Mods\OOO_REFRFix\
    enabled.txt
    Scripts\
        main.lua
        spawn_deltas.lua
        tests.lua
```

The folder holds no `settings.json`. That is the release configuration: logging is off.

## Warning: logging and crashes

**Logging is for troubleshooting only. The game may crash more often while logging is on.** Turn it off again after the test.

- The release has no `settings.json`. Logging is then off (since v2.55.0, 2026-12-24). The mod writes no file, it does not scan at a spell cast,
  and it writes one start line to the UE4SS console: `[REFRFIX] BOOT v2.55.0  mode=fix  logging off`.
- The fixes do not need the log. They are the same with logging on and off.
- Ready files for light and heavy logging, and the instructions: `ue4ss_mods/diagnostics/README.md` (MapClone repository).

### How to turn the log on

1. Close the game. Make the folder `C:\Temp` if it does not exist.
2. Make the file `settings.json` in the folder `Mods\OOO_REFRFix`, beside `enabled.txt`, with this text:

```json
{
  "logging": true
}
```

3. Start the game. The mod reads the file one time, at the start. The log is `C:\Temp\OOO_REFRFix.log`.
4. After the test, copy the log. Then close the game and delete `settings.json`.

The method is the same as in Begone: plain JSON, `//` line comments are permitted, keys are in lower case.

| Key | Default | Meaning |
|-----|---------|---------|
| `logging` | `false` | Write `C:\Temp\OOO_REFRFix.log`, show the progress lines on the UE4SS console, turn on the F8 dump, and run the unit tests at the start. |
| `cast_hook` | `false` | Needs `logging`. At each player spell cast, scan all actors and write a `DIAG DUMP`. |
| `keep_log` | `false` | Needs `logging`. Add to the log of the last session. With `false`, the log starts empty at each game start. |

- A key that the file does not set keeps its default. A value of the wrong kind keeps the default. The mod ignores an unknown key.
- A file that is not valid JSON means that logging is off. The fixes still work. The console shows one `SETTINGS ERR` line.
- If the mod cannot write the log, for example with no folder `C:\Temp`, logging is off. The console line gives the reason.
- With logging off, the console shows only the first error of a timer, because a timer can repeat an error each 500 ms.
- **Before the first start with `logging` on, copy an old `OOO_REFRFix.log` that you want to keep.** The versions before v2.55.0 never emptied it.
- The versions before v2.55.0 also wrote `C:\Temp\OOO_REFRFix_tests_last.txt`. The mod does not use this file now.

## Testing workflow

The mod ships with `MODE = "fix"`. Enter any OOO shifted cell (e.g. **zOOOArondar**) and
NPCs/creatures snap to their correct positions automatically.

With logging on, monitor `C:\Temp\OOO_REFRFix.log`:

```
[2026-04-04 12:00:00] [REFRFIX] ZONE_CHANGE  new=L_Arondar
[2026-04-04 12:00:02] [REFRFIX] #1  zone=L_Arondar  pawns=18  snap=14  fallback=0  skip=4  moved=14  err=0
```

`ZONE_CHANGE` fires automatically when `bIsVisible` streaming levels change. Scans run every
500 ms within a 45 s window after zone entry (no manual timing needed).

**F8** — dump all current pawn positions to the log (for diagnostics, only with `logging`).  
**F9** — force an immediate rescan (use if auto-scan fired before all actors spawned). It writes nothing while logging is off.

Known limit since v2.53.0 (from the source of UE4SS, not tested in the game): UE4SS runs the F8 and F9 functions on its own thread.
The script reads the level list only on the game thread. So F9 finds no cell and moves nothing, and F8 writes only `no active Arondar cell, abort`.
The automatic scan is not affected. To get a dump, use `cast_hook` and cast a spell.

### Probe mode (optional)

To inspect without moving actors, change `local MODE = "fix"` → `local MODE = "probe"` in
`Scripts\main.lua`, re-deploy, and enter the cell.  Log will show `[PROBE]` lines with
`snap=` / `want=` positions but `moved=0`.

## Cells covered

Primary mechanism: absolute snap-to-target via `spawn_deltas.lua` (ox/oy/oz → tx/ty/tz).  
Fallback (no matching spawn entry within 3000 cm): per-level delta.

| Cell | Level | Fallback UE5 delta (cm) |
|------|-------|------------------------|
| zOOOArondar    | L_Arondar      | X=−2687.2, Y=+2915.0, Z=−8416.8  |
| zOOOArondar02  | L_Arondar02    | X=−2297.0, Y=+3000.0, Z=−5741.2  |
| zOOOArondar03  | L_Arondar03    | X=+2027.9, Y=+2982.3, Z=−11527.5 |
| zOOOBarastas   | L_Baras        | X=−288.7,  Y=+4081.1, Z=−8990.4  |
| zOOOBarastas02 | L_Baras02      | X=+462.5,  Y=−3595.7, Z=−9288.3  |
| BloodClotCave  | L_BloodClotCave| X=0.0,     Y=0.0,     Z=+704.9   |
| zOOONarind     | L_NarindXXX    | X=+4986.2, Y=+5088.1, Z=−9752.9  |
| zOOONarid02    | L_Narid02XXXX  | X=+3091.6, Y=+11716.5,Z=−10327.0 |

Coordinate convention: UE5 (X, Y, Z) = TES4 (X×1.4162, −Y×1.4162, Z×1.4162)

## Context: relationship to actor_position_fix

The `actor_position_fix` mod handles:

- `VDoorTeleportMarker` — door XTEL destinations, fixed at actor creation via `NotifyOnNewObject`

This mod (`OOO_REFRFix`) handles:

- NPC/creature pawns (`Character`/`Pawn` scan) — snap from sky-stash positions to geometry targets
- Player XTEL landing (v2.54.0): only a player at an OLD position (a landing minus the cell shift, or the sky) goes to the correct landing of the same door.
  A player at a door landing, or somewhere else in the dungeon, stays. Before, each player from outside went to one landing per dungeon. At Narind and Blood Clot
  Cave that was a passage door from zone 2 (NARINDLAND-T3-B). Table and test: `investigations/narind-door-link/`
- Operates within a 45 s window per zone entry; ZONE_CHANGE detected via `StreamingLevels` polling

**Why sky-stash**: Stale save `ChangedForm` data causes the engine to spawn NPCs/creatures at the
old OOO coordinates (~8000–9000 UE5 Z) rather than the patched ESP values. This mod brings them
back down each time the zone loads. Static geometry uses `OOO_PositionFix.esp` and needs no runtime fix.
