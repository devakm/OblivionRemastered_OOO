# Installation

> **First time?** Install the [dependencies](dependencies.md) (Oblivion Remastered, UE4SS, MagicLoader, TesSyncMapInjector) before installing OOORF.

> **Upgrading from alpha91 or earlier:** install "UE4SS new" (see
> [dependencies](dependencies.md)) **before** you install OOORF. Install the
> UE4SS update and the OOORF archive together. The new `RAX` DLL cannot
> load on the old UE4SS, and the alpha91 `RAX` DLL is not safe on the new UE4SS.
>
> alpha91 also installed `Begone` and `OOO_REFRFix` into `…\Binaries\Win64\ue4ss\Mods\`
> by default. The betas do not: they are optional test mods, from beta1.1 in
> a separate download (see *Optional test mods*). Installing over alpha91 does **not** remove the old
> copies. Delete `Mods\Begone\` and `Mods\OOO_REFRFix\` unless you want them; to
> use them, copy in the new versions from that download.

> **Upgrading from an alpha to a beta:** delete the old OOO paks from
> `…\Content\Paks\~mods\` before you install. The betas have three pak sets
> (`OOO_Maps_P`, `OOO_Items_P`, `OOO_Creatures_P`) instead of up to a hundred loose
> ones. If an old map pak stays in the folder, the game can load the old map instead of the new map. See
> *Upgrading from an alpha* below.

## Check UE4SS first

OOORF works with two versions of UE4SS. You need one of them:

| UE4SS | Where to get it | Git SHA |
|-------|-----------------|---------|
| **"UE4SS new" (v3.0.1-1164)**, recommended | [UE4SS Nexus page](https://www.nexusmods.com/oblivionremastered/mods/32), under **Update files** | `5e627997` |
| **v4.0.0** | [UE4SS on GitHub](https://github.com/UE4SS-RE/RE-UE4SS/releases/tag/v4.0.0), the file `UE4SS_v4.0.0.zip` | `30afe5ff` |

Later versions are not tested. The Nexus page tells you to try "stable" first, but "stable" does not work with OOORF: the bundled `RAX` mod cannot load with "stable", and without RAX the new dungeons do not load.

Already have UE4SS? Start the game once, open `…\Binaries\Win64\ue4ss\UE4SS.log`, and look for one of these lines near the top:

```
UE4SS - v3.0.1 Beta #0 - Git SHA #5e627997
UE4SS - v4.0.0 - Git SHA #30afe5ff
```

Compare the **Git SHA**, not the version number: "stable" says v3.0.1 too. If you see another SHA, install "UE4SS new" over your UE4SS.

## Get the archive

Download the latest `.7z` from the [GitHub Releases page](https://github.com/devakm/OblivionRemastered_OOO/releases) or from [Nexus Mods](https://www.nexusmods.com/oblivionremastered/mods/5928). Both have the same game files; the GitHub archive also holds the installer picture. The test mods `Begone` and `OOO_REFRFix` and the log settings are a separate download in both places. You do not need them to play. Each release archive's contents mirror the structure of the game install — the `.7z` holds the folder `OblivionRemastered\` and two files that the game does not need: `OOOInstallerFloydian1.jpg` (the installer banner image) and `old_pak_files.txt` (the alpha paks to delete, see *Upgrading from an alpha*).

You need about 4 GB of free space. An existing save works. You do not need the Deluxe Edition, but on the Standard Edition one line in `Plugins.txt` must change: see [Standard Edition: switch off AltarDeluxe.esp](#standard-edition-switch-off-altardeluxeesp).

## Install — Mod Organizer 2 (Deluxe Edition only)

The tested way to install OOORF is *Install — manual* below. You do not need a mod manager. With the Deluxe Edition, Mod Organizer 2 should work, but we did not test it. For Vortex, see [Standard Edition with Vortex](#standard-edition-with-vortex).

> **Mod Organizer 2 and beta1 from GitHub:** beta1 held the optional test mods in the main archive, and MO2 installed them although you
> did not choose them, because it moves every `ue4ss\Mods` folder that it finds in an archive into the mod. beta1.1 and later releases do
> not have this fault: replace beta1 with the current release. Or delete `UE4SS\Begone\` from the OOORF mod folder, and `UE4SS\OOO_REFRFix\` too unless you play a save from an old
> alpha.

> **Standard Edition:** do not use the steps in this section. MO2 keeps `AltarDeluxe.esp` switched on, and you cannot uncheck it. There is no tested way to use OOORF with MO2 on the Standard Edition. Use *Install — manual* below (see [why](#standard-edition-switch-off-altardeluxeesp)).

1. In MO2, **Add a new mod** → **Install a new mod from archive**.
2. Select the OOORF `.7z` you downloaded.
3. MO2 will detect the `OblivionRemastered\` root and offer to install it as a "Game data" mod. Accept.
4. Activate the mod (check it in the left pane).
5. In the right-pane plugin list, ensure `Oscuro's_Oblivion_Overhaul.esp` is checked. Optionally check any of the OptionalPatches that match your other mods.
6. Sort load order with LOOT (or your preferred tool).

