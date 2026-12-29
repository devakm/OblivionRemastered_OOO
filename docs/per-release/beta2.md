# beta2 — release notes

_Compared against `beta1.1`._

## Highlights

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

## Pak files

The archive installs these pak sets in `Content\Paks\~mods\`, each as `.pak`, `.ucas` and `.utoc`. The file lists below name the loose containers inside them.

| Pak set | Holds | Size |
|---|---|---|
| `OOO_Creatures_P` | 14 containers | 552 MiB |
| `OOO_Items_P` | 94 containers | 2,374 MiB |
| `OOO_Maps_P` | 49 containers | 758 MiB |

**Upgrading from an alpha: delete the loose OOO paks first.** Some of them have the same load priority as `OOO_Maps_P`, so an old map fix could win over the new one.

<details><summary>The 486 loose files to delete, if present</summary>

```text
AncestralItems.pak
AncestralItems.ucas
AncestralItems.utoc
AncestralMaterials.pak
AncestralMaterials.ucas
AncestralMaterials.utoc
AncientMithrilItems.pak
AncientMithrilItems.ucas
AncientMithrilItems.utoc
AncientMithrilMaterials.pak
AncientMithrilMaterials.ucas
AncientMithrilMaterials.utoc
ArcticBearCreature.pak
ArcticBearCreature.ucas
ArcticBearCreature.utoc
ArcticCamp1Exterior_P.pak
ArcticCamp1Exterior_P.ucas
ArcticCamp1Exterior_P.utoc
ArcticCamp1Landscape_P.pak
ArcticCamp1Landscape_P.ucas
ArcticCamp1Landscape_P.utoc
ArcticCamp3Exterior_P.pak
ArcticCamp3Exterior_P.ucas
ArcticCamp3Exterior_P.utoc
ArcticCamp3Landscape_P.pak
ArcticCamp3Landscape_P.ucas
ArcticCamp3Landscape_P.utoc
ArcticFurItems.pak
ArcticFurItems.ucas
ArcticFurItems.utoc
ArcticFurMaterials.pak
ArcticFurMaterials.ucas
ArcticFurMaterials.utoc
ArcticWolvesLandscape_P.pak
ArcticWolvesLandscape_P.ucas
ArcticWolvesLandscape_P.utoc
AureusItems.pak
AureusItems.ucas
AureusItems.utoc
AureusMaterials.pak
AureusMaterials.ucas
AureusMaterials.utoc
AyleidItems.pak
AyleidItems.ucas
AyleidItems.utoc
AyleidMaterials.pak
AyleidMaterials.ucas
AyleidMaterials.utoc
BGlassItems.pak
BGlassItems.ucas
BGlassItems.utoc
BGlassMaterials.pak
BGlassMaterials.ucas
BGlassMaterials.utoc
BladesEliteItems.pak
BladesEliteItems.ucas
BladesEliteItems.utoc
BladesEliteMaterials.pak
BladesEliteMaterials.ucas
BladesEliteMaterials.utoc
BloodLeatherItems.pak
BloodLeatherItems.ucas
BloodLeatherItems.utoc
BloodLeatherMaterials.pak
BloodLeatherMaterials.ucas
BloodLeatherMaterials.utoc
BlueGlassItems.pak
BlueGlassItems.ucas
BlueGlassItems.utoc
BlueGlassMaterials.pak
BlueGlassMaterials.ucas
BlueGlassMaterials.utoc
BogOgreCreature.pak
BogOgreCreature.ucas
BogOgreCreature.utoc
DaedricPrinceItems.pak
DaedricPrinceItems.ucas
DaedricPrinceItems.utoc
DaedricPrinceMaterials.pak
DaedricPrinceMaterials.ucas
DaedricPrinceMaterials.utoc
DarkMalachiteItems.pak
DarkMalachiteItems.ucas
DarkMalachiteItems.utoc
DarkMalachiteMaterials.pak
DarkMalachiteMaterials.ucas
DarkMalachiteMaterials.utoc
DraconisItems.pak
DraconisItems.ucas
DraconisItems.utoc
DraconisMaterials.pak
DraconisMaterials.ucas
DraconisMaterials.utoc
DragonborneItems.pak
DragonborneItems.ucas
DragonborneItems.utoc
DragonborneMaterials.pak
DragonborneMaterials.ucas
DragonborneMaterials.utoc
DrakefiredItems.pak
DrakefiredItems.ucas
DrakefiredItems.utoc
DrakefiredMaterials.pak
DrakefiredMaterials.ucas
DrakefiredMaterials.utoc
DreadItems.pak
DreadItems.ucas
DreadItems.utoc
DreadMaterials.pak
DreadMaterials.ucas
DreadMaterials.utoc
DremoraEliteItems.pak
DremoraEliteItems.ucas
DremoraEliteItems.utoc
DremoraEliteMaterials.pak
DremoraEliteMaterials.ucas
DremoraEliteMaterials.utoc
DurableIronItems.pak
DurableIronItems.ucas
DurableIronItems.utoc
DurableIronMaterials.pak
DurableIronMaterials.ucas
DurableIronMaterials.utoc
DurableSteelItems.pak
DurableSteelItems.ucas
DurableSteelItems.utoc
DurableSteelMaterials.pak
DurableSteelMaterials.ucas
DurableSteelMaterials.utoc
EboronItems.pak
EboronItems.ucas
EboronItems.utoc
EboronMaterials.pak
EboronMaterials.ucas
EboronMaterials.utoc
ElvenEldarItems.pak
ElvenEldarItems.ucas
ElvenEldarItems.utoc
ElvenEldarMaterials.pak
ElvenEldarMaterials.ucas
ElvenEldarMaterials.utoc
ElvenNightItems.pak
ElvenNightItems.ucas
ElvenNightItems.utoc
ElvenNightMaterials.pak
ElvenNightMaterials.ucas
ElvenNightMaterials.utoc
ElvenSkyItems.pak
ElvenSkyItems.ucas
ElvenSkyItems.utoc
ElvenSkyMaterials.pak
ElvenSkyMaterials.ucas
ElvenSkyMaterials.utoc
FrostTitanCreature.pak
FrostTitanCreature.ucas
FrostTitanCreature.utoc
GargoyleCreature.pak
GargoyleCreature.ucas
GargoyleCreature.utoc
GoblinTribalShieldsItems.pak
GoblinTribalShieldsItems.ucas
GoblinTribalShieldsItems.utoc
GoblinTribalShieldsMaterials.pak
GoblinTribalShieldsMaterials.ucas
GoblinTribalShieldsMaterials.utoc
GoldenBronzeItems.pak
GoldenBronzeItems.ucas
GoldenBronzeItems.utoc
GoldenBronzeMaterials.pak
GoldenBronzeMaterials.ucas
GoldenBronzeMaterials.utoc
GolemCreatures.pak
GolemCreatures.ucas
GolemCreatures.utoc
GraveGroundExterior_P.pak
GraveGroundExterior_P.ucas
GraveGroundExterior_P.utoc
GrayFoxItems.pak
GrayFoxItems.ucas
GrayFoxItems.utoc
GrayFoxMaterials.pak
GrayFoxMaterials.ucas
GrayFoxMaterials.utoc
HeavensFuryActivators.pak
HeavensFuryActivators.ucas
HeavensFuryActivators.utoc
HeavensFuryItems.pak
HeavensFuryItems.ucas
HeavensFuryItems.utoc
HeavensFuryLongswordItems.pak
HeavensFuryLongswordItems.ucas
HeavensFuryLongswordItems.utoc
HeavensFuryLongswordMaterials.pak
HeavensFuryLongswordMaterials.ucas
HeavensFuryLongswordMaterials.utoc
HeavensFuryMaterials.pak
HeavensFuryMaterials.ucas
HeavensFuryMaterials.utoc
HellHoundCreature.pak
HellHoundCreature.ucas
HellHoundCreature.utoc
HiddenCampExterior_P.pak
HiddenCampExterior_P.ucas
HiddenCampExterior_P.utoc
ImagoStormItems.pak
ImagoStormItems.ucas
ImagoStormItems.utoc
ImagoStormMaterials.pak
ImagoStormMaterials.ucas
ImagoStormMaterials.utoc
L_Arondar_Map.pak
L_Arondar_Map.ucas
L_Arondar_Map.utoc
L_Baras_Map.pak
L_Baras_Map.ucas
L_Baras_Map.utoc
L_BloodClotCave_Map.pak
L_BloodClotCave_Map.ucas
L_BloodClotCave_Map.utoc
L_BrokenToothCaveXX_Map.pak
L_BrokenToothCaveXX_Map.ucas
L_BrokenToothCaveXX_Map.utoc
L_Cehan_Map.pak
L_Cehan_Map.ucas
L_Cehan_Map.utoc
L_DeepCoverCav_Map.pak
L_DeepCoverCav_Map.ucas
L_DeepCoverCav_Map.utoc
L_Dostares_Map.pak
L_Dostares_Map.ucas
L_Dostares_Map.utoc
L_DrownedHopesCa_Map.pak
L_DrownedHopesCa_Map.ucas
L_DrownedHopesCa_Map.utoc
L_GloomWayCaveXX_Map.pak
L_GloomWayCaveXX_Map.ucas
L_GloomWayCaveXX_Map.utoc
L_GraveGroundCaveXX_Map.pak
L_GraveGroundCaveXX_Map.ucas
L_GraveGroundCaveXX_Map.utoc
L_LipsTarn03_Map.pak
L_LipsTarn03_Map.ucas
L_LipsTarn03_Map.utoc
L_Moranda_Identity_Map.pak
L_Moranda_Identity_Map.ucas
L_Moranda_Identity_Map.utoc
L_NarindXXX_Map.pak
L_NarindXXX_Map.ucas
L_NarindXXX_Map.utoc
L_OOOR1waterCave_Map.pak
L_OOOR1waterCave_Map.ucas
L_OOOR1waterCave_Map.utoc
L_OOOR2waterCave02_Map.pak
L_OOOR2waterCave02_Map.ucas
L_OOOR2waterCave02_Map.utoc
L_OOORCastleInterior_Map.pak
L_OOORCastleInterior_Map.ucas
L_OOORCastleInterior_Map.utoc
L_OscuroWaterCellCHMGWell0_Map.pak
L_OscuroWaterCellCHMGWell0_Map.ucas
L_OscuroWaterCellCHMGWell0_Map.utoc
L_RedGillCave_Map.pak
L_RedGillCave_Map.ucas
L_RedGillCave_Map.utoc
L_RosulasXX_Map.pak
L_RosulasXX_Map.ucas
L_RosulasXX_Map.utoc
L_ThunderingSte_Map.pak
L_ThunderingSte_Map.ucas
L_ThunderingSte_Map.utoc
L_VarastalXX_Map.pak
L_VarastalXX_Map.ucas
L_VarastalXX_Map.utoc
L_Yele_Map.pak
L_Yele_Map.ucas
L_Yele_Map.utoc
LeopardCreature.pak
LeopardCreature.ucas
LeopardCreature.utoc
LightOfDawn0Items.pak
LightOfDawn0Items.ucas
LightOfDawn0Items.utoc
LightOfDawn0Materials.pak
LightOfDawn0Materials.ucas
LightOfDawn0Materials.utoc
LightOfDawnAItems.pak
LightOfDawnAItems.ucas
LightOfDawnAItems.utoc
LightOfDawnAMaterials.pak
LightOfDawnAMaterials.ucas
LightOfDawnAMaterials.utoc
LightOfDawnBItems.pak
LightOfDawnBItems.ucas
LightOfDawnBItems.utoc
LightOfDawnBMaterials.pak
LightOfDawnBMaterials.ucas
LightOfDawnBMaterials.utoc
LightOfDawnItems.pak
LightOfDawnItems.ucas
LightOfDawnItems.utoc
LightOfDawnMaterials.pak
LightOfDawnMaterials.ucas
LightOfDawnMaterials.utoc
MarlekCampExterior_P.pak
MarlekCampExterior_P.ucas
MarlekCampExterior_P.utoc
MarlekLandscape_P.pak
MarlekLandscape_P.ucas
MarlekLandscape_P.utoc
MarshPunkCampExterior_P.pak
MarshPunkCampExterior_P.ucas
MarshPunkCampExterior_P.utoc
MarshPunkLandscape_P.pak
MarshPunkLandscape_P.ucas
MarshPunkLandscape_P.utoc
MelusGraveExterior_P.pak
MelusGraveExterior_P.ucas
MelusGraveExterior_P.utoc
NarindExterior_P.pak
NarindExterior_P.ucas
NarindExterior_P.utoc
NayonCampExterior_P.pak
NayonCampExterior_P.ucas
NayonCampExterior_P.utoc
NayonCampNorthExterior_P.pak
NayonCampNorthExterior_P.ucas
NayonCampNorthExterior_P.utoc
NayonLandscape_P.pak
NayonLandscape_P.ucas
NayonLandscape_P.utoc
NobleItems.pak
NobleItems.ucas
NobleItems.utoc
NobleMaterials.pak
NobleMaterials.ucas
NobleMaterials.utoc
ObsidianItems.pak
ObsidianItems.ucas
ObsidianItems.utoc
ObsidianMaterials.pak
ObsidianMaterials.ucas
ObsidianMaterials.utoc
OOO_CampAssets.pak
OOO_CampAssets.ucas
OOO_CampAssets.utoc
OOOExteriorNavmesh_P.pak
OOOExteriorNavmesh_P.ucas
OOOExteriorNavmesh_P.utoc
OOOWallNotices.pak
OOOWallNotices.ucas
OOOWallNotices.utoc
OOOWispColours.pak
OOOWispColours.ucas
OOOWispColours.utoc
PasswallHumanCreature.pak
PasswallHumanCreature.ucas
PasswallHumanCreature.utoc
RGlassItems.pak
RGlassItems.ucas
RGlassItems.utoc
RGlassMaterials.pak
RGlassMaterials.ucas
RGlassMaterials.utoc
SeducerCreature.pak
SeducerCreature.ucas
SeducerCreature.utoc
SeranCampExterior_P.pak
SeranCampExterior_P.ucas
SeranCampExterior_P.utoc
SeranLandscape_P.pak
SeranLandscape_P.ucas
SeranLandscape_P.utoc
ShadowMailItems.pak
ShadowMailItems.ucas
ShadowMailItems.utoc
ShadowMailMaterials.pak
ShadowMailMaterials.ucas
ShadowMailMaterials.utoc
ShadowscaleItems.pak
ShadowscaleItems.ucas
ShadowscaleItems.utoc
ShadowscaleMaterials.pak
ShadowscaleMaterials.ucas
ShadowscaleMaterials.utoc
SmokeHoleCampExterior_P.pak
SmokeHoleCampExterior_P.ucas
SmokeHoleCampExterior_P.utoc
SmokeHoleLandscape_P.pak
SmokeHoleLandscape_P.ucas
SmokeHoleLandscape_P.utoc
SnowLeopardCreature.pak
SnowLeopardCreature.ucas
SnowLeopardCreature.utoc
SnowMountainLionCreature.pak
SnowMountainLionCreature.ucas
SnowMountainLionCreature.utoc
StridRiverCampExterior_P.pak
StridRiverCampExterior_P.ucas
StridRiverCampExterior_P.utoc
StridRiverLandscape_P.pak
StridRiverLandscape_P.ucas
StridRiverLandscape_P.utoc
TheBearItems.pak
TheBearItems.ucas
TheBearItems.utoc
TheBearMaterials.pak
TheBearMaterials.ucas
TheBearMaterials.utoc
TundraWolfCreature.pak
TundraWolfCreature.ucas
TundraWolfCreature.utoc
UnfinishedAncestralItems.pak
UnfinishedAncestralItems.ucas
UnfinishedAncestralItems.utoc
UnfinishedAncestralMaterials.pak
UnfinishedAncestralMaterials.ucas
UnfinishedAncestralMaterials.utoc
UnfinishedSteelItems.pak
UnfinishedSteelItems.ucas
UnfinishedSteelItems.utoc
UnfinishedSteelMaterials.pak
UnfinishedSteelMaterials.ucas
UnfinishedSteelMaterials.utoc
UnfinishedWornSteelItems.pak
UnfinishedWornSteelItems.ucas
UnfinishedWornSteelItems.utoc
UnfinishedWornSteelMaterials.pak
UnfinishedWornSteelMaterials.ucas
UnfinishedWornSteelMaterials.utoc
ValenItems.pak
ValenItems.ucas
ValenItems.utoc
ValenMaterials.pak
ValenMaterials.ucas
ValenMaterials.utoc
VykaCampExterior_P.pak
VykaCampExterior_P.ucas
VykaCampExterior_P.utoc
WargCreature.pak
WargCreature.ucas
WargCreature.utoc
WestKvatchCampExterior_P.pak
WestKvatchCampExterior_P.ucas
WestKvatchCampExterior_P.utoc
WestKvatchLandscape_P.pak
WestKvatchLandscape_P.ucas
WestKvatchLandscape_P.utoc
WornAncestralItems.pak
WornAncestralItems.ucas
WornAncestralItems.utoc
WornAncestralMaterials.pak
WornAncestralMaterials.ucas
WornAncestralMaterials.utoc
WornDwemerItems.pak
WornDwemerItems.ucas
WornDwemerItems.utoc
WornDwemerMaterials.pak
WornDwemerMaterials.ucas
WornDwemerMaterials.utoc
WornFurItems.pak
WornFurItems.ucas
WornFurItems.utoc
WornFurMaterials.pak
WornFurMaterials.ucas
WornFurMaterials.utoc
WornIronItems.pak
WornIronItems.ucas
WornIronItems.utoc
WornIronMaterials.pak
WornIronMaterials.ucas
WornIronMaterials.utoc
WornLeatherItems.pak
WornLeatherItems.ucas
WornLeatherItems.utoc
WornLeatherMaterials.pak
WornLeatherMaterials.ucas
WornLeatherMaterials.utoc
WornSteelItems.pak
WornSteelItems.ucas
WornSteelItems.utoc
WornSteelMaterials.pak
WornSteelMaterials.ucas
WornSteelMaterials.utoc
YeleriExterior_P.pak
YeleriExterior_P.ucas
YeleriExterior_P.utoc
```

</details>

## Summary

- **Dungeon map paks rebuilt (18 paks / 34 zones):** L_Arondar_Map, L_Baras_Map, L_BloodClotCave_Map, L_BrokenToothCaveXX_Map, L_Cehan_Map, L_DeepCoverCav_Map, L_Dostares_Map, L_DrownedHopesCa_Map, L_GloomWayCaveXX_Map, L_GraveGroundCaveXX_Map, L_LipsTarn03_Map, L_NarindXXX_Map, L_RedGillCave_Map, L_RosulasXX_Map, L_ThunderingSte_Map, L_VarastalXX_Map, L_Yele_Map, YeleriExterior_P
- **SyncMap:** ~0 asset remappings (+179 -0) — see below
- **MagicLoader `Oscuro's_Oblivion_Overhaul_ARMO.json`:** +5 -0 ~0 display names
- **UE5-layer ghost suppression (static, baked into map paks):** net +58 entries
- **ESP records:** see ESP changes section(s) below

