# Handoff: beta1 release staging, 2026-12-23

> **Closed. beta1 is released** (2026-12-25) and so is beta1.1 (2026-12-26). Start with
> [beta1-release-record.md](beta1-release-record.md). This file is history.

The state on 2026-12-23, before the release. Read `docs/release-process.md` (the runbook) next. Beta1 is not released: no tag, no archive.
OOO = this repo. The user deploys and tests in game; you never write to the game install.

## 0. Update, 2026-12-23, second session (it replaces sections 2 and 3 where they differ)

- **Gathered:** the 19 newer files. The planner lists nothing newer in the install.
- **Logging (step 2): done.** Begone script v1.6.0 is staged from MapClone (`61fc29ae7c996112`; the installed copy is
  still v1.5.0, so the planner shows it as `stale-mtime`, which is right). MapClone's `light` and `heavy`
  sets replace the three RAX files in the options folder (user, 2026-12-23), under `alpha92_test_optional/logging/`,
  with `READ-FIRST-logging-warning.txt` (all untracked until `release.py` commits them). The warning is in the README,
  `docs/installation.md`, `docs/dependencies.md`, `docs/overview.md`, the highlights and the website.
- **Pak sets (step 5): built again** after the gather, all gates pass (`work/pakset_build_20261223.txt`). The merge first
  stopped on `BP_OOOGrassExclusion`, which the Marsh-Punk and Melus grave paks both carry, byte-identical. It now keeps
  such an asset once (`481891d`). Never tested in game. Build again if `SeranCampExterior_P` changes.
- **SyncMap (step 4): waits for the user at gate 1.** `work/beta1_syncmap_gate1_20261223.txt` shows each row that the sync
  changes: `00DEA6` on in the standard file, the four Seducer rows off in the Deluxe file. After it the two files are
  identical: the source has no Deluxe model row left (alpha93 had 72 swaps). `release.py` stops until this is done, also
  for `--test-archive`.
- **Notes (step 7): done.** The highlights are level with the website, corrected in both: the seven goblin shields have no
  icons of their own (all use the leather shield icon), Ancient Mithril has dragon eyes on the battle axe too, no Deluxe
  SyncMap swap, and the Giant Wolf name (it was "o").
- **Website:** checked page by page against the staged files. Corrections are on devnull `beta1-pages` (`0f5ba4f`,
  `bd32924`, `16db6a7`), not merged, not pushed. Its text "no SyncMap swap" is true only after the SyncMap sync. The `TODO-BETA1` placeholders wait for `release.py`. After the release also add the Spawn Danger data.
- **Still the user's:** SERAN-PEN-T2, ROCKDOUBLE-T1, SyncMap gate 1, then the test download.

## 1. Merges: all local, nothing pushed

User, 2026-12-23: "make sure everything is merged but not pushed". Every push still needs the user's word.

| Repo | Merged into local `main` | Merge commit | Commits not pushed |
|---|---|---|---|
| OOO | `staging/beta1` | the merge that brings in this file | 28 |
| MapClone | `claude/beta1-orchestration` | `5a5b2d85` | 213 |
| devnull (website) | `beta1-pages` | `d6a9f76` | 66 |
| ItemClone | `syncmap-stat-00dea6` | `23e02d4` | 3 |
| RAX | `claude/pairing-crash-cehdoor` (`claude/equipfix-valen` was already in, `87a49b9`) | `4e83842` | 2 |
| CrashTools | `claude/pairing-crash-cehdoor` | `117d198` | 2 |
| knowledge | nothing open | | 0 |

- **The checkouts still sit on their branches.** Only `main` moved. Continue on the branch, then merge again.
- **Pushing devnull `main` publishes the website.** Its placeholders are not filled yet (section 3, step 9).
- **Not merged, on purpose:** SpawnClone `claude/seducer-armor-thumb` (the Seducer is in work and not in beta1), RAX `streamwatch-loadhook` (November, conflicts), OOO `variants/alpha32nex` (a variant branch).

## 2. State

- **Staged in `release/`:** everything installed up to 2026-12-22 16:25. The text edits there are uncommitted until `release.py`, as the runbook says. Do not stash or `commit -a`.
- **Newer in the install, not staged:** 19 files (dry run 2026-12-23): the OOO plugin, `MarshPunkCampExterior_P`, and eight dungeon maps with the new NPC navigation (Blood Clot, Broken Tooth, Deep Cover, Dostares, Drowned Hopes, Gloom Way, Narind, Red Gill).
- **Pak sets:** `build_pakset.py` makes `OOO_Maps_P`, `OOO_Items_P` and `OOO_Creatures_P` in about a minute, and `release.py` packs them. All file checks passed on 2026-12-22. **Never tested in game.** They are out of date after the next gather.
- **RAX:** the staged DLL is build `0661ba4` (SHA-256 `b2caa54d45271096`). RAX `main` has the same code, so no new build is needed.
- **Dungeon navigation:** complete and confirmed in game (MapClone INAV-T1 to T4, 2026-12-22).

