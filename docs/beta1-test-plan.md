# Beta1 test plan

> **Closed. beta1 is released** (2026-12-25) and so is beta1.1 (2026-12-26). Start with
> [beta1-release-record.md](beta1-release-record.md). All tests passed before the release.

Last update: 2026-12-24, 23:40. A new test is added only when the user agrees to it.

## Open

Nothing. Every agreed in-game test has passed.

## Passed

User, 2026-12-24, about 22:37: "I already tested Varastal, Gloom Way, and  Darkfathom (Seducer)". The log of the run that started at 22:12 agrees. It ran with the
three merged sets, the rebuilt `OOO_Maps_P` of 15:35, and no `_1_P` files.

| Test | Result |
|---|---|
| Clean run, 23:03 to 23:20, without the RAX `.json` files, `Begone` and `OOO_REFRFix` | User: "Clean run done, check the log". The log has every start line that the README lists, with `slot fix on`, `torso fix on (default, no Mods/RAX/equipwatch.json)` and `native body-slot hooks: ok`. All debug logs off, no new debug files, no error, a normal exit, no new crash folder. What the user did in it: next row. Installed: the third build. Copy: `work/beta1_test_2026-12-24/run5_clean/` |
| Gloom Way | Arrival at (-67, 648), in the entry tunnel |
| Varastal | Arrival at (-764, 6673), at the door |
| The original equip case, in the clean run: Strid River Camp, a Blood Golem placed while the Bosmer slept, then the Valen guards at Rosulas | User: "The Bosmer woke up, equipped their armor correctly, fought the Blood Golem, killed it, and went back to bed. I then rode to Rosulas and fought the Valen guards there. This means we have seen a wide collection of OOO-added armor, NPCs, camps, and dungeons now without issue." Log: the rangers from 23:07, the golem at 23:09:53, the Valen from 23:14. RAX's fixes were on and wrote no `re-sent` line, so every slot came out right without a correction this time |
| Extra checks by the user: Arctic Wolves' camp, Smoke Hole, Cehani | User: "I also loaded my Arctic Wolves test save and observed the guards on patrol around the camp, watched Vyka return to the camp and go straight to her alchemy workstation to eat dinner. Then I loaded a test save from Smike Hole camp, watched the Bosmer sleeping there, walked to Cehani, entered and watched the Valen NPCs open the gate on their own to chase me." |
| Blood Clot, inner door from the second zone to the first | User, 2026-12-24: "Blood Clot inner door works fine." |
| Creatures: the Seducer in Darkfathom Cave | `1101478C` spawned as `BP_Seducer_C` from `OOO_Creatures_P` |
| Maps and items (12:33 to 12:58, second download) | User: "Seran loads fine, no crash jumping, Marsh Punk fine, Blue Glass, Light of Dawn, and other armor and weapon sets work fine and look right." |
