### The game files of beta1, without the test mods

beta1.1 changes nothing in the game. It is a full install with the same dungeons, items,
creatures, plugins and RAX as beta1. **If beta1 works for you and you do not see `Begone` in
your mod folder, you do not need it.**

**Why:** the beta1 archive on GitHub also held two optional test mods, `Begone` and
`OOO_REFRFix`. Mod Organizer 2 installed both by itself, although players did not choose
them. They are now a separate download, `beta1.1_debugging_tools.7z`. **You do not need it to
play.** The main file on Nexus Mods never had them.

### If you installed beta1 from GitHub with Mod Organizer 2

Replace beta1 with beta1.1. Or keep beta1 and delete `UE4SS\Begone\` from the OOORF mod
folder, and `UE4SS\OOO_REFRFix\` too unless you play a save from an old OOORF alpha.

### Check your UE4SS

OOORF needs the UE4SS file named **"UE4SS new" (v3.0.1-1164)**, under *Update files* on the
[UE4SS page](https://www.nexusmods.com/oblivionremastered/mods/32). "UE4SS stable" does not
work: RAX cannot load there, and without RAX the new dungeons do not load. Open `UE4SS.log`
and look for `Git SHA #5e627997` near the top. Do not go by the version number, because
"stable" says v3.0.1 too.

UE4SS **v4.0.0** from [GitHub](https://github.com/UE4SS-RE/RE-UE4SS/releases/tag/v4.0.0)
works too (tested in game on 26 December 2026). Its line says `Git SHA #30afe5ff`. The
[install guide](https://devakm.github.io/devnull/OOO/OBR/install.html) has the details.

### In the debugging tools

**Begone v1.6.2:** on an old UE4SS it writes one line that names the UE4SS to install, and
stops. Before, it filled the log with `ERR timer` lines that looked like the cause of a crash.

### Coming from an alpha

Follow the upgrade steps in the
[beta1 notes](https://github.com/devakm/OblivionRemastered_OOO/releases/tag/beta1): delete the
old OOO paks first.
