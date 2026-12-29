# beta2 staging state

> **beta2 is released (2026-12-28): GitHub, Nexus Mods and the website.** Open: only the Nexus links on the website, step 6 at the end.

State: 2026-12-28, 14:20, branch `claude/beta2`. Runbook: [`release-process.md`](release-process.md).
Scope, user 2026-12-27: *"I want a fast release to fix more critical issues."* The release notes are in
[`release-highlights/beta2.md`](release-highlights/beta2.md).

## Staged in `release/`

| What | SHA-256, first 16 digits | Source and test |
|---|---|---|
| `Oscuro's_Oblivion_Overhaul.esp` | `d2e5e6879fc6a002` | Live plugin of 2026-12-28 13:51. Its description says beta2. Against beta1.1: no record added or removed, 386 changed, and the file header |
| RAX `main.dll` | `15d340abf83becae` | RAX `main`, build `55dfd55`: the console fix (CLICKFIX-T1 passed) and the script effect icons (`efficon`, verified in game 2026-12-28). User 2026-12-28: "Yes, in beta2" |
| `Data/EffectIcons/Oscuro's_Oblivion_Overhaul.ini` | `52a090ab7d8bbaf5` | New file, needed by `efficon`. From ItemClone's item tracker, table *Release data files*. Same as ItemClone `dist/EffectIcons/` |
| `OptionalPatches/OOO_BUR_compatibility.esp` | `c758403b449e6aa9` | ItemClone `tools/bur_compat_patch.py`, tested and approved in game 2026-12-28. User 2026-12-28: "Ship it as optional". 428 records: 393 equal the staged main plugin, 22 are level versions that OOO does not hold, 13 are the user's own values (Diadem of Euphoria, Thorn Shield) |
| 18 map containers | MapClone `ooo_release_handoff.json` | All tests passed, the last one on 2026-12-28 (NORTH-T2, *"Yeleri map passed"*). Each file is equal to the tested build |
| `_BOOK.json`, `_CREA.json` | in git | Anvil notices and Blood Golem, on `main` since 2026-12-26. Since 2026-12-28 both are UTF-8: 39 old characters in 9 books and 5 creature names are correct now (ItemClone key-learning 278: MagicLoader reads the files as UTF-8) |
| SyncMap, both versions | in git | 179 new rows, 4139 in all, no row lost. Each new row has the user's approval in ItemClone `decisions.jsonl`. `diff-check` says OK |
| `_AMMO.json`, `_ARMO.json`, `_CLOT.json`, `_MISC.json` | in git | 44 new item names |
| `_SCPT.json` | in git | Menu choices of the weather shard and the grinder, NLTEXT-T2 and T2-v2 passed 2026-12-28. The plugin needs it |

The 386 records:

| Records | What |
|---|---|
| 68 placed objects, 11 scripts | MapClone fixes. Two of the scripts changed again for the menu choices (NLTEXT-T2) |
| 133 icons: 17 armor, 114 weapons, 2 arrows | ItemClone `OOO_LookalikeItems.esp`, *"All look right"* |
| 9 pieces of clothing (icon, name), 1 cuirass (name) | Same plugin, second build. The 2 arrows got a name too. ItemClone `0a29296`: complete in game |
| 66 more: 48 misc items, 10 clothing, 3 armor, 3 weapons, 1 potion, 1 light | Same plugin, third build: icons and names. ItemClone `77a906d`, *"All look right"*. |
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

## Checked on the staged files, 2026-12-28 14:20

- All 178 changed OOO items have a SyncMap row, and each of the 4139 rows has its record in the plugin.
- 313 name keys of the changed records: all have their text in `release/`, only `LOC_FN_BW08` is in the game's own table.
- `gather_live.py` finds nothing more to add or update.
- `OOO_BUR_compatibility.esp` still fits the plugin (393 of its records are equal, 13 are the user's own values).

**Script messages, all passed in game:** the weather question with NLTEXT-T2. User, 2026-12-28, on the locked cupboard
(`player.moveto 00081365`): *"no [NL] tag"*. On the messages after the death of Eregor: *"was already tested and verified"*.

**When OOO's quest rewards change again,** build `OOO_BUR_compatibility.esp` again: it holds copies of OOO's records.

## Not in beta2, unless the user says so

| What | Why |
|---|---|
| Seducer with glowing tattoos, with tattered wings | Not tested in game, see SpawnClone `docs/creatures.toml` |
| The lost glows of OOO | User: after beta2. MapClone `investigations/custom-lights/README.md`, section 8 |
| `EboronMaterials` of ItemClone `dist/` (2026-12-28 09:47) | Not built on purpose: the ItemClone test `test_piece_src_token.py` runs `build_materials.py --set eboron`, which writes this file into `dist/`. Nobody tested it in game. The staged one (2026-10-24) is the one of beta1 |

All other item and creature containers are equal to `dist/` of their project.

## After that

1. **Done: the install test passed, 2026-12-28.** User: *"Yeleri grass and map both look right"* (outer door, `player.moveto 11002ACA`).
   `dist/beta2-test.7z` (1,423,496,254 bytes, SHA-256 `139d5485224a9ca2`): all 40 game files in the install equal it, and no `_1_P`
   pack was left. The run of 17:06 to 17:25 with UE4SS v4.0.0: RAX build `55dfd55`, no error line, a normal exit.
2. **Done: the version texts,** README, `installation.md`, `dependencies.md`, `changelog.md` and `nexus/`. `nexus/page.bbcode` is ahead of the
   live Nexus page. The website has its beta2 pages on devnull `claude/beta2-site`.
3. **Done: built locally, 2026-12-28.** Release commit and tag `beta2` on `claude/beta2`, not pushed. Every file in both archives equals the
   tested archive. The tag was moved once, before any push, to correct three sentences in the notes.

   | Archive | Files | Bytes | SHA-256 |
   |---|---|---|---|
   | `dist/beta2.7z` | 49 | 1,423,496,254 | `df331b1c2a27fddd171d0a9ba14774ee4da71683b725bea48e9d799be0c6ba9d` |
   | `dist/beta2_debugging_tools.7z` | 17 | 49,214 | `3a92a5a31e1a0176c01e281a18c17a8e8ed9817362fd76053ff52d6b6a403c39` |

4. **Done: published on GitHub, 2026-12-28 18:00 (US Central), marked as Latest.** User: *"Publish beta2. Merge into main, push with the tag, release
   as Latest. Website and Nexus wait"*. Merge `0e94b53`, tag `beta2` = `120e9c8`. The size and SHA-256 of both archives on GitHub equal the table
   above, and the text of the release equals `per-release/beta2.md`.
5. **Done:** the website is live with beta2, 2026-12-28 (devnull `main` `854cdfa`).
6. Nexus ([`nexus/README.md`](nexus/README.md)): the main file is built and checked, `dist/nexus/OOORF_beta2.7z`, 1,423,308,522 bytes, 48 files, SHA-256
   `e63b73ac522fc16309d04e9a85e4e8b8d0174c93a7d44bb575c3f4cef9952659`: `beta2.7z` without the installer picture. The debugging tools have the same files as `OOORF_beta1_debugging_tools_2.7z`, which is on Nexus, so they need no new upload.
   **Uploaded by the user, 2026-12-28 19:06,** with the page text and the changelog. The three requirements of the file are
   set, the virus scan is done, and Beta1 is in *Old files*. The website session puts the Nexus links back (devnull: `git revert 0446c9b`).
7. **Done:** MapClone's `ooo_release_handoff.json` is empty again and counts from beta2.
