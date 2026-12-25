# Beta1 test plan

Last update: 2026-12-24, 23:00. A new test is added only when the user agrees to it.

## Open

### Clean run

Why: every run so far had the debug files installed. Players do not have them.

RAX's slot fix and torso fix do not need `equipwatch.json`. The file holds two things: the switch of the equipment log (`"enabled"`), and the settings of the two
fixes. Without the file the log is off and both fixes run with their defaults, which are the values in the user's file now (read in the source of the shipped
build `0661ba4`). No saved log of a run without the file was found, so this run is also the first proof in game. The log must show:

```text
[RAX][equipfix] slot fix on
[RAX][equipfix] torso fix on (default, no Mods/RAX/equipwatch.json): ...
[RAX][bodyhooks] native body-slot hooks: ok
```

Before you start the game, move these out of the UE4SS `Mods` folder. Put them back afterwards.

- `RAX\equipwatch.json`, `RAX\formsplit.json`, `RAX\spawnlog.json`, `RAX\streamwatch.json`
- the folders `Begone` and `OOO_REFRFix`

Play as you normally would, for as long as you like. **Pass:** nothing looks or acts wrong. Then tell the release session, which reads `UE4SS.log`.

On an older save, some outdoor objects can stand in their old places without `OOO_REFRFix`. That is not a fail.

## Passed

User, 2026-12-24, about 22:37: "I already tested Varastal, Gloom Way, and  Darkfathom (Seducer)". The log of the run that started at 22:12 agrees. It ran with the
three merged sets, the rebuilt `OOO_Maps_P` of 15:35, and no `_1_P` files.

| Test | Result |
|---|---|
| Gloom Way | Arrival at (-67, 648), in the entry tunnel |
| Varastal | Arrival at (-764, 6673), at the door |
| Blood Clot, inner door from the second zone to the first | User, 2026-12-24: "Blood Clot inner door works fine." |
| Creatures: the Seducer in Darkfathom Cave | `1101478C` spawned as `BP_Seducer_C` from `OOO_Creatures_P` |
| Maps and items (12:33 to 12:58, second download) | User: "Seran loads fine, no crash jumping, Marsh Punk fine, Blue Glass, Light of Dawn, and other armor and weapon sets work fine and look right." |
