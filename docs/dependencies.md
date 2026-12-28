# Dependencies

These are the runtime components a player needs to install themselves. **None of them are bundled in the OOORF release archive** — install them separately before deploying OOORF.

## Required

### Oblivion Remastered

The base game, Steam version. Game Pass is not supported.

| Detail | Value |
|--------|-------|
| Engine | Unreal Engine 5.3 |
| Default content path | `…\Oblivion Remastered\OblivionRemastered\Content\` |
| Default mod-pak path | `…\Oblivion Remastered\OblivionRemastered\Content\Paks\~mods\` |
| TES4 data path | `…\Oblivion Remastered\OblivionRemastered\Content\Dev\ObvData\Data\` |

### MagicLoader

[Nexus page](https://www.nexusmods.com/oblivionremastered/mods/1966).

OOORF ships its plugin in **two complementary forms**: a single `Oscuro's_Oblivion_Overhaul.esp` plus a per-record-type JSON config family containing localization strings and map-loading instructions under `…\ObvData\Data\MagicLoader\`. **MagicLoader** reads those JSONs at game start and merges them into the live record set. For non-English speakers, the localization strings can be replaced with your language of choice.

- Required for custom dungeons to load correctly and for localization strings to work (books, creature names, item names, spell names, location names, quest dialogue, etc.).

### TesSyncMapInjector (UE4SS Lua mod)