## File-level changes

- Added: 2
- Removed: 0
- Changed: 47

### Added (2)

- `OblivionRemastered/Content/Dev/ObvData/Data/EffectIcons/Oscuro's_Oblivion_Overhaul.ini`
- `OblivionRemastered/Content/Dev/ObvData/Data/OptionalPatches/OOO_BUR_compatibility.esp`

### Changed (47)

- `OblivionRemastered/Binaries/Win64/ue4ss/Mods/RAX/dlls/main.dll`
- `OblivionRemastered/Content/Dev/ObvData/Data/MagicLoader/Oscuro's_Oblivion_Overhaul_AMMO.json`
- `OblivionRemastered/Content/Dev/ObvData/Data/MagicLoader/Oscuro's_Oblivion_Overhaul_ARMO.json`
- `OblivionRemastered/Content/Dev/ObvData/Data/MagicLoader/Oscuro's_Oblivion_Overhaul_BOOK.json`
- `OblivionRemastered/Content/Dev/ObvData/Data/MagicLoader/Oscuro's_Oblivion_Overhaul_CLOT.json`
- `OblivionRemastered/Content/Dev/ObvData/Data/MagicLoader/Oscuro's_Oblivion_Overhaul_CREA.json`
- `OblivionRemastered/Content/Dev/ObvData/Data/MagicLoader/Oscuro's_Oblivion_Overhaul_MISC.json`
- `OblivionRemastered/Content/Dev/ObvData/Data/MagicLoader/Oscuro's_Oblivion_Overhaul_SCPT.json`
- `OblivionRemastered/Content/Dev/ObvData/Data/OptionalPatches/SyncMap - DeluxeEdition/Oscuro's_Oblivion_Overhaul.ini`
- `OblivionRemastered/Content/Dev/ObvData/Data/Oscuro's_Oblivion_Overhaul.esp`
- `OblivionRemastered/Content/Dev/ObvData/Data/SyncMap/Oscuro's_Oblivion_Overhaul.ini`
- `OblivionRemastered/Content/Paks/~mods/L_Arondar_Map.ucas`
- `OblivionRemastered/Content/Paks/~mods/L_Arondar_Map.utoc`
- `OblivionRemastered/Content/Paks/~mods/L_Baras_Map.ucas`
- `OblivionRemastered/Content/Paks/~mods/L_Baras_Map.utoc`
- `OblivionRemastered/Content/Paks/~mods/L_BloodClotCave_Map.ucas`
- `OblivionRemastered/Content/Paks/~mods/L_BloodClotCave_Map.utoc`
- `OblivionRemastered/Content/Paks/~mods/L_BrokenToothCaveXX_Map.ucas`
- `OblivionRemastered/Content/Paks/~mods/L_BrokenToothCaveXX_Map.utoc`
- `OblivionRemastered/Content/Paks/~mods/L_Cehan_Map.ucas`
- `OblivionRemastered/Content/Paks/~mods/L_Cehan_Map.utoc`
- `OblivionRemastered/Content/Paks/~mods/L_DeepCoverCav_Map.ucas`
- `OblivionRemastered/Content/Paks/~mods/L_DeepCoverCav_Map.utoc`
- `OblivionRemastered/Content/Paks/~mods/L_Dostares_Map.ucas`
- `OblivionRemastered/Content/Paks/~mods/L_Dostares_Map.utoc`
- `OblivionRemastered/Content/Paks/~mods/L_DrownedHopesCa_Map.ucas`
- `OblivionRemastered/Content/Paks/~mods/L_DrownedHopesCa_Map.utoc`
- `OblivionRemastered/Content/Paks/~mods/L_GloomWayCaveXX_Map.ucas`
- `OblivionRemastered/Content/Paks/~mods/L_GloomWayCaveXX_Map.utoc`
- `OblivionRemastered/Content/Paks/~mods/L_GraveGroundCaveXX_Map.ucas`
- `OblivionRemastered/Content/Paks/~mods/L_GraveGroundCaveXX_Map.utoc`
- `OblivionRemastered/Content/Paks/~mods/L_LipsTarn03_Map.ucas`
- `OblivionRemastered/Content/Paks/~mods/L_LipsTarn03_Map.utoc`
- `OblivionRemastered/Content/Paks/~mods/L_NarindXXX_Map.ucas`
- `OblivionRemastered/Content/Paks/~mods/L_NarindXXX_Map.utoc`
- `OblivionRemastered/Content/Paks/~mods/L_RedGillCave_Map.ucas`
- `OblivionRemastered/Content/Paks/~mods/L_RedGillCave_Map.utoc`
- `OblivionRemastered/Content/Paks/~mods/L_RosulasXX_Map.ucas`
- `OblivionRemastered/Content/Paks/~mods/L_RosulasXX_Map.utoc`
- `OblivionRemastered/Content/Paks/~mods/L_ThunderingSte_Map.ucas`
- `OblivionRemastered/Content/Paks/~mods/L_ThunderingSte_Map.utoc`
- `OblivionRemastered/Content/Paks/~mods/L_VarastalXX_Map.ucas`
- `OblivionRemastered/Content/Paks/~mods/L_VarastalXX_Map.utoc`
- `OblivionRemastered/Content/Paks/~mods/L_Yele_Map.ucas`
- `OblivionRemastered/Content/Paks/~mods/L_Yele_Map.utoc`
- `OblivionRemastered/Content/Paks/~mods/YeleriExterior_P.ucas`
- `OblivionRemastered/Content/Paks/~mods/YeleriExterior_P.utoc`