### Optional test mods

`Begone` and `OOO_REFRFix` are UE4SS mods for testing. You do not need them to play. From beta1.1 they are a separate download: `<release>_debugging_tools.7z` on GitHub, "OOORF Debugging Tools" on Nexus Mods. Do not install that archive with a mod manager: extract it somewhere, and to enable one mod, copy its folder from `alpha92_test_optional\Binaries\Win64\ue4ss\Mods\` into `…\Binaries\Win64\ue4ss\Mods\`.

> **Warning: the game may crash more often while logging is on.** Logging is for troubleshooting only, and it is off by default. Make a separate save before you turn a log on, turn on one log at a time, and turn it off again directly after the test.

It also holds two ready-made sets of log settings for RAX, Begone and OOO_REFRFix, `logging\light\` and `logging\heavy\`. No mod needs them: copy one file from a set into the installed folder of that mod under `…\Mods\` only to turn that log on. Use `light\` for a normal play session, and `heavy\` only when a developer asks. What each file records, and the rules for a safe test: [README: Bundled UE4SS mod: RAX](../README.md#bundled-ue4ss-mod-rax).

### Optional patches

To enable any OptionalPatch, **drag the relevant `.esp` from `…\Data\OptionalPatches\` up into `…\Data\`** so the engine sees it. Repeat for each you want.

On the Deluxe Edition, enable `OOO_DeluxeEdition.esp` the same way. From beta1 there is no SyncMap file to swap: the one in `…\Data\OptionalPatches\SyncMap - DeluxeEdition\` is the same as the installed one.

`OOO_NoSeducers.esp` keeps the Seducer out of OOO's spawn lists, for players who do not want to meet her. Enable it in the same way, and load it below `Oscuro's_Oblivion_Overhaul.esp`.

