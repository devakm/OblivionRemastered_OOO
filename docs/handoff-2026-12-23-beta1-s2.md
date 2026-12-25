# Handoff: beta1 release, 2026-12-23, 09:10 (second orchestrator session)

Start here. It replaces `docs/handoff-2026-12-23-beta1.md`; read that one only for history. Then read
`docs/release-process.md` (the runbook).

- **Beta1 is not released:** no tag, no archive, not even a test archive.
- OOO = this repo (`X:\dev\OblivionRemastered_OOO`). OOORF = the mod. The user deploys and tests in game; you never write
  to the game install.
- **One thing holds the release:** the incoming Seran and Deep Cover work from MapClone (section 3).

## 1. Where everything stands

| Part | State |
|---|---|
| **The release** | **Built on this PC on 2026-12-24 at 23:52, nothing pushed or published.** User: "fix the texts, merge, and build the final beta1." Commit `06e2a8e`, tag `beta1` (local `main`), `dist/beta1.7z`: 1,423,627,598 bytes, 64 files, SHA-256 `14367685ea16a95416b48adb9f4d2ed079d3b42b300fd8ab199ef1a377e94292`. All 64 files are byte for byte those of the third test download that passed in game. Notes: `docs/per-release/beta1.md` (98,801 characters, under GitHub's limit of 125,000). Left: the website's date placeholders, then publishing on the user's word (section 7, step 8) |
| Installed files gathered into `release/` | Done 2026-12-24 03:40, with the Seducer; the final main plugin and `OOO_NoSeducers.esp` at 10:20 (section 9). A re-check finds nothing to add or update |
| SyncMap, two variants | **Done** 2026-12-24, the four Seducer rows are on, no drift (section 4) |
| Pak sets `OOO_Maps_P`, `OOO_Items_P`, `OOO_Creatures_P` | Built 2026-12-24 from the full gather: Maps 49 containers, Items 94, Creatures 14 with the Seducer. All file checks pass. **The first build failed in game (2026-12-24 10:42); rebuilt at 11:03 with the fix `7549439`. Maps and items passed in game on 2026-12-24 (12:33 to 12:58); creatures (the Seducer) passed at 22:22.** Rebuilt at 15:35 with the fixed Gloom Way: only `OOO_Maps_P` changed, by one chunk. Out of date as soon as a pak file is gathered |
| Logging defaults and instructions | Done (section 5) |
| Release highlights `docs/release-highlights/beta1.md` | Level with the website |
| Website (devnull `beta1-pages`) | Complete except the placeholders and the incoming work (section 6) |
| **Open in-game tests** | **`docs/beta1-test-plan.md`** (user, 2026-12-24: "where is your test plan?"). **Nothing open: all agreed tests passed on 2026-12-24.** The clean run without debug files (23:03 to 23:20) has a clean log, and in it the user repeated the original equip case at Strid River Camp (sleeping Bosmer, a Blood Golem): armor correct. The user's judgement: "we have seen a wide collection of OOO-added armor, NPCs, camps, and dungeons now without issue." Blood Clot (user: "Blood Clot inner door works fine."), Gloom Way, Varastal and the Seducer passed with the third build (user, 22:37: "I already tested Varastal, Gloom Way, and  Darkfathom (Seducer)"; the log agrees). C-OOO-001 and C-OOO-002 are promoted to lesson OB-56. The first version had invented test cases; user: "Why are you inventing new issues to test?" Add a test only on the user's yes (WF-26). Keep it up to date with each result |
| Test download | **Third build 2026-12-24 15:38, the current one:** `dist/beta1-test.7z`, 1,423,627,611 bytes, SHA-256 `8cdf05c5393b8fed...`, 64 files. The only content change is the fixed Gloom Way in `OOO_Maps_P`. Its `OOO_Maps_P` is installed since the evening of 2026-12-24, and the three `L_GloomWayCaveXX_Map_1_P` test files are gone. **Second build 11:04,** now `work/beta1_test_2026-12-24/beta1-test_2nd_build_1104.7z`, 1,423,503,196 bytes, SHA-256 `bf1b5f71b06f9da4...`, 64 files, same checks as the first plus the container ID. **In-game test:** user: "Seran loads fine, no crash jumping, Marsh Punk fine, Blue Glass, Light of Dawn, and other armor and weapon sets work fine and look right." Open: creatures (the Seducer from `OOO_Creatures_P`), a run without the debug files, and a drop at the Gloom Way entrance (user: "when the first zone loads it dumps me down into a lower room below with a wine cask in it"; "Maybe unrelated to the packing"), see the Gloom Way entry in section 9. **First build 10:25** (user: "Build it"), SHA-256 `d4c97751ef66c766...`, now `work/beta1_test_2026-12-24/beta1-test_FAILED_wrong_container_id.7z`. Checked: every file equals `release/` or its checked pak set, `7z t` passes. None of the 33 other mods installed here shares an asset with the sets. **In-game test failed** (user, 10:47: "looked fine when I first loaded but as soon as I went to Seran things went off the rails. At Seran camp whole world is covered in snow [...] and when I jumped out of the fence the game crashed"). The installed files were equal to the archive. Evidence: `work/beta1_test_2026-12-24/` (UE4SS.log, crash folder, screenshot). **Cause, for the crash and very probably for the white ground:** the header chunk of each merged set was stored under another container ID than the one in its `.utoc`. The game then finds no header, loads replaced Tamriel cells with the base game's import list (wild pointer in the Marsh-Punk cell), and cannot find the 3,050 new packages. `build_pakset.py` now writes the ID that retoc writes, and gate (f) compares them. Load priority was checked and is not a cause. Reports: `crash/` and `snow/` in the evidence folder. For the test the user's old paks and debug files go to `work/beta1-test-old-paks/` for it |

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
- Leave alone: RAX `streamwatch-loadhook`, OOO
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

## 4. SyncMap: done

- **What it was:** the two SyncMap files in `release/` were behind the approved source. The user had approved both changes before:
  - `00DEA6`, the joined snow-tent roof: on in both files (user, 2026-12-19: "Approve both"; ItemClone `c97780b`);
  - `00126A`, `014789`, `01478B`, `01478C`, the Seducer: off in both files until 2026-12-24, because her files were not included (user,
    2026-11-29). Now her files are in and the rows are on in both files (section 9).
- **Run on 2026-12-23:** `sync-content`, `apply-swap` (nothing to flip), `diff-check`: no drift. The two files are byte-identical. The
  source has no Deluxe model row left (alpha93 had 72 swaps), so "no swap needed" on the website is now true.
- **After each later gather** run `diff-check`. No drift: go on. Drift: look which rows differ.
  - Rows that the user approved before (check ItemClone `sets/_syncmap/decisions.jsonl` and `scripts/syncmap_release_excludes.txt`): run
    `sync-content`, `apply-swap` and `diff-check` in one turn, and report it. Do not ask.
  - A row that the user has not seen: show it and ask.
- The planner lists the Deluxe file as `stale-mtime`, because the installed file has the `00DEA6` row in another place. The rows
  are the same; leave it.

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

**Steps 1 to 7 are done, except the date placeholders of the website. Step 8 is left.** The commands are in `docs/release-process.md`, "Phase 3 - publish". Do not run `release.py beta1` again: the tag exists. Commits after the tag sit on branch `docs/beta1-built`, so local `main` is exactly the release. **The final notes are on that branch, not in the tag** (`ed20421`: the 149 creatures paragraph; user, 2026-12-25: "add the 149 creatures text to the release notes"). The user then reworded the opening of the main changes, and the notes now name all three new RAX fixes: torso, slot, pairing (user: "You left out two of the three new RAX game fixes."). Edit the highlights file and the built notes together. Merge it into `main` before the push, and give `gh release create` that notes file. The website has the same words (devnull `beta1-pages` `60edac4`).

1. Gather the Seran pen fix: `gather_live.py --tag beta1`, read it, then `--apply`. Check the Begone hash (section 5).
2. Watch for 3b. When the user confirms it: gather, check the plugin, change the texts (3c).
3. After the last gather: `py -3 scripts/sync_syncmap.py diff-check`. On "no drift" go on (section 4).
4. `py -3 scripts/build_pakset.py` (about a minute, all sets).
5. `release.py beta1 --test-archive` writes `dist/beta1-test.7z`. The user installs it as a player does: old paks deleted, no JSON file
   in `Mods\RAX\`. Check the RAX start lines that the README lists. This is the first in-game test of the pak sets
   (candidates C-OOO-001 and C-OOO-002 in the knowledge register: record the result there).
   **Light of Dawn: test only with the four Test versions**, `00DE98` to `00DE9B` (`player.additem 1100DE98 1` and so on in the user's load order). Scripts replace
   every other version with the one for the current quest progress. User, 2026-12-24: "Light of Dawn automatically replaces itself with the correct progress version
   so your test won't work. We need to use a test version that isn't tracked by scripts" and "The Test versions are how I tested it during development". Measured: the
   four have no script and no record refers to them; they use the four models `LightOfDawn0Sword`, `ASword`, `BSword` and `Sword`.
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
settings only in the options folder; heavy logging off by default with a warning. Also: the upgrade
advice (delete the old paks, start a new game) is approved; website and release notes say the same and the website text wins.

**Changed on 2026-12-24: the Seducer IS in beta1, always with her bikini on.** This replaces every line above that says she is not.
User, 2026-12-24 01:03, to the SpawnClone session s52 (read in its transcript): "The add-on works and shows the bikini, which is cool.
We can pack this option with the distribution files for beta1 [...] Anyway, all I really want right now is for OOO to gather the
current Seducer along with her bikini." Not in beta1: the tattered wings and the glowing tattoos.

- **One pak, bikini built in.** User, 2026-12-24 01:07, to s52: "The bikini has to be on by default or we will get rated as an adult mod", then:
  "so it gets packed into the main creature archive". So `SeducerCreature` goes into `OOO_Creatures_P`. No add-on, no options folder.
- **Never gather build 12** (`SeducerCreature.ucas` `1c977f2ce16181b0`): alone it shows her without the bikini. Never gather
  `SeducerCreature_Bikini_P` (withdrawn). The build for beta1 is **12b**: `SeducerCreature` `.ucas` `3c8be114b63b2f7b`, `.utoc`
  `cddbba09335774b8`. Check the hash before each copy: the planner takes what is installed.
- **Nothing in the release may show or offer her without the bikini:** no file, no picture, no line of text.
- **Her spawns.** The plugin staged before, `e63d5420e7e2931a`, did not refer to her four creatures. The patch: SpawnClone
  `dist/OOO_SeducerSpawnLists.esp` `b7401c624a1f4674`, 28 spawn lists. Checked here against the staged plugin: her list goes into 27 lists, the only
  entries removed are two for the empty NPC list, and no NPC Seducer can be reached. **Merged by the user on 2026-12-24 (03:05):** the installed
  plugin is `2527a71553a0abae`. Against the staged one only the 28 lists differ (measured). Five differ from the patch, by the user's merge: four `LL1Daedra` lists
  have one level 14 entry where the patch has two, and `MS48RespawningCreatureLvl100` has her at level 7, not 8. `OOO_NoSeducers.esp` `7964ec477f650ce3` equals
  the merged lists without her (28 of 28), so it is final. User: "noSeducers plugin is verified". Record: SpawnClone `docs/recon/seducer-spawn-lists.md`.
- **Staged on 2026-12-24 at 03:40.** User: "Re-gather and include the Seducer". In `release/`: build 12b, the merged plugin `2527a71553a0abae`, and
  `OptionalPatches/OOO_NoSeducers.esp` `7964ec477f650ce3`. Measured again on the staged files: 28 records changed, all of them creature lists that hold her;
  no list holds an NPC Seducer; the optional plugin covers all 28. Her pak is in `OOO_Creatures_P`. The plugin from before is kept as
  `work/OOO_plugin_before_seducer_e63d5420.esp`.
- **Both plugin files staged again on 2026-12-24 at 10:20.** User, 10:19, to s52: "Yes, stage them" (read in its transcript). Why: user, 09:45, to
  s85 (read in its transcript): "This got me to take a closer look at the daedra lists. I fixed some errors in your patch. Recalculate." The installed
  plugin is now `14ee776d99be4e66` (09:50): 11 creature lists differ from `2527a71553a0abae`, nothing else (measured). 25 lists hold her, none holds an NPC
  Seducer. The add-on that goes with it is the user's own version, `cef51dbb76dcde73` (author "devakm"; user, 10:12, to s52: "I made changes to
  NoSeducers to remove your script name as the author"). It is installed and equal to the installed lists without her, 25 of 25 (measured). The old add-on
  `7964ec477f650ce3` would undo the user's changes in 6 lists, so the two files are always staged together. Measured
  after staging: both equal the installed files, no SyncMap drift, pak sets current, `work/pakset/install/` made again. The files from before are kept as
  `work/OOO_plugin_before_daedra_fixes_2527a715.esp` and `work/OOO_NoSeducers_before_daedra_fixes_7964ec47.esp`.
- **Seen in game on 2026-12-24:** she appears in Darkfathom Cave from the normal spawn lists, with her bikini on (build 12b, plugin `14ee776d99be4e66`). s52
  asked for both, the user answered "Yes, both" (10:12). The two runs before (08:52, no Seducer) were with the older lists. This was with her own loose
  pak, so `OOO_Creatures_P` is still untested.
- **Gloom Way entrance, found on 2026-12-24.** The outside door puts the player in the room below the entry tunnel. A navmesh fault in `L_GloomWayCaveXX_Map`, a regression against
  alpha93, not the packing and not OOO_REFRFix. Everything (measurements, cause, open points, fix, tests, the rocks outside) is in **`docs/gloomway-entrance-2026-12-24.md`**. **Fixed and
  confirmed the same day.** User: "Gloom Way works now, stage it and rebuild OOO_Maps_P. The maps agent suggested you should get the files from the dist folder since they are not
  renamed." Staged from MapClone's `dist/` (`.ucas` `517087a86192cde0`, equal to the tested `_1_P` files), sets rebuilt, new test download. The user also tested Varastal: "it works
  fine (there is no room below it)". Blood Clot z2 to z1 (`0A016ECD`): "works fine".
- **SyncMap:** `00126A`, `014789`, `01478B` and `01478C` are out of `scripts/syncmap_release_excludes.txt` and on in both files. No other row changed.
- **How her pak got past the planner:** SpawnClone's tracker had her as `in_progress` until its merge `b136820` (now "released"), so the first copy used `--creature-tracker` with a copy of
  the tracker that has only her readiness changed (`work/beta1_creature_tracker_with_seducer.json`). A plain run now follows her pak like the others.
- **Only the creature, not the NPC version.** User, 2026-12-24 01:06, to s52: "We need to be careful to leave out the NPC version of the Seducer,
  which we have not built yet." The plugin has 12 NPC records (`OOOSeducerFemale1` to `5D`, `06EA67` to `06EA72`). No list, placement, quest, script or
  spell refers to them (measured). Their 12 SyncMap rows (bandit forms) and names are the same as in alpha93: leave them. Never match by the word "Seducer" alone.
- **Tracker:** it lists one pak for her, `SeducerCreature`, and marks her ready only after the user saw build 12b in game.
- **`OOO_NoSeducers.esp`, for players who do not want to meet her.** User, 2026-12-24 01:06, to s52 (read in its transcript): "After we add
  the Seducer back into the spawn lists, we'll need to make an optional addon OOO_NoSeducers.esp for those who don't want to encounter her."
  - Place: `Data/OptionalPatches/`, like the four other optional plugins. It is off until the player moves it up into `Data/`.
  - Order: s85's spawn list patch, the user's merge, then the final file from the merged plugin. Do not gather an earlier version. s85 sends the hash and
    the text for players.
  - `gather_live.py` needs a REDIRECTS row for it (live `Data/` to `OptionalPatches/`). Texts to change: README, `docs/installation.md`,
    `docs/overview.md`, highlights, and the same website pages.
  - The four present optional plugins change no spawn list (measured), so they do not clash with it or with her lists.

**Also decided on 2026-12-24 (user, in the orchestrator session):**

- **OOO_REFRFix gets a log switch, off by default** ("yes"). Built: v2.55.0, MapClone `c7dc27dc`, `main.lua` `5d4360ca002a3fb0`, `tests.lua`
  `4fba25563e235124`. Reviewed here: only logging and settings changed. Waits for the in-game test REFRLOG-T1. When it passes: gather it, copy the
  `light` and `heavy` sets again from MapClone `ue4ss_mods/diagnostics/` (each has a new `OOO_REFRFix/settings.json`), and add the switch to the README, the docs, the
  warning text file and the website.
- **Light of Dawn v27 and the corrected Blue Glass:** the user installs them from ItemClone `dist/` and looks at them. Expected `.ucas`: `LightOfDawnMaterials`
  `bead077fc8df7a3f`, `LightOfDawnAMaterials` `88646c47476c9f08`, `LightOfDawnBMaterials` `a9e47b6897f96d1b`, `BlueGlassMaterials` `553bdaea8227a020`.

## 10. Good to know

- The planner's normal output now: 4 `stale-mtime` (Deluxe SyncMap, Begone config, Begone script, `OOO_REFRFix` deltas), 8 `no-source` (the logging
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
- SyncMap: done. After the last gather run diff-check. Ask me only about rows I have not approved before.
- Nothing is pushed or published without my word.

Start with the project-knowledge skill (Orient) and list the rules in force. Then report: what is staged, what is incoming,
what waits for me, and the next step.
```
