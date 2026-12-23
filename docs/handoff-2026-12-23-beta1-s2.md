# Handoff: beta1 release, 2026-12-23, 09:10 (second orchestrator session)

Start here. It replaces `docs/handoff-2026-12-23-beta1.md`; read that one only for history. Then read
`docs/release-process.md` (the runbook).

- **Beta1 is not released:** no tag, no archive, not even a test archive.
- OOO = this repo (`X:\dev\OblivionRemastered_OOO`). OOORF = the mod. The user deploys and tests in game; you never write
  to the game install.
- **Two things hold the release:** the user's review of the SyncMap (section 4) and the incoming Seran and Deep Cover
  work from MapClone (section 3).

## 1. Where everything stands

| Part | State |
|---|---|
| Installed files gathered into `release/` | Done up to 2026-12-23 01:40. **One newer file set since then:** `SeranCampExterior_P` (section 3) |
| SyncMap, two variants | **Gate 1 waits for the user** (section 4) |
| Pak sets `OOO_Maps_P`, `OOO_Items_P`, `OOO_Creatures_P` | Built 2026-12-23 01:44, all file checks pass. **Never tested in game.** Out of date as soon as a map file is gathered |
| Logging defaults and instructions | Done (section 5) |
| Release highlights `docs/release-highlights/beta1.md` | Level with the website |
| Website (devnull `beta1-pages`) | Complete except the placeholders and the incoming work (section 6) |
| Test download | Not built. `release.py` stops until the SyncMap is done |

## 2. Branches: merged into local `main`, nothing pushed

| Repo | Branch with the newest work | Not in local `main` | Local `main` not pushed |
|---|---|---|---|
| OOO | `staging/beta1` | nothing: merged with this file | 38 commits |
| devnull | `beta1-pages`, `16db6a7` | nothing: merged | 70 commits |
| MapClone | `claude/beta1-orchestration` | 8 commits, work goes on there | 213 commits |
| ItemClone, RAX | nothing open for beta1 | 0 | 3 and 2 commits |
| knowledge | nothing open | 0 | 0 (pushed) |

