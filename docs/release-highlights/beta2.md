### A bug-fix release for beta1

beta2 fixes bugs that we and our players found in beta1. It adds no new creatures, items or
quests. It is a full install, for new players and for everyone who has beta1 or beta1.1.

### The main fixes

- **A crash in the console is fixed.** A click on some chests and doors while the console was
  open crashed the game. This is a bug of the base game, and RAX now prevents it.
- **Cehani: a closed gate is gone.** It stood in a hall where OOO has no gate, with six chests
  behind it.
- **More chests sit flat on solid surfaces.** After recent build process changes, 47 chests, barrels and other containers in 10 dungeons hung in the air, leaned or were sunk into the floor. These are fixed now.
- **Objects that OOO removed are actually gone again.** Recent build process changes caused removed items to reappear. More than 70 objects are now removed again in the OOO dungeons.
- **The droppable torch works as intended** when you draw a two-handed weapon, or a weapon with a shield. When you pick the torch up again with your weapon sheathed, you automatically start carrying it again. Message spam from the process is suppressed.
- **More script messages and menus show without the `[NL]` tag,** for example after the death of Eregor. More also show variable values now, such as your current gem count during grinding and the amount of gem dust you received.
- **OOO's special effects have their own names and icons in the menus.** Before, many of them were
  just called "Script Effect", and they all had the same icon. These are fixed now using an extensible system in RAX that works much like SyncMap to define the script effect icons for any mod. 
- **168 weapons, staves, robes and other items have a model and an icon now.** Most of them are
  from the Shivering Isles. OOO already gave them to its enemies and chests.

### Installing over beta1 or beta1.1

- **Manual install:** extract beta2 over it and replace all files. There is nothing to delete.
- **Mod Organizer 2:** replace the old OOORF mod with beta2.
- **An existing save works.** But a save can keep the old position of an object in a place that
  you have already visited. There, a chest can still hang in the air.

### Standard Edition: switch off AltarDeluxe.esp

