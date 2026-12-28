# Oscuro's Oblivion Overhaul Remastered FULL

**Oscuro's Oblivion Overhaul Remastered FULL** (OOORF) brings Oscuro's Oblivion Overhaul to Oblivion Remastered. The first part of this page is what you need to install and play it: where to download it, what to install first, and the bundled RAX mod. The last part, [For developers: the release tracker](#for-developers-the-release-tracker), is only for people who clone this repository.

## Downloading a release

Every release's `.7z` install archive is attached to its **GitHub Release** at <https://github.com/devakm/OblivionRemastered_OOO/releases>. The current release is also on [Nexus Mods](https://www.nexusmods.com/oblivionremastered/mods/5928). The Pages site at [https://devakm.github.io/devnull/OOO/OBR/](https://devakm.github.io/devnull/OOO/OBR/index.html) has a friendlier index + per-release changelog.

**Upgrading from an alpha:** delete the old OOO paks from `…\Content\Paks\~mods\` before you install. If an old map pak stays in the folder, the game can load the old map instead of the new map. The archive lists them in `old_pak_files.txt`, and [Upgrading from an alpha](docs/installation.md#upgrading-from-an-alpha) has the steps.

Install steps: [`docs/installation.md`](docs/installation.md). What the archive contains: [`docs/overview.md`](docs/overview.md).

## Dependencies

These are the runtime components a player installs separately. **None of them are bundled in the OOORF release archive**; install them before deploying OOORF. The same information is on the [Dependencies page](https://devakm.github.io/devnull/OOO/OBR/dependencies.html) and in [`docs/dependencies.md`](docs/dependencies.md).

### Required

| Dependency | Why OOORF needs it |
| ------------ | -------------------- |
| **Oblivion Remastered** | The base game (Unreal Engine 5.3), Steam version. Game Pass is not supported. |
| **[MagicLoader](https://www.nexusmods.com/oblivionremastered/mods/1966)** | OOORF ships its plugin in two complementary forms: `Oscuro's_Oblivion_Overhaul.esp` plus a per-record-type JSON family under `…\ObvData\Data\MagicLoader\` that carries localization strings and map-loading instructions. MagicLoader reads those JSONs at game start and merges them into the live record set. Required for the custom dungeons to load and for localized strings (books, creature, item, spell and location names, quest dialogue). Non-English speakers can swap the strings for their own language. |
| **[TesSyncMapInjector](https://www.nexusmods.com/oblivionremastered/mods/1272)** (UE4SS Lua mod) | Reads `…\ObvData\Data\SyncMap\Oscuro's_Oblivion_Overhaul.ini` (`<TES4 FormID>=<UE5 SoftObjectPath>` lines) at load time and binds each FormID to its UE5 asset. Required to avoid invisible or missing assets and crashes when NPCs and creatures spawn, and for every new item set. |
| **UE4SS — "UE4SS new", v3.0.1-1164** | Required from alpha92. Get it from the [UE4SS Nexus page](https://www.nexusmods.com/oblivionremastered/mods/32), under **Update files**, the file named **"UE4SS new"**; it installs over an existing UE4SS. **UE4SS v4.0.0** from [GitHub](https://github.com/UE4SS-RE/RE-UE4SS/releases/tag/v4.0.0) works too (tested with beta1.1 and beta2); later versions are not tested. The older **"UE4SS stable"** (3.0.1.a) is **not supported**: OOORF's `RAX` DLL is built for "UE4SS new" and cannot load in "UE4SS stable". The `RAX` DLL of alpha91 is not safe with "UE4SS new". TesSyncMapInjector v0.1.8 and MagicLoader v2.9 work with "UE4SS new" and with UE4SS v4.0.0. |

### Bundled UE4SS mod: RAX

`RAX` (Remastered Adjustments & eXtensions, under `…\Binaries\Win64\ue4ss\Mods\RAX\`) ships inside the OOORF archive. It is a native DLL (`dlls\main.dll`) built for "UE4SS new" v3.0.1-1164, and it works with UE4SS v4.0.0 too. Do not use it with any other UE4SS version.

#### Easy setup

1. Install "UE4SS new" (see *Required* above). Near the top, its `UE4SS.log` must show `Git SHA #5e627997` (or `#30afe5ff` if you use UE4SS v4.0.0). Do not go by the version number: "UE4SS stable" says v3.0.1 too.
2. Install the OOORF archive. From an alpha, delete the old OOO paks first (see *Downloading a release* above). RAX is in the archive; there is nothing to copy and nothing to configure.
3. Start the game once and open `…\Binaries\Win64\ue4ss\UE4SS.log`. Look for these lines:

   ```text
   [RAX] build <git sha>
   [RAX][levlist] classic level band on
   [RAX][formsplit] one form object per creature on
   [RAX][pairfix] on (default, no Mods/RAX/formsplit.json): binds a NotFoundInDatatable REFR to the cooked actor with its Guid; ...
   [RAX][equipfix] slot fix on
   [RAX][equipfix] torso fix on (...): radius 12000, every 1000 ms, ...
   [RAX][efficon] Oscuro's_Oblivion_Overhaul.esp (load index ...): 148 effects with the icon of their line, ...
   ```

   No `[RAX] build` line means the DLL did not load (usually the wrong UE4SS version).

The default install has no RAX config file. Without one, all nine fixes below are on and every debug option is off. There is nothing to clean up after a test: delete the config files you copied in and RAX is back to the default.

| Fix | The problem | What RAX does | Turn it off |
|-----|-------------|---------------|-------------|
| Custom maps | OOO's new dungeons are custom UE5 maps (`L_*_Map`) that the game's asset registry does not list, so they do not load. | At game start it reads the map lists in the MagicLoader JSON files (OOO's is `Oscuro's_Oblivion_Overhaul_CELLMAP.json`) and adds each custom interior map (`[RAX][AR] Maps: add ...` lines in `UE4SS.log`). | not possible |
| Leveled spells | NPCs and creatures can carry a leveled spell list (a spell picked by level) in their spell list. | When the game builds such an actor's spell list, RAX sends each leveled spell list on to be resolved into a real spell for that actor, and drops spell IDs that do not exist. (Antrix's fix.) | not possible |
| Leveled lists | The remaster counts a leveled list's 8-level band down from your level. Classic Oblivion counts it down from the highest entry you qualify for. When your level falls between a list's entries, the remaster leaves out the lower entries (see the skeleton example below). | For "calculate from all levels" lists it gives the game's own picker the level of the highest entry you qualify for. The game still rolls. | not possible |
| One form per creature | Creatures that share a 3D model show as the same creature. OOO's imps and gargoyles share one: a group of gargoyles shows as five Ancient Gargoyles, with that creature's name, stats and loot. Before the fix 20–28% of creatures showed as the wrong one. | Gives each creature or NPC its own copy of the shared form object. After the fix, 0 of 181 showed as the wrong one. | `formsplit.json` in `Mods\RAX\` containing `{ "enabled": false }` (pairfix stays on) |
| Placed-actor pairing (pairfix) | The game pairs each placed reference with the UE5 actor cooked into the map, through a table that lists only base-game references. A mod reference with its own cooked actor (OOO's snow tents at the Arctic camps) finds no row, so the game spawns a second, run-time copy at the same spot: two tents in one place. | When the game is about to spawn that copy, RAX finds the cooked actor with the same ID and binds the reference to it, so nothing extra spawns. It never binds an `Oblivion.esm` reference. Results go to `UE4SS.log` as `[RAX][pairfix]` lines. | `formsplit.json` in `Mods\RAX\` containing `{ "pairfix": false }`. `{ "pairfix_rebind": false }` turns off only its rebind step. |
| Torso fix | An NPC asleep in a one-piece outfit and woken by combat (for example OOO's Bosmer rangers) puts on greaves, gauntlets and boots but no cuirass. The chest stays bare until the sleep package ends, although the inventory shows the cuirass equipped. The game starts loading the cuirass, then cancels that load when it takes the outfit off. | Re-sends the cuirass equip that the game cancelled, through the game's own equip function. Upper body only. Results go to `UE4SS.log` as `[RAX][equipfix]` lines. | `equipwatch.json` in `Mods\RAX\` containing `{ "torso_fix": false }` |
| Slot fix | An NPC shows one item in a body slot while the game last asked for another, for example a shirt drawn where the NPC wears a cuirass. | When a slot (helmet, head, upper body, lower body, hands, feet) shows a different item than the newest one the game requested for it, RAX sends that request again through the game's own equip function. It needs *One form per creature* on. It does not cover an outfit that fills several slots at once (a robe over a cuirass); OOO avoids that case in its item lists. | `equipwatch.json` in `Mods\RAX\` containing `{ "slot_fix": false }` |
| Console click crash | A bug of the base game: if you click some chests and doors in the console, the game crashes. The game reads the type of the object, but these objects have no type. | Gives the game the type `NONE` for such an object. The console then shows the name and the FormID of the object, and the game does not crash. | not possible |
| Script effect icons (efficon) | The game shows the same Script Effect icon for every magic effect that runs a script. OOO has many script effects: the Gargoyle shards, the Geomancy spells, and unique weapons such as Light of Dawn. | Gives 191 of OOO's script effects an icon that fits the effect. RAX reads the icons from the file `…\ObvData\Data\EffectIcons\Oscuro's_Oblivion_Overhaul.ini`, which OOO installs. If a spell has more than one effect, the spell shows the icon of the effect with the highest magicka cost, as in the base game. Other mods can add an icon file for their own plugin. | delete or rename the `.ini` file |

**Leveled lists example.** RAX restores the classic Oblivion level band for "calculate from all levels" leveled lists: entries within 8 levels of the highest entry you qualify for. Note that the two rules only differ when your level falls between a list's entries. For example, `LL1SkeletonMelee100Pack`, the melee skeleton pack list. Its entries go up the skeleton ranks, and there's a gap between level 16 and level 26:

| Entry level | Skeleton |
|-------------|----------|
| 1 | Skeleton |
| 8 | Skeleton Guardian |
| 10 | Skeleton |
| 12 | Skeleton Hero |
| 16 | Skeleton Champion |
| 26 | Hero, Champion ×3, Lord |
| 30 | Lord ×2 |

At player level 22:

- **Remaster:** it counts 8 levels down from your level, so 14–22. The only entry in that range is the level-16 Champion, so every pack from this list is Skeleton Champions.
- **Classic (RAX levlist):** it counts 8 levels down from the highest entry you qualify for. That's 16, so the range is 8–16. Guardian, Skeleton, Hero and Champion come up a quarter of the time each.

This holds from level 21 to 25. At 25 the remaster's range (17–25) is empty, so the game falls back to the highest entry you've reached, which is still the Champion. Between levels 17 and 20 the remaster's choice shrinks from three entries to two. With levlist on, the mix stays the same until level 26, where the next entries begin.

#### What RAX writes to `UE4SS.log` by default

With no config file RAX writes no files of its own. It writes these lines to `UE4SS.log`:

| When | Lines |
|------|-------|
| Game start, once | `[RAX] build`, an on or off line per fix, about 16 `Hooked` lines, and one `[RAX][AR] Maps: add` line per custom interior map (about 200 for OOO). |
| Each custom interior load | About 7 `[RAX][AR]` lines (query, guard, load, result). |
| An actor with an OOO leveled spell or spell | `[RAX][LVSP]` lines (`PreDefer`, `Apply`, `Spell: from=...`) for each such spell: a few hundred lines after a save loads in a busy area. They stay on by design: they show the leveled-spell fix at work, and they are what to check if a creature or NPC has a missing or wrong spell. |
| pairfix | One line per save load, one line per bind (at most 200 of each kind), and a `last minute:` summary every 60 seconds while the game pairs actors. |
| formsplit | Up to 50 `own copy` lines. |
| Torso fix | 3 `[RAX][equipfix]` lines for each NPC it acts on, again when that NPC comes back within 120 m or a map loads. |
| Slot fix | A `re-sent` line and a `fixed` or `no effect` line for each slot it corrects, and a `first seen` line for an NPC whose newest equip requests name a different item than the one shown. |

#### Debug options (manual deploy)

> **Warning: the game may crash more often while logging is on.** Logging is for troubleshooting only, and it is off by default. Make a separate save before you turn a log on, turn on one log at a time, and turn it off again directly after the test.

The debug settings are **not** in the default install. From beta1.1 they ship in a separate download, `<release>_debugging_tools.7z` ("OOORF Debugging Tools" on Nexus Mods), as two ready-made sets, `OblivionRemastered\alpha92_test_optional\logging\light\` and `OblivionRemastered\alpha92_test_optional\logging\heavy\`, each laid out like the UE4SS `Mods` folder. To turn a log on, close the game, copy its `.json` file from `light\Mods\RAX\` or `heavy\Mods\RAX\` into `…\Binaries\Win64\ue4ss\Mods\RAX\` (next to `dlls\` and `enabled.txt`), then start the game. The `Mods\Begone\settings.json` and the `Mods\OOO_REFRFix\settings.json` of a set go into the installed folder of that mod the same way, and need that mod installed. Copy only the file you want; to turn the log off, delete it. The tables below explain every key.

**Which log for which question**

| Question | `light\`: fine for a normal play session | `heavy\`: only when a developer asks |
|----------|-------------------------------------------|---------------------------------------|
| The game crashes when you walk between areas or load a save | `streamwatch.json` | not needed |
| Which creature or NPC spawned here | `spawnlog.json`: one line for each spawn | `spawnlog.json`: also the positions within 100 m and every leveled-list roll (large logs) |
| Where was I, and how deep is the water | Begone `settings.json`: one entry for each spell cast | the same file, also the objects near you if you set `navtrace` to `false` |
| An NPC does not find its way | not possible | Begone `settings.json` (NavTrace). It holds one site, the Smoke Hole camp; ask the developer for the values of the place to test |
| An NPC wears the wrong armor or none | not possible | `equipwatch.json` |
| What did OOO_REFRFix move in an old save | OOO_REFRFix `settings.json`: the areas you enter and the actors it moves | the same file, also every actor at each spell cast |

**Rules for a safe test**

1. Close the game before you add or remove a settings file. The mods read them once, at game start.
2. Use one file at a time. If the game crashes, you then know which log was on.
3. Keep a heavy test to 10 to 15 minutes, at one place, and do not save over a normal save.
4. Do not use `player.moveto` while NPCs chase you. Load a save first.
5. NavTrace starts with a spell cast. Stop it with F7 before you leave the area.
6. Copy the logs before you start the game again, also after a crash: Begone empties its log at each start. Send the log, the crash folder and the name of the file that was on.
7. Delete the files you copied when the test is over.

| File | What it records | Output (under `Mods\RAX\`) |
|------|-----------------|----------------------------|
| `spawnlog.json` | Every creature and NPC as it spawns: reference and base FormID, your level, location and cell. One file per game start, with a run number per loaded save. | `spawnlogs\spawnlog_<UTC start>.csv`, `track_<UTC start>.csv`, and the `rnglog_*.csv` / `formwatch_*.csv` files of the options below |
| `streamwatch.json` | A snapshot of the world's streaming-level list (slot contents, nearby actors, recent spawns) when an entry is null or invalid. For the "null `StreamingLevels` entry" crash. Read-only. | `streamlogs\streamwatch_<UTC start>.jsonl` |
| `equipwatch.json` | What NPCs near you equip per body slot (every NPC within 40 m unless you list some), what the game draws, their AI package, and every native equip call on them. For bare or wrongly dressed NPCs. Read-only. Also holds the torso fix and slot fix settings (`torso_fix*`, `slot_fix`). | `equiplogs\equipwatch_<UTC start>.jsonl`; torso fix results go to `UE4SS.log` as `[RAX][equipfix]` lines |

**`spawnlog.json` keys**

| Key | Light | Heavy | Meaning |
|-----|-------|-------|---------|
| `enabled` | `true` | `true` | Turns the spawn logger on. |
| `interval_ms` | `1000` | `1000` | How often to look for new spawns, in milliseconds (minimum 200). |
| `include_npcs` | `true` | `true` | Also log NPCs (bandits, marauders, rangers), not only creatures. |
| `track_radius` | `0` | `10000` | Also write `track_*.csv`: your position and every creature or NPC within this many Unreal units (10000 = 100 m), with position, dead/alive state and shown name. `0` turns the track off. |
| `rng_trace` | `false` | `true` | Also record every leveled-list roll and the game's `rand`/`srand` use (`rnglog_*.csv`). Hooks game functions by address; large logs. |
| `watch_form` | `""` | `""` | Editor ID of a UE5 form (for example `"CreatureImp"`). Puts a hardware breakpoint on its FormID and logs the game code that writes and reads it (`formwatch_*.csv`). Leave empty unless you test the same-model spawn collapse. |
| `output_dir` | `"spawnlogs"` | `"spawnlogs"` | Folder under `Mods\RAX\` for the logs. RAX uses only the last folder name of the value. |

**`streamwatch.json` keys**

| Key | Both sets | Meaning |
|-----|--------------|---------|
| `enabled` | `true` | Turns the probe on. |
| `delete_listener` | `true` | Also watch for the area object being freed and capture a short call stack. |
| `spawn_history_s` | `30` | Seconds of spawn history in a snapshot (only if `spawnlog` is also on; 0 to 300). |
| `sweep_radius` | `10000` | Radius in Unreal units for the actor sweep at snapshot time (10000 = 100 m; 0 to 50000). |
| `keep_files` | `5` | Newest session files kept in `streamlogs\` (1 to 50). |

**`equipwatch.json` keys**

| Key | Heavy | Meaning |
|-----|--------------|---------|
| `enabled` | `true` | Turns the equipment probe on. Independent of `torso_fix`. |
| `interval_ms` | `500` | Scan period in milliseconds (100 to 10000). |
| `radius` | `4000` | NPCs farther than this many Unreal units (4000 = 40 m) are not recorded (0 to 100000). |
| `watch` | `[]` | Base FormIDs (NPC or creature, from any plugin) in load-order form, for example `"11007F85"`. When `watch` and `watch_refs` are both empty, every NPC within `radius` is watched; a list watches only those NPCs. |
| `watch_refs` | `[]` | Reference FormIDs (click the NPC in the console), watched in addition to `watch`. |
| `all_npcs` | `false` | `true` watches every NPC within `radius` as well as the ones listed. |
| `hooks` | `true` | Log the native equip and remove calls (`call` lines). |
| `keep_files` | `5` | Newest session files kept in `equiplogs\`. |
| `max_mb` | `50` | Per-file size cap in MB for change and call lines (1 to 1024); snapshots are always written. |
| `torso_fix` | `true` | The torso fix (on by default, also with no `equipwatch.json`). `false` turns it off. Independent of `enabled`. |
| `torso_fix_interval_ms` | `1000` | Torso fix scan period in milliseconds (100 to 10000). |
| `torso_fix_radius` | `12000` | Torso fix range in Unreal units (12000 = 120 m). |
| `torso_fix_check_ms` | `2000` | Milliseconds to wait after re-sending the cuirass before checking the upper-body slot again (250 to 30000). |
| `torso_fix_on_arrival` | `true` | Also act on an NPC first seen with leg armor and nothing on the upper body. |
| `torso_fix_max_attempts` | `2` | Re-sends tried before giving up on that NPC until its upper body holds something again (1 to 5). |
| `slot_fix` | `true` | The slot fix (on by default, also with no `equipwatch.json`). `false` turns it off. Independent of `enabled` and `torso_fix`; it uses the `torso_fix_*` interval, radius, check time and attempts. |

The set's `equipwatch.json` leaves out the `torso_fix_*` keys; the table gives their defaults. Any other key that a file leaves out keeps the value in its table, except `enabled` (off) and, in `spawnlog.json`, `rng_trace` (off) and `track_radius` (`10000`). A value out of its range is clamped to it. The files may hold `//` comments. The old key names `fix` and `fix_*` (before beta1) are ignored; RAX logs a line naming any it finds.

### Optional compatibility patches

ESPs under `…\Data\OptionalPatches\`; move one up into `…\Data\` to enable it.

| Patch ESP | Compatibility with |
| ----------- | -------------------- |
| `OOO_DeluxeEdition.esp` | Oblivion Remastered Deluxe Edition. From beta1 there is no SyncMap to swap: the file in `SyncMap - DeluxeEdition/` is the same as the installed one. |
| `OOO_OOMC_Compatibility_Patch.esp` | [Opulent Outfits: Mages of Cyrodiil](https://www.nexusmods.com/oblivionremastered/mods/4992) |
| `OOO_UORP.esp` | [The Unofficial Oblivion Remaster Patch](https://www.nexusmods.com/oblivionremastered/mods/477) |
| `OOO_UnlimitedRingsReduxPatch.esp` | [Unlimited Rings Redux](https://www.nexusmods.com/oblivionremastered/mods/2457) |
| `OOO_BUR_compatibility.esp` | [Balanced Unleveled Rewards](https://www.nexusmods.com/oblivionremastered/mods/157), from beta2. Load `Balanced Unleveled Rewards.esp` below OOORF, and this patch at the end of the list. |

`OOO_NoSeducers.esp` in the same folder needs no other mod. It keeps the Seducer out of OOO's spawn lists, for players who do not want to meet her. Enable it in the same way, and load it below `Oscuro's_Oblivion_Overhaul.esp`.

### Optional test UE4SS mods (manual deploy)

Not required for normal play; they support the alpha-testing workflow. From beta1.1 they are a separate download, `<release>_debugging_tools.7z` ("OOORF Debugging Tools" on Nexus Mods), with their install tree intact under `OblivionRemastered\alpha92_test_optional\`. To use one, extract the download somewhere and copy its folder from `alpha92_test_optional\Binaries\Win64\ue4ss\Mods\` into `OblivionRemastered\Binaries\Win64\ue4ss\Mods\`. Installing alpha92 over alpha91 does not remove the alpha91 copies; delete `Mods\Begone\` and `Mods\OOO_REFRFix\` unless you want them.

| Mod | Role |
|-----|------|
| `Begone/` | Test recording and debugging. With the shipped files it suppresses nothing (ghost suppression is baked into the map paks). See *Begone* below. |
| `OOO_REFRFix/` | Save-file migration helper for saves carrying OOO references from older alpha releases. From v2.55.0 (beta1) it writes no log unless `Mods\OOO_REFRFix\settings.json` turns it on; the alphas logged every spell cast. **The game may crash more often while logging is on.** Keys, all `false` by default: `logging`, `cast_hook` (also list every actor at each spell cast), `keep_log` (do not empty the log at the game start). The log is `C:\Temp\OOO_REFRFix.log`; create the folder `C:\Temp` first. |

#### Begone

> **Warning: the game may crash more often while logging is on.** Logging is for troubleshooting only, and it is off by default. Make a separate save before you turn a log on, turn on one log at a time, and turn it off again directly after the test.

- **UE4SS:** Begone needs "UE4SS new". On an older UE4SS it writes one `[BEGONE]` line to `UE4SS.log` that says so, and stops (from v1.6.2; v1.6.1, in the beta1 archive, wrote `ERR timer` lines at each area load instead). UE4SS v4.0.0 has the same Lua functions, but Begone is not tested there.
- **Mod Organizer 2:** MO2 installed Begone and `OOO_REFRFix` by itself from the beta1 archive on GitHub, because it moves every `ue4ss\Mods` folder in an archive into the mod. Later releases do not hold them: replace beta1 with the current release, or delete the two folders from the mod.
- **Log:** `C:\Temp\Begone.log`, emptied at each game start. Create the folder `C:\Temp` first; without it Begone logs nothing.
- **Settings:** `Mods\Begone\settings.json`, plain JSON (`//` comments allowed), read once at game start. Begone ships without one (ready-made files are in the `light\` and `heavy\` sets, see *Debug options* above), so every key below has its default: every probe, the spell cast log and NavTrace off. A key the file does not set, or sets to a value of the wrong kind, keeps its default; the first `SETTINGS` lines of the log say what Begone read.
- **Defaults:** Installed without a `settings.json`, Begone still writes a small basic log: its start lines (`SETTINGS`, `LOAD`, `BOOT`, `NAV CONFIG`), a `RESTART` line when you change area, and a `PROBE` line when the loaded interior changes or you go in or out of the water in a water cave. No setting turns that off; delete `Mods\Begone\` after the test. A spell cast writes nothing (from v1.6.0, in beta1; the alpha versions logged every cast). To record where you are with each cast, use the `light\` set's `settings.json` (`{ "cast_hook": true }`).
- **Suppression:** Begone hides the actors that any `*.json` in `Mods\Begone\Config\` or `Content\Dev\ObvData\Data\Begone\` lists. The shipped `Config\OscurosOblivionOverhaul.json` lists none, and the log shows `BOOT configs=1 levels=0 entries=0`. A higher `entries` count means an older list (for example from alpha91) is still there: delete it.

| Key | Default | Meaning |
|-----|---------|---------|
| `verbose` | `false` | Log a `MATCH` line for each matched actor and a `SUPR` line for each suppression. |
| `cast_hook` | `false` | `true` hooks the player spell cast: each cast writes an `ACTION` line and a water probe. Leave it `false` when another mod hooks the cast (`OOO_REFRFix` with its own `cast_hook` on). NavTrace needs it. |
| `dump_nearby_actors` | `false` | On each cast, log the actors within `nearby_radius` of you. |
| `nearby_radius` | `900` | Radius of that dump, Unreal units (minimum 1). |
| `dump_actor_components` | `false` | In that dump, also log the world position of each static mesh component. |
| `dump_camp_actors` | `false` | On each cast, log each actor within `camp_radius` and the position of each of its components. |
| `camp_radius` | `250` | Radius of the camp dump, Unreal units (minimum 1). |
| `navtrace` | `false` | NavTrace, a diagnostic of NPC movement at one camp (`NAV` lines). A spell cast starts it, **F7** stops it. It needs `navtrace_camp`, `navtrace_fire` and `navtrace_marker` (or `navtrace_sites`); without them it stays off. |
| `navtrace_camp` / `navtrace_fire` / `navtrace_marker` | none | The site: census centre `{"x":, "y":}`, fire point and camp marker `{"x":, "y":, "z":}`, Unreal world units. |
| `navtrace_targets` / `navtrace_fprint` | `[]` | Route-query targets and fingerprint points: `[{"id":, "x":, "y":, "z":}]`. |
| `navtrace_sites` | `[]` | More sites, `[{"name":, "camp":, "fire":, "marker":, "targets":, "census_radius":}]`; a cast picks the site nearest you. |
| `navtrace_census_radius` / `navtrace_census_every` | `2000` / `20` | Census ring radius (Unreal units) and how often it runs (every N ticks). |
| `navtrace_grid_radius` / `navtrace_period_ms` | `1500` / `500` | Navmesh grid radius around the fire, and the tick period in milliseconds (minimum 100). |
| `navtrace_cast_dumps` | `false` | With NavTrace on, a cast skips the actor and camp dumps unless this is `true` (the dumps froze the game once with NavTrace on). |
| `navtrace_live_queries` | `true` | Live navmesh queries (`QPATH`, `RAY`, `GRID`, `ROUTE`, `FPRINT`); `false` records positions and AI state only. |
| `navtrace_acc_radius` | `false` | **Keep it `false`:** `true` crashed the game. |
| `navtrace_hits` / `navtrace_hits_len` | `false` / `600` | Physics traces where an NPC stalls and at each cast (`NAV HIT`, `NAV FLOOR` lines); ray length in Unreal units. Needs NavTrace on. |

## Credits

OOORF stands on the work of many people. Thank you to:

- **Sotobrastos** — creator of classic Oscuro's Oblivion Overhaul.
- **Walker In Shadows** and **CorePC** — for keeping classic OOO supported over the years.
- **Saldron** — classic OOO for Shivering Isles.
- **[SquigM](https://www.nexusmods.com/profile/SquigM/mods?gameId=7587)** — [Gold-Blue Glass Armour and Weapons](https://www.nexusmods.com/oblivionremastered/mods/4671) and [Bronze-Black Glass Armour and Weapons](https://www.nexusmods.com/oblivionremastered/mods/5019), the bases of the BlueGlass and Obsidian sets.
- **[ProhagonCreations](https://www.nexusmods.com/profile/ProhagonCreations/mods?gameId=7587)** — [Blackened Steel Glass Armor and Weapons](https://www.nexusmods.com/oblivionremastered/mods/556), the base of the DarkMalachite and Drakefired sets.
- **Antrix** — for the inspiration and the initial version of RAX.
- **Wrye**, and all contributors to [Wrye Bash](https://github.com/wrye-bash/wrye-bash).
- **VibrantLGBT** — [MagicLoader](https://www.nexusmods.com/oblivionremastered/mods/1966).
- **Godschildgaming** — [TesSyncMapInjector](https://www.nexusmods.com/oblivionremastered/mods/1272).
- The **UE4SS** team and contributors — [RE-UE4SS](https://github.com/UE4SS-RE/RE-UE4SS).
- The developers of [FModel](https://github.com/4sval/FModel) and [retoc](https://github.com/trumank/retoc).
- **ElminsterAU** and **Robert** — for the xEdit updates.
- **shadeMe** — for the updates to CSE.
- **Arthmoor** — for the UOP and the UORP.
- **Psymon** — OOORF playtesting and Discord admin.
- **slowpard** — Discord help.
- **Tripster** — UE5 brainstorming.
- **wxMichael** — mesh fixes.
- **Davitto94** — feedback.

Special thanks to all the [classic OOO](https://www.nexusmods.com/oblivion/mods/15256) fans and contributors over the last 20+ years.

---

## For developers: the release tracker

Everything below is about this repository and its tools, not about playing the mod.

> **License:** GNU General Public License v3.0 — see [`LICENSE`](LICENSE).
> Adopted because this project depends on [Wrye Bash](https://github.com/wrye-bash/wrye-bash) (GPL v3) for TES4 plugin parsing.

This repository is a version-controlled archive of every alpha / beta / release build of OOORF. It is the source of truth for the small editable parts of every release (configs, INIs, Lua, MagicLoader JSONs, tracking metadata); binaries (paks, ESPs, DLLs, etc.) live in `dist/<tag>.7z` and are uploaded as **GitHub Release assets**.

For the architecture rationale + every design decision: [`docs/v2-design.md`](docs/v2-design.md).

### What you get

- **Editable working tree at [`release/`](release/)** — text-only mirror of the install layout. Edit JSON / INI / Lua / etc. directly in the repo.
- **Per-binary `.md` co-files** alongside every binary — track which release shipped which SHA, with direct download URL pointing at the matching GitHub Release asset.
- **Per-ESP `.records/` inventories** — structured per-record-type JSON files for every ESP/ESM. `git diff alpha85..alpha90 -- '*.records/'` shows actual armor / weapon / leveled-list / cell changes between any two releases.
- **Per-release notes at [`docs/per-release/`](docs/per-release/)** — auto-generated file-level diff + ESP content diff for every tag.
- **Manifests at [`manifests/`](manifests/)** — SHA-256 of every file (text + binary) per release; the integrity record.

### How history is organized

- One commit per release; commit subject = the release name (e.g. `alpha37`).
- One git tag per release; same name.
- Linear history on `main` from `alpha00-premerge` through the latest alpha.
- The `alpha32nex` variant lives on `variants/alpha32nex` (forked off the `alpha32` commit).

### Fetching one historical binary

To grab a binary that shipped with a specific historical release without downloading the whole `.7z`:

```powershell
py -3 scripts/fetch_binary.py --tag alpha75 release/.../Oscuro's_Oblivion_Overhaul.esp
```

This reads the binary's sibling `.md` co-file, downloads the matching `.7z` (cached at `work/_release_cache/`), extracts only the requested file, and verifies its SHA-256.

### Tooling at a glance

```
scripts/release.py          # cut a new release end-to-end (the user-facing command)
scripts/backfill_v2.py      # one-shot historical rebuild from source folders
scripts/fetch_binary.py     # grab a historical binary from its GitHub Release
scripts/gather_live.py      # stage live-install files into release/ (dry-run default; --apply, --only)
scripts/sync_pages.py       # diff-only preview of the devnull OBR pages (pages are hand-maintained)
scripts/sync_syncmap.py     # generate both SyncMap variants from OOO_SyncGen source (3-gate workflow)
scripts/publish_github.py   # standalone gh-release uploader
scripts/build_records.py    # standalone ESP inventory writer
scripts/diff_records.py     # standalone inventory diff renderer
scripts/update_cofile.py    # standalone .md co-file appender
scripts/tes4_parser.py      # Wrye Bash adapter
scripts/_wrye_bootstrap.py  # bootstraps Wrye Bash as a library
```

See [`docs/toolchain.md`](docs/toolchain.md) for the full toolchain reference and [`docs/release-process.md`](docs/release-process.md) for the runbook.

### Setup

```powershell
# 1. Python deps (runtime requirements for the parser adapter)
py -3 -m pip install -r requirements.txt

# 2. Wrye Bash checkout (GPL v3) — used as a library for TES4 parsing
git clone https://github.com/wrye-bash/wrye-bash X:\dev\wrye-bash
# OR set WRYE_BASH_MOPY env var if your checkout is elsewhere

# 3. 7-Zip + GitHub CLI (for packaging + publishing)
winget install 7zip.7zip
winget install GitHub.cli
gh auth login
```