## SyncMap asset remappings — +179 -0 ~0

FormID → UE5 asset mappings (TesSyncMapInjector). Changed entries re-point existing FormIDs at new item-set visuals, grouped by target set.

### Added (179)

- `000F08`: `SE30AmberSwordMatrix`
- `000F09`: `SE30AmberSwordMatrix`
- `0020C9`: `EboronBoots`
- `002A8A`: `UpperRobe02hood`
- `002A8B`: `UpperRobe02hood`
- `003F24`: `SE30AmberSwordMatrix`
- `003F25`: `SE30AmberHammerMatrix`
- `003F26`: `SE30AmberHammerMatrix`
- `003F27`: `SE30AmberHammerMatrix`
- `00AD1E`: `SE30MadnessAxeMatrix`
- `00AD1F`: `SE30MadnessAxeMatrix`
- `00AD20`: `SE30MadnessSwordMatrix`
- `00AD21`: `SE30MadnessSwordMatrix`
- `00AD22`: `SE30MadnessAxeMatrix`
- `00AD23`: `SE30MadnessAxeMatrix`
- `00C1D7`: `SE30MadnessHelmetMatrix`
- `0116FA`: `ImperialPalaceCuirass`
- `0116FB`: `ImperialPalaceCuirass`
- `012AFE`: `SE30AmberBowMatrix`
- `01882E`: `ImperialPalaceCuirass`
- `0191D6`: `SEMadnessSword1`
- `0191D7`: `WeapDaedricBattleAxe`
- `0191D8`: `WeapDaedricMace`
- `0191D9`: `WeapDaedricWarHammer`
- `0191DB`: `SEMadnessAxe1`
- `025BBB`: `OrcishShield`
- `02AEF4`: `WeapGlassWarAxe`
- `02AEF5`: `WeapGlassWarAxe`
- `02AEF6`: `WeapGlassWarAxe`
- `02AEF7`: `WeapGlassWarAxe`
- `02AF12`: `WeapDaedricDagger`
- `02AF13`: `WeapDaedricShortsword`
- `02AF14`: `WeapDaedricLongsword`
- `02AF15`: `WeapDaedricDagger`
- `02AF16`: `WeapDaedricShortsword`
- `02AF17`: `WeapDaedricLongsword`
- `02AF18`: `WeapDaedricDagger`
- `02AF19`: `WeapDaedricLongsword`
- `02AF1A`: `WeapDaedricShortsword`
- `02AF1B`: `WeapDaedricDagger`
- `02AF1C`: `WeapDaedricLongsword`
- `02AF1D`: `WeapDaedricShortsword`
- `033FD7`: `Gem5EmeraldFlawless`
- `037637`: `SEPriestBoundDagger`
- `037D46`: `SEOrderPriestHood`
- `037D47`: `SEOrderPriestHood`
- `037D48`: `SEOrderPriestHood`
- `037D49`: `SEOrderPriestHood`
- `037D4A`: `SEOrderPriestRobe`
- `037D4B`: `SEOrderPriestRobe`
- `037D4C`: `SEOrderPriestRobe`
- `037D4D`: `SEOrderPriestRobe`
- `037D4E`: `SEOrderPriestRobe`
- `037D4F`: `SEOrderPriestRobe`
- `037D62`: `SEOrderPriestHood`
- `037D63`: `SEOrderPriestRobe`
- `038467`: `SE03FocusCrystal`
- `03DA2C`: `BlackHood`
- `03DA2D`: `SEHereticHood`
- `03DA2E`: `UpperRobe02hood`
- `03DA2F`: `UpperRobe02hood`
- `03DA30`: `LowerRobe05hood`
- `03DDFC`: `BlackHood`
- `043EE7`: `SEAmberHelmet5`
- `045B0D`: `SEGoldenSaintArrow7`
- `04621A`: `SEGoldenSaint1Waraxe`
- `04621B`: `SEGoldenSaint3Shortsword`
- `04621C`: `SEGoldenSaint2Mace`
- `04621D`: `SEGoldenSaint4Longsword`
- `046249`: `SEGoldenSaint4Longsword`
- `04624A`: `SEGoldenSaint2Mace`
- `04624B`: `SEGoldenSaint3Shortsword`
- `04624C`: `SEGoldenSaint1Waraxe`
- `046252`: `SEGoldenSaint4Longsword`
- `046253`: `SEGoldenSaint2Mace`
- `046254`: `SEGoldenSaint3Shortsword`
- `046255`: `SEGoldenSaint1Waraxe`
- `04625B`: `SEGoldenSaint4Longsword`
- `04625C`: `SEGoldenSaint2Mace`
- `04625D`: `SEGoldenSaint3Shortsword`
- `04625E`: `SEGoldenSaint1Waraxe`
- `046264`: `SEGoldenSaint4Longsword`
- `046265`: `SEGoldenSaint2Mace`
- `046266`: `SEGoldenSaint3Shortsword`
- `046267`: `SEGoldenSaint1Waraxe`
- `04696B`: `SEDarkSeducerBow`
- `04696D`: `WeapEbonyDagger`
- `046971`: `StaffofTurnUndeadArea`
- `046980`: `SEDarkSeducerBow`
- `046982`: `WeapEbonyDagger`
- `046986`: `StaffofTurnUndeadArea`
- `046994`: `SEDarkSeducerBow`
- `046996`: `WeapEbonyDagger`
- `04699A`: `StaffofTurnUndeadArea`
- `04699E`: `SEDarkSeducerBow`
- `0469A0`: `WeapEbonyDagger`
- `0469A4`: `StaffofTurnUndeadArea`
- `0469A8`: `SEDarkSeducerBow`
- `0469AA`: `WeapEbonyDagger`
- `0469AE`: `StaffofTurnUndeadArea`
- `0485D8`: `BlackwoodCuirass`
- `048FE3`: `BlackHood`
- `06EA1B`: `Gem6DiamondFlawless`
- `06EA1C`: `Gem1PearlFlawless`
- `06EA1D`: `Gem3RubyFlawless`
- `06EA1E`: `Gem3RubyFlawless`
- `06EA1F`: `Gem2TopazFlawless`
- `06EA20`: `Gem2TopazFlawless`
- `06EA21`: `Gem2TopazFlawless`
- `06EA22`: `Gem4SapphireFlawless`
- `06EA23`: `Gem4SapphireFlawless`
- `06EA24`: `Gem5EmeraldFlawless`
- `0A6F57`: `SEDarkSeducerArrow8`
- `0B39D5`: `SEZealotHood`
- `0B39D6`: `SEHereticHood`
- `0B39D9`: `SEHereticHood`
- `0B39DB`: `LowerRobe02`
- `0B39DC`: `SEHereticRobe`
- `0B39E1`: `SEZealotRobe`
- `0C4344`: `SEGrummiteMace`
- `0CD37C`: `StaffofShockDamageGreater`
- `0CD37E`: `StaffofFrostDamageGreater`
- `0CD37F`: `StaffoftheHealer`
- `0CD380`: `StaffofSilenceGreater`
- `0CDA7C`: `StaffofFrostDamage`
- `0CDA7D`: `StaffofShockDamage`
- `0CDA7E`: `StaffofDamageHealthGreater`
- `0CDA7F`: `StaffofDrainFatigueGreater`
- `0CDA80`: `StaffofDrainMagickaGreater`
- `0CDA81`: `StaffofSilenceGreater`
- `0CDA82`: `StaffofDamageHealthGreater`
- `0CDA87`: `StaffofFireDamageGreater`
- `0CDA88`: `StaffofFrostDamageGreater`
- `0CDA89`: `StaffofShockDamageGreater`
- `0CDA8A`: `StaffofSilenceGreater`
- `0CDA8B`: `StaffofDisintegrateWeaponGreater`
- `0CDA8C`: `StaffofDamageFatigueGreater`
- `0CDA8D`: `StaffofFrostDamageArea`
- `0CDA8E`: `StaffofFireDamageAreaGreater`
- `0CDA8F`: `StaffofDisintegrateWeaponGreater`
- `0CDA92`: `StaffoftheMundane`
- `0CDA93`: `StaffofSilenceGreater`
- `0CDA94`: `StaffofDamageHealthGreater`
- `0CDA95`: `StaffofWithering`
- `0CDA96`: `StaffofWeakness`
- `0CDA97`: `StaffofWithering`
- `0CDA98`: `StaffoftheMundane`
- `0CDA99`: `StaffofSilenceGreater`
- `0CDA9D`: `StaffofDamageHealthGreater`
- `0CDA9E`: `StaffofFrostDamageAreaGreater`
- `0CDA9F`: `StaffofShockDamageAreaGreater`
- `0CDAA0`: `StaffofFireDamageAreaGreater`
- `0CDAA3`: `StaffofFrostDamageAreaLesser`
- `0CDAA4`: `StaffofShockDamageAreaLesser`
- `0CDAA5`: `StaffofDamageHealthLesser`
- `0CDAA6`: `StaffofFireDamageAreaLesser`
- `0CDAA7`: `StaffofDrainMagickaLesser`
- `0CDAA8`: `StaffofDrainAgilityLesser`
- `0CDAA9`: `StaffofDrainFatigueLesser`
- `0CDAAA`: `StaffofBurdenLesser`
- `0CDAAB`: `StaffofDamageAgilityLesser`
- `0CDAAC`: `StaffofDamageIntelligenceLesser`
- `0CDAAD`: `StaffofDamageEnduranceLesser`
- `0CDAAE`: `StaffofDrainWillpowerLesser`
- `0CDAAF`: `StaffofDrainStrengthLesser`
- `0CDAB0`: `StaffofDrainSpeedLesser`
- `0CDAB1`: `StaffofFrostDamage`
- `0CDAB2`: `StaffofShockDamage`
- `0CDAB3`: `StaffofFireDamage`
- `0CDAB4`: `StaffofDamageFatigue`
- `0CDAB5`: `StaffofSilence`
- `0CE1B7`: `StaffofVulnerability`
- `0CE1B8`: `StaffofWeakness`
- `0CE8C8`: `StaffofFrostDamageGreater`
- `0CE8C9`: `StaffofShockDamageGreater`
- `0CE8CA`: `StaffofDamageHealthGreater`
- `0CE8CB`: `StaffofFireDamageGreater`
- `12D187`: `SEHereticRobe`
- `12D188`: `SEHereticRobe`

