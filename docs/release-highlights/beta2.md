### A bug-fix release for beta1

beta2 fixes bugs that we and our players found in beta1. It adds no new creatures, items or
quests. It is a full install, for new players and for everyone who has beta1 or beta1.1.

### The main fixes

- **The droppable torch works as intended** when you draw a two-handed weapon, or a weapon with a shield. When you pick the torch up again with your weapon sheathed, you automatically start carrying it again. Message spam from the process is suppressed.
- **OOO's added script magic effects have their own names and icons in the menus.** Before, many of them were
  just called "Script Effect", and they all had the generic Script Effect icon. These are fixed now using an extensible system in RAX that works much like SyncMap to define the script effect icons for any mod. 
- **168 weapons, staves, robes and other items have a SyncMap model and an icon now.** Most of them are from the Shivering Isles. 
- **More chests sit flat on solid surfaces.** After recent build process changes, 47 chests, barrels and other containers in 10 dungeons hung in the air, leaned or were sunk into the floor. These are fixed now.
- **Objects that OOO removed are actually gone again.** Recent build process changes to pair UE5 and TES4 objects caused removed items to reappear. More than 70 objects are now removed again in the OOO dungeons.
- **More script messages and menus show without the `[NL]` tag,** for example after the death of Eregor. More also show variable values now, such as your current gem count during grinding and the amount of gem dust you received.
- **A crash in the console is fixed.** Using the console to get the id of some objects (vanilla or modded) can cause the game to crash. This is especially true for containers and doors. This is a base game engine bug, and RAX now prevents it.

### Installing over beta1 or beta1.1

- **Manual install:** extract the beta2 archive into your game folder and replace all files. You do
  not need to delete files first.
- **Mod Organizer 2:** replace the old OOORF mod with beta2.
- **An existing save works.** A save can keep the old position of an object in a place that you
  visited before beta2. In such a place, a chest can still hang in the air.

### Standard Edition: switch off AltarDeluxe.esp

