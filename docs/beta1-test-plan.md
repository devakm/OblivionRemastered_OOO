# Beta1 test plan

Last update: 2026-12-24, 23:40. A new test is added only when the user agrees to it.

## Open

Nothing. Every agreed in-game test has passed.

## Passed

User, 2026-12-24, about 22:37: "I already tested Varastal, Gloom Way, and  Darkfathom (Seducer)". The log of the run that started at 22:12 agrees. It ran with the
three merged sets, the rebuilt `OOO_Maps_P` of 15:35, and no `_1_P` files.

| Test | Result |
|---|---|
| Clean run, 23:03 to 23:20, without the RAX `.json` files, `Begone` and `OOO_REFRFix` | User: "Clean run done, check the log". The log has every start line that the README lists, with `slot fix on`, `torso fix on (default, no Mods/RAX/equipwatch.json)` and `native body-slot hooks: ok`. All debug logs off, no new debug files, no error, a normal exit, no new crash folder. The slot fix checked the NPCs and had nothing to correct. No OOO dungeon was entered in this run. Installed: the third build. Copy: `work/beta1_test_2026-12-24/run5_clean/` |
| Gloom Way | Arrival at (-67, 648), in the entry tunnel |
| Varastal | Arrival at (-764, 6673), at the door |
| Blood Clot, inner door from the second zone to the first | User, 2026-12-24: "Blood Clot inner door works fine." |
| Creatures: the Seducer in Darkfathom Cave | `1101478C` spawned as `BP_Seducer_C` from `OOO_Creatures_P` |
| Maps and items (12:33 to 12:58, second download) | User: "Seran loads fine, no crash jumping, Marsh Punk fine, Blue Glass, Light of Dawn, and other armor and weapon sets work fine and look right." |