## MagicLoader changes

Display-name (`FullNames`) changes in the MagicLoader JSON exports.

### `Oscuro's_Oblivion_Overhaul_ARMO.json` — +5 -0 ~0

- + `LOC_FN_CMIronBattleShield09OOO2` = "Ranger's Insignia Shield"
- + `LOC_FN_DaedricHelmetLavaNoGlow` = "Daedric Prince Helmet"
- + `LOC_FN_ImperialPalaceCuirassCapePurple` = "Imperial Watch Cuirass"
- + `LOC_FN_ImperialPalaceCuirassCapePurpleGuard` = "Imperial Elite Cuirass"
- + `LOC_FN_ImperialPalaceCuirassCapeWhite` = "Imperial Watch Cuirass"

## Map cell changes since `beta1.1`

Each OOO cell layers TES4-injected OOO content over UE5-baked remaster geometry; these reconcile the two so each object renders from exactly one layer. Sourced from MapClone configs (baseline `bc59c4c0b7ae`).

- **TES4 REFR suppression** — disable OOO REFRs that *duplicate* UE5-baked architecture (drop the TES4 twin, keep the UE5 copy).
- **UE5-layer ghost suppression (static)** — remove UE5-baked actors with *no* TES4 counterpart (drop the UE5 ghost, keep TES4). Applied at build time by MapClone's static patcher and baked into the map paks; the Begone UE4SS mod no longer suppresses anything at runtime.
- **Position overrides** — re-seat OOO REFRs (chests/furniture) left floating once a supporting STAT was disabled.

