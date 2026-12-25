# Beta1 test plan

Last update: 2026-12-24, 22:40. A new test is added only when the user agrees to it.

## Open

### Clean run

Why: every run so far had the debug files installed. Players do not have them.

Before you start the game, move these out of the UE4SS `Mods` folder. Put them back afterwards.

- `RAX\equipwatch.json`, `RAX\formsplit.json`, `RAX\spawnlog.json`, `RAX\streamwatch.json`
- the folders `Begone` and `OOO_REFRFix`

Play as you normally would, for as long as you like. **Pass:** nothing looks or acts wrong. Then tell the release session, which reads `UE4SS.log`.

On an older save, some outdoor objects can stand in their old places without `OOO_REFRFix`. That is not a fail.

### Blood Clot (optional)

Why: the check of all door landings predicts a drop of about 7 m here, probably harmless.

```
player.moveto 11016ECD
```

This puts you at the inner door in the second zone. Use it to go to the first zone. **Pass:** you can go on from where you land.

## Passed

User, 2026-12-24, about 22:37: "I already tested Varastal, Gloom Way, and  Darkfathom (Seducer)". The log of the run that started at 22:12 agrees. It ran with the
three merged sets, the rebuilt `OOO_Maps_P` of 15:35, and no `_1_P` files.

| Test | What the log shows |
|---|---|
| Gloom Way | Arrival at (-67, 648), in the entry tunnel |
| Varastal | Arrival at (-764, 6673), at the door |
| Creatures: the Seducer in Darkfathom Cave | `1101478C` spawned as `BP_Seducer_C` from `OOO_Creatures_P` |
| Maps and items (12:33 to 12:58, second download) | User: "Seran loads fine, no crash jumping, Marsh Punk fine, Blue Glass, Light of Dawn, and other armor and weapon sets work fine and look right." |
