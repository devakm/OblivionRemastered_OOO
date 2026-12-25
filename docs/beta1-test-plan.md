# Beta1 test plan

Last update: 2026-12-24. The in-game checks that are still open before the release. The release session keeps this file up to date: tell it the result of a
test by its number ("T2 all fine", "T2.6 invisible").

**Download under test:** `dist/beta1-test.7z`, built 2026-12-24 15:38, SHA-256 `8cdf05c5393b8fed...`.

FormIDs start with `11`, OOO's place in the user's load order. On another PC, use OOO's own place there.

| Test | What | Time | State |
|---|---|---|---|
| T1 | Gloom Way from the rebuilt `OOO_Maps_P` | 2 min | open |
| T2 | One creature of each kind from `OOO_Creatures_P` | 10 min | open |
| T3 | A run as a normal player, without test files | 30 min | open |
| T4 | Blood Clot inner door (optional) | 2 min | open |

T1, T2 and T4 fit in one session. T3 needs a restart of the game, so do it last.

## Install first

1. Delete the three `L_GloomWayCaveXX_Map_1_P` files from `~mods`. If they stay, T1 tests them and not the new `OOO_Maps_P`.
2. Copy the three `OOO_Maps_P` files from `work\pakset\OOO_Maps_P\out` in this repo over the installed ones. The items and creatures sets did not change.

## T1. Gloom Way from the rebuilt set

1. `player.moveto 1101E131`
2. Use the door, about 8 m south-west.

**Pass:** you stand in the entry tunnel. **Fail:** you are in the room with the wine cask.

## T2. Creatures

Stand in an open place outside, turn on god mode (`tgm`), and spawn one at a time. Each line is one of the 14 creature paks that were merged into
`OOO_Creatures_P`, so one of each is enough.

**Pass:** it is visible, looks as described, has the right name, moves and attacks. **Fail:** invisible, a wrong or grey look, a wrong name, or a crash.

| No. | Command | Name | Look |
|---|---|---|---|
| T2.1 | `player.placeatme 1100126A 1` | Seducer | Winged daedra, bikini on |
| T2.2 | `player.placeatme 11002256 1` | Blood Golem | Its own blood body, not a frost atronach |
| T2.3 | `player.placeatme 1104088C 1` | Gargoyle | Horns, stone hide. The eyes turn to stone when it dies |
| T2.4 | `player.placeatme 11003293 1` | Hell Hound | Undead body in fire, flames in the eye sockets |
| T2.5 | `player.placeatme 110093A9 1` | Frost Titan | White-grey Minotaur Lord with pale horns |
| T2.6 | `player.placeatme 11000D56 1` | Bog Ogre | Swamp-worn ogre |
| T2.7 | `player.placeatme 110098C6 1` | Arctic Bear | Cream coat |
| T2.8 | `player.placeatme 11003294 1` | Tundra Wolf | Real wolf, white coat |
| T2.9 | `player.placeatme 11003295 1` | Shadow Wolf | Real wolf, dark grey stripes, reddish paws |
| T2.10 | `player.placeatme 11003296 1` | Jaguar | Orange coat, dark rosettes |
| T2.11 | `player.placeatme 11003297 1` | Snow Leopard | White spotted coat |
| T2.12 | `player.placeatme 11003298 1` | Snow Mountain Lion | Near-white coat, grey tail tip |
| T2.13 | `player.placeatme 1102512C 1` | Blood Cloud | A wisp in its own colour, with its own death burst |
| T2.14 | `player.placeatme 110939B7 1` | Dead Citizen of Passwall | Zombie skin, human shape |

To meet the Seducer the normal way as well: `player.moveto 00034E32` (Darkfathom Cave) at level 13 or higher. She is there in about 8 of 10 fresh visits.

## T3. A run as a normal player

This checks what a player gets, with every log off. Move these out of the UE4SS `Mods` folder first, and put them back after the test:

- in `RAX`: `equipwatch.json`, `formsplit.json`, `spawnlog.json`, `streamwatch.json`
- the folders `Begone` and `OOO_REFRFix`
- the folder `StaleUObjectProbe` (a test tool that is on now; the other test tools there are off)

A new game is best. An older save works too, but without `OOO_REFRFix` some outdoor objects can stand in their old places. That is not a fail.

1. Start the game and load in.
2. Play for about 30 minutes: a town, a camp, two or three caves or ruins, some fights. Cast a spell before some of the doors.
3. Close the game and tell the release session. It reads `UE4SS.log` for the RAX start lines that the README promises.

**Pass:** no crash, NPCs are dressed, nothing invisible, and RAX's start lines are in the log.
**A crash at the end of a loading screen** is a known issue that the release notes name. Report it with the time, but it does not fail this test.

## T4. Blood Clot inner door (optional)

1. `player.moveto 11016ECD` puts you at the door in the second zone of Blood Clot Cave.
2. Use the door to the first zone.

**Expected:** you may drop about 7 m straight down as you arrive. **Fail:** you cannot get back to the door or on into the cave.

## Passed

| Date | Test | User |
|---|---|---|
| 2026-12-24 | Second test download: maps, items, Seran, no crash | "Seran loads fine, no crash jumping, Marsh Punk fine, Blue Glass, Light of Dawn, and other armor and weapon sets work fine and look right." |
| 2026-12-24 | Gloom Way entrance, with the `_1_P` test files | "Gloom Way works now, stage it and rebuild OOO_Maps_P." |
| 2026-12-24 | Varastal entrance | "I also tested and verified Varastal since it has a similar added entry hall, but it works fine (there is no room below it)" |
| 2026-12-24 | Seducer in Darkfathom Cave with her bikini, from her own loose pak | "Yes, both" |

In the second download's log a gargoyle and a jaguar loaded from `OOO_Creatures_P`. Nobody has reported how they looked.

## Not asked again

- The dungeons without a visit since their last rebuild (Grave Ground, Lipsand Tarn, Thundering Steps, Yeleri, Rosulas). The user ruled: "I do not see any reason to
  retest more than this."
- MapClone's own list, `docs/open-test-asks.md` there, has no open check.
- `Light of Dawn`: test it only with `1100DE98` to `1100DE9B`. Scripts replace every other version.