### UE5-layer ghost suppression (static, baked into map paks)

net +58 entries (1371 → 1429; 46 → 48 cells)

- **L_DeepCoverCav**: +12 (total 114)
- **L_DeepCoverCav02**: +12 (total 118)
- **L_DrownedHopesCa**: +11 (total 144)
- **L_RedGillCave**: +8 (total 41)
- **L_Cehan**: +2 (total 15)
- **L_GraveGroundCaveXX**: +2 (total 36)
- **L_Yele03**: +2 (total 11)
- **L_Arondar03**: +1 (total 10)
- **L_BloodClotCave02**: +1 (total 22)
- **L_DeepCoverCav02_Del**: +1 (total 1) *(new cell)*
- **L_GloomWayCaveXX**: +1 (total 95)
- **L_NarindXXX**: +1 (total 9)
- **L_Rosulas02XX**: +1 (total 13)
- **L_RosulasXX**: +1 (total 33)
- **L_ThunderingSte02**: +1 (total 21)
- **L_VarastalXX_Li**: +1 (total 1) *(new cell)*

## ESP changes — `Oscuro's_Oblivion_Overhaul.esp`

### Ammunition (AMMO) — +0 -0 ~2

**Changed:**

- `OOOSEGoldenSaintArrow9` (FormID `045B0D`) — "LOC_FN_OOOSEGoldenSaintArrow9" — `full`: `'Lustrous Aureal Arrow'` → `'LOC_FN_OOOSEGoldenSaintArrow9'`
- `OOOSEDarkSeducerArrow9` (FormID `0A6F57`) — "LOC_FN_OOOSEDarkSeducerArrow9" — `full`: `'Beguiling Mazken Arrow'` → `'LOC_FN_OOOSEDarkSeducerArrow9'`