If you do not own the Deluxe Edition, change the line `AltarDeluxe.esp` in `Plugins.txt` to
`#AltarDeluxe.esp`. If you do not change this line, OOORF's creatures and items do not get their
models. The game can then crash as soon as you leave the starter dungeon. The change also works with
an existing save. The [install guide](https://devakm.github.io/devnull/OOO/OBR/install.html) has the
details.

### Drop Lit Torches

If you hold a torch and draw a two-handed weapon, a staff or a bow, OOO makes you drop the torch.
beta2 fixes four problems:

- Your shield no longer shows next to a two-handed weapon.
- The dropped torch no longer returns to your hand when you put the weapon away.
- If you carry a shield and draw a one-handed weapon, you drop the torch at once. Before, you dropped
  the torch later, when you closed the inventory.
- OOO shows far fewer messages when you drop a torch or pick up a torch.

If you draw a one-handed weapon and carry no shield, you keep the torch in your hand.

### Names and icons for OOO's script effects

Some of OOO's magic effects run a script. The Gargoyle shards, the Geomancy spells and unique weapons
such as Light of Dawn have script effects. Before, all of OOO's script effects had the generic Script
Effect icon, and 75 of them had only the name "Script Effect".

- **Names:** the 75 effects now show the names that OOO gave them. For example, the effect of the Gust
  Shard is called "Gust of Wind".
- **Icons:** RAX now gives 191 script effects an icon that fits the effect. For example, the effect
  of the Windfist Shard has the Telekinesis icon. The effect "Geomancy" has the icon of the gem or
  metal that gives you the spell.
- **Spells with more than one effect:** the spell shows the icon of the effect with the highest
  magicka cost. This is the rule of the base game, and beta2 does not change it.

RAX reads the icons from the new file `EffectIcons/Oscuro's_Oblivion_Overhaul.ini`. beta2 installs
the `EffectIcons` folder next to the `SyncMap` folder.

### Texts

The game shows the tag `[NL]` in front of a text that it does not find in its text files.

- **Messages without `[NL]`:** the messages after the death of Eregor, the message about the jewel
  from Narind, and the message at the locked cupboard in Ma'zaddha's house. The messages of the
  Arcane Theft Shard, the Elemental Shard and the mortar and pestle are fixed too.
- **Menu choices without `[NL]`:** the weather menu of the Elemental Shard, and the menu for grinding
  gems with the mortar and pestle.
- **Item names:** more than 40 items did not have their name in the text files. They have it now, for
  example Long Fang's Pelt and the Luminary Shoes.
- **Special letters:** nine books and the names of five creatures in Lipsand Tarn now show letters
  such as "ë" correctly, for example in "Tulwë".
- **Blood Golem:** the golem that vampires summon is now called Blood Golem. Before, it was called
  Flesh Golem.
- **Notices in Anvil:** the notices now say "Countess Umbranox", and we corrected the spelling.

### Dungeons

- **Yeleri, entrance:** grass no longer grows through the stone floor.
- **Yeleri, Eregor's room:** two sarcophagi that OOO removed are gone. One of them stood around a
  brazier, so the brazier is free now. The statue and its six candles hung in the air above another
  sarcophagus. They stand on it now.
- **Cehani:** a closed gate stood in a hall where OOO has no gate. Six chests were behind the gate.
  The gate is gone. Ten chests that hung in the air or were sunk into the stone now stand on the
  stone.
- **Arondar:** in Arondar Arestenia, a base-game chest stood on a pedestal, and OOO's armory chest
  was hidden inside the pedestal. The base-game chest is gone. The armory chest stands on the
  pedestal now.
- **Deep Cover Cave:** OOO removed two campfires and two traps, but some parts of them still showed.
  The stone rings of the campfires are gone. The maces and the pressure plates of the traps are gone
  too.
- **Drowned Hopes Cave:** the stone ring of a campfire that OOO removed is gone.
- **Red Gill Cave:** OOO moved four trap planks, a candle and a bowl, but copies of them still stood
  at the old places. These copies are gone. A chest that hung in the air now stands on the floor.
- **Broken crates and barrels** that OOO removed are gone from Deep Cover Cave, Drowned Hopes Cave,
  Grave Ground Cave and Red Gill Cave.
- **Thundering Steps Cave:** there were two copies of the exit ladder. Now there is one ladder.
- **Varastal:** OOO removed a door, but the glow of the door still hung in the empty arch. The glow
  is gone.
- **Narind:** the spikes of a trap that OOO removed are gone. Nine chests that hung in the air or
  were sunk into the floor now stand on the floor.
- **Barastas:** a chest that was sunk deep into the floor now stands on the floor.
- **Blood Clot Cave:** two barrels next to a fire were sunk into the ground. They stand on the ground
  now.
- **Local map:** in 12 dungeons, north on the local map pointed in the wrong direction. It is correct
  now in these dungeons: Blood Clot Cave, Broken Tooth Cave, Dostares, Drowned Hopes Cave, Gloom Way
  Cave, Grave Ground Cave, Lipsand Tarn Sacred Halls, Narind, Red Gill Cave, Rosulas, Varastal and
  Yeleri.

### Two custom lights replaced

A custom light in a plugin can crash Oblivion Remastered. OOO still had two custom lights: the
lantern in Ocato's chambers in the Imperial City, and the light of a dropped torch. beta2 replaces
these two lights with base-game lights. We have no report of a crash from these two lights.

### Items that had no model

Most of these items used classic OOO art that does not exist in Oblivion Remastered. Each item now
has the model and the icon of a similar item. The items keep the damage and the enchantments that OOO
gave them.

- **Golden Saints:** the one-handed Aureal weapons and the Lustrous Aureal Arrow. Golden
  Saints now always carry a one-handed weapon. OOO could also give them a two-handed weapon, but
  Oblivion Remastered has no two-handed model for Golden Saints.
- **Dark Seducers:** the Mazken bows, daggers and staves, and the Beguiling Mazken Arrow.
- **Priests of Order:** the robes, the masks, and the dagger that the priests conjure. The spell that
  conjures the dagger has its name and icon now.
- **Heretics and zealots:** the axes, blades, robes and hoods.
- **Staves:** 57 staves that Grummites and heretics can carry, for example the Welkynd Staff of Frost.
- **Ghostly weapons:** the longsword, war axe, battle axe, mace and warhammer.
- **Amber and Madness matrices:** the 14 matrices that OOO adds have a model, an icon and a name. OOO
  gave 22 base-game matrices an icon that does not exist in Oblivion Remastered. These matrices have
  the base-game icon again.
- **Gargoyle shards:** the ten shards that Gargoyles can carry, for example the Windfist Shard, now
  have a gem as their model. Their icons already showed gems.
- **Single items in the Shivering Isles:** Bregor's Helmet, the Baliwog Mace, the Obelisk Shard and
  the Dark Crystals.
- **Single items in Cyrodiil:** the Hestarius Family Crest Shield, the Boots of the Void, the Valen
  Hood, and the Imperial Watch, Imperial Elite and Unfinished Blackwood Cuirasses.
- **Capes and cloaks:** the base game has no capes. OOO's capes and cloaks, for example the Crimson
  Cape, show as a hood (for now).

### Changed item values

- **Cirion's Helmet** has the same armor rating and the same enchantment at every level. Before, your
  level decided how strong the helmet was.
- **Bone arrows** do the same damage at every level. Before, your level decided the damage.
- **The Bound Bow** does more damage. It now does the same damage as in the Unofficial Oblivion
  Remastered Patch.

### New optional patch: Balanced Unleveled Rewards

[Balanced Unleveled Rewards](https://www.nexusmods.com/oblivionremastered/mods/157) gives quest
rewards the same values at every level. The new optional plugin `OOO_BUR_compatibility.esp` lets you
use Balanced Unleveled Rewards together with OOORF:

- Load `Balanced Unleveled Rewards.esp` below OOORF. Load `OOO_BUR_compatibility.esp` at the end of
  the list.
- If OOO changes a quest reward, the reward keeps OOO's values. All other quest rewards get the values
  of Balanced Unleveled Rewards.
- The Diadem of Euphoria and the Thorn Shield are exceptions. With the patch, their values are the
  same at every level. In OOORF without Balanced Unleveled Rewards, their values depend on your level.

The patch is in `Data/OptionalPatches`. You need the patch only if you use Balanced Unleveled Rewards.

### Known issues

- **Crash at the end of a loading screen:** this crash happens most often in the first few loads
  after you install new map files. The crash is older than beta1, and beta2 does not fix it.
  We have not seen this crash since beta1, but we do not know the reason. It could be the smaller
  number of pak files (97 in alpha93, 3 since beta1), or that we removed the test mods `Begone` and
  `OOO_REFRFix` from our setup, or that recent builds changed other kinds of things.
- **Strid River and West Kvatch camps:** one or two rangers float a little above their bedrolls when
  they sleep.
- **Blood Golem:** after a hit, a fire-and-shock vapour can stay around the golem for up to a minute,
  even after the golem dies.

### Check your UE4SS

OOORF needs one of these two UE4SS versions:

- **"UE4SS new" (v3.0.1-1164)**, under *Update files* on the
  [UE4SS page](https://www.nexusmods.com/oblivionremastered/mods/32). Its Git SHA is `5e627997`.
- **UE4SS v4.0.0** from [GitHub](https://github.com/UE4SS-RE/RE-UE4SS/releases/tag/v4.0.0). Its Git
  SHA is `30afe5ff`.

Look for the line with `Git SHA` near the top of `UE4SS.log`. "UE4SS stable" does not work with OOORF.
Do not go by the version number, because "UE4SS stable" also says v3.0.1.

### Coming from an alpha

Delete the old OOO paks before you install beta2. The
[beta1 notes](https://github.com/devakm/OblivionRemastered_OOO/releases/tag/beta1) have the steps.