`OOO_BUR_compatibility.esp` (from beta2) is for [Balanced Unleveled Rewards](https://www.nexusmods.com/oblivionremastered/mods/157). Without the patch, Balanced Unleveled Rewards replaces OOO's values on many quest rewards. Load the three plugins in this order, and keep the patch at the end of the list:

> Oscuro's_Oblivion_Overhaul.esp\
> Balanced Unleveled Rewards.esp\
> OOO_BUR_compatibility.esp

## Install — manual

1. Open the `.7z` in 7-Zip.
2. Drag the contents of `OblivionRemastered\` into your `…\Oblivion Remastered\OblivionRemastered\` folder, accepting overwrites.
3. (Optional) For each patch you want active, move its ESP from `…\Data\OptionalPatches\` up one level into `…\Data\`.
4. Open `Plugins.txt` in `OblivionRemastered\Content\Dev\ObvData\Data` and add this line at the end: `Oscuro's_Oblivion_Overhaul.esp` (see *Example load order*). Add each optional patch you moved, below it.
5. **Standard Edition only:** in the same file, change the line `AltarDeluxe.esp` to `#AltarDeluxe.esp` (see the next section).
6. Run MagicLoader, then start the game.
7. Check the logs after this first launch (see *Verifying the install*).

### Standard Edition: switch off AltarDeluxe.esp

If you do not own the Deluxe Edition, change the line `AltarDeluxe.esp` in `Plugins.txt` to this:

```
#AltarDeluxe.esp
```

Steam installs this file with the Standard Edition too, but the game does not load it. TesSyncMapInjector still counts it. Every plugin below it then gets the wrong number, and OOORF's creatures and items do not get their models. The game can crash when the first OOORF creature appears, for example as soon as you leave the starter dungeon.

- Keep the line at its place in the list.
- You can do this with an existing save.
- If you own the Deluxe Edition, do not change the line.

#### Standard Edition with Vortex

Vortex writes `Plugins.txt` itself. A change that you make by hand can be lost. Make the change in Vortex:

1. Open the **Load order** page for Oblivion Remastered.
2. Uncheck `AltarDeluxe.esp`. Do not move it. Vortex saves the change immediately.
3. Vortex shows the warning "Native plugins are disabled, this may cause crashes!". Ignore this warning. Do not click **Fix**, because **Fix** switches `AltarDeluxe.esp` on again.
4. Do not use **Sort via LOOT** or **Reset Plugins File**. Each of these buttons switches `AltarDeluxe.esp` on again.

#### Standard Edition with Mod Organizer 2

MO2 keeps `AltarDeluxe.esp` switched on, and you cannot uncheck it. There is no tested way to use OOORF with MO2 on the Standard Edition. Use the manual install.

#### Check the change

Start the game and wait at the main menu. `UE4SS.log` must contain this line: `#AltarDeluxe.esp skipped! No esp found.`

### Example load order

This is `Plugins.txt` with the game's own files first, then the Unofficial Patch, then OOORF, then other mods. Leave out every line that you have no file for.

> **AltarDeluxe.esp, Standard Edition:** write `#AltarDeluxe.esp` instead, and leave out the two other lines with "Deluxe" in the name (see [why](#standard-edition-switch-off-altardeluxeesp)). On the Deluxe Edition, keep the line as it is.
>
> Linked lines are mods we recommend. They are optional. Click a name to open its page.
>
> Oblivion.esm\
> DLCBattlehornCastle.esp\
> DLCFrostcrag.esp\
> DLCHorseArmor.esp\
> DLCMehrunesRazor.esp\
> DLCOrrery.esp\
> DLCShiveringIsles.esp\
> DLCSpellTomes.esp\
> DLCThievesDen.esp\
> DLCVileLair.esp\
> Knights.esp\
> AltarESPMain.esp\
> **AltarDeluxe.esp**\
> [Unofficial Oblivion Remastered Patch.esp](https://www.nexusmods.com/oblivionremastered/mods/477)\
> [Unofficial Oblivion Remastered Patch - Deluxe.esp](https://www.nexusmods.com/oblivionremastered/mods/477)\
> **Oscuro's_Oblivion_Overhaul.esp**\
> [Shades_Simple_Saddlebags.esp](https://www.nexusmods.com/oblivionremastered/mods/1667)\
> [UnlimitedRingsRedux.esp](https://www.nexusmods.com/oblivionremastered/mods/2457)\
> [OOMC_ImperialCityMages.esp](https://www.nexusmods.com/oblivionremastered/mods/4992)\
> OOO_OOMC_Compatibility_Patch.esp\
> OOO_UnlimitedRingsReduxPatch.esp\
> OOO_DeluxeEdition.esp\
> OOO_UORP.esp

The patches that start with `OOO_` go last, below the main plugin and below the mod that each one is for.

These mods in the list are recommended, not required:

| Mod | OOO patch |
|-----|-----------|
| [Unofficial Oblivion Remastered Patch](https://www.nexusmods.com/oblivionremastered/mods/477) | `OOO_UORP.esp` |
| [Unlimited Rings Redux](https://www.nexusmods.com/oblivionremastered/mods/2457) | `OOO_UnlimitedRingsReduxPatch.esp` |
| [Opulent Outfits: Mages of Cyrodiil](https://www.nexusmods.com/oblivionremastered/mods/4992) | `OOO_OOMC_Compatibility_Patch.esp` |
| [Shade's Saddlebags](https://www.nexusmods.com/oblivionremastered/mods/1667) | none needed. You will need this to carry all the great loot you find if you survive. |

## Known issue: crash after loading a save

The game can crash at the end of loading a save file, most often in the first few loads after you install, because UE4SS is rebuilding its cached changes. Keep trying and the issue will stop after a few attempts. As a general precaution for playing any mods, save often and always keep more than one save.

If the game crashes every time at the same place, for example each time you leave the starter dungeon, and you have the Standard Edition, check the line `AltarDeluxe.esp` in `Plugins.txt` (see [Standard Edition](#standard-edition-switch-off-altardeluxeesp)).

## Verifying the install

After the first launch, `<game>\OblivionRemastered\Binaries\Win64\ue4ss\UE4SS.log` should contain these lines:

```
UE4SS - v3.0.1 Beta #0 - Git SHA #5e627997
[RAX] build 17f3d4d
[RAX][levlist] classic level band on
[RAX][formsplit] one form object per creature on
[RAX][pairfix] on (...)
[RAX][consolefix] console click crash fix on
[RAX][xaagfix] spawn point pairing ID fix on
[RAX][equipfix] slot fix on
[RAX][equipfix] torso fix on (...)
[RAX][efficon] Oscuro's_Oblivion_Overhaul.esp (load index ...): 148 effects with the icon of their line, ...
[RAX][AR] Maps: add "/game/maps/interiors/..." from "Oscuro's_Oblivion_Overhaul_CELLMAP.json" (MagicLoader)
[Lua] [BB's TesSyncMapInjector v0.1.8] --[[ Got Oblivion's Unreal Sync Map! ]]--
[Lua] [BB's TesSyncMapInjector v0.1.8] Applying Oscuro's_Oblivion_Overhaul.ini...
```

With UE4SS v4.0.0, the first line is `UE4SS - v4.0.0 - Git SHA #30afe5ff`.

Build `17f3d4d` is the RAX of the patch beta2.1. With beta2 alone the line says `[RAX] build 55dfd55`, and there is no `xaagfix` line.

If the log looks different:

| What the log shows | What it means | What to do |
|--------------------|---------------|------------|
| A Git SHA other than `5e627997` or `30afe5ff` | Wrong UE4SS | Install "UE4SS new" over it (see *Check UE4SS first*). |
| `Failed to load dll <…\RAX\dlls\main.dll> for mod RAX` | Wrong UE4SS: RAX cannot load, so the new dungeons do not load | The same. |
| No `[RAX] build` line | RAX did not load | Check the Git SHA. If it is one of the two, check that `Mods\RAX\` holds `enabled.txt` and `dlls\main.dll`. |
| Standard Edition: `AltarDeluxe.esp skipped! No ini or json found.` above the line `Oscuro's_Oblivion_Overhaul.esp loaded with plugin id` | TesSyncMapInjector counts a plugin that the game does not load, so OOORF's creatures and items do not get their models. The game can crash when an OOORF creature appears. | Write `#AltarDeluxe.esp` in `Plugins.txt` (see [Standard Edition](#standard-edition-switch-off-altardeluxeesp)). The log then says `#AltarDeluxe.esp skipped! No esp found.` On the Deluxe Edition, the line is correct as it is. |
| `[BEGONE] This UE4SS is too old`, or many `[BEGONE] ERR timer` lines | Wrong UE4SS. These lines are not the cause of a crash. | Install "UE4SS new" over it. You can also delete `Mods\Begone\`: it is a test tool that you do not need to play. |

MagicLoader is a separate program that runs before the game. It writes its own log at `<game>\MagicLoader\Log.txt`, not the UE4SS log.

In-game smoke test: spawn into the world (any new game or existing save). Encountering OOO-only creatures, items, or the Obsidian armor / weapons confirms records loaded; teleporting to one of the new `L_*_Map` cells confirms the engine paks loaded.

## Upgrading from an alpha

**Mod Organizer 2:** install the new archive as a new mod and disable or remove the
old OOO mod. Do not merge them.

**Manual:** `old_pak_files.txt` in the archive lists every loose pak file an OOO alpha
installed. Delete the ones you have from `…\Content\Paks\~mods\`, then install
the new release. To do it in one step, open PowerShell in the `~mods` folder, with
`old_pak_files.txt` copied into it. This shows what it would delete:

```powershell
Get-Content .\old_pak_files.txt | Where-Object { Test-Path -LiteralPath $_ } | Remove-Item -WhatIf
```

Run it again without `-WhatIf` to delete the files.

**Saves:** an existing save still works, but start a new game to see every fix. A save
records the outdoor world the first time the character leaves the starter dungeon. A
save that did that with an OOO alpha installed keeps the old positions of moved camp and
entrance objects. A save that never had an OOO alpha shows them all.

## Updating to a newer release

From an alpha, follow *Upgrading from an alpha* above instead.

1. Download the new `.7z` from GitHub Releases.
2. **Recommended:** review the diff doc on the release page (auto-generated from the manifest) to see which files changed — useful for spotting breaking changes ahead of time.
3. Reinstall on top of the existing install (overwrite). MO2 users: install the new archive as a separate mod and disable the old one, OR overwrite the existing mod entry.
4. **Save compatibility**: most updates are compatible with existing saves, but check the per-release notes — any release that changes ESP record FormIDs or removes ESPs may require a clean save or a new game.

## Uninstalling

- **MO2**: deactivate the mod entry, optionally delete it.
- **Manual**: delete the `Oscuro's_Oblivion_Overhaul.esp` from `…\Data\`, the matching `MagicLoader/Oscuro's_Oblivion_Overhaul_*.json`, the `SyncMap/Oscuro's_Oblivion_Overhaul.ini`, the `EffectIcons/Oscuro's_Oblivion_Overhaul.ini`, the RAX mod folder `…\Binaries\Win64\ue4ss\Mods\RAX\`, and the nine files `OOO_Maps_P`, `OOO_Items_P` and `OOO_Creatures_P` (`.pak`, `.ucas`, `.utoc`) from `…\Paks\~mods\`. For an alpha, delete the files that `old_pak_files.txt` lists instead.