### Armor (ARMO) — +0 -0 ~4

**Changed:**

- `CMIronBattleShield09OOO2` (FormID `00BE58`) — "LOC_FN_CMIronBattleShield09OOO2" — `full`: `"Ranger's Insignia Shield"` → `'LOC_FN_CMIronBattleShield09OOO2'`
- `ImperialPalaceCuirassCapePurple` (FormID `0116FA`) — "LOC_FN_ImperialPalaceCuirassCapePurple" — `full`: `'Imperial Watch Cuirass'` → `'LOC_FN_ImperialPalaceCuirassCapePurple'`
- `ImperialPalaceCuirassCapeWhite` (FormID `0116FB`) — "LOC_FN_ImperialPalaceCuirassCapeWhite" — `full`: `'Imperial Watch Cuirass'` → `'LOC_FN_ImperialPalaceCuirassCapeWhite'`
- `ImperialPalaceCuirassCapePurpleGuard` (FormID `01882E`) — "LOC_FN_ImperialPalaceCuirassCapePurpleGuard" — `full`: `'Imperial Elite Cuirass'` → `'LOC_FN_ImperialPalaceCuirassCapePurpleGuard'`

### Clothing (CLOT) — +0 -0 ~19

**Changed:**

- `OOOSeducerClean` (FormID `0015A9`) — "LOC_FN_OOOSeducerClean" — `full`: `'Cleaning Token'` → `'LOC_FN_OOOSeducerClean'`
- `CrimsonCapeOOO` (FormID `002A8A`) — "LOC_FN_CrimsonCapeOOO" — `full`: `'Crimson Cape'` → `'LOC_FN_CrimsonCapeOOO'`
- `CrimsonCloakOOO` (FormID `002A8B`) — "LOC_FN_CrimsonCloakOOO" — `full`: `'Crimson Cloak'` → `'LOC_FN_CrimsonCloakOOO'`
- `OOOSE35BrithaurShirt` (FormID `0128B7`) — "LOC_FN_OOOSE35BrithaurShirt" — `full`: `'Shirt'` → `'LOC_FN_OOOSE35BrithaurShirt'`
- `OOOSEOrderShardBlocker` (FormID `03846A`) — "LOC_FN_OOOSEOrderShardBlocker" — `full`: `'Copper Ring'` → `'LOC_FN_OOOSEOrderShardBlocker'`
- `XOOONPCBlackCapeTinyLegionPC` (FormID `03DA2C`) — "LOC_FN_XOOONPCBlackCapeTinyLegionPC" — `full`: `'Black Legion Cape'` → `'LOC_FN_XOOONPCBlackCapeTinyLegionPC'`
- `XOOONPCBlueCapeTinyLegionPC` (FormID `03DA2D`) — "LOC_FN_XOOONPCBlueCapeTinyLegionPC" — `full`: `'Blue Legion Cape'` → `'LOC_FN_XOOONPCBlueCapeTinyLegionPC'`
- `XOOONPCPurpleCapeTinyLegionPC` (FormID `03DA2E`) — "LOC_FN_XOOONPCPurpleCapeTinyLegionPC" — `full`: `'Purple Legion Cape'` → `'LOC_FN_XOOONPCPurpleCapeTinyLegionPC'`
- `XOOONPCRedCapeTinyLegionPC` (FormID `03DA2F`) — "LOC_FN_XOOONPCRedCapeTinyLegionPC" — `full`: `'Red Legion Cape'` → `'LOC_FN_XOOONPCRedCapeTinyLegionPC'`
- `XOOONPCWhiteCapeLegionPC` (FormID `03DA30`) — "LOC_FN_XOOONPCWhiteCapeLegionPC" — `full`: `'White Legion Cape'` → `'LOC_FN_XOOONPCWhiteCapeLegionPC'`
- `BlackandRedCloakOOO` (FormID `048FE3`) — "LOC_FN_BlackandRedCloakOOO" — `full`: `'Black and Red Cloak'` → `'LOC_FN_BlackandRedCloakOOO'`
- `OOOSE11LuminaryShoes` (FormID `05C930`) — "LOC_FN_OOOSE11LuminaryShoes" — `full`: `'Luminary Shoes'` → `'LOC_FN_OOOSE11LuminaryShoes'`
- `OOOSEZealotHood3` (FormID `0B39D5`) — "LOC_FN_OOOSEZealotHood3" — `full`: `'Zealot Proselytizer Hood'` → `'LOC_FN_OOOSEZealotHood3'`
- `OOOSEHereticHood3` (FormID `0B39D6`) — "LOC_FN_OOOSEHereticHood3" — `full`: `'Heretic Crusader Hood'` → `'LOC_FN_OOOSEHereticHood3'`
- `OOOSEHereticHood1` (FormID `0B39D7`) — "LOC_FN_OOOSEHereticHood1" — `full`: `'Heretic Novice Hood'` → `'LOC_FN_OOOSEHereticHood1'`
- `OOOSEHereticHood5` (FormID `0B39D9`) — "LOC_FN_OOOSEHereticHood5" — `full`: `'Heretic Transformed Hood'` → `'LOC_FN_OOOSEHereticHood5'`
- `OOOSEHereticRobe1` (FormID `0B39DB`) — "LOC_FN_OOOSEHereticRobe1" — `full`: `'Heretic Novice Robe'` → `'LOC_FN_OOOSEHereticRobe1'`
- `OOOSEHereticRobe3` (FormID `0B39DC`) — "LOC_FN_OOOSEHereticRobe3" — `full`: `'Heretic Crusader Robe'` → `'LOC_FN_OOOSEHereticRobe3'`
- `OOOSEZealotRobe3` (FormID `0B39E1`) — "LOC_FN_OOOSEZealotRobe3" — `full`: `'Zealot Proselytizer Robe'` → `'LOC_FN_OOOSEZealotRobe3'`

