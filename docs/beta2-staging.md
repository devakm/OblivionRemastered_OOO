# beta2 staging state

State: 2026-12-27, branch `claude/beta2`. Runbook: [`release-process.md`](release-process.md).
Scope, user 2026-12-27: *"I want a fast release to fix more critical issues."* The release notes are in
[`release-highlights/beta2.md`](release-highlights/beta2.md).

## Staged in `release/`

| What | SHA-256, first 16 digits | Source and test |
|---|---|---|
| `Oscuro's_Oblivion_Overhaul.esp` | `c72750993ef58b61` | Live plugin of 2026-12-27 21:53. Its description says beta2. Against beta1.1: no record added or removed, 99 changed, and the file header |
| RAX `main.dll` | `c605646e642fe23f` | RAX `main`, build `eeeda59`, CLICKFIX-T1 passed |
| 18 map containers | MapClone `ooo_release_handoff.json` | Copied with `--without NORTH-T2`: each one is a build that the user tested. `L_BrokenToothCaveXX_Map` is the same as in beta1.1 |
| `_BOOK.json`, `_CREA.json` | in git | Anvil notices and Blood Golem, on `main` since 2026-12-26 |

The 99 records: 68 placed objects, 11 scripts, 6 records of Cirion's Helmet, 14 bone arrows. MapClone's guide counts 90,
because it leaves out nine objects of `OOO_LeftoverFix.esp` where only the flag "Initially Disabled" changed.
The helmet and the arrows are the user's own edit in the plugin (user, 2026-12-28). The notes have a section on them.

The files from before (beta1.1) are in `work/beta1.1_before_beta2/` (not in git).

## Before the pak sets

1. **NORTH-T2, Yeleri.** The user passed the 15 other maps. The installed Yeleri test pack has no
   `L_Yele_Map_1_P.pak`, so the game does not load it and shows the Yeleri of beta1. Copy that file from MapClone `dist/`,
   and remove the three `L_Yele_Map` files without `_1_P`. Then test. After the pass, MapClone sets `passed` in its JSON.
   Then run its script again, this time without `--without`. It replaces ten containers.
   The line "Local map" in the notes counts 12 dungeons and is right only after this step. Without it, the number is 2.
2. **NLTEXT-T1.** The messages without `[NL]` are in the staged plugin and not tested in game. Quick test in MapClone
   `docs/open-test-asks.md`, number 30. All 21 text keys have a sentence in `release/`.

## Not in beta2, unless the user says so

| What | Why |
|---|---|
| `OOO_BUR_compatibility.esp` (Balanced Unleveled Rewards) | New optional patch, not tested in game. The installed copy (`3bffb40b2d7fcc55`) differs from ItemClone `dist/` (`770dc70e54ed0f52`) in 33 records. `gather_live.py` does not know it: it needs a line in `REDIRECTS` |
| Script effect icons: RAX `main.dll` build `55dfd55` (`15d340abf83becae`) and `Data/EffectIcons/Oscuro's_Oblivion_Overhaul.ini` (`52a090ab7d8bbaf5`) | Verified in game on 2026-12-28, after the scope of beta2 was set. OOO's script effects show their own icon, not the script icon. The two files belong together. **Careful:** both are installed, so `gather_live.py --apply` without `--only` stages this RAX, and also the icon file when ItemClone's branch `script-effect-names` is in its `main`. If they go in: replace the RAX row above, add a line to the notes, and add the file to `README.md` (RAX table: eight fixes, "Script effect icons"), `overview.md`, `dependencies.md` (folder tree) and `installation.md` (uninstall) |
| Seducer with glowing tattoos, with tattered wings | Not tested in game, see SpawnClone `docs/creatures.toml` |
| The lost glows of OOO | User: after beta2. MapClone `investigations/custom-lights/README.md`, section 8 |
| `EboronMaterials` of ItemClone `dist/` (2026-11-02) | Newer than the staged one (2026-10-24), which beta1 shipped too, and of the same size. ItemClone's `builds.jsonl`, its commits of those days and its handoffs do not name this build |

All other item and creature containers are equal to `dist/` of their project.

## After that

1. `py -3 scripts/build_pakset.py`, the full command, then the `--pakset` check of MapClone's guide.
2. `release.py beta2 --test-archive` and the install test. The user removes the nine `_1_P` files first.
3. Texts that still say beta1 or beta1.1: README, `installation.md`, `changelog.md`, `nexus/`, the website.
4. `release.py beta2`, then publish on the user's word.
