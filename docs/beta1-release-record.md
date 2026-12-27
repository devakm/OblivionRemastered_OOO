# beta1 release record

How beta1 and beta1.1 were released, what went wrong, and what we changed because of it.
Closed on 2026-12-27. For the steps of the next release, use [`release-process.md`](release-process.md);
for the Nexus page, [`nexus/README.md`](nexus/README.md). All times are US Central.

## What is public

| Where | Published | File | Size, contents | SHA-256 |
|---|---|---|---|---|
| GitHub [`beta1`](https://github.com/devakm/OblivionRemastered_OOO/releases/tag/beta1), commit `06e2a8e` | 2026-12-25 01:11 | `beta1.7z` | 1,423,627,598 bytes, 64 files | `14367685ea16a95416b48adb9f4d2ed079d3b42b300fd8ab199ef1a377e94292` |
| GitHub [`beta1.1`](https://github.com/devakm/OblivionRemastered_OOO/releases/tag/beta1.1), commit `6632251`, **Latest** | 2026-12-26 08:09 | `beta1.1.7z` | 1,423,510,365 bytes, 47 files | `154ea67ddfe3b7b0b83d3908e23e9d220a51502ab71f279cdfc55f441a551f35` |
| the same release | the same | `beta1.1_debugging_tools.7z` | 49,223 bytes, 17 files | `087cc86974f29f00bbdae8cdd4869157acfb705d191f559649960e81fdfdba18` |
| [Nexus Mods, mod 5928](https://www.nexusmods.com/oblivionremastered/mods/5928), main file | 2026-12-25 11:31 | `OOORF_beta1.7z` | 1,423,322,341 bytes, 46 files | `5a2a4d1b2406b0ee4a974f788d9de53f59c2ee6d5afb52d34a741a74ed42fed6` |
| Nexus Mods, optional file | 2026-12-26 07:41 | `OOORF_beta1_debugging_tools_2.7z` | 49,218 bytes, 17 files | `ea55e7861b018f634d05ebdab3c947586314aa345b0c33e05ddd28f6571b3308` |

- **The game files are the same in all of them.** beta1.1 is beta1 without the 17 test files. The Nexus main file is beta1.1
  without the installer picture. So Nexus did not need a new main file for beta1.1.
- **Website:** <https://devakm.github.io/devnull/OOO/OBR/>. The beta1 pages went live after the release on 2026-12-25, the Spawn
  Danger data at 01:45, the texts written for Nexus at 16:05, and beta1.1 on 2026-12-26.
- **Release texts:** `per-release/beta1.md` and `per-release/beta1.1.md` equal the text on GitHub. They are newer than the copies
  inside the tags, because wording was corrected after the release.

## Timeline

| Date | What |
|---|---|
| 2026-10-31 | alpha93, the release before |
| 2026-11-08 to 12-22 | Gathers over several sessions. New ship-list sources: SpawnClone's creatures, camp ground paint, the NPC navmesh, extra map paks |
| 2026-12-05 | First merge of the loose paks. The retoc round trip failed, the raw chunk merge passed the file checks |
| 2026-12-22 | User: one pak set per group (maps, items, creatures). Heavy logging off by default, with a warning |
| 2026-12-23 | Last map work (Seran, Deep Cover, Narind, Yeleri). Release handed to a new orchestrator session |
| 2026-12-24 02:13 | Audit of the staged files. Two old item builds found and replaced |
| 2026-12-24 10:23 | First test download. It failed in game at 10:42, was corrected at 11:03, and passed for maps and items at 12:58 |
| 2026-12-24 15:35 | Gloom Way entrance fixed, `OOO_Maps_P` rebuilt, third test download |
| 2026-12-24 22:22 | The Seducer seen in game from `OOO_Creatures_P`. All three sets passed |
| 2026-12-24 23:20 | Clean run without any debug file. Log checked |
| 2026-12-24 23:50 | `release.py beta1`: commit, tag, archive. All 64 files equal the third test download |
| 2026-12-25 01:11 | User: "fixed your wording. commit and publish beta1". Push, GitHub release, website |
| 2026-12-25 11:31 | Nexus page published by the user |
| 2026-12-26 08:09 | beta1.1, because Mod Organizer 2 installed the test mods from the beta1 archive |
| 2026-12-26 17:26 | UE4SS v4.0.0 named as the second version that works, after the user's game test |

## How it was built

1. Gather from the live install with `gather_live.py`, repeated until the dry run listed nothing new.
2. Audit the staged files against the projects' own builds ([`beta1-audit-2026-12-24.md`](beta1-audit-2026-12-24.md)).
3. SyncMap gates, then `build_pakset.py`: 157 loose containers (49 maps, 94 items, 14 creatures; 3,941 chunks) into three sets.
4. `release.py beta1 --test-archive`, three times. The user installed each one as a player does and played it
   ([`beta1-test-plan.md`](beta1-test-plan.md)).
5. The user read and corrected the release notes, then `release.py beta1`, then the push and `gh release create`.
6. Website, Spawn Danger data, Nexus page, in this order.

## What went wrong, and what we changed

| What happened | Cause | What changed |
|---|---|---|
| First test download: snow over the whole world at Seran Camp, then a crash. Every file check had passed | The merged set's header carried another container ID than its `.utoc`. The game then mounts the set with an empty header and reports nothing | `build_pakset.py` checks the ID in three places (`7549439`). Lesson OB-56. File checks do not replace the game test |
| Light of Dawn v26 was staged, v27 was approved. Blue Glass was staged with five wrong names | `gather_live.py` compares with the live install only. A finished build that nobody installed is invisible to it | Audit stage in the runbook |
| Gloom Way: the entrance dropped the player into a room below | The new navmesh had no floor in the entry tunnel | Fixed in MapClone, tested beside the installed set as a small `_1_P` set ([record](gloomway-entrance-2026-12-24.md)) |
| The Light of Dawn test item changed by itself | Scripts replace every version with the one for the quest progress | Test only with `00DE98` to `00DE9B`. Check an item for scripts before it goes into a test |
| The test list grew without need. User: "Why are you inventing new issues to test?" | The session added cases after the plan was agreed | A test is added only when the user agrees |
| The user was asked three times about SyncMap rows already approved | The handoff listed the rows, not the approvals | Look up the approval first (ItemClone `decisions.jsonl`, `syncmap_release_excludes.txt`) |
| The notes left out two of the three new RAX fixes, and two lines were wrong after the release | Notes were not compared with the list of changes | Show the notes before the build. Corrections after the release: runbook, *Correcting the notes* |
| Mod Organizer 2 installed Begone and OOO_REFRFix from the beta1 archive | It takes every `ue4ss\Mods` folder in an archive | Test mods ship in an archive of their own (`dd8d966`), beta1.1 |
| Players had "UE4SS stable", where RAX does not load | It shows the same version number, v3.0.1, as "UE4SS new" | The install texts check the `Git SHA` line in `UE4SS.log` |
| Our docs listed Game Pass as supported | Nobody had tested it. The archive uses the Steam folder layout, and RAX uses fixed addresses of the Steam program | "Steam only" in the README, the docs, the website and the Nexus page |
| All pictures on the Nexus page broke after a paste | Two files with almost the same name, one with placeholders | One file, `nexus/page.bbcode`, always ready to paste |
| A strict JSON reader rejected the book texts | Raw tabs in two strings. MagicLoader accepts them | Tabs removed, `tests/test_release_json.py` added |

## Bug reports so far

| Report | Result |
|---|---|
| Crash at the Arcane University, lost mouse control (2026-12-26) | Gone after the player removed Begone and OOO_REFRFix. The user could not repeat either. Cause not proven: the player may have changed UE4SS at the same time |
| Water in Sideways Cave (the same report) | Base game water. Creatures behave normally there in the user's test |
| Crash at the second room of Barastas (2026-12-26) | The player reports that it is stable now. No log or dump seen, cause not proven. If it returns: UE4SS version, folders in `ue4ss\Mods`, `UE4SS.log`, newest `crash_*.dmp` |
| JSON error in the book texts, line 264 (2026-12-26) | Fixed on `main`, not in a download yet |
| Crash when entering Cehani (2026-12-27) | No details given. The user asked for the dependencies and a crash dump, and closed it on Nexus |

**First question for any new report:** the `Git SHA` and `[RAX] build` lines of `UE4SS.log`. `5e627997` is "UE4SS new",
`30afe5ff` is v4.0.0. If one of the two lines is missing, UE4SS is the wrong one.

## Fixed on `main`, waits for the next release

- The golem that vampires summon is named "Blood Golem", not "Flesh Golem" (`_CREA.json`).
- The Anvil notices: no raw tabs, "Countess Umbranox", and corrected spelling (`_BOOK.json`).

`git diff beta1.1 -- release/` shows both. Work that other projects finished after beta1 shows up in the next gather.

## Still open, blocks nothing

- **Crash at the end of a loading screen:** a known issue, older than beta1. MapClone counts clean runs with the corrected Lua mods
  (STREAMNULL-T1). No text may say that it is fixed.
- **Not tested:** beta1.1 installed with Mod Organizer 2 by us, and Begone on UE4SS v4.0.0.
- **Nexus page:** the permissions say that the author "has not specified" if the mod uses assets of others. Only the user can answer it.
  The main file shows version "1"; the page shows beta1.
- **Website:** drop the link on the Flame Atronach credit, or keep it. User, 2026-12-26: "maybe later".
- **Glass katanas on bandits:** no ordinary bandit can hold glass or daedric armor (0 of 264 records). But 88 of these records can draw
  from the list `OOOWeaponKatana100Leveled` (`01DA4F`), which has the Glass Katana and the Glass Dai-Katana from level 23. The user has
  not decided whether that is wanted. The Nexus page speaks of armor only, so its text is right either way.
- **`build_pakset.py`, gap in the last check:** `problems()`, which `release.py` asks before it packs, checks each set alone. It does not
  read the result of the cross gate (no chunk in two sets, none missing), and `--group` skips that gate. After a failed cross gate or a
  rebuild of one set, run the full `build_pakset.py --gates-only` and see "cross gate PASS" before `release.py`. beta1 passed it.

## Where the evidence is

- **In git:** `manifests/beta1.json`, `manifests/beta1.1.json`, `manifests/paksets/`, the co-files and `.records/` of each tag.
- **On this computer only** (`work/`, not in git): `beta1_test_2026-12-24/` (logs of the test runs), `beta1_audit/`, `spawn_danger_beta1/`,
  `nexus_page/`, and the main plugin before each late change (`OOO_plugin_before_*.esp`).
- **Older papers, closed:** [first handoff](handoff-2026-12-23-beta1.md), [second handoff](handoff-2026-12-23-beta1-s2.md) (its section 9 has
  the user's rulings on the Seducer), [audit](beta1-audit-2026-12-24.md), [test plan](beta1-test-plan.md),
  [Gloom Way](gloomway-entrance-2026-12-24.md).
- **Knowledge base:** lesson OB-56, candidates C-OOO-001 and C-OOO-002 (closed).