## 3. Next steps, in order

1. **Two MapClone tests are open**, in its `docs/open-test-asks.md`:
   - SERAN-PEN-T2: prisoners stand outside the Seran pen when the player walks there from Marsh-Punk. MapClone marks it "fix before the release". The new `SeranCampExterior_P` (`1c20daa51263d63d`) is built, not installed.
   - ROCKDOUBLE-T1: do OOO's moved rocks show twice?
2. **Logging rules from MapClone:** its `ue4ss_mods/diagnostics/README.md`, section 2. User, 2026-12-22: "we need to make sure all the heavy logging is turned off in RAX and Begone by default and we give clear warnings for anyone who needs to enable them that they may encounter more frequent crashes while logging is enabled." To do here:
   - Ship Begone script v1.6.0. The staged and the installed copies are both older.
   - Put the light and heavy sets in the options folder, or keep the present three RAX files with the warning beside them.
   - Put the warning in the README and `docs/installation.md`, and correct the README's Begone defaults (from v1.6.0 a spell cast logs nothing without a settings file).
3. **Last gather:** `gather_live.py --tag beta1`, then `--apply`.
4. **SyncMap, three gates with the user's review at each.** Gate 1 waits for the user: `work/beta1_syncmap_diffshow_20261222.txt`. The standard file lacks row `00DEA6` (the joined tent roof), and the Deluxe file has the four Seducer rows on. The source INI is right, so `sync-content` corrects both. Do not run it before the user says so.
5. **Pak sets:** `py -3 scripts/build_pakset.py`.
6. **Test download:** `release.py beta1 --test-archive` writes `dist/beta1-test.7z` with no commit or tag. The user installs it the way a player does (old paks deleted, no JSON file in `Mods\RAX\`) and tests in game. Check the RAX start lines that the README lists.
7. **Release notes:** `docs/release-highlights/beta1.md` is behind the website. The beta1 section of devnull `docs/OOO/OBR/changelog.html` is the checked text (each line compared with alpha93). Missing here: the "main changes" list, the two base-game bugs by name (interior doors that a mod adds, clothing and armor), the dungeon navigation, the low fires in Blood Clot Cave (delete that known issue), and the hidden Shadowscale quest.
8. **Release:** `release.py` commits and tags on `main`. Switch this checkout to `main` first. The staged edits carry over, because no committed `release/` file differs between the two branches.
9. **Publish**, only on the user's word: push, GitHub release, then the website placeholders (`TODO-BETA1` in devnull: tag, date, sizes, counts, file lists) and its push.

## 4. Rulings to keep

In `CLAUDE.md`, Constraints, with the user's words: three pak sets; the RAX slot fix stays on; the `[RAX][LVSP]` log lines stay on; debug settings ship only in the options folder. Also:
- The Seducer is not in beta1.
- The user approved the upgrade advice (delete the old paks, start a new game to see every fix). It is in the notes and `docs/installation.md`.
- Release notes and website say the same thing. The website text wins.

## 5. Things to know

- `gather_live.py` warns that the SpawnClone creature tracker lacks six creatures and reads SpawnClone's registry instead. That is expected.
- Two tests in `tests/test_collect_repos.py` fail. They read the state of neighbouring repos and have nothing to do with the release.
- RAX `docs/actor-visual-issues.md` line 330 says that the slot fix "never fixed a Valen case". The user says that is wrong. Not corrected there yet; the shared lesson OB-11 is.
- `release.py` leaves every `.md` file out of the archive. A text for players in the options folder must be `.txt`.
- An old loose map pak in the mods folder can win over `OOO_Maps_P`. The archive has `old_pak_files.txt` for this.
- Website work goes to the session "devnull: beta1 OBR pages, add content since 12-05" (`local_adaa759e-1ddc-4753-b788-eac467871bc1`), which knows the pages.
- Two RAX worktrees are left (`X:\dev\RAX-wt-equipfix-valen`, merged, and `X:\dev\RAX-wt-pairlog-54c682d`). This session did not make them, so they are untouched.
- No retrospective was written with this handoff.
