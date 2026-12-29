# beta2.1 — release notes

_Compared against `beta2`._

> **Patch release.** `beta2.1.7z` contains one file, the RAX mod file `main.dll`. Install `beta2` first, then extract `beta2.1.7z` over it and replace the file.

## Highlights

### A small patch for beta2: better compatibility with other mods

beta2.1 replaces one file of beta2, the RAX mod file `main.dll`. RAX is the UE4SS mod that comes
with OOORF. The download is about 0.5 MB. **It is not a full install. Install beta2 first, then this
patch.** Every beta2 player can use it.

### OblivionPerfFix and OOORF work together now

OblivionPerfFix 2.1.0 and RAX change the same two places in the game. In beta2, RAX then switched off
two of its fixes:

- Some creatures showed the name, stats and loot of another creature with the same model. For
  example, an Ancient Gargoyle could show as a Gargoyle.
- The tents in snowy bandit camps showed twice, one inside the other.

With beta2.1, these two fixes work with OblivionPerfFix 2.1.0. We tested this in the game. We did not
test other versions of OblivionPerfFix.

### No more crash at spawn points with a wrong XAAG entry

XAAG is the pairing ID that connects an object in a plugin to an object of the UE5 map. A spawn point
must not have one. No spawn point in `Oblivion.esm` or `AltarESPMain.esp` has one. A popular xEdit
script for modders adds XAAG to every placed reference in a plugin, spawn points (LVLC) included. Such
a spawn point can crash the game. The fault is not in OOORF: any plugin that was made with this script
can have it. Two mods that we know:

- `Sheep.esp`: two bandit spawn points near Barren Cave.
- `Little Quests.esp`: two conjurer spawn points in Fort Black Boot. This mod has had no update since
  June 2025.

The game crashes each time you come near such a spawn point, and the address in the crash report ends
in `472f2a0`. Your save keeps the XAAG entry, also after you remove the other mod.

RAX now clears the XAAG entry when the game loads the spawn point, so you should not need a new game.
We tested this in the game with `Sheep.esp` and with `Little Quests.esp`. The game did not crash, and
the enemies appeared.

**If you make mods:** remove XAAG and XACN from every spawn point (LVLC) in your plugin.

### Install

You need beta2, and the same UE4SS as for beta2.

1. Close the game.
2. Extract the patch into your game folder, the same way as beta2. Replace `main.dll`.
3. With a mod manager: install the patch as a new mod, and let it overwrite the files of OOORF. We did
   not test the patch with a mod manager.

An existing save works. To check the patch, open `UE4SS.log` in the folder
`OblivionRemastered\Binaries\Win64\ue4ss` and look for this line:

```
[RAX] build 17f3d4d
```

### If you still have a problem

Send us `UE4SS.log`, and the newest `crash_*.dmp` file if the game crashed. Copy `UE4SS.log` before you
start the game again, because each start writes a new one. Tell us where in the world it happens, and
which other mods change that area. The log can show the name of your Windows user folder.

RAX was created by Antrix. The later fixes are by devakm.

## Summary

- **ESP records:** no plugin changed

## File-level changes

- Added: 0
- Removed: 0
- Changed: 1

### Changed (1)

- `OblivionRemastered/Binaries/Win64/ue4ss/Mods/RAX/dlls/main.dll`
