# Beta1 test plan

Last update: 2026-12-24. The four open in-game tests, no more. A new test is added only when the user agrees to it.

## Install

1. Delete the three `L_GloomWayCaveXX_Map_1_P` files from `~mods`.
2. Copy the three `OOO_Maps_P` files from `X:\dev\OblivionRemastered_OOO\work\pakset\OOO_Maps_P\out` over the installed ones.

## 1. Gloom Way

Why: the passed test used the `_1_P` files. This one tests the fix inside `OOO_Maps_P`, which is what players get.

```
player.moveto 1101E131
```

Use the door, about 8 m south-west. **Pass:** you stand in the entry tunnel, not in the room with the wine cask.

## 2. Creatures: the Seducer

Why: she passed with her own loose pak. Nothing from `OOO_Creatures_P` has been reported yet.

Load a save at level 15 from before you first entered Darkfathom Cave, because a cave keeps the creatures it rolled on the first visit.

```
player.moveto 00034E32
```

This puts you inside the entrance. **Pass:** she is visible, with her bikini on. About 86 % of fresh visits have at least one Seducer. If there is none, load the save and go in again.

## 3. Clean run

Why: every run so far had the debug files installed. Players do not have them.

Before you start the game, move these out of the UE4SS `Mods` folder. Put them back afterwards.

- `RAX\equipwatch.json`, `RAX\formsplit.json`, `RAX\spawnlog.json`, `RAX\streamwatch.json`
- the folders `Begone` and `OOO_REFRFix`

Play as you normally would, for as long as you like. **Pass:** nothing looks or acts wrong. Then tell the release session, which reads `UE4SS.log`.

On an older save, some outdoor objects can stand in their old places without `OOO_REFRFix`. That is not a fail.

## 4. Blood Clot (optional)

Why: the check of all door landings predicts a drop of about 7 m here, probably harmless.

```
player.moveto 11016ECD
```

This puts you at the inner door in the second zone. Use it to go to the first zone. **Pass:** you can go on from where you land.
