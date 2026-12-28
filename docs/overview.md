# Overview — what OOORF bundles

**Oscuro's Oblivion Overhaul Remastered FULL** ("OOORF") is the Oblivion Remastered (UE5) re-release of the long-running **Oscuro's Oblivion Overhaul** (OOO) gameplay mod, with Shivering Isles content extended to match. This repo tracks every alpha and beta build.

## How releases are stored

The repo uses a **Releases-for-Assets** split — text content is checked into git, binary content lives only in the `.7z` attached to the matching GitHub Release.

| What | Where |
|------|-------|
| Per-release manifest (SHA-256 of every file) | `manifests/<tag>.json` in git |
| Per-release diff doc (added/removed/changed) | `docs/per-release/<tag>.md` in git |
| Text files from the release tree (JSON, INI, Lua, etc.) | `release/` in git, mirroring source paths |
| Binary files (paks, ESPs, DLLs, textures) | `dist/<tag>.7z` (locally built, gitignored) → uploaded to [GitHub Releases](https://github.com/devakm/OblivionRemastered_OOO/releases) |

This means `git checkout <tag>` reproduces the **text content** of any historical release, and `git diff <tagA>..<tagB> -- release/` shows actual line-level changes inside MagicLoader records / SyncMap mappings / Lua scripts. To get the binaries for a historical release, download `<tag>.7z` from the matching GitHub Release.

## What ships in a release

A release is a directory tree the user merges into their `Oblivion Remastered\` install. From `beta1` it includes:

### Game-data overlay (`OblivionRemastered/Content/Dev/ObvData/Data/`)

| Path | Purpose |
|------|---------|
| `Oscuro's_Oblivion_Overhaul.esp` | The main OOO TES4 plugin — leveled lists, NPCs, creatures, items, quests, factions, dialog, etc. |
| `OptionalPatches/OOO_DeluxeEdition.esp` | Optional content for the Deluxe edition of the game. |
| `OptionalPatches/OOO_OOMC_Compatibility_Patch.esp` | Compatibility for **OOMC** ([Opulent Outfits: Mages of Cyrodiil](https://www.nexusmods.com/oblivionremastered/mods/4992)). |
| `OptionalPatches/OOO_UORP.esp` | Compatibility for the Unofficial Oblivion Remaster Patch. |
| `OptionalPatches/OOO_UnlimitedRingsReduxPatch.esp` | Compatibility for the Unlimited Rings Redux mod. |
| `OptionalPatches/OOO_BUR_compatibility.esp` | Compatibility for [Balanced Unleveled Rewards](https://www.nexusmods.com/oblivionremastered/mods/157), from beta2. Quest rewards that OOO changes keep OOO's values. |
| `OptionalPatches/OOO_NoSeducers.esp` | Keeps the Seducer out of OOO's spawn lists, for players who do not want to meet her. Load it below `Oscuro's_Oblivion_Overhaul.esp`. |
| `OptionalPatches/SyncMap - DeluxeEdition/Oscuro's_Oblivion_Overhaul.ini` | SyncMap copy for Deluxe-edition users. The alphas pointed some sets at Deluxe Edition models here; from beta1 those sets have their own models and the file is the same as the standard one. |
| `MagicLoader/Oscuro's_Oblivion_Overhaul_*.json` | Per-record-type JSON exports (ACTI, ALCH, AMMO, ARMO, BOOK, CELL, CELLMAP, CLAS, CLOT, CONT, CREA, DIAL, DOOR, ENCH, FACT, INGR, KEY, MISC, NPC_, QUST, SCPT, SGST, SLGM, SPELL, WEAP). Consumed by **MagicLoader** at game launch. |
| `SyncMap/Oscuro's_Oblivion_Overhaul.ini` | TES4 FormID → UE5 SoftObjectPath mappings consumed by **TesSyncMapInjector** at load time. |
| `EffectIcons/Oscuro's_Oblivion_Overhaul.ini` | Menu icons of OOO's script effects (`<FormID>=<icon path>`), read by the bundled `RAX` mod at game start. From beta2. |

### Engine overlay (`OblivionRemastered/Content/Paks/~mods/`)

Three IoStore pak sets, each a `.pak`, `.ucas` and `.utoc` (nine files):

| Set | Holds |
|-----|-------|
| `OOO_Maps_P` | 21 interior maps (OOO's 17 dungeons and caves, and four other interiors), the camps and exterior fixes, the camp ground, and the NPC navigation data |
| `OOO_Items_P` | Every item set (armor, weapons and shields), the quest objects and the wall notices |
| `OOO_Creatures_P` | The creatures with their own look, and the wisp colours |

`old_pak_files.txt` in the archive lists the loose paks of the alphas, which an upgrade deletes. The loose containers that each set merges are recorded in `manifests/paksets/<tag>.json`.

### UE4SS mods (`OblivionRemastered/Binaries/Win64/ue4ss/Mods/`)

| Mod | What it does |
|-----|--------------|
| `RAX/` | Native DLL (`dlls/main.dll`): custom map loading, the leveled-spell fix, the classic leveled-list level band, one form object per creature that shares a UE5 model, placed-actor pairing (no second copy of an object that has its own cooked actor), the torso fix (puts back a cuirass the game drops in an outfit-to-armor swap), the slot fix (an NPC shows the item it wears), the fix for a game crash when you click some chests and doors in the console, and the icons of OOO's script effects (from the file in `Data/EffectIcons/`). Built for "UE4SS new" v3.0.1-1164; it works with UE4SS v4.0.0 too. The only UE4SS mod installed by default, with no config file (all debug options off). Setup and options: [README: Bundled UE4SS mod: RAX](../README.md#bundled-ue4ss-mod-rax). |

### Optional test mods (separate download)

From alpha92, these are **not installed by default**. From beta1.1 they are not in the release archive: they ship in `<release>_debugging_tools.7z`, under `OblivionRemastered/alpha92_test_optional/`, with their install tree intact (`Binaries/Win64/ue4ss/Mods/...`), so you can deploy them by hand. alpha91 and earlier installed them by default.

| Mod | What it does |
|-----|--------------|
| `Begone/` | Test recording and debugging. It hides nothing now (the map paks carry that), and it logs a spell cast only when a `settings.json` turns that on. |
| `OOO_REFRFix/` | Fixes spawn / placement deltas for OOO references (`Scripts/spawn_deltas.lua`). It writes a log only when a `settings.json` turns that on. |
| `logging/light/`, `logging/heavy/` (settings files only, outside `Binaries/`) | Two ready-made sets of log settings for RAX (`spawnlog.json`, `streamwatch.json`, and in `heavy/` also `equipwatch.json`), Begone and OOO_REFRFix (`settings.json` each). Copy one file into the installed folder of that mod under `Mods/` to turn that log on: `light/` for a normal play session, `heavy/` only when a developer asks. |

The game may crash more often while a log is on: `READ-FIRST-logging-warning.txt` in the folder says how to use them safely.

## How a release evolves

| Number range | What was happening |
|--------------|---------------------|
| `alpha00-premerge` | Pre-merge snapshot — multiple legacy ESPs side-by-side (137, 137ESM, _ESP, _merged) before consolidation. |
| `alpha01`–`alpha14` | Single consolidated ESP + the first MagicLoader JSON (SPELL only at first), gradually adding more record-type JSONs. |
| `alpha15`–`alpha40` | The full record-type JSON family lands; OptionalPatches start appearing. |
| `alpha32nex` | Parallel Nexus-prep variant of `alpha32` (lives on the `variants/alpha32nex` branch). |
| `alpha41`–`alpha70` | Mostly tuning passes — small file counts changing each build, ESP iteration. |
| `alpha71`–`alpha90` | UE4SS mods (`RAX`, `Begone`, `OOO_REFRFix`) and IoStore content (`L_*_Map`, Obsidian set) get layered in. |

## Where the source comes from

Source release folders live at `X:\games\Oscuro\Oscuro's_Oblivion_Remastered_Shivering_Full_alphaNN\` — these are read-only inputs; the repo is downstream of them. Every git commit is a faithful snapshot of one such folder.

## How to compare two releases

```bash
git diff alpha75..alpha90 -- manifests/    # see exactly which file SHA-256s changed
cat docs/per-release/alpha90.md            # human-readable added/removed/changed list
git log --oneline alpha75..alpha90         # the commit subjects (= release names) between
```