[Nexus page](https://www.nexusmods.com/oblivionremastered/mods/1272).

OOORF's `…\ObvData\Data\SyncMap\Oscuro's_Oblivion_Overhaul.ini` is a list of `<TES4 FormID hex>=<UE5 SoftObjectPath>` lines. **TesSyncMapInjector** consumes this at load time and rebinds each FormID to its UE5 asset path — the bridge that lets ESP records point at UE5 meshes/blueprints.

- Required to avoid invisible or missing assets and to prevent crashes when NPCs and creatures spawn. Also required for any new items, like the bundled item sets.

### UE4SS

The Unreal Engine 4 / 5 Scripting System. A loader for native DLL and Lua mods inside Unreal games.

**UE4SS — "UE4SS new", v3.0.1-1164 (required).**
Get it from <https://www.nexusmods.com/oblivionremastered/mods/32>, under
**Update files**, the file named **"UE4SS new"** (uploaded 10 Oct 2026). It
installs over an existing UE4SS: overwrite the files.

**UE4SS v4.0.0** from [GitHub](https://github.com/UE4SS-RE/RE-UE4SS/releases/tag/v4.0.0)
(`UE4SS_v4.0.0.zip`) works too: it was tested in game with beta1.1 and
beta2 in December 2026. If you have it, keep it. Later versions are not tested.

The **"UE4SS stable"** main file (3.0.1.a) is **not supported** from alpha92.
OOO's `RAX` mod contains a native DLL built for "UE4SS new". On
"stable" it cannot load, and without it the new dungeons do not load. To see
which one you have, see *Check UE4SS first* in [installation](installation.md).

- Required by **TesSyncMapInjector** (Lua) and by the bundled `RAX` mod (and by the optional `Begone` and `OOO_REFRFix` test mods, if you deploy them).

## Optional but supported

The OptionalPatches/ subfolder ships ESPs that add compatibility with these mods if you also have them installed:

| Patch ESP | Provides compatibility with |
|-----------|------------------------------|
| `OOO_DeluxeEdition.esp` | Oblivion Remastered Deluxe Edition (extra cosmetic/content). From beta1 there is no SyncMap to swap with it. |
| `OOO_OOMC_Compatibility_Patch.esp` | OOMC ([Opulent Outfits: Mages of Cyrodiil](https://www.nexusmods.com/oblivionremastered/mods/4992)). |
| `OOO_UORP.esp` | [The Unofficial Oblivion Remaster Patch](https://www.nexusmods.com/oblivionremastered/mods/477). |
| `OOO_UnlimitedRingsReduxPatch.esp` | [Unlimited Rings Redux](https://www.nexusmods.com/oblivionremastered/mods/2457). |
| `OOO_BUR_compatibility.esp` | [Balanced Unleveled Rewards](https://www.nexusmods.com/oblivionremastered/mods/157), from beta2. |

The subfolder also holds `OOO_NoSeducers.esp`, which needs no other mod. It keeps the Seducer out of OOO's spawn lists, for players who do not want to meet her.

## Bundled UE4SS mods (auto-installed)

These ride along *inside* the OOORF archive — don't install separately, but they DO require UE4SS to be installed first.

| Mod (under `…\Binaries\Win64\ue4ss\Mods\`) | Role |
|--------------|------|
| `RAX/` | Native DLL (`dlls/main.dll`), built for "UE4SS new" v3.0.1-1164; it works with UE4SS v4.0.0 too. Do not use it with any other UE4SS version. Loads the custom UE5 maps (the new `L_*_Map` dungeons) and fixes leveled spells, the classic leveled-list level band, creatures that share a UE5 model, placed objects that have their own cooked actor (pairfix), NPCs left without a cuirass after an outfit-to-armor swap (torso fix), NPCs that show a different item than the one they wear (slot fix), a game crash when you click some chests and doors in the console, and the icons of OOO's script effects. Nothing to configure. Its debug settings are not installed by default: they ship in the separate debugging tools download, in two ready-made sets, `logging\light\` and `logging\heavy\`; copy a file into `Mods\RAX\` to turn that log on. The game may crash more often while a log is on. Setup and every option: [README: Bundled UE4SS mod: RAX](../README.md#bundled-ue4ss-mod-rax). |

## Optional test UE4SS mods (manual deploy)

These run on UE4SS too, but are **not required for normal play**; they support the alpha-testing workflow. From alpha92 they are **not** installed by default. From beta1.1 they are a separate download, `<release>_debugging_tools.7z` on GitHub and "OOORF Debugging Tools" on Nexus Mods, with their install tree intact under `OblivionRemastered\alpha92_test_optional\`. To use one, extract the download somewhere and copy its folder from `alpha92_test_optional\Binaries\Win64\ue4ss\Mods\` into `OblivionRemastered\Binaries\Win64\ue4ss\Mods\`.

| Mod | Role |
|-----|------|
| `Begone/` | **Test recording and debugging.** Originally Begone hid UE5 ghost objects at runtime per `Config/OscurosOblivionOverhaul.json`; alpha90 baked that suppression into the map paks. From alpha92 Begone is log-only: it suppresses nothing. From beta1 it logs a spell cast only when a `settings.json` turns that on. The game may crash more often while logging is on. Its remaining use is capturing per-cell object inventories during alpha-test walkthroughs and checking suppression coverage when new map paks are built. |
| `OOO_REFRFix/` | **Save-file migration helper.** Patches OOO reference placements that need runtime correction; see `Scripts/spawn_deltas.lua`. Only needed if you have existing saves carrying OOO references from older alpha releases. From beta1 it writes a log only when a `settings.json` turns that on. The game may crash more often while logging is on. |

## Game install layout reference

```
…\Oblivion Remastered\
├── OblivionRemastered\
│   ├── Binaries\Win64\
│   │   └── ue4ss\          ← UE4SS install lives here; bundled Mods\ overlays into it
│   └── Content\
│       ├── Dev\ObvData\Data\
│       │   ├── MagicLoader\         ← MagicLoader looks here
│       │   ├── SyncMap\             ← TesSyncMapInjector looks here
│       │   ├── EffectIcons\         ← RAX looks here (icons of script effects)
│       │   ├── OptionalPatches\     ← OOORF-shipped patch ESPs (move into Data\ to enable)
│       │   ├── *.esp                ← TES4 plugins
│       │   └── *.esm                ← TES4 master files
│       └── Paks\
│           └── ~mods\               ← IoStore content (.pak/.ucas/.utoc) drops here
```