- **OOO `staging/beta1` and devnull `beta1-pages` are merged into local `main`** (user, 2026-12-23: "Resolve the diffs and merge
  both"). There were no conflicts. The checkouts still sit on their branches: continue there, then merge again when the user
  approves. The user's wish for beta1 (2026-12-23): "make sure everything is merged but not pushed".
- **A push of devnull `main` publishes the website.** Not before the release exists and the placeholders are filled.
- Leave alone: SpawnClone `claude/seducer-armor-thumb` (the Seducer is not in beta1), RAX `streamwatch-loadhook`, OOO
  `variants/alpha32nex`.
- `release/` edits are uncommitted on purpose. `release.py` commits them. No `git stash`, no `git commit -a`, no `git clean`.
  Untracked and wanted there: `alpha92_test_optional/logging/` and `alpha92_test_optional/READ-FIRST-logging-warning.txt`.
  Deleted on purpose: the three RAX JSON files in `alpha92_test_optional/.../Mods/RAX/`.

## 3. Incoming from MapClone

Source of truth: MapClone `docs/handoff-2026-12-23-deepcover-entrance.md`, `docs/test-locations.md` (rows SERAN-*), and
`git log` after `2c8c81be`. The session "Deep Cover entrance build" (`local_1eb67ccb-7305-46de-93b2-3ca84e6c1292`) was at work on
it at 09:05. Do not edit MapClone files and do not start a second session on this work.

### 3a. Seran: the prisoners stay in the pen. Confirmed, ready to gather

- User, 2026-12-23: "SERAN-PEN-T2 passed. No slaves outside the fence in either test."
- File: `SeranCampExterior_P`, `.ucas` `1c20daa51263d63d`. Installed and equal to MapClone `dist/`. The staged copy is the older
  `17591e394c379351`. `gather_live.py` lists it as 2 updated files.
- MapClone may build this pak again for the plants in 3b. A second gather does no harm.
- It is on no page and not in the highlights. **Before you write a line, find out if alpha93 had the fault.** If only a beta1
  build had it, it is not a fix for players and stays out of the notes.

### 3b. The freed prisoners' way into Deep Cover Cave. In work, not confirmed

- **Fault:** the freed prisoners leave the pen and reach the cave, but cannot get to the door `0A015C2A`. The remaster lost the
  ground that OOO shaped there. The user approved MapClone's plan on 2026-12-23: "I approve all 4 steps of your plan".
- **Which files can change:**

| File | What changes | State at 09:05 |
|---|---|---|
| `SeranLandscape_P` | The ground at the cave mouth is raised | Built 09:00 in MapClone `dist/`: `.ucas` `7579826e92ff26b8`. Installed and staged are both the older `41e40927ce5aed27` |
| `SeranCampExterior_P` | Plants on the changed ground, if any must move | Not built again yet |
| `OOOExteriorNavmesh_P` | New NPC navigation for that ground | In work. All copies are still `18d66d0252ab12bb` |
| `OOO_DeepCoverLandFix.esp` | TES4 ground of cell (43,-17) | Built 09:00. The release ships no separate patch plugin: it counts only when it is in `Oscuro's_Oblivion_Overhaul.esp` |

- **It is ready to stage only when** the user reports that the in-game test passed (MapClone calls it SERAN-FLEE-T3) and the
  files are installed. A built file in `dist/` is not enough.
- The planner knows the three paks already. It will not list the patch plugin. So check that the main plugin changed too, and ask
  the user if the ground record was merged into it (staged and installed plugin now: `55c7d097b7771cb7`).

### 3c. When 3b is confirmed: the texts to change

The website first, then the same words in the highlights.

- "The ground is also raised at the entrances of Cehani and Rosulas": add Deep Cover Cave. It is in the changelog, twice on the
  Overview, and in the highlights (`grep "Cehani and Rosulas"`).
- Changelog: the Seran Camp line or the dungeon entrances line, and "New NPC navigation across Tamriel" if it names places.
- Devlog: a dated entry with what the user saw.
- New Stuff: the Seran slave traders entry (it names the five Black Marsh Prisoners) and the Deep Cover Cave entry, if the
  rescue is worth a sentence there. Take quest facts from MapClone's record, not from memory.

### 3d. Still open, small

ROCKDOUBLE-T1: do three rocks that OOO moved show twice? Not tested. Steps: MapClone `docs/open-test-asks.md`, check 13.

## 4. SyncMap: gate 1 waits for the user

- Review file: `work/beta1_syncmap_gate1_20261223.txt`. All rows that change:
  - standard file: `00DEA6` (joined tent roof) turned on;
  - Deluxe file: `00126A`, `014789`, `01478B`, `01478C` (Seducer) turned off.
- After the sync the two files are identical. The source has no Deluxe model row left (alpha93 had 72 swaps). The website and the
  docs already say "no swap needed", which is true only after the sync.
- On the user's yes: `sync-content`, show the result (gate 2), `apply-swap`, show the result (gate 3). At each gate show the diff and
  stop. Do not run a step before the user says so.
- The user was asked twice and answered other things. Do not press; bring it up when it is the next step.
- Run it after the last gather. The gather copies the Deluxe file from the install, which has the Seducer rows on. If the planner
  stages that file again, run the gates again. `py -3 work/beta1_tools/sync_sim.py` shows the changes and writes nothing.

## 5. Logging: done, keep it so

- **Default install:** RAX with no JSON file, no Begone. All seven RAX fixes are on, every debug log is off. Checked in the code and
  in the folder that the download is made from.
- **Options folder** `alpha92_test_optional/`: MapClone's sets `logging/light/` and `logging/heavy/`, byte-identical to its
  `ue4ss_mods/diagnostics/`. User, 2026-12-23: "Swap the three RAX files for the light and heavy sets, and update the docs".
- **Begone** script v1.6.0 is staged (`61fc29ae7c996112`). The installed copy is v1.5.0 (`ba75d69f829ce761`). The planner shows it as
  `stale-mtime` and leaves it alone. After each gather check that the staged hash did not go back.
- The crash warning is in the README, the docs, the text file and on the website. Any new text about logs needs it too.
- Rows in `CLAUDE.md`, Constraints: "Debug settings ship only in the options folder", "Heavy logging off by default, with a warning".

## 6. Website

- **Who edits:** the session "devnull: beta1 OBR pages, add content since 12-05" (`local_adaa759e-1ddc-4753-b788-eac467871bc1`, idle). It
  knows the pages. Send it a complete list with the facts and the source of each, on `beta1-pages`, commit, no merge, no push.
  Then check its commit yourself.
- **Check:** `py -3 work/beta1_tools/site_audit.py` tests links, anchors, images and tags. Last result: no fault.
- **Placeholders:** `git grep -n TODO-BETA1 -- docs` in devnull.

| Page | Needs, after `release.py` |
|---|---|
| Home (`docs/index.html`) | tag, date |
| OBR index | tag, archive name, file count, size |
| Changelog | tag, four counts, SyncMap and plugin record lines, file lists |
| Devlog | month, date (two places), one line on the last test |
| Install | tag |
| Overview | file count, size |

- **Spawn Danger** still shows alpha93 as latest. Its data is made after the release (steps in devnull
  `docs/OOO/OBR/CONTRIBUTING.md`).
- **For the user to check:** the regions of the six new dungeon entries on New Stuff come mostly from UESP or from the nearest
  base-game places. Those entries have no picture and no loot.

## 7. Next steps, in order

1. Gather the Seran pen fix: `gather_live.py --tag beta1`, read it, then `--apply`. Check the Begone hash (section 5).
2. Watch for 3b. When the user confirms it: gather, check the plugin, change the texts (3c).
3. SyncMap gates (section 4), after the last gather.
4. `py -3 scripts/build_pakset.py` (about a minute, all sets).
5. `release.py beta1 --test-archive` writes `dist/beta1-test.7z`. The user installs it as a player does: old paks deleted, no JSON file
   in `Mods\RAX\`. Check the RAX start lines that the README lists. This is the first in-game test of the pak sets
   (candidates C-OOO-001 and C-OOO-002 in the knowledge register: record the result there).
6. Merge the newest branch work, switch this checkout to `main`, then `release.py beta1`. The staged edits carry over: no committed `release/` file
   differs between the branches.
7. Inspect the archive and the notes. Then fill the website placeholders.
8. Publish only on the user's word: push, GitHub release, website push, Spawn Danger data.

**Open question for the user, not asked yet:** does beta1 wait for the Deep Cover route? This handoff assumes yes.

## 8. What this session changed

- **Script:** `build_pakset.py` keeps an asset once when two containers of a set carry identical copies (`BP_OOOGrassExclusion` in the
  Marsh-Punk and Melus grave paks). A difference still stops the build. Three tests (`481891d`).
- **Texts corrected, website and docs:** the seven goblin shields all use the leather shield icon; Ancient Mithril dragon eyes are on
  the battle axe too; no Deluxe SyncMap swap; "v3.0.1-1164" without "or later"; the Giant Wolf name was "o"; all 17 dungeons are on
  New Stuff; the logging warning. `docs/overview.md` describes the three pak sets. "OOORS Full" is now "OOORF" in the player docs.
- **Knowledge:** trial lines for C-OOO-001 and C-OOO-002, merged and pushed.

## 9. Rulings that stand

In `CLAUDE.md`, Constraints, with the user's words: three pak sets; the RAX slot fix stays on; the `[RAX][LVSP]` lines stay on; debug
settings only in the options folder; heavy logging off by default with a warning. Also: the Seducer is not in beta1; the upgrade
advice (delete the old paks, start a new game) is approved; website and release notes say the same and the website text wins.

## 10. Good to know

- The planner's normal output now: 3 `stale-mtime` (Begone config, Begone script, `OOO_REFRFix` deltas), 8 `no-source` (the logging
  sets and the text file), and a warning about six creatures of the SpawnClone tracker.
- Two tests in `tests/test_collect_repos.py` fail. They read neighbouring repos and have nothing to do with the release.
- `release.py` leaves every `.md` file out of the archive. A text for players must be `.txt`.
- `OOO_REFRFix` (optional) has its own spell-cast log on when someone installs it. Begone writes a small basic log when installed. No
  setting turns that off.
- devnull `notes/devlog-beta1-draft.md` no longer matches the devlog page. The page is right.
- No retrospective was written with this handoff. OOO has never had one.

## 11. Prompt for the next orchestrator thread

Start it in `X:\dev\OblivionRemastered_OOO`, no worktree.

```text
You are the new orchestrator for the beta1 release of OOORF. Read
X:\dev\OblivionRemastered_OOO\docs\handoff-2026-12-23-beta1-s2.md first, then docs\release-process.md.

First job: check for new changes that are incoming and tell me what is ready.
1. Seran Camp: the prisoners stay in the pen (SERAN-PEN-T2). I confirmed it in game and it is installed. Gather it.
2. The freed slaves' route into Deep Cover Cave: MapClone is building it. Read MapClone's
   docs\handoff-2026-12-23-deepcover-entrance.md, docs\test-locations.md (rows SERAN-*) and its git log after 2c8c81be.
   Tell me which files are built, which are installed, and which I have confirmed in game.
3. Anything else that is newer in the install than in release\ (dry run of gather_live.py), and any new commits in
   MapClone, ItemClone, SpawnClone main and RAX that touch what beta1 ships.

Rules:
- Stage only what is installed and confirmed in game. Do not edit MapClone files or start a second session on its work.
- When a change is confirmed, bring the website and the release highlights up to date with the same words. Send website
  edits to the session "devnull: beta1 OBR pages, add content since 12-05" and check its commit.
- SyncMap: three gates. Show me the diff at each gate and wait for my answer.
- Nothing is pushed or published without my word.

Start with the project-knowledge skill (Orient) and list the rules in force. Then report: what is staged, what is incoming,
what waits for me, and the next step.
```
