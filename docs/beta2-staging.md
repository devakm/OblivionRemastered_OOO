# beta2 staging state

State: 2026-12-28, 12:45, branch `claude/beta2`. Runbook: [`release-process.md`](release-process.md).
Scope, user 2026-12-27: *"I want a fast release to fix more critical issues."* The release notes are in
[`release-highlights/beta2.md`](release-highlights/beta2.md).

## Staged in `release/`

| What | SHA-256, first 16 digits | Source and test |
|---|---|---|
| `Oscuro's_Oblivion_Overhaul.esp` | `bd7fb3a075fe9cfb` | Live plugin of 2026-12-28 12:01. Its description says beta2. Against beta1.1: no record added or removed, 310 changed, and the file header |
| RAX `main.dll` | `15d340abf83becae` | RAX `main`, build `55dfd55`: the console fix (CLICKFIX-T1 passed) and the script effect icons (`efficon`, verified in game 2026-12-28). User 2026-12-28: "Yes, in beta2" |
| `Data/EffectIcons/Oscuro's_Oblivion_Overhaul.ini` | `52a090ab7d8bbaf5` | New file, needed by `efficon`. From ItemClone's item tracker, table *Release data files*. Same as ItemClone `dist/EffectIcons/` |
| 18 map containers | MapClone `ooo_release_handoff.json` | All tests passed, the last one on 2026-12-28 (NORTH-T2, *"Yeleri map passed"*). Each file is equal to the tested build |
| `_BOOK.json`, `_CREA.json` | in git | Anvil notices and Blood Golem, on `main` since 2026-12-26 |
| `_SCPT.json` | in git | Menu choices of the weather shard and the grinder, NLTEXT-T2 and T2-v2 passed 2026-12-28. The plugin needs it |

The 310 records:

| Records | What |
|---|---|
| 68 placed objects, 11 scripts | MapClone fixes. Two of the scripts changed again for the menu choices (NLTEXT-T2) |
| 133 icons: 17 armor, 114 weapons, 2 arrows | ItemClone `OOO_LookalikeItems.esp`, *"All look right"* |
| 1 loot list `00041517` | Same plugin: Golden Saints get one-handed weapons only |
| 75 effect names: 55 spells, 16 enchantments, 4 potions | ItemClone `OOO_ScriptEffectNames.esp`. Each new name has its text in `release/` |
| 1 magic effect `BW08`, 1 weapon `BoundBow` | Bound dagger of the Priests of Order (tested), Bound Bow damage 20 as in UORP |
| 6 versions of Cirion's Helmet, 14 bone arrows | The user's own edit (user, 2026-12-28) |

The helmet has seven versions and all are equal now. One of them (`0009725A`) had these values before.

The files from before (beta1.1) are in `work/beta1.1_before_beta2/` (not in git). RAX build `eeeda59`, staged until
2026-12-28, is in `work/beta2_before_efficon/`. The plugin of 2026-12-27 is in `work/beta2_before_1228/`.

## Pak sets: built 2026-12-28 12:31

`build_pakset.py`, all gates and the cross gate pass (3941 chunks). MapClone's `--pakset` check: no fault, all chunks of the
three `_1_P` test packs are in `OOO_Maps_P`. Log: `work/pakset_beta2_build.txt`. Build again only if a container in `release/` changes.

| Set | `.ucas` SHA-256 | Against beta1.1 |
|---|---|---|
| `OOO_Maps_P` | `17d998b2f5f30215` | New |
| `OOO_Items_P` | `7020acf966f2db51` | The same file |
| `OOO_Creatures_P` | `9904fd2e93c8df20` | The same file |

## Still to gather

1. **SyncMap, both variants.** The user is still adding rows (2026-12-28). `sync_syncmap.py diff-check` says drift until then.
   At 12:30 the live file had 153 new rows and no lost row: 10 Gargoyle shards, the bound dagger, 136 look-alike items, 6 pieces of clothing.
   When the user says that the rows are done: `sync-content`, `apply-swap`, `diff-check`. **The notes on the items with a new model are
   true only with these rows.**
2. **Text entries.** ItemClone prepares name entries for the clothing and three other items (`OOO_LookalikeItems.esp`, second build). They change
   the plugin and the MagicLoader files, so gather both again.
3. **NLTEXT-T1, the rest.** The locked cupboard (`player.moveto 00081365`) and the messages after the death of Eregor are not tested in game.
   The weather question passed with NLTEXT-T2.

## Not in beta2, unless the user says so

| What | Why |
|---|---|
| `OOO_BUR_compatibility.esp` (Balanced Unleveled Rewards) | New optional patch. Tested and approved in game on 2026-12-28, and the installed copy is ItemClone's build (`c758403b449e6aa9`). The user decides if it ships. `gather_live.py` needs a line in `REDIRECTS`, and README, `overview.md`, `dependencies.md` and `nexus/` need a line |
| Seducer with glowing tattoos, with tattered wings | Not tested in game, see SpawnClone `docs/creatures.toml` |
| The lost glows of OOO | User: after beta2. MapClone `investigations/custom-lights/README.md`, section 8 |
| `EboronMaterials` of ItemClone `dist/` (2026-12-28 09:47) | Not built on purpose: the ItemClone test `test_piece_src_token.py` runs `build_materials.py --set eboron`, which writes this file into `dist/`. Nobody tested it in game. The staged one (2026-10-24) is the one of beta1 |

All other item and creature containers are equal to `dist/` of their project.

## After that

1. `release.py beta2 --test-archive` and the install test. The user removes the nine `_1_P` files first.
2. Texts that still say beta1 or beta1.1: README, `installation.md`, `changelog.md`, `nexus/`, the website. The icons and the
   console fix are already in README, `overview.md`, `dependencies.md`, `installation.md` and the notes, not yet in `nexus/` and on the website.
3. `release.py beta2`, then publish on the user's word.