### Light (LIGH) — +0 -0 ~1

**Changed:**

- `Torchkeyold` (FormID `00651E`) — "LOC_FN_Torchkeyold" — `full`: `'Old Torch Key'` → `'LOC_FN_Torchkeyold'`

### Leveled Item List (LVLI) — +0 -0 ~1

**Changed:**

- `SELL0NPCGoldenSaintWeaponLvl100` (FormID `041517`) — - entry: level 1 × 1 → `0470C5`

### Magic Effect (MGEF) — +0 -0 ~1

**Changed:**

- `BW08` (FormID `094008`) — "LOC_FN_BW08" — `full`: `'Bound Priest Dagger'` → `'LOC_FN_BW08'`

### Misc Item (MISC) — +0 -0 ~18

**Changed:**

- `OOOSE30AmberShortswordMatrix` (FormID `000F08`) — "LOC_FN_OOOSE30AmberShortswordMatrix" — `full`: `'Amber Shortsword Matrix'` → `'LOC_FN_OOOSE30AmberShortswordMatrix'`
- `OOOSE30AmberClaymoreMatrix` (FormID `000F09`) — "LOC_FN_OOOSE30AmberClaymoreMatrix" — `full`: `'Amber Claymore Matrix'` → `'LOC_FN_OOOSE30AmberClaymoreMatrix'`
- `OOOSE30AmberDaggerMatrix` (FormID `003F24`) — "LOC_FN_OOOSE30AmberDaggerMatrix" — `full`: `'Amber Dagger Matrix'` → `'LOC_FN_OOOSE30AmberDaggerMatrix'`
- `OOOSE30AmberWarAxeMatrix` (FormID `003F25`) — "LOC_FN_OOOSE30AmberWarAxeMatrix" — `full`: `'Amber War Axe Matrix'` → `'LOC_FN_OOOSE30AmberWarAxeMatrix'`
- `OOOSE30AmberBattleAxeMatrix` (FormID `003F26`) — "LOC_FN_OOOSE30AmberBattleAxeMatrix" — `full`: `'Amber Battle Axe Matrix'` → `'LOC_FN_OOOSE30AmberBattleAxeMatrix'`
- `OOOSE30AmberStaffMatrix` (FormID `003F27`) — "LOC_FN_OOOSE30AmberStaffMatrix" — `full`: `'Amber Staff Matrix'` → `'LOC_FN_OOOSE30AmberStaffMatrix'`
- `OOOSE30MadnessBattleAxeMatrix` (FormID `00AD1E`) — "LOC_FN_OOOSE30MadnessBattleAxeMatrix" — `full`: `'Madness Battle Axe Matrix'` → `'LOC_FN_OOOSE30MadnessBattleAxeMatrix'`
- `OOOSE30MadnessStaffMatrix` (FormID `00AD1F`) — "LOC_FN_OOOSE30MadnessStaffMatrix" — `full`: `'Madness Staff Matrix'` → `'LOC_FN_OOOSE30MadnessStaffMatrix'`
- `OOOSE30MadnessDaggerMatrix` (FormID `00AD20`) — "LOC_FN_OOOSE30MadnessDaggerMatrix" — `full`: `'Madness Dagger Matrix'` → `'LOC_FN_OOOSE30MadnessDaggerMatrix'`
- `OOOSE30MadnessShortswordMatrix` (FormID `00AD21`) — "LOC_FN_OOOSE30MadnessShortswordMatrix" — `full`: `'Madness Shortsword Matrix'` → `'LOC_FN_OOOSE30MadnessShortswordMatrix'`
- `OOOSE30MadnessWarhammerMatrix` (FormID `00AD22`) — "LOC_FN_OOOSE30MadnessWarhammerMatrix" — `full`: `'Madness Warhammer Matrix'` → `'LOC_FN_OOOSE30MadnessWarhammerMatrix'`
- `OOOSE30MadnessMaceMatrix` (FormID `00AD23`) — "LOC_FN_OOOSE30MadnessMaceMatrix" — `full`: `'Madness Mace Matrix'` → `'LOC_FN_OOOSE30MadnessMaceMatrix'`
- `OOOSE30MadnessHelmetOpenMatrix` (FormID `00C1D7`) — "LOC_FN_OOOSE30MadnessHelmetOpenMatrix" — `full`: `'Madness Open Helmet Matrix'` → `'LOC_FN_OOOSE30MadnessHelmetOpenMatrix'`
- `OOOSE30AmberLongbowMatrix` (FormID `012AFE`) — "LOC_FN_OOOSE30AmberLongbowMatrix" — `full`: `'Amber Composite Bow Matrix'` → `'LOC_FN_OOOSE30AmberLongbowMatrix'`
- `WolfPeltWargGiant` (FormID `02929A`) — "LOC_FN_WolfPeltWargGiant" — `full`: `"Long Fang's Pelt"` → `'LOC_FN_WolfPeltWargGiant'`
- `OOOSEObeliskShard` (FormID `038467`) — "LOC_FN_OOOSEObeliskShard" — `full`: `'Obelisk Shard'` → `'LOC_FN_OOOSEObeliskShard'`
- `OOOSheepWool` (FormID `06EA5B`) — "LOC_FN_OOOSheepWool" — `full`: `'Wool'` → `'LOC_FN_OOOSheepWool'`
- `OOOSEJayredBone` (FormID `11F16E`) — "LOC_FN_OOOSEJayredBone" — `full`: `'Bone'` → `'LOC_FN_OOOSEJayredBone'`

## ESP changes — `OOO_BUR_compatibility.esp`

_Initial inventory (no prior version to compare against)._

- **Ammunition (AMMO):** 16 records
- **Armor (ARMO):** 120 records
- **Clothing (CLOT):** 55 records
- **Enchantment (ENCH):** 1 records
- **Leveled Item List (LVLI):** 1 records
- **Weapon (WEAP):** 235 records

## ESP changes — `OOO_DeluxeEdition.esp`

_No record-level changes detected._

## ESP changes — `OOO_NoSeducers.esp`

_No record-level changes detected._

## ESP changes — `OOO_OOMC_Compatibility_Patch.esp`

_No record-level changes detected._

## ESP changes — `OOO_UnlimitedRingsReduxPatch.esp`

_No record-level changes detected._

## ESP changes — `OOO_UORP.esp`

_No record-level changes detected._