If you do not own the Deluxe Edition, change the line `AltarDeluxe.esp` in `Plugins.txt` to
`#AltarDeluxe.esp`. Without this, OOORF's creatures and items do not get their models, and the
game can crash as soon as you leave the starter dungeon. You can do this with an existing save.
The [install guide](https://devakm.github.io/devnull/OOO/OBR/install.html) has the details.

### Dungeons

- **Yeleri:** no grass grows through the stone floor at the entrance. In Eregor's room, two
  sarcophagi that OOO removed are gone. The statue and its candles stand on the stone, and the
  brazier stands free.
- **Cehani:** the gate in the hall is gone, and ten chests stand on their stone.
- **Arondar:** the armory chest in Arondar Arestenia was inside its pedestal, and another chest
  stood in its place. Now the right chest stands on top.
- **Deep Cover Cave and Drowned Hopes Cave:** the stone rings of campfires that OOO removed are
  gone, and so are parts of two old traps in Deep Cover Cave. In both caves, in Red Gill Cave and
  in Grave Ground Cave, broken crates and barrels that OOO removed are gone too.
- **Red Gill Cave:** the old copies of trap planks, a candle and a bowl that OOO moved are gone.
  One of the chests hung in the air and is now on the floor.
- **Thundering Steps:** the exit ladder stood there twice.
- **Varastal:** the glow of a door that OOO removed is gone.
- **Narind:** the spikes of a trap that OOO removed are gone, and nine chests stand on the floor.
- **Barastas and Blood Clot Cave:** a chest and a barrel were sunk deep into the floor.
- **Local map:** in 12 dungeons the local map now has the north that OOO gave it. Before, it had
  the north of the base-game dungeon that the map was built from.

### Torches

If you hold a torch and draw a two-handed weapon, a staff or a bow, OOO drops the torch. Four
things are better:

- Your shield no longer shows next to a two-handed weapon.
- The dropped torch does not come back into your hand when you put the weapon away.
- When you draw a one-handed weapon with a shield, the torch drops at once, not later when you
  close the inventory. With no shield, you keep the torch in your hand.
- There are far fewer messages.

### Two custom lights replaced

A custom light in a plugin can crash Oblivion Remastered. Two were still in use: the lantern in
Ocato's chambers in the Imperial City, and the light of a dropped torch. Both are base-game
lights now. We have no crash report from either of them.

### Items that had no model

OOO's own art for these items does not exist in Oblivion Remastered. They now use the model and
the icon of a base-game item that looks like them. The name, damage and enchantment stay OOO's.

- **Shivering Isles:** weapons of the Golden Saints and Dark Seducers, 57 staves, the robes and
  masks of the Priests of Order, and the weapons and robes of heretics and zealots.
- **Amber and Madness matrices:** the 14 that OOO adds have a model, an icon and a name. 22 of the
  base game have their own icon back.
- **Golden Saints** always carry a one-handed weapon now. OOO could also give them a two-handed
  one, and the base game has no model that fits it.
- **The dagger that Priests of Order conjure** has a model, and its spell has its name and icon.
- **The ten shards of the Gargoyles** look like gems, as their icons do.
- **Cyrodiil:** a few single pieces, for example the Hestarius Family Crest Shield and the Boots of
  the Void. The base game has no capes, so OOO's capes and cloaks show as a hood.

### Names and icons for OOO's special effects

Many effects of OOO run a script: those of the shards, of unique weapons such as Light of Dawn,
and of the Geomancy spells. The game showed the same script icon for all of them, and 75 of them
were only called "Script Effect". Those 75 have their own names now, and RAX gives 191 effects a
fitting icon. For example, the Windfist Shard shows Telekinesis, and a Geomancy spell shows its
stone on the line "Geomancy". The spell itself keeps the icon of its costliest effect, as in the
base game.

The icons need the new file `EffectIcons/Oscuro's_Oblivion_Overhaul.ini`, which beta2 installs
next to the `SyncMap` folder.

### Texts

- The messages of eight scripts no longer show the `[NL]` tag: the death of Eregor, the jewel of
  Jephre, the mortar and pestle, the Arcane Theft Shard, the Elemental Shard and a locked cupboard.
- The choices in two menus have no `[NL]` tag either: the weather menu of the Elemental Shard, and
  the menu for grinding with the mortar and pestle.
- More than 40 items have their name in the text files now, for example Long Fang's Pelt and the
  Luminary Shoes. Before, it was missing there.
- Nine books and five creatures of Lipsand Tarn show letters like the "ë" in "Tulwë" correctly.
- The golem that vampires summon is named Blood Golem, not Flesh Golem.
- The notices in Anvil have corrected wording and say "Countess Umbranox".

### Changed item values

- **Cirion's Helmet** has an armor rating of 6.75 and the same enchantment at every level. Before,
  the rating was 4.25 to 8, depending on your level.
- **Bone arrows** do 17 or 18 damage at every level, depending on the type. Before, it was 11 to
  19, depending on your level.
- **The Bound Bow** does 20 damage, not 15, as in the Unofficial Oblivion Remastered Patch.

### New optional patch: Balanced Unleveled Rewards

[Balanced Unleveled Rewards](https://www.nexusmods.com/oblivionremastered/mods/157) gives quest
rewards the same values at every level. It can load after OOORF now, with the new optional plugin
`OOO_BUR_compatibility.esp`:

- Load `Balanced Unleveled Rewards.esp` below OOORF, and the patch at the end of the list.
- Rewards that OOO changes keep OOO's values. All other rewards get the values of that mod.
- There are two exceptions. With the patch, the Diadem of Euphoria and the Thorn Shield have the
  same values at every level. In OOO alone, they depend on your level.

The patch is in `Data/OptionalPatches`. You do not need it if you do not use that mod.

### Known issues

- **Crash at the end of a loading screen.** The game can crash there, most often the first few
  loads after new map files are installed. This crash is older than beta1, and beta2 does not
  fix it.
- The other known issues of
  [beta1](https://github.com/devakm/OblivionRemastered_OOO/releases/tag/beta1) are still open.

### Check your UE4SS

OOORF needs the UE4SS file named **"UE4SS new" (v3.0.1-1164)**, under *Update files* on the
[UE4SS page](https://www.nexusmods.com/oblivionremastered/mods/32), or UE4SS **v4.0.0** from
[GitHub](https://github.com/UE4SS-RE/RE-UE4SS/releases/tag/v4.0.0). "UE4SS stable" does not
work, although it says v3.0.1 too. Look near the top of `UE4SS.log` for `Git SHA #5e627997`
("UE4SS new") or `Git SHA #30afe5ff` (v4.0.0).

### Coming from an alpha

Follow the upgrade steps in the
[beta1 notes](https://github.com/devakm/OblivionRemastered_OOO/releases/tag/beta1): delete the
old OOO paks first.
