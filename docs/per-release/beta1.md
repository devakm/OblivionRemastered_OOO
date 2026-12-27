> **Use [beta1.1](https://github.com/devakm/OblivionRemastered_OOO/releases/tag/beta1.1) instead.** It has the same game files, without the optional test mods `Begone` and `OOO_REFRFix`, which Mod Organizer 2 installs by itself from the archive below. If you already use beta1 and do not see `Begone` in your mod folder, you do not need to change anything.

# beta1 — release notes

_Compared against `alpha93`._

## Highlights

**OOORF is feature complete.** It replicates or expands on every major feature of
classic OOO with minimal Remastered issues. However, it has only been tested by a
small group of players so far. Our hope is that a beta test period with a larger
audience will help to reveal any minor issues we missed during the 1.5 years of
continuous refinement (there were 93 alpha versions) it took to get here.

### The main changes

- **New art** for thirteen groups of OOO creatures who previously used vanilla art, from Snow
  Leopards, Gargoyles and Hell Hounds to ten kinds of golem, the Shivering Isles wisps and
  the Dead Citizens of Passwall. All of the new creatures have distinct colors, effects or
  textures. The Gargoyle is adapted from the vanilla Imp, but with horns and its own texture.
  The Hell Hounds are flaming skeleton dogs. The Blood Golem and Water Golem got a unique
  shape and death effects. The Seducer is our most ambitious new creature, inspired by the
  classic OOO Seducer, using a heavily modified Spriggan like the original did.
- **Eight armor and weapon sets** with their own look: Heaven's Fury, Ancient Mithril,
  Shadowscale, Worn Iron, Durable Iron, Worn Dwemer, the Goblin Tribal Shields and Valen armor.
- **A new hidden quest** that leads to the Shadowscale armor and weapons.
- **Better detail on existing sets:** weapons keep their full detail up close, and armor on
  the ground shows its own model in 35 sets.
- **Quest objects and all 35 wall notices** stay in place and look right.
- **A changed landscape at ten camps.** The ground is raised or leveled where a camp needs
  it, soil or snow replaces the grass under the tents, campfires burn, and the tents in the
  Jerall Mountains are covered in snow. The alchemy table at the Arctic Wolves' Clan camp has
  a custom snow-covered roof. The ground is also raised at the entrances of Cehani, Rosulas,
  Narind and Deep Cover Cave.
- **New NPC navigation** for the map cells that OOO changes, across Tamriel and in the
  dungeons and caves, checked in game. NPCs walk around OOO's tents, furniture and clutter,
  and follow a corrected road network.
- **All 17 dungeons and caves rebuilt,** with many small bugs fixed: doubled objects,
  exits, fires, bedrolls and leftover traps.
- **A base-game bug with doors fixed:** in the base game, NPCs cannot use an interior door
  that a mod adds. In OOO's dungeons they now open the doors and gates.
- **Three new game fixes in RAX,** all on by default:
  - NPCs woken by combat put on their cuirass instead of fighting bare-chested.
  - NPCs show the armor they wear, not another item in the same slot, such as a shirt.
  - Objects that a mod adds with their own model in the map, such as OOO's snow-covered
    tents, do not appear twice.

  RAX already corrected the level range of spawns since alpha93, whose release notes failed to mention this: creatures are now picked from the same range of levels as in classic Oblivion.

### Upgrading from an alpha

- **Delete the old OOO paks first.** Beta1 installs three pak sets, `OOO_Maps_P`,
  `OOO_Items_P` and `OOO_Creatures_P`, in place of the loose ones (97 in alpha93).
  An old map pak left in `~mods` can win over the new one. The archive's
  `old_pak_files.txt` lists every file to delete. In Mod Organizer 2, replace the
  old OOO mod instead of installing over it.
- **Start a new game to see every fix.** An existing save still works, but a save
  records the outdoor world the first time the character leaves the starter dungeon.
  A save that did that with an OOO alpha installed keeps the old positions of moved
  camp and entrance objects. A save that never had an OOO alpha shows them all.
- **Deluxe Edition: no SyncMap swap any more.** The file in
  `OptionalPatches\SyncMap - DeluxeEdition\` is now the same as the standard one, because
  the sets that used Deluxe Edition models have their own.

### New creature art

New art for thirteen groups of OOO creatures that previously used vanilla art:

- **Snow Leopards** get their own spotted white coat instead of borrowing the
  mountain lion's.
- **Tundra Wolves** are real wolves with a white winter coat, no longer reskinned dogs.
- **Arctic Bears** get a cream arctic coat instead of the black bear's.
- **Gargoyles** get horns, a stone hide, and eyes that turn to stone when they die.
- **Hell Hounds** burn: an undead body wrapped in atronach fire, with flames in the
  eye sockets. The new **Greater Hell Hounds** get the same look.
- **Golems** stop sharing one look: Blood, Ebony, Glass, Gold, Iron, Magma, Mithril,
  Mud, Silver and Water golems (summons included) each get their own.
- **Bog Ogres** get their own swamp-worn look, in two variants.
- **Jaguars** (with Ol' Lurker, Jephre's Shadow and Jephre's Jungle Guardian) get
  an orange coat with dark rosettes instead of the mountain lion's.
- **Snow Mountain Lions** get a near-white coat with a grey tail tip.
- **Shadow Wolves** are real wolves with a dark grey striped coat and reddish paws.
  They looked like dogs before.
- **Frost Titans**: the eight Frost Titans get a white-grey Minotaur Lord body with
  pale horns. They looked like a plain minotaur before.
- **Shivering Isles wisps**: each OOO wisp family (Wisp, Baleful Spirit, Blood
  Cloud, Eidolon, Higgs, Small God, Vatte-lys, Vafurlogi) gets its own colour, and
  its own death burst and corpse.
- **Dead Citizens of Passwall**: all ten (human, Argonian and Orc) get zombie skin
  in the classic style, in three grey variants, and their classic placements and
  names are back.

**The Seducer** comes on top of these thirteen groups: a winged daedra from classic OOO that
alpha93 did not have, now in the game with new art. She can appear in Kvatch, in the
planes of Oblivion, near open Oblivion gates, and with conjurers in dungeons. If you do not
want to meet her, enable the new optional plugin `OOO_NoSeducers.esp`.

**Base-game creatures look right:** 149 OOO creatures now use the base-game look that
matches them. In alpha93, OOO's wolves looked like dogs, its brown bears like black bears
and its does like bucks, and all of its minotaurs, horses and zombies shared one look each.

Blood Golems are now named **Blood Golem**; they showed as Flesh Golem. Some Giant
Wolves showed only the letter "o" as their name; they now show Giant Wolf.

### New armor and weapon sets

- **Heaven's Fury** armor (6 pieces) now has its own models and materials, with or
  without the Deluxe Edition patch. In alpha93 it used the Deluxe Edition models
  with Deluxe, and borrowed light armor without it. The **Heaven's Fury Longsword**
  gets its own model: a polished silver blade with a ruby in place of the
  Thornblade's green gem. The **Heaven's Fury Claymore** uses the Ancient Mithril
  Claymore.
- **Ancient Mithril** weapons get their own look for the first time: 9 weapons in the
  same style as the Heaven's Fury armor, with glowing gems, dragon eyes on the mace, war
  axe, warhammer and battle axe, and their own inventory icons. In alpha93 these weapons
  used the Deluxe Edition Order weapons with Deluxe, and iron and steel weapons without
  it.
- **Worn Iron**, **Durable Iron** and **Worn Dwemer** armor (6 pieces each) get their
  own look. They used the plain Iron and Dwarven armor before. Vanilla Iron and
  Dwarven armor are unchanged.
- **Shadowscale** (the set called Ancient Harbinger in alpha93) gets its own black armor and
  weapons with blood-red glowing gems: 6 armor pieces and 9 weapons, with or without
  the Deluxe Edition patch. In alpha93 it used the Deluxe Edition Cataclysm models
  with Deluxe, and other armor and weapons without it.
- **Goblin Tribal Shields**: the seven OOO goblin shields get their own look. They
  used the leather shield before.
- **Valen** and **Heavy Valen** armor (12 pieces) get their own look: Elven armor
  with dark green cloth and green-tinted metal, and their own inventory icons.

### Improvements to existing sets

- Armor dropped on the ground now shows its own set's model in 35 armor sets. It
  showed the vanilla armor before.
- Ayleid, Obsidian and Light of Dawn weapons keep their full detail up close. The
  game swapped them to a low-detail model at a short distance. (The new Ancient
  Mithril, Shadowscale and Heaven's Fury Longsword weapons ship with full detail.)
- Elven Night, Sky and Eldar armor lose their grime specks, and their helmets now
  fit Khajiit.
- Ancestral: the gauntlets' silver trim is cleaned up, and the back of the shield gets its
  own etched rim band, hardware and strap knotwork.
- The Light of Dawn's colours are corrected, and the Ayleid pommel stones and longsword
  etching are redone.

### A hidden Shadowscale quest

An "Old Letter to Teinaava and Scar-Tail" lies on the table in Ocheeva's quarters in the
Cheydinhal Sanctuary. With it, finding the Shadowscale armor and weapons becomes a hidden
quest that the journal does not track.

### Quest objects

- **Path of Iron (Melus Petilius):** the two Heaven's Fury swords stand upright in
  the altar instead of falling over as loose items. The grave slab of Vena, Melus
  Petilius's wife, is weathered stone like its gravestone, and a dead bush no
  longer grows out of the middle of it.
- **Wall notices:** OOO's 35 wall notices in the cities and roadside inns sit flat
  on their walls, with an Imperial Notice header in place of the Black Horse Courier
  masthead. All 35 were checked in game.

### Three new game fixes in RAX

RAX corrects three more bugs of the base game, all on by default. The first two are in how
NPCs put on clothing and armor:

- **NPCs without their cuirass (torso fix):** an NPC asleep in a one-piece outfit and woken
  by combat, for example OOO's Bosmer rangers, put on greaves, gauntlets and boots
  but no cuirass, and fought bare-chested until their sleep package ended, although
  their inventory showed the cuirass equipped. The game started loading the
  cuirass, then cancelled the load when it took the outfit off. RAX now re-sends
  the cancelled equip. To turn it off, create `equipwatch.json` in
  `OblivionRemastered\Binaries\Win64\ue4ss\Mods\RAX\` containing
  `{ "torso_fix": false }`.
- **A shirt over a cuirass (slot fix):** by the same kind of bug, an NPC could show one
  item while the game had put on another, for example a shirt drawn where the NPC wears
  a cuirass. RAX sends the newest equip request again, so the NPC shows what it wears.
  The fix covers one body slot at a time. An outfit that covers several, such as a robe,
  could still replace a cuirass, so OOO's Sylvan enemies no longer carry such outfits.
  To turn the fix off, use `{ "slot_fix": false }` in the same file.
- **Doubled objects (pairing fix):** the game matches each placed object with its model in
  the map through a table that lists only base-game objects. When a mod adds an object with
  its own model in the map, the game does not find it there and puts a second copy in the
  same place. Without the fix, OOO's snow-covered tents would stand there twice. RAX
  connects the object to its model, so no copy appears. To turn it off, create
  `formsplit.json` in the same folder containing `{ "pairfix": false }`.
- **Spawn level range (since alpha93, not in its release notes):** the game picks a spawn
  from the entries within 8 levels. Classic Oblivion counts those 8 levels down from the
  highest entry you qualify for. The remaster counts them down from your own level, so when
  your level falls between two entries it leaves out weaker creatures that should still
  appear. RAX uses the classic rule. This fix has no off switch.
- **Log settings in the options folder:** beta1 ships two ready-made sets for RAX,
  Begone and OOO_REFRFix, `light` and `heavy`, in
  `OblivionRemastered\alpha92_test_optional\logging\`. Copy one file into the installed
  folder of that mod under `Mods\` to turn that log on: `light` for a normal play session, `heavy` only when a developer asks. As in
  alpha93, the default install has no RAX config file, so every fix is on and every debug
  log is off. The README documents each file and every key. **The game may crash more often
  while a log is on,** so turn one on only for a test, and off again directly after it.
- **Two new debug logs for testers:** `equipwatch.json` records what nearby NPCs
  equip and wear, for bare or wrongly dressed NPCs, and `streamwatch.json` records
  the game's map-streaming list, to trace a crash in map streaming.
- **Begone (optional test mod)** no longer logs every spell cast. It logs casts only when a
  `settings.json` turns that on.
- **OOO_REFRFix (optional, for saves started on an older alpha)** writes no log unless a
  `settings.json` turns it on. The alphas logged every spell cast. It also no longer moves
  you to the wrong door inside Narind and Blood Clot Cave.

RAX still needs **"UE4SS new" (v3.0.1-1164)**.

### Camps

The Remastered ground does not follow the ground OOO shaped for its camps, so
camps could float, sink into slopes, or have grass growing through them. Beta1
fits the OOO camps to the Remastered ground:

- **The landscape is changed at ten camps:** Smoke Hole, Strid River, West Kvatch, Arctic
  Wolves' Clan, Ice Dragon Clan, two more Skyrim bandit camps, Nayon, Marsh-Punk and
  Seran. The ground is raised or leveled at the Ice Dragon Clan camp and the two bandit
  camps.
- **Strid River** Sylvan Ranger camp moves onto the Remastered ground, with tents
  and bedrolls following the slope, and clear of a border wall that crossed it. The
  **West Kvatch** camp, moved onto the Remastered ground in alpha93, is moved again.
- **Campfires burn** at Smoke Hole, Strid River, West Kvatch, Ice Dragon Clan and
  Arctic Wolves' Clan camps, and at the Skyrim bandit camp east of Hidden Camp. An
  OOO campfire showed only logs before.
- **Ground under the tents:** soil and no grass under the tents and bedrolls at Smoke
  Hole, Strid River, West Kvatch, Nayon, Marsh-Punk and Seran camps, and around the fires
  at the first three. At Marsh-Punk the grass that grew through two sacks is gone.
- **Snow camps:** snow covers the tents at the four Skyrim bandit camps, and the snow
  on the ground comes up to them.
- **Arctic Wolves' Clan Camp:** Vyka's clan lives in the camp. In alpha93 it gathered
  at the camp's old site, about 55 m up the mountain. Two rocks and the bushes that
  stood in the tents are gone, and Vyka's alchemy table has a custom snow-covered roof in
  place of the plain cloth one.
- **Ice Dragon Clan Camp:** two tents that stood on steep ground move to flatter
  ground, and clan members no longer appear inside a tent or half buried beside the
  fire. The ground around the fire is level, the stools are no longer sunk in the
  slope, and the clan sits down there for dinner. The jewelry box that hung in the air
  is in Marlek's tent.
- **Two more Skyrim bandit camps**, one near Cloud Ruler Temple and one east of
  Hidden Camp, no longer float over the slope: the ground now meets the tents.
- **Nayon Camp:** three OOO tents and a table that never showed now appear, and the
  bedrolls are clear of the bushes.
- **Hidden Camp:** two of the base game's tents no longer stick into the rocks.
- **Seran Camp:** soil and no grass under the OOO tents and bedrolls, the plants
  that grew inside a tent are gone, and a floating rock sits on the ground. The
  slave guards' bedroll, sack and stool move off the steep hillside to the other
  side of the slave pen, and NPCs no longer walk into the cliff beside the pen. The
  Argonian prisoners now stay inside the pen. Before, they could stand outside the fence
  when you arrived. Once you free them, they now reach Deep Cover Cave and go inside.
  Before, they got stuck on the rocks at the entrance.

### Dungeons

All 17 OOO dungeons are rebuilt:

- **Base-game bug fixed: NPCs and mod-added interior doors.** The base game puts a copy of
  an interior door that a mod adds in the same place, which the player can use and NPCs
  cannot. In OOO's dungeons NPCs stopped at these doors and gates; now they open them.
- **No more doubled objects:** many lights, bridges and walls stood twice in the same
  place.
- **Rosulas:** leaving the ruin puts you on the walkway in front of the door, not above
  the roof of the entrance, and the ground under the entrance is raised to support the
  walkway.
- **Cehani:** the ground meets the paving at the entrance, so the Bosmer rangers of the
  Smoke Hole camp no longer get stuck there, and they go inside to fight. The treasury
  chest sits on its shelf.
- **Narind:** the ground under the entrance is raised, so the enemies there no longer end
  up under the floor. A boulder no longer stands in the arch, and a rock no longer comes
  up through the stairs.
- **Yeleri:** two plants that were buried in a rock stand clear, and five floating rocks
  sit in the ground.
- **Arondar and Barastas:** the Sylvan enemies start inside the ruins. Many started far
  above them, outside the walls.
- **Gloom Way Cave:** a missing campfire burns, an oversized bonfire is now a glowing
  woodpile with one low flame that burns you, two bedrolls that were buried in the rock
  or too close to the fire stand on platforms, barrels and crates rest on the rock, and
  the Argonians sit down to eat at their bench.
- **Blood Clot Cave:** the two bonfires in the last chamber, which burned far too tall, are
  now low fires.
- **Drowned Hopes Cave:** two leftover base-game traps, whose planks penned in the
  Argonians, are gone.
- **Deep Cover Cave:** two bedrolls move out of the mud and the rock, and the ground at the
  cave mouth is raised, so NPCs can reach the door.
- **Red Gill Cave:** the campfire burns you from both sides, not only from the east.

### NPC navigation

- **In the dungeons and caves.** The navigation data did not include the benches, stools,
  crates, barrels and fires that OOO adds, so NPCs could get stuck on them. New data is
  built for every part of a dungeon where they stood in the way: Blood Wound Deep (Blood
  Clot Cave), Shattered Bone Halls (Broken Tooth Cave), Whispering Echoes Grotto (Gloom
  Way Cave), Red Gill Cave, Narind Vadosel (Narind), and both parts of Deep Cover Cave,
  Drowned Hopes Cave and Dostares.
- **Across Tamriel.** The game's navigation data does not include the objects OOO adds. New
  data is built for the map cells that OOO changes, at its camps, dungeon entrances and
  clutter, so NPCs path around tents and
  other objects instead of walking into them or getting stuck. The Smoke Hole rangers
  walk through their camp instead of over their tents, and the clan at Arctic Wolves'
  Clan Camp patrols the camp and sleeps in its tents.
- **Road fix:** OOO now carries the road network of the Unofficial Oblivion
  Remastered Patch, with 54 road points moved onto the Remastered ground and new
  road points that lead the Smoke Hole rangers to the road. Players with and
  without that patch get it.

### Known issues

- **Crash at the end of a loading screen.** The game can crash there, most often the
  first few loads after new map files are installed. This crash is older than beta1.
- **Strid River and West Kvatch camps:** one or two rangers float slightly above their
  bedrolls when they sleep.
- **Blood Golem:** one that has been hit can keep a fire-and-shock vapour around it for up
  to a minute, including after it dies.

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

- **Item sets added (9):** AncientMithril, DurableIron, GoblinTribalShields, HeavensFury, HeavensFuryLongsword, Shadowscale, Valen, WornDwemer, WornIron
- **Dungeon map paks rebuilt (19 paks / 34 zones):** GraveGroundExterior_P, L_Arondar_Map, L_Baras_Map, L_BloodClotCave_Map, L_BrokenToothCaveXX_Map, L_Cehan_Map, L_DeepCoverCav_Map, L_Dostares_Map, L_DrownedHopesCa_Map, L_GloomWayCaveXX_Map, L_GraveGroundCaveXX_Map, L_LipsTarn03_Map, L_NarindXXX_Map, L_RedGillCave_Map, L_RosulasXX_Map, L_ThunderingSte_Map, L_VarastalXX_Map, L_Yele_Map, WestKvatchCampExterior_P
- **Item sets updated (35):** Ancestral, ArcticFur, Aureus, Ayleid, BladesElite, BloodLeather, BlueGlass, DaedricPrince, DarkMalachite, Drakefired, Dread, DremoraElite, DurableSteel, Eboron, ElvenEldar, ElvenNight, ElvenSky, GoldenBronze, GrayFox, ImagoStorm, LightOfDawn, LightOfDawn0, LightOfDawnA, LightOfDawnB, Noble, Obsidian, ShadowMail, TheBear, UnfinishedAncestral, UnfinishedSteel, UnfinishedWornSteel, WornAncestral, WornFur, WornLeather, WornSteel
- **Map assets added (42):** ArcticBearCreature, ArcticCamp1Exterior_P, ArcticCamp1Landscape_P, ArcticCamp3Exterior_P, ArcticCamp3Landscape_P, ArcticWolvesLandscape_P, BogOgreCreature, FrostTitanCreature, GargoyleCreature, GolemCreatures, HeavensFuryActivators, HellHoundCreature, HiddenCampExterior_P, LeopardCreature, MarlekCampExterior_P, MarlekLandscape_P, MarshPunkCampExterior_P, MarshPunkLandscape_P, MelusGraveExterior_P, NarindExterior_P, NayonCampExterior_P, NayonCampNorthExterior_P, NayonLandscape_P, OOOExteriorNavmesh_P, OOOWallNotices, OOOWispColours, OOO_CampAssets, PasswallHumanCreature, SeducerCreature, SeranCampExterior_P, SeranLandscape_P, SmokeHoleCampExterior_P, SmokeHoleLandscape_P, SnowLeopardCreature, SnowMountainLionCreature, StridRiverCampExterior_P, StridRiverLandscape_P, TundraWolfCreature, VykaCampExterior_P, WargCreature, WestKvatchLandscape_P, YeleriExterior_P
- **SyncMap:** ~415 asset remappings (+10 -0) — see below
- **MagicLoader `Oscuro's_Oblivion_Overhaul_ARMO.json`:** +6 -6 ~0 display names
- **UE5-layer ghost suppression (static, baked into map paks):** net +8 entries
- **ESP records:** see ESP changes section(s) below

## File-level changes

- Added: 191
- Removed: 0
- Changed: 147

### Added (191)

- `OblivionRemastered/Content/Dev/ObvData/Data/OptionalPatches/OOO_NoSeducers.esp`
- `OblivionRemastered/Content/Paks/~mods/AncientMithrilItems.pak`
- `OblivionRemastered/Content/Paks/~mods/AncientMithrilItems.ucas`
- `OblivionRemastered/Content/Paks/~mods/AncientMithrilItems.utoc`
- `OblivionRemastered/Content/Paks/~mods/AncientMithrilMaterials.pak`
- `OblivionRemastered/Content/Paks/~mods/AncientMithrilMaterials.ucas`
- `OblivionRemastered/Content/Paks/~mods/AncientMithrilMaterials.utoc`
- `OblivionRemastered/Content/Paks/~mods/ArcticBearCreature.pak`
- `OblivionRemastered/Content/Paks/~mods/ArcticBearCreature.ucas`
- `OblivionRemastered/Content/Paks/~mods/ArcticBearCreature.utoc`
- `OblivionRemastered/Content/Paks/~mods/ArcticCamp1Exterior_P.pak`
- `OblivionRemastered/Content/Paks/~mods/ArcticCamp1Exterior_P.ucas`
- `OblivionRemastered/Content/Paks/~mods/ArcticCamp1Exterior_P.utoc`
- `OblivionRemastered/Content/Paks/~mods/ArcticCamp1Landscape_P.pak`
- `OblivionRemastered/Content/Paks/~mods/ArcticCamp1Landscape_P.ucas`
- `OblivionRemastered/Content/Paks/~mods/ArcticCamp1Landscape_P.utoc`
- `OblivionRemastered/Content/Paks/~mods/ArcticCamp3Exterior_P.pak`
- `OblivionRemastered/Content/Paks/~mods/ArcticCamp3Exterior_P.ucas`
- `OblivionRemastered/Content/Paks/~mods/ArcticCamp3Exterior_P.utoc`
- `OblivionRemastered/Content/Paks/~mods/ArcticCamp3Landscape_P.pak`
- `OblivionRemastered/Content/Paks/~mods/ArcticCamp3Landscape_P.ucas`
- `OblivionRemastered/Content/Paks/~mods/ArcticCamp3Landscape_P.utoc`
- `OblivionRemastered/Content/Paks/~mods/ArcticWolvesLandscape_P.pak`
- `OblivionRemastered/Content/Paks/~mods/ArcticWolvesLandscape_P.ucas`
- `OblivionRemastered/Content/Paks/~mods/ArcticWolvesLandscape_P.utoc`
- `OblivionRemastered/Content/Paks/~mods/BogOgreCreature.pak`
- `OblivionRemastered/Content/Paks/~mods/BogOgreCreature.ucas`
- `OblivionRemastered/Content/Paks/~mods/BogOgreCreature.utoc`
- `OblivionRemastered/Content/Paks/~mods/DurableIronItems.pak`
- `OblivionRemastered/Content/Paks/~mods/DurableIronItems.ucas`
- `OblivionRemastered/Content/Paks/~mods/DurableIronItems.utoc`
- `OblivionRemastered/Content/Paks/~mods/DurableIronMaterials.pak`
- `OblivionRemastered/Content/Paks/~mods/DurableIronMaterials.ucas`
- `OblivionRemastered/Content/Paks/~mods/DurableIronMaterials.utoc`
- `OblivionRemastered/Content/Paks/~mods/FrostTitanCreature.pak`
- `OblivionRemastered/Content/Paks/~mods/FrostTitanCreature.ucas`
- `OblivionRemastered/Content/Paks/~mods/FrostTitanCreature.utoc`
- `OblivionRemastered/Content/Paks/~mods/GargoyleCreature.pak`
- `OblivionRemastered/Content/Paks/~mods/GargoyleCreature.ucas`
- `OblivionRemastered/Content/Paks/~mods/GargoyleCreature.utoc`
- `OblivionRemastered/Content/Paks/~mods/GoblinTribalShieldsItems.pak`
- `OblivionRemastered/Content/Paks/~mods/GoblinTribalShieldsItems.ucas`
- `OblivionRemastered/Content/Paks/~mods/GoblinTribalShieldsItems.utoc`
- `OblivionRemastered/Content/Paks/~mods/GoblinTribalShieldsMaterials.pak`
- `OblivionRemastered/Content/Paks/~mods/GoblinTribalShieldsMaterials.ucas`
- `OblivionRemastered/Content/Paks/~mods/GoblinTribalShieldsMaterials.utoc`
- `OblivionRemastered/Content/Paks/~mods/GolemCreatures.pak`
- `OblivionRemastered/Content/Paks/~mods/GolemCreatures.ucas`
- `OblivionRemastered/Content/Paks/~mods/GolemCreatures.utoc`
- `OblivionRemastered/Content/Paks/~mods/HeavensFuryActivators.pak`
- `OblivionRemastered/Content/Paks/~mods/HeavensFuryActivators.ucas`
- `OblivionRemastered/Content/Paks/~mods/HeavensFuryActivators.utoc`
- `OblivionRemastered/Content/Paks/~mods/HeavensFuryItems.pak`
- `OblivionRemastered/Content/Paks/~mods/HeavensFuryItems.ucas`
- `OblivionRemastered/Content/Paks/~mods/HeavensFuryItems.utoc`
- `OblivionRemastered/Content/Paks/~mods/HeavensFuryLongswordItems.pak`
- `OblivionRemastered/Content/Paks/~mods/HeavensFuryLongswordItems.ucas`
- `OblivionRemastered/Content/Paks/~mods/HeavensFuryLongswordItems.utoc`
- `OblivionRemastered/Content/Paks/~mods/HeavensFuryLongswordMaterials.pak`
- `OblivionRemastered/Content/Paks/~mods/HeavensFuryLongswordMaterials.ucas`
- `OblivionRemastered/Content/Paks/~mods/HeavensFuryLongswordMaterials.utoc`
- `OblivionRemastered/Content/Paks/~mods/HeavensFuryMaterials.pak`
- `OblivionRemastered/Content/Paks/~mods/HeavensFuryMaterials.ucas`
- `OblivionRemastered/Content/Paks/~mods/HeavensFuryMaterials.utoc`
- `OblivionRemastered/Content/Paks/~mods/HellHoundCreature.pak`
- `OblivionRemastered/Content/Paks/~mods/HellHoundCreature.ucas`
- `OblivionRemastered/Content/Paks/~mods/HellHoundCreature.utoc`
- `OblivionRemastered/Content/Paks/~mods/HiddenCampExterior_P.pak`
- `OblivionRemastered/Content/Paks/~mods/HiddenCampExterior_P.ucas`
- `OblivionRemastered/Content/Paks/~mods/HiddenCampExterior_P.utoc`
- `OblivionRemastered/Content/Paks/~mods/LeopardCreature.pak`
- `OblivionRemastered/Content/Paks/~mods/LeopardCreature.ucas`
- `OblivionRemastered/Content/Paks/~mods/LeopardCreature.utoc`
- `OblivionRemastered/Content/Paks/~mods/MarlekCampExterior_P.pak`
- `OblivionRemastered/Content/Paks/~mods/MarlekCampExterior_P.ucas`
- `OblivionRemastered/Content/Paks/~mods/MarlekCampExterior_P.utoc`
- `OblivionRemastered/Content/Paks/~mods/MarlekLandscape_P.pak`
- `OblivionRemastered/Content/Paks/~mods/MarlekLandscape_P.ucas`
- `OblivionRemastered/Content/Paks/~mods/MarlekLandscape_P.utoc`
- `OblivionRemastered/Content/Paks/~mods/MarshPunkCampExterior_P.pak`
- `OblivionRemastered/Content/Paks/~mods/MarshPunkCampExterior_P.ucas`
- `OblivionRemastered/Content/Paks/~mods/MarshPunkCampExterior_P.utoc`
- `OblivionRemastered/Content/Paks/~mods/MarshPunkLandscape_P.pak`
- `OblivionRemastered/Content/Paks/~mods/MarshPunkLandscape_P.ucas`
- `OblivionRemastered/Content/Paks/~mods/MarshPunkLandscape_P.utoc`
- `OblivionRemastered/Content/Paks/~mods/MelusGraveExterior_P.pak`
- `OblivionRemastered/Content/Paks/~mods/MelusGraveExterior_P.ucas`
- `OblivionRemastered/Content/Paks/~mods/MelusGraveExterior_P.utoc`
- `OblivionRemastered/Content/Paks/~mods/NarindExterior_P.pak`
- `OblivionRemastered/Content/Paks/~mods/NarindExterior_P.ucas`
- `OblivionRemastered/Content/Paks/~mods/NarindExterior_P.utoc`
- `OblivionRemastered/Content/Paks/~mods/NayonCampExterior_P.pak`
- `OblivionRemastered/Content/Paks/~mods/NayonCampExterior_P.ucas`
- `OblivionRemastered/Content/Paks/~mods/NayonCampExterior_P.utoc`
- `OblivionRemastered/Content/Paks/~mods/NayonCampNorthExterior_P.pak`
- `OblivionRemastered/Content/Paks/~mods/NayonCampNorthExterior_P.ucas`
- `OblivionRemastered/Content/Paks/~mods/NayonCampNorthExterior_P.utoc`
- `OblivionRemastered/Content/Paks/~mods/NayonLandscape_P.pak`
- `OblivionRemastered/Content/Paks/~mods/NayonLandscape_P.ucas`
- `OblivionRemastered/Content/Paks/~mods/NayonLandscape_P.utoc`
- `OblivionRemastered/Content/Paks/~mods/OOOExteriorNavmesh_P.pak`
- `OblivionRemastered/Content/Paks/~mods/OOOExteriorNavmesh_P.ucas`
- `OblivionRemastered/Content/Paks/~mods/OOOExteriorNavmesh_P.utoc`
- `OblivionRemastered/Content/Paks/~mods/OOOWallNotices.pak`
- `OblivionRemastered/Content/Paks/~mods/OOOWallNotices.ucas`
- `OblivionRemastered/Content/Paks/~mods/OOOWallNotices.utoc`
- `OblivionRemastered/Content/Paks/~mods/OOOWispColours.pak`
- `OblivionRemastered/Content/Paks/~mods/OOOWispColours.ucas`
- `OblivionRemastered/Content/Paks/~mods/OOOWispColours.utoc`
- `OblivionRemastered/Content/Paks/~mods/OOO_CampAssets.pak`
- `OblivionRemastered/Content/Paks/~mods/OOO_CampAssets.ucas`
- `OblivionRemastered/Content/Paks/~mods/OOO_CampAssets.utoc`
- `OblivionRemastered/Content/Paks/~mods/PasswallHumanCreature.pak`
- `OblivionRemastered/Content/Paks/~mods/PasswallHumanCreature.ucas`
- `OblivionRemastered/Content/Paks/~mods/PasswallHumanCreature.utoc`
- `OblivionRemastered/Content/Paks/~mods/SeducerCreature.pak`
- `OblivionRemastered/Content/Paks/~mods/SeducerCreature.ucas`
- `OblivionRemastered/Content/Paks/~mods/SeducerCreature.utoc`
- `OblivionRemastered/Content/Paks/~mods/SeranCampExterior_P.pak`
- `OblivionRemastered/Content/Paks/~mods/SeranCampExterior_P.ucas`
- `OblivionRemastered/Content/Paks/~mods/SeranCampExterior_P.utoc`
- `OblivionRemastered/Content/Paks/~mods/SeranLandscape_P.pak`
- `OblivionRemastered/Content/Paks/~mods/SeranLandscape_P.ucas`
- `OblivionRemastered/Content/Paks/~mods/SeranLandscape_P.utoc`
- `OblivionRemastered/Content/Paks/~mods/ShadowscaleItems.pak`
- `OblivionRemastered/Content/Paks/~mods/ShadowscaleItems.ucas`
- `OblivionRemastered/Content/Paks/~mods/ShadowscaleItems.utoc`
- `OblivionRemastered/Content/Paks/~mods/ShadowscaleMaterials.pak`
- `OblivionRemastered/Content/Paks/~mods/ShadowscaleMaterials.ucas`
- `OblivionRemastered/Content/Paks/~mods/ShadowscaleMaterials.utoc`
- `OblivionRemastered/Content/Paks/~mods/SmokeHoleCampExterior_P.pak`
- `OblivionRemastered/Content/Paks/~mods/SmokeHoleCampExterior_P.ucas`
- `OblivionRemastered/Content/Paks/~mods/SmokeHoleCampExterior_P.utoc`
- `OblivionRemastered/Content/Paks/~mods/SmokeHoleLandscape_P.pak`
- `OblivionRemastered/Content/Paks/~mods/SmokeHoleLandscape_P.ucas`
- `OblivionRemastered/Content/Paks/~mods/SmokeHoleLandscape_P.utoc`
- `OblivionRemastered/Content/Paks/~mods/SnowLeopardCreature.pak`
- `OblivionRemastered/Content/Paks/~mods/SnowLeopardCreature.ucas`
- `OblivionRemastered/Content/Paks/~mods/SnowLeopardCreature.utoc`
- `OblivionRemastered/Content/Paks/~mods/SnowMountainLionCreature.pak`
- `OblivionRemastered/Content/Paks/~mods/SnowMountainLionCreature.ucas`
- `OblivionRemastered/Content/Paks/~mods/SnowMountainLionCreature.utoc`
- `OblivionRemastered/Content/Paks/~mods/StridRiverCampExterior_P.pak`
- `OblivionRemastered/Content/Paks/~mods/StridRiverCampExterior_P.ucas`
- `OblivionRemastered/Content/Paks/~mods/StridRiverCampExterior_P.utoc`
- `OblivionRemastered/Content/Paks/~mods/StridRiverLandscape_P.pak`
- `OblivionRemastered/Content/Paks/~mods/StridRiverLandscape_P.ucas`
- `OblivionRemastered/Content/Paks/~mods/StridRiverLandscape_P.utoc`
- `OblivionRemastered/Content/Paks/~mods/TundraWolfCreature.pak`
- `OblivionRemastered/Content/Paks/~mods/TundraWolfCreature.ucas`
- `OblivionRemastered/Content/Paks/~mods/TundraWolfCreature.utoc`
- `OblivionRemastered/Content/Paks/~mods/ValenItems.pak`
- `OblivionRemastered/Content/Paks/~mods/ValenItems.ucas`
- `OblivionRemastered/Content/Paks/~mods/ValenItems.utoc`
- `OblivionRemastered/Content/Paks/~mods/ValenMaterials.pak`
- `OblivionRemastered/Content/Paks/~mods/ValenMaterials.ucas`
- `OblivionRemastered/Content/Paks/~mods/ValenMaterials.utoc`
- `OblivionRemastered/Content/Paks/~mods/VykaCampExterior_P.pak`
- `OblivionRemastered/Content/Paks/~mods/VykaCampExterior_P.ucas`
- `OblivionRemastered/Content/Paks/~mods/VykaCampExterior_P.utoc`
- `OblivionRemastered/Content/Paks/~mods/WargCreature.pak`
- `OblivionRemastered/Content/Paks/~mods/WargCreature.ucas`
- `OblivionRemastered/Content/Paks/~mods/WargCreature.utoc`
- `OblivionRemastered/Content/Paks/~mods/WestKvatchLandscape_P.pak`
- `OblivionRemastered/Content/Paks/~mods/WestKvatchLandscape_P.ucas`
- `OblivionRemastered/Content/Paks/~mods/WestKvatchLandscape_P.utoc`
- `OblivionRemastered/Content/Paks/~mods/WornDwemerItems.pak`
- `OblivionRemastered/Content/Paks/~mods/WornDwemerItems.ucas`
- `OblivionRemastered/Content/Paks/~mods/WornDwemerItems.utoc`
- `OblivionRemastered/Content/Paks/~mods/WornDwemerMaterials.pak`
- `OblivionRemastered/Content/Paks/~mods/WornDwemerMaterials.ucas`
- `OblivionRemastered/Content/Paks/~mods/WornDwemerMaterials.utoc`
- `OblivionRemastered/Content/Paks/~mods/WornIronItems.pak`
- `OblivionRemastered/Content/Paks/~mods/WornIronItems.ucas`
- `OblivionRemastered/Content/Paks/~mods/WornIronItems.utoc`
- `OblivionRemastered/Content/Paks/~mods/WornIronMaterials.pak`
- `OblivionRemastered/Content/Paks/~mods/WornIronMaterials.ucas`
- `OblivionRemastered/Content/Paks/~mods/WornIronMaterials.utoc`
- `OblivionRemastered/Content/Paks/~mods/YeleriExterior_P.pak`
- `OblivionRemastered/Content/Paks/~mods/YeleriExterior_P.ucas`
- `OblivionRemastered/Content/Paks/~mods/YeleriExterior_P.utoc`
- `OblivionRemastered/alpha92_test_optional/READ-FIRST-logging-warning.txt`
- `OblivionRemastered/alpha92_test_optional/logging/heavy/Mods/Begone/settings.json`
- `OblivionRemastered/alpha92_test_optional/logging/heavy/Mods/OOO_REFRFix/settings.json`
- `OblivionRemastered/alpha92_test_optional/logging/heavy/Mods/RAX/equipwatch.json`
- `OblivionRemastered/alpha92_test_optional/logging/heavy/Mods/RAX/spawnlog.json`
- `OblivionRemastered/alpha92_test_optional/logging/heavy/Mods/RAX/streamwatch.json`
- `OblivionRemastered/alpha92_test_optional/logging/light/Mods/Begone/settings.json`
- `OblivionRemastered/alpha92_test_optional/logging/light/Mods/OOO_REFRFix/settings.json`
- `OblivionRemastered/alpha92_test_optional/logging/light/Mods/RAX/spawnlog.json`
- `OblivionRemastered/alpha92_test_optional/logging/light/Mods/RAX/streamwatch.json`

### Changed (147)

- `OblivionRemastered/Binaries/Win64/ue4ss/Mods/RAX/dlls/main.dll`
- `OblivionRemastered/Content/Dev/ObvData/Data/MagicLoader/Oscuro's_Oblivion_Overhaul_ARMO.json`
- `OblivionRemastered/Content/Dev/ObvData/Data/MagicLoader/Oscuro's_Oblivion_Overhaul_BOOK.json`
- `OblivionRemastered/Content/Dev/ObvData/Data/MagicLoader/Oscuro's_Oblivion_Overhaul_CREA.json`
- `OblivionRemastered/Content/Dev/ObvData/Data/MagicLoader/Oscuro's_Oblivion_Overhaul_WEAP.json`
- `OblivionRemastered/Content/Dev/ObvData/Data/OptionalPatches/OOO_DeluxeEdition.esp`
- `OblivionRemastered/Content/Dev/ObvData/Data/OptionalPatches/OOO_UORP.esp`
- `OblivionRemastered/Content/Dev/ObvData/Data/OptionalPatches/SyncMap - DeluxeEdition/Oscuro's_Oblivion_Overhaul.ini`
- `OblivionRemastered/Content/Dev/ObvData/Data/Oscuro's_Oblivion_Overhaul.esp`
- `OblivionRemastered/Content/Dev/ObvData/Data/SyncMap/Oscuro's_Oblivion_Overhaul.ini`
- `OblivionRemastered/Content/Paks/~mods/AncestralItems.ucas`
- `OblivionRemastered/Content/Paks/~mods/AncestralItems.utoc`
- `OblivionRemastered/Content/Paks/~mods/AncestralMaterials.ucas`
- `OblivionRemastered/Content/Paks/~mods/AncestralMaterials.utoc`
- `OblivionRemastered/Content/Paks/~mods/ArcticFurItems.ucas`
- `OblivionRemastered/Content/Paks/~mods/ArcticFurItems.utoc`
- `OblivionRemastered/Content/Paks/~mods/AureusItems.ucas`
- `OblivionRemastered/Content/Paks/~mods/AureusItems.utoc`
- `OblivionRemastered/Content/Paks/~mods/AyleidItems.ucas`
- `OblivionRemastered/Content/Paks/~mods/AyleidItems.utoc`
- `OblivionRemastered/Content/Paks/~mods/AyleidMaterials.ucas`
- `OblivionRemastered/Content/Paks/~mods/AyleidMaterials.utoc`
- `OblivionRemastered/Content/Paks/~mods/BladesEliteItems.ucas`
- `OblivionRemastered/Content/Paks/~mods/BladesEliteItems.utoc`
- `OblivionRemastered/Content/Paks/~mods/BloodLeatherItems.ucas`
- `OblivionRemastered/Content/Paks/~mods/BloodLeatherItems.utoc`
- `OblivionRemastered/Content/Paks/~mods/BlueGlassItems.ucas`
- `OblivionRemastered/Content/Paks/~mods/BlueGlassItems.utoc`
- `OblivionRemastered/Content/Paks/~mods/BlueGlassMaterials.ucas`
- `OblivionRemastered/Content/Paks/~mods/BlueGlassMaterials.utoc`
- `OblivionRemastered/Content/Paks/~mods/DaedricPrinceItems.ucas`
- `OblivionRemastered/Content/Paks/~mods/DaedricPrinceItems.utoc`
- `OblivionRemastered/Content/Paks/~mods/DarkMalachiteItems.ucas`
- `OblivionRemastered/Content/Paks/~mods/DarkMalachiteItems.utoc`
- `OblivionRemastered/Content/Paks/~mods/DrakefiredItems.ucas`
- `OblivionRemastered/Content/Paks/~mods/DrakefiredItems.utoc`
- `OblivionRemastered/Content/Paks/~mods/DreadItems.ucas`
- `OblivionRemastered/Content/Paks/~mods/DreadItems.utoc`
- `OblivionRemastered/Content/Paks/~mods/DremoraEliteItems.ucas`
- `OblivionRemastered/Content/Paks/~mods/DremoraEliteItems.utoc`
- `OblivionRemastered/Content/Paks/~mods/DurableSteelItems.ucas`
- `OblivionRemastered/Content/Paks/~mods/DurableSteelItems.utoc`
- `OblivionRemastered/Content/Paks/~mods/EboronItems.ucas`
- `OblivionRemastered/Content/Paks/~mods/EboronItems.utoc`
- `OblivionRemastered/Content/Paks/~mods/ElvenEldarItems.ucas`
- `OblivionRemastered/Content/Paks/~mods/ElvenEldarItems.utoc`
- `OblivionRemastered/Content/Paks/~mods/ElvenEldarMaterials.ucas`
- `OblivionRemastered/Content/Paks/~mods/ElvenEldarMaterials.utoc`
- `OblivionRemastered/Content/Paks/~mods/ElvenNightItems.ucas`
- `OblivionRemastered/Content/Paks/~mods/ElvenNightItems.utoc`
- `OblivionRemastered/Content/Paks/~mods/ElvenNightMaterials.ucas`
- `OblivionRemastered/Content/Paks/~mods/ElvenNightMaterials.utoc`
- `OblivionRemastered/Content/Paks/~mods/ElvenSkyItems.ucas`
- `OblivionRemastered/Content/Paks/~mods/ElvenSkyItems.utoc`
- `OblivionRemastered/Content/Paks/~mods/ElvenSkyMaterials.ucas`
- `OblivionRemastered/Content/Paks/~mods/ElvenSkyMaterials.utoc`
- `OblivionRemastered/Content/Paks/~mods/GoldenBronzeItems.ucas`
- `OblivionRemastered/Content/Paks/~mods/GoldenBronzeItems.utoc`
- `OblivionRemastered/Content/Paks/~mods/GraveGroundExterior_P.ucas`
- `OblivionRemastered/Content/Paks/~mods/GraveGroundExterior_P.utoc`
- `OblivionRemastered/Content/Paks/~mods/GrayFoxItems.ucas`
- `OblivionRemastered/Content/Paks/~mods/GrayFoxItems.utoc`
- `OblivionRemastered/Content/Paks/~mods/ImagoStormItems.ucas`
- `OblivionRemastered/Content/Paks/~mods/ImagoStormItems.utoc`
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
- `OblivionRemastered/Content/Paks/~mods/LightOfDawn0Items.ucas`
- `OblivionRemastered/Content/Paks/~mods/LightOfDawn0Items.utoc`
- `OblivionRemastered/Content/Paks/~mods/LightOfDawn0Materials.ucas`
- `OblivionRemastered/Content/Paks/~mods/LightOfDawn0Materials.utoc`
- `OblivionRemastered/Content/Paks/~mods/LightOfDawnAItems.ucas`
- `OblivionRemastered/Content/Paks/~mods/LightOfDawnAItems.utoc`
- `OblivionRemastered/Content/Paks/~mods/LightOfDawnAMaterials.ucas`
- `OblivionRemastered/Content/Paks/~mods/LightOfDawnAMaterials.utoc`
- `OblivionRemastered/Content/Paks/~mods/LightOfDawnBItems.ucas`
- `OblivionRemastered/Content/Paks/~mods/LightOfDawnBItems.utoc`
- `OblivionRemastered/Content/Paks/~mods/LightOfDawnBMaterials.ucas`
- `OblivionRemastered/Content/Paks/~mods/LightOfDawnBMaterials.utoc`
- `OblivionRemastered/Content/Paks/~mods/LightOfDawnItems.ucas`
- `OblivionRemastered/Content/Paks/~mods/LightOfDawnItems.utoc`
- `OblivionRemastered/Content/Paks/~mods/LightOfDawnMaterials.ucas`
- `OblivionRemastered/Content/Paks/~mods/LightOfDawnMaterials.utoc`
- `OblivionRemastered/Content/Paks/~mods/NobleItems.ucas`
- `OblivionRemastered/Content/Paks/~mods/NobleItems.utoc`
- `OblivionRemastered/Content/Paks/~mods/ObsidianItems.ucas`
- `OblivionRemastered/Content/Paks/~mods/ObsidianItems.utoc`
- `OblivionRemastered/Content/Paks/~mods/ObsidianMaterials.ucas`
- `OblivionRemastered/Content/Paks/~mods/ObsidianMaterials.utoc`
- `OblivionRemastered/Content/Paks/~mods/ShadowMailItems.ucas`
- `OblivionRemastered/Content/Paks/~mods/ShadowMailItems.utoc`
- `OblivionRemastered/Content/Paks/~mods/TheBearItems.ucas`
- `OblivionRemastered/Content/Paks/~mods/TheBearItems.utoc`
- `OblivionRemastered/Content/Paks/~mods/UnfinishedAncestralItems.ucas`
- `OblivionRemastered/Content/Paks/~mods/UnfinishedAncestralItems.utoc`
- `OblivionRemastered/Content/Paks/~mods/UnfinishedAncestralMaterials.ucas`
- `OblivionRemastered/Content/Paks/~mods/UnfinishedAncestralMaterials.utoc`
- `OblivionRemastered/Content/Paks/~mods/UnfinishedSteelItems.ucas`
- `OblivionRemastered/Content/Paks/~mods/UnfinishedSteelItems.utoc`
- `OblivionRemastered/Content/Paks/~mods/UnfinishedWornSteelItems.ucas`
- `OblivionRemastered/Content/Paks/~mods/UnfinishedWornSteelItems.utoc`
- `OblivionRemastered/Content/Paks/~mods/WestKvatchCampExterior_P.ucas`
- `OblivionRemastered/Content/Paks/~mods/WestKvatchCampExterior_P.utoc`
- `OblivionRemastered/Content/Paks/~mods/WornAncestralItems.ucas`
- `OblivionRemastered/Content/Paks/~mods/WornAncestralItems.utoc`
- `OblivionRemastered/Content/Paks/~mods/WornAncestralMaterials.ucas`
- `OblivionRemastered/Content/Paks/~mods/WornAncestralMaterials.utoc`
- `OblivionRemastered/Content/Paks/~mods/WornFurItems.ucas`
- `OblivionRemastered/Content/Paks/~mods/WornFurItems.utoc`
- `OblivionRemastered/Content/Paks/~mods/WornLeatherItems.ucas`
- `OblivionRemastered/Content/Paks/~mods/WornLeatherItems.utoc`
- `OblivionRemastered/Content/Paks/~mods/WornSteelItems.ucas`
- `OblivionRemastered/Content/Paks/~mods/WornSteelItems.utoc`
- `OblivionRemastered/alpha92_test_optional/Binaries/Win64/ue4ss/Mods/Begone/Scripts/main.lua`
- `OblivionRemastered/alpha92_test_optional/Binaries/Win64/ue4ss/Mods/OOO_REFRFix/Scripts/main.lua`
- `OblivionRemastered/alpha92_test_optional/Binaries/Win64/ue4ss/Mods/OOO_REFRFix/Scripts/tests.lua`

## SyncMap asset remappings — +10 -0 ~415

FormID → UE5 asset mappings (TesSyncMapInjector). Changed entries re-point existing FormIDs at new item-set visuals, grouped by target set.

### Changed (415)

**CreatureWolf** (38)

- `007FB9`: `CreatureDog` → `CreatureWolf`
- `007FBA`: `CreatureDog` → `CreatureWolf`
- `007FBB`: `CreatureDog` → `CreatureWolf`
- `007FBC`: `CreatureDog` → `CreatureWolf`
- `007FBD`: `CreatureDog` → `CreatureWolf`
- `007FBE`: `CreatureDog` → `CreatureWolf`
- `007FBF`: `CreatureDog` → `CreatureWolf`
- `007FC0`: `CreatureDog` → `CreatureWolf`
- `007FC3`: `CreatureDog` → `CreatureWolf`
- `007FC4`: `CreatureDog` → `CreatureWolf`
- `007FC5`: `CreatureDog` → `CreatureWolf`
- `007FC7`: `CreatureDog` → `CreatureWolf`
- `007FC8`: `CreatureDog` → `CreatureWolf`
- `007FC9`: `CreatureDog` → `CreatureWolf`
- `007FCB`: `CreatureDog` → `CreatureWolf`
- `007FCC`: `CreatureDog` → `CreatureWolf`
- `007FCD`: `CreatureDog` → `CreatureWolf`
- `00B444`: `CreatureDog` → `CreatureWolf`
- `00B445`: `CreatureDog` → `CreatureWolf`
- `00B446`: `CreatureDog` → `CreatureWolf`
- `00B447`: `CreatureDog` → `CreatureWolf`
- `014651`: `CreatureDog` → `CreatureWolf`
- `014652`: `CreatureDog` → `CreatureWolf`
- `014653`: `CreatureDog` → `CreatureWolf`
- `014654`: `CreatureDog` → `CreatureWolf`
- `0215ED`: `CreatureDog` → `CreatureWolf`
- `0215EE`: `CreatureDog` → `CreatureWolf`
- `025162`: `CreatureDog` → `CreatureWolf`
- `025BDC`: `CreatureDog` → `CreatureWolf`
- `025E05`: `CreatureDog` → `CreatureWolf`
- `025E06`: `CreatureDog` → `CreatureWolf`
- `025E07`: `CreatureDog` → `CreatureWolf`
- `025E08`: `CreatureDog` → `CreatureWolf`
- `027976`: `CreatureDog` → `CreatureWolf`
- `02797A`: `CreatureDog` → `CreatureWolf`
- `02E0E5`: `CreatureDog` → `CreatureWolf`
- `02F4FB`: `CreatureDog` → `CreatureWolf`
- `04389B`: `CreatureDog` → `CreatureWolf`

**CreatureWarg** (15)

- `003295`: `CreatureDog` → `CreatureWarg`
- `003D13`: `CreatureDog` → `CreatureWarg`
- `003D15`: `CreatureDog` → `CreatureWarg`
- `003D16`: `CreatureDog` → `CreatureWarg`
- `01D512`: `CreatureDog` → `CreatureWarg`
- `01D514`: `CreatureDog` → `CreatureWarg`
- `01D515`: `CreatureDog` → `CreatureWarg`
- `01D516`: `CreatureDog` → `CreatureWarg`
- `027DA5`: `CreatureDog` → `CreatureWarg`
- `027DA6`: `CreatureDog` → `CreatureWarg`
- `027DA7`: `CreatureDog` → `CreatureWarg`
- `027DA8`: `CreatureDog` → `CreatureWarg`
- `027DAA`: `CreatureDog` → `CreatureWarg`
- `02929B`: `CreatureDog` → `CreatureWarg`
- `029825`: `CreatureDog` → `CreatureWarg`

**CreatureMinotaurLord** (13)

- `016470`: `CreatureMinotaur1` → `CreatureMinotaurLord`
- `016471`: `CreatureMinotaur1` → `CreatureMinotaurLord`
- `023E87`: `CreatureMinotaur1` → `CreatureMinotaurLord`
- `02590B`: `CreatureMinotaur1` → `CreatureMinotaurLord`
- `02590C`: `CreatureMinotaur1` → `CreatureMinotaurLord`
- `02590D`: `CreatureMinotaur1` → `CreatureMinotaurLord`
- `025E42`: `CreatureMinotaur1` → `CreatureMinotaurLord`
- `025E63`: `CreatureMinotaur1` → `CreatureMinotaurLord`
- `028352`: `CreatureMinotaur1` → `CreatureMinotaurLord`
- `0399D0`: `CreatureMinotaur1` → `CreatureMinotaurLord`
- `03A270`: `CreatureMinotaur1` → `CreatureMinotaurLord`
- `0438A6`: `CreatureMinotaur1` → `CreatureMinotaurLord`
- `0438A9`: `CreatureMinotaur1` → `CreatureMinotaurLord`

**TestBear** (13)

- `007FDF`: `CreatureBearBlack` → `TestBear`
- `007FE0`: `CreatureBearBlack` → `TestBear`
- `007FE1`: `CreatureBearBlack` → `TestBear`
- `007FE2`: `CreatureBearBlack` → `TestBear`
- `007FE3`: `CreatureBearBlack` → `TestBear`
- `007FE4`: `CreatureBearBlack` → `TestBear`
- `007FE5`: `CreatureBearBlack` → `TestBear`
- `007FE6`: `CreatureBearBlack` → `TestBear`
- `01CFF1`: `CreatureBearBlack` → `TestBear`
- `01CFF3`: `CreatureBearBlack` → `TestBear`
- `026956`: `CreatureBearBlack` → `TestBear`
- `027977`: `CreatureBearBlack` → `TestBear`
- `02F4FA`: `CreatureBearBlack` → `TestBear`

**Valen** (12)

- `00DDFC`: `ElvenGreaves` → `ValenGreaves`
- `03DDF3`: `ElvenBoots` → `ValenBoots`
- `03DDF4`: `ElvenCuirass` → `ValenCuirass`
- `03DDF5`: `ElvenGauntlets` → `ValenGauntlets`
- `03DDF6`: `ElvenGreaves` → `ValenGreaves`
- `03DDF7`: `ElvenHelmet` → `ValenHelmet`
- `03DDF8`: `ElvenShield` → `ValenShield`
- `03DDF9`: `ElvenBoots` → `ValenBoots`
- `03DDFA`: `ElvenGauntlets` → `ValenGauntlets`
- `03DDFB`: `ElvenHelmet` → `ValenHelmet`
- `03DDFD`: `ElvenShield` → `ValenShield`
- `03DDFE`: `ElvenCuirass` → `ValenCuirass`

**CreatureGargoyle** (11)

- `00DE15`: `CreatureImp` → `CreatureGargoyle`
- `00DE16`: `CreatureImp` → `CreatureGargoyle`
- `00DE17`: `CreatureImp` → `CreatureGargoyle`
- `00DE18`: `CreatureImp` → `CreatureGargoyle`
- `00DE19`: `CreatureImp` → `CreatureGargoyle`
- `04088C`: `CreatureImp` → `CreatureGargoyle`
- `0417E9`: `CreatureImp` → `CreatureGargoyle`
- `0417EA`: `CreatureImp` → `CreatureGargoyle`
- `0417EB`: `CreatureImp` → `CreatureGargoyle`
- `0417EC`: `CreatureImp` → `CreatureGargoyle`
- `0417EF`: `CreatureImp` → `CreatureGargoyle`

**OOOWallNotice** (10)

- `0111BC`: `Broadsheet01Assassination` → `OOOWallNotice`
- `011586`: `Broadsheet01Assassination` → `OOOWallNotice`
- `011587`: `Broadsheet01Assassination` → `OOOWallNotice`
- `011634`: `Broadsheet01Assassination` → `OOOWallNotice`
- `013198`: `Broadsheet01Assassination` → `OOOWallNotice`
- `014244`: `Broadsheet01Assassination` → `OOOWallNotice`
- `014254`: `Broadsheet01Assassination` → `OOOWallNotice`
- `01426A`: `Broadsheet01Assassination` → `OOOWallNotice`
- `0147B2`: `Broadsheet01Assassination` → `OOOWallNotice`
- `019372`: `Broadsheet01Assassination` → `OOOWallNotice`

**CreatureGlassGolem** (9)

- `00225D`: `CreatureAtronachFrost` → `CreatureGlassGolem`
- `0030A2`: `CreatureAtronachFrost` → `CreatureGlassGolem`
- `0030A3`: `CreatureAtronachFrost` → `CreatureGlassGolem`
- `0030A4`: `CreatureAtronachFrost` → `CreatureGlassGolem`
- `0030A5`: `CreatureAtronachFrost` → `CreatureGlassGolem`
- `004746`: `CreatureAtronachFrost` → `CreatureGlassGolem`
- `00474C`: `CreatureAtronachFrost` → `CreatureGlassGolem`
- `00DF56`: `CreatureAtronachFrost` → `CreatureGlassGolem`
- `030F38`: `CreatureAtronachFrost` → `CreatureGlassGolem`

**CreatureGoldGolem** (9)

- `002262`: `CreatureAtronachFrost` → `CreatureGoldGolem`
- `0030A6`: `CreatureAtronachFrost` → `CreatureGoldGolem`
- `0030A7`: `CreatureAtronachFrost` → `CreatureGoldGolem`
- `0030A8`: `CreatureAtronachFrost` → `CreatureGoldGolem`
- `0030A9`: `CreatureAtronachFrost` → `CreatureGoldGolem`
- `004747`: `CreatureAtronachFrost` → `CreatureGoldGolem`
- `004755`: `CreatureAtronachFrost` → `CreatureGoldGolem`
- `00DF57`: `CreatureAtronachFrost` → `CreatureGoldGolem`
- `02AC05`: `CreatureAtronachFrost` → `CreatureGoldGolem`

**CreatureDeerDoe** (8)

- `007FEE`: `CreatureDeerBuck` → `CreatureDeerDoe`
- `007FEF`: `CreatureDeerBuck` → `CreatureDeerDoe`
- `007FF0`: `CreatureDeerBuck` → `CreatureDeerDoe`
- `021105`: `CreatureDeerBuck` → `CreatureDeerDoe`
- `021106`: `CreatureDeerBuck` → `CreatureDeerDoe`
- `026434`: `CreatureDeerBuck` → `CreatureDeerDoe`
- `026435`: `CreatureDeerBuck` → `CreatureDeerDoe`
- `02CFF6`: `CreatureDeerBuck` → `CreatureDeerDoe`

**CreatureFrostTitan** (8)

- `0017DE`: `CreatureMinotaur1` → `CreatureFrostTitan`
- `0017DF`: `CreatureMinotaur1` → `CreatureFrostTitan`
- `0093A9`: `CreatureMinotaur1` → `CreatureFrostTitan`
- `0093AB`: `CreatureMinotaur1` → `CreatureFrostTitan`
- `02BB45`: `CreatureMinotaur1` → `CreatureFrostTitan`
- `034F87`: `CreatureMinotaur1` → `CreatureFrostTitan`
- `038646`: `CreatureMinotaur1` → `CreatureFrostTitan`
- `038647`: `CreatureMinotaur1` → `CreatureFrostTitan`

**CreatureMithrilGolem** (8)

- `00226D`: `CreatureAtronachFrost` → `CreatureMithrilGolem`
- `0030B2`: `CreatureAtronachFrost` → `CreatureMithrilGolem`
- `0030B3`: `CreatureAtronachFrost` → `CreatureMithrilGolem`
- `0030B4`: `CreatureAtronachFrost` → `CreatureMithrilGolem`
- `0030B5`: `CreatureAtronachFrost` → `CreatureMithrilGolem`
- `004748`: `CreatureAtronachFrost` → `CreatureMithrilGolem`
- `004756`: `CreatureAtronachFrost` → `CreatureMithrilGolem`
- `00DF5A`: `CreatureAtronachFrost` → `CreatureMithrilGolem`

**CreatureSilverGolem** (8)

- `002276`: `CreatureAtronachFrost` → `CreatureSilverGolem`
- `0030BA`: `CreatureAtronachFrost` → `CreatureSilverGolem`
- `0030BB`: `CreatureAtronachFrost` → `CreatureSilverGolem`
- `0030BC`: `CreatureAtronachFrost` → `CreatureSilverGolem`
- `0030BD`: `CreatureAtronachFrost` → `CreatureSilverGolem`
- `004749`: `CreatureAtronachFrost` → `CreatureSilverGolem`
- `004757`: `CreatureAtronachFrost` → `CreatureSilverGolem`
- `02A707`: `CreatureAtronachFrost` → `CreatureSilverGolem`

**CreatureWaterGolem** (8)

- `002279`: `CreatureAtronachFrost` → `CreatureWaterGolem`
- `0030BE`: `CreatureAtronachFrost` → `CreatureWaterGolem`
- `0030BF`: `CreatureAtronachFrost` → `CreatureWaterGolem`
- `0030C0`: `CreatureAtronachFrost` → `CreatureWaterGolem`
- `0030C1`: `CreatureAtronachFrost` → `CreatureWaterGolem`
- `0042B6`: `CreatureAtronachFrost` → `CreatureWaterGolem`
- `004758`: `CreatureAtronachFrost` → `CreatureWaterGolem`
- `030558`: `CreatureAtronachFrost` → `CreatureWaterGolem`

**CreatureEbonyGolem** (7)

- `002259`: `CreatureAtronachFrost` → `CreatureEbonyGolem`
- `00309E`: `CreatureAtronachFrost` → `CreatureEbonyGolem`
- `00309F`: `CreatureAtronachFrost` → `CreatureEbonyGolem`
- `0030A0`: `CreatureAtronachFrost` → `CreatureEbonyGolem`
- `0030A1`: `CreatureAtronachFrost` → `CreatureEbonyGolem`
- `00474B`: `CreatureAtronachFrost` → `CreatureEbonyGolem`
- `030552`: `CreatureAtronachFrost` → `CreatureEbonyGolem`

**CreatureIronGolem** (7)

- `002266`: `CreatureAtronachFrost` → `CreatureIronGolem`
- `0030AA`: `CreatureAtronachFrost` → `CreatureIronGolem`
- `0030AB`: `CreatureAtronachFrost` → `CreatureIronGolem`
- `0030AC`: `CreatureAtronachFrost` → `CreatureIronGolem`
- `0030AD`: `CreatureAtronachFrost` → `CreatureIronGolem`
- `00474A`: `CreatureAtronachFrost` → `CreatureIronGolem`
- `00DF58`: `CreatureAtronachFrost` → `CreatureIronGolem`

**CreatureLeopard** (7)

- `002A4D`: `CreatureMountainLion` → `CreatureLeopard`
- `003296`: `CreatureMountainLion` → `CreatureLeopard`
- `003D21`: `CreatureMountainLion` → `CreatureLeopard`
- `003D22`: `CreatureMountainLion` → `CreatureLeopard`
- `003D23`: `CreatureMountainLion` → `CreatureLeopard`
- `025BC2`: `CreatureMountainLion` → `CreatureLeopard`
- `026447`: `CreatureMountainLion` → `CreatureLeopard`

**CreatureMinotaur4** (7)

- `00BE1B`: `CreatureMinotaur1` → `CreatureMinotaur4`
- `016472`: `CreatureMinotaur1` → `CreatureMinotaur4`
- `016474`: `CreatureMinotaur1` → `CreatureMinotaur4`
- `0399CE`: `CreatureMinotaur1` → `CreatureMinotaur4`
- `03A273`: `CreatureMinotaur1` → `CreatureMinotaur4`
- `0438A8`: `CreatureMinotaur1` → `CreatureMinotaur4`
- `0438AA`: `CreatureMinotaur1` → `CreatureMinotaur4`

**CreatureMinotaurLordWeapon** (7)

- `023E88`: `CreatureMinotaur1` → `CreatureMinotaurLordWeapon`
- `02590E`: `CreatureMinotaur1` → `CreatureMinotaurLordWeapon`
- `02590F`: `CreatureMinotaur1` → `CreatureMinotaurLordWeapon`
- `025910`: `CreatureMinotaur1` → `CreatureMinotaurLordWeapon`
- `0399D1`: `CreatureMinotaur1` → `CreatureMinotaurLordWeapon`
- `03A271`: `CreatureMinotaur1` → `CreatureMinotaurLordWeapon`
- `051397`: `CreatureMinotaur1` → `CreatureMinotaurLordWeapon`

**CreatureBloodGolem** (6)

- `002256`: `CreatureAtronachFrost` → `CreatureBloodGolem`
- `003099`: `CreatureAtronachFrost` → `CreatureBloodGolem`
- `00309A`: `CreatureAtronachFrost` → `CreatureBloodGolem`
- `00309B`: `CreatureAtronachFrost` → `CreatureBloodGolem`
- `00309C`: `CreatureAtronachFrost` → `CreatureBloodGolem`
- `00DA6B`: `CreatureAtronachFrost` → `CreatureBloodGolem`

**CreatureBogOgre** (6)

- `000D56`: `CreatureOgre` → `CreatureBogOgre`
- `0089EF`: `CreatureOgre` → `CreatureBogOgre`
- `00BE0A`: `CreatureOgre` → `CreatureBogOgre`
- `01CD16`: `CreatureOgre` → `CreatureBogOgre`
- `01CD17`: `CreatureOgre` → `CreatureBogOgre`
- `01CD19`: `CreatureOgre` → `CreatureBogOgre`

**CreatureMagmaGolem** (6)

- `00226A`: `CreatureAtronachStorm` → `CreatureMagmaGolem`
- `0030AE`: `CreatureAtronachFrost` → `CreatureMagmaGolem`
- `0030AF`: `CreatureAtronachFrost` → `CreatureMagmaGolem`
- `0030B0`: `CreatureAtronachFrost` → `CreatureMagmaGolem`
- `0030B1`: `CreatureAtronachFrost` → `CreatureMagmaGolem`
- `00DF59`: `CreatureAtronachFrost` → `CreatureMagmaGolem`

**CreatureMudGolem** (6)

- `002272`: `TestCreaturesFleshAtronach` → `CreatureMudGolem`
- `0030B6`: `TestCreaturesFleshAtronach` → `CreatureMudGolem`
- `0030B7`: `TestCreaturesFleshAtronach` → `CreatureMudGolem`
- `0030B8`: `TestCreaturesFleshAtronach` → `CreatureMudGolem`
- `0030B9`: `TestCreaturesFleshAtronach` → `CreatureMudGolem`
- `00DF5B`: `TestCreaturesFleshAtronach` → `CreatureMudGolem`

**DurableIron** (6)

- `00DE28`: `IronBoots` → `DurableIronBoots`
- `00DE29`: `IronCuirass` → `DurableIronCuirass`
- `00DE2A`: `IronGauntlets` → `DurableIronGauntlets`
- `00DE2B`: `IronGreaves` → `DurableIronGreaves`
- `00DE2C`: `IronHelmet` → `DurableIronHelmet`
- `00DE2D`: `IronShield` → `DurableIronShield`

**HeavensFury** (6)

- `004C84`: `NDArmorLightBoots5` → `HeavensFuryBoots`
- `004C85`: `NDArmorLightCuirass5` → `HeavensFuryCuirass`
- `004C86`: `NDArmorLightGauntlets5` → `HeavensFuryGauntlets`
- `004C87`: `NDArmorLightGreaves5` → `HeavensFuryGreaves`
- `004C88`: `NDArmorLightHelmet5` → `HeavensFuryHelmet`
- `004C8A`: `NDArmorLightShield5` → `HeavensFuryShield`

**Shadowscale** (6)

- `00DE56`: `ObsidianBoots` → `ShadowscaleBoots`
- `00DE57`: `ObsidianCuirass` → `ShadowscaleCuirass`
- `00DE58`: `ObsidianGauntlets` → `ShadowscaleGauntlets`
- `00DE59`: `ObsidianGreaves` → `ShadowscaleGreaves`
- `00DE5A`: `ObsidianHelmet` → `ShadowscaleHelmet`
- `00DE5B`: `ObsidianShield` → `ShadowscaleShield`

**WornDwemer** (6)

- `0011EB`: `DwarvenCuirass` → `WornDwemerCuirass`
- `001202`: `DwarvenBoots` → `WornDwemerBoots`
- `001204`: `DwarvenGauntlets` → `WornDwemerGauntlets`
- `001205`: `DwarvenGreaves` → `WornDwemerGreaves`
- `001210`: `DwarvenHelmet` → `WornDwemerHelmet`
- `001213`: `DwarvenShield` → `WornDwemerShield`

**WornIron** (6)

- `001C4F`: `IronBoots` → `WornIronBoots`
- `001C50`: `IronCuirass` → `WornIronCuirass`
- `001C51`: `IronGauntlets` → `WornIronGauntlets`
- `001C52`: `IronGreaves` → `WornIronGreaves`
- `001C53`: `IronShield` → `WornIronShield`
- `001C54`: `IronHelmet` → `WornIronHelmet`

**CreatureBogOgreBrunette** (5)

- `0089EE`: `CreatureOgre` → `CreatureBogOgreBrunette`
- `00BE09`: `CreatureOgre` → `CreatureBogOgreBrunette`
- `01C2DB`: `CreatureOgre` → `CreatureBogOgreBrunette`
- `01CD15`: `CreatureOgre` → `CreatureBogOgreBrunette`
- `02830A`: `CreatureOgre` → `CreatureBogOgreBrunette`

**CreatureMinotaur2Weapon** (5)

- `00BE16`: `CreatureMinotaur1` → `CreatureMinotaur2Weapon`
- `016473`: `CreatureMinotaur1` → `CreatureMinotaur2Weapon`
- `034F86`: `CreatureMinotaur1` → `CreatureMinotaur2Weapon`
- `0399CF`: `CreatureMinotaur1` → `CreatureMinotaur2Weapon`
- `03A272`: `CreatureMinotaur1` → `CreatureMinotaur2Weapon`

**CreatureSnowCougar** (5)

- `003298`: `CreatureMountainLion` → `CreatureSnowCougar`
- `003D18`: `CreatureMountainLion` → `CreatureSnowCougar`
- `003D1C`: `CreatureMountainLion` → `CreatureSnowCougar`
- `003D1D`: `CreatureMountainLion` → `CreatureSnowCougar`
- `025BC5`: `CreatureMountainLion` → `CreatureSnowCougar`

**CreatureSnowLeopard** (5)

- `003297`: `CreatureMountainLion` → `CreatureSnowLeopard`
- `003D1E`: `CreatureMountainLion` → `CreatureSnowLeopard`
- `003D1F`: `CreatureMountainLion` → `CreatureSnowLeopard`
- `003D20`: `CreatureMountainLion` → `CreatureSnowLeopard`
- `025BC4`: `CreatureMountainLion` → `CreatureSnowLeopard`

**CreatureTundraWolf** (5)

- `003294`: `CreatureDog` → `CreatureTundraWolf`
- `003D0D`: `CreatureDog` → `CreatureTundraWolf`
- `003D0E`: `CreatureDog` → `CreatureTundraWolf`
- `003D0F`: `CreatureDog` → `CreatureTundraWolf`
- `025BC9`: `CreatureDog` → `CreatureTundraWolf`

**CreatureGoblin4Shaman** (4)

- `0084E6`: `GoblinTribeShamanA` → `CreatureGoblin4Shaman`
- `0084E7`: `GoblinTribeShamanC` → `CreatureGoblin4Shaman`
- `0210F9`: `GoblinTribeShamanB` → `CreatureGoblin4Shaman`
- `0210FA`: `GoblinTribeShamanE` → `CreatureGoblin4Shaman`

**CreatureHellHound** (4)

- `003293`: `CreatureDog` → `CreatureHellHound`
- `003D0A`: `CreatureDog` → `CreatureHellHound`
- `003D0B`: `CreatureDog` → `CreatureHellHound`
- `003D0C`: `CreatureDog` → `CreatureHellHound`

**CreaturePasswallHuman** (4)

- `0039BA`: `TestIstZombie01` → `CreaturePasswallHuman`
- `0039BD`: `TestIstZombie01` → `CreaturePasswallHuman`
- `0939B7`: `TestIstZombie01` → `CreaturePasswallHuman`
- `0939BF`: `TestIstZombie01` → `CreaturePasswallHuman`

**CreatureArcticBear** (3)

- `0098C6`: `CreatureBearBlack` → `CreatureArcticBear`
- `0098C7`: `CreatureBearBlack` → `CreatureArcticBear`
- `0098C8`: `CreatureBearBlack` → `CreatureArcticBear`

**CreaturePasswallHuman2** (3)

- `0039BB`: `TestIstZombie01` → `CreaturePasswallHuman2`
- `0939B8`: `TestIstZombie01` → `CreaturePasswallHuman2`
- `0939C0`: `TestIstZombie01` → `CreaturePasswallHuman2`

**CreaturePasswallHuman3** (3)

- `0039BC`: `TestIstZombie01` → `CreaturePasswallHuman3`
- `0139BE`: `TestIstZombie01` → `CreaturePasswallHuman3`
- `0939B9`: `TestIstZombie01` → `CreaturePasswallHuman3`

**ImpLegionHorseAleswell** (3)

- `012392`: `TestHorseSkeleton` → `ImpLegionHorseAleswell`
- `03A27E`: `TestHorseSkeleton` → `ImpLegionHorseAleswell`
- `03A289`: `TestHorseSkeleton` → `ImpLegionHorseAleswell`

**CreatureHorseBay** (2)

- `0084EC`: `TestHorseSkeleton` → `CreatureHorseBay`
- `0084ED`: `TestHorseSkeleton` → `CreatureHorseBay`

**CreatureHorseChestnut** (2)

- `0084EF`: `TestHorseSkeleton` → `CreatureHorseChestnut`
- `0084F1`: `TestHorseSkeleton` → `CreatureHorseChestnut`

**CreatureHorsePaint** (2)

- `0084F2`: `TestHorseSkeleton` → `CreatureHorsePaint`
- `0084F3`: `TestHorseSkeleton` → `CreatureHorsePaint`

**CreatureMinotaur3Weapon** (2)

- `00BE18`: `CreatureMinotaur1` → `CreatureMinotaur3Weapon`
- `051398`: `CreatureMinotaur1` → `CreatureMinotaur3Weapon`

**CreatureOOOWispEidolon000** (2)

- `0280FC`: `CreatureWillotheWisp` → `CreatureOOOWispEidolon000`
- `0915D5`: `CreatureWillotheWisp` → `CreatureOOOWispEidolon000`

**CreatureSheepRam** (2)

- `0089F3`: `CreatureSheep` → `CreatureSheepRam`
- `0089F4`: `CreatureSheep` → `CreatureSheepRam`

**CreatureZombie2** (2)

- `008A41`: `TestIstZombie01` → `CreatureZombie2`
- `008A42`: `TestIstZombie01` → `CreatureZombie2`

**CreatureZombie3** (2)

- `008A43`: `TestIstZombie01` → `CreatureZombie3`
- `008A44`: `TestIstZombie01` → `CreatureZombie3`

**CreatureZombie4** (2)

- `008A45`: `TestIstZombie01` → `CreatureZombie4`
- `008A46`: `TestIstZombie01` → `CreatureZombie4`

**CreatureZombieDread2** (2)

- `008A49`: `TestIstZombie01` → `CreatureZombieDread2`
- `008A4A`: `TestIstZombie01` → `CreatureZombieDread2`

**CreatureZombieDread3** (2)

- `008A4B`: `TestIstZombie01` → `CreatureZombieDread3`
- `008A4C`: `TestIstZombie01` → `CreatureZombieDread3`

**CreatureZombieDread4** (2)

- `008A4D`: `TestIstZombie01` → `CreatureZombieDread4`
- `008A4E`: `TestIstZombie01` → `CreatureZombieDread4`

**CreatureZombieHeadless1** (2)

- `008A4F`: `TestIstZombie01` → `CreatureZombieHeadless1`
- `008A50`: `TestIstZombie01` → `CreatureZombieHeadless1`

**CreatureZombieHeadless2** (2)

- `008A51`: `TestIstZombie01` → `CreatureZombieHeadless2`
- `008A52`: `TestIstZombie01` → `CreatureZombieHeadless2`

**CreatureZombieHeadless3** (2)

- `008A53`: `TestIstZombie01` → `CreatureZombieHeadless3`
- `008A54`: `TestIstZombie01` → `CreatureZombieHeadless3`

**CreatureZombieHeadless4** (2)

- `008A55`: `TestIstZombie01` → `CreatureZombieHeadless4`
- `008A56`: `TestIstZombie01` → `CreatureZombieHeadless4`

**WeapAncientMithrilClaymore** (2)

- `007AE6`: `WeapSilverClaymore` → `WeapAncientMithrilClaymore`
- `00DE73`: `WeapSteelClaymoreFine` → `WeapAncientMithrilClaymore`

**CreatureGoblin5Warlord** (1)

- `011B99`: `CreatureGoblin1` → `CreatureGoblin5Warlord`

**CreatureMinotaur1Weapon** (1)

- `00BE15`: `CreatureMinotaur1` → `CreatureMinotaur1Weapon`

**CreatureMinotaur2** (1)

- `00BE17`: `CreatureMinotaur1` → `CreatureMinotaur2`

**CreatureMinotaur3** (1)

- `00BE19`: `CreatureMinotaur1` → `CreatureMinotaur3`

**CreatureMinotaur4Weapon** (1)

- `00BE1A`: `CreatureMinotaur1` → `CreatureMinotaur4Weapon`

**CreatureOOOWispBale** (1)

- `033902`: `CreatureWillotheWisp` → `CreatureOOOWispBale`

**CreatureOOOWispBloodCloud** (1)

- `02512C`: `CreatureWillotheWisp` → `CreatureOOOWispBloodCloud`

**CreatureOOOWispEidolon144** (1)

- `02DC15`: `CreatureWillotheWisp` → `CreatureOOOWispEidolon144`

**CreatureOOOWispEidolon288** (1)

- `02DCB5`: `CreatureWillotheWisp` → `CreatureOOOWispEidolon288`

**CreatureOOOWispHiggs000** (1)

- `021A58`: `CreatureWillotheWisp` → `CreatureOOOWispHiggs000`

**CreatureOOOWispHiggs144** (1)

- `02BF39`: `CreatureWillotheWisp` → `CreatureOOOWispHiggs144`

**CreatureOOOWispHiggs288** (1)

- `02BFD9`: `CreatureWillotheWisp` → `CreatureOOOWispHiggs288`

**CreatureOOOWispMidi000** (1)

- `095DE7`: `CreatureWillotheWisp` → `CreatureOOOWispMidi000`

**CreatureOOOWispMidi150** (1)

- `00FB97`: `CreatureWillotheWisp` → `CreatureOOOWispMidi150`

**CreatureOOOWispMidi300** (1)

- `09E758`: `CreatureWillotheWisp` → `CreatureOOOWispMidi300`

**CreatureOOOWispReg000** (1)

- `0C4E55`: `CreatureWillotheWisp` → `CreatureOOOWispReg000`

**CreatureOOOWispReg144** (1)

- `091D66`: `CreatureWillotheWisp` → `CreatureOOOWispReg144`

**CreatureOOOWispReg288** (1)

- `091D70`: `CreatureWillotheWisp` → `CreatureOOOWispReg288`

**CreatureOOOWispSGod000** (1)

- `028103`: `CreatureWillotheWisp` → `CreatureOOOWispSGod000`

**CreatureOOOWispSGod144** (1)

- `02F21D`: `CreatureWillotheWisp` → `CreatureOOOWispSGod144`

**CreatureOOOWispSGod288** (1)

- `02F2BD`: `CreatureWillotheWisp` → `CreatureOOOWispSGod288`

**CreatureOOOWispVari000** (1)

- `010946`: `CreatureWillotheWisp` → `CreatureOOOWispVari000`

**CreatureOOOWispVari180** (1)

- `01096E`: `CreatureWillotheWisp` → `CreatureOOOWispVari180`

**CreatureOOOWispVari270** (1)

- `0300DB`: `CreatureWillotheWisp` → `CreatureOOOWispVari270`

**GoblinShield1BloodyHand** (1)

- `038E02`: `LeatherShield` → `GoblinShield1BloodyHand`

**GoblinShield2RockBiter** (1)

- `038E03`: `LeatherShield` → `GoblinShield2RockBiter`

**GoblinShield3SkullBreaker** (1)

- `038E04`: `LeatherShield` → `GoblinShield3SkullBreaker`

**GoblinShield4WhiteSkin** (1)

- `038E05`: `LeatherShield` → `GoblinShield4WhiteSkin`

**GoblinShield5ThreeFeather** (1)

- `038E06`: `LeatherShield` → `GoblinShield5ThreeFeather`

**GoblinShield6SharpTooth** (1)

- `038E07`: `LeatherShield` → `GoblinShield6SharpTooth`

**GoblinShield7DustEater** (1)

- `038E08`: `LeatherShield` → `GoblinShield7DustEater`

**HeavensFuryBootsActivator** (1)

- `0098F3`: `NDArmorLightBoots5` → `HeavensFuryBootsActivator`

**HeavensFuryClaymoreActivator** (1)

- `008E7B`: `WeapSilverClaymore` → `HeavensFuryClaymoreActivator`

**HeavensFuryCuirassActivator** (1)

- `0098F4`: `NDArmorLightCuirass5` → `HeavensFuryCuirassActivator`

**HeavensFuryGauntletsActivator** (1)

- `0098F5`: `NDArmorLightGauntlets5` → `HeavensFuryGauntletsActivator`

**HeavensFuryGreavesActivator** (1)

- `0098F6`: `NDArmorLightGreaves5` → `HeavensFuryGreavesActivator`

**HeavensFuryHelmetActivator** (1)

- `0098F7`: `NDArmorLightHelmet5` → `HeavensFuryHelmetActivator`

**HeavensFuryLongswordActivator** (1)

- `00DDB7`: `WeapSilverLongsword` → `HeavensFuryLongswordActivator`

**HeavensFuryShieldActivator** (1)

- `0093B3`: `NDArmorHeavyShield1` → `HeavensFuryShieldActivator`

**ImpLegionHorseAnvil** (1)

- `0052D6`: `TestHorseSkeleton` → `ImpLegionHorseAnvil`

**ImpLegionHorseChey** (1)

- `03A291`: `TestHorseSkeleton` → `ImpLegionHorseChey`

**ImpLegionHorseChorrol** (1)

- `03B18E`: `TestHorseSkeleton` → `ImpLegionHorseChorrol`

**ImpLegionHorseCrossroads** (1)

- `03B196`: `TestHorseSkeleton` → `ImpLegionHorseCrossroads`

**ImpLegionHorseFalls** (1)

- `03A2A1`: `TestHorseSkeleton` → `ImpLegionHorseFalls`

**ImpLegionHorseGottshaw** (1)

- `0052BF`: `TestHorseSkeleton` → `ImpLegionHorseGottshaw`

**ImpLegionHorseLey** (1)

- `03A798`: `TestHorseSkeleton` → `ImpLegionHorseLey`

**ImpLegionHorseNikel** (1)

- `03A284`: `TestHorseSkeleton` → `ImpLegionHorseNikel`

**ImpLegionHorseRidge** (1)

- `0052BC`: `TestHorseSkeleton` → `ImpLegionHorseRidge`

**ImpLegionHorseRock** (1)

- `03ACA2`: `TestHorseSkeleton` → `ImpLegionHorseRock`

**ImpLegionHorseRoxey** (1)

- `0052CB`: `TestHorseSkeleton` → `ImpLegionHorseRoxey`

**ImpLegionHorseSardavar** (1)

- `004D3C`: `TestHorseSkeleton` → `ImpLegionHorseSardavar`

**ImpLegionHorseSlope** (1)

- `004D44`: `TestHorseSkeleton` → `ImpLegionHorseSlope`

**ImpLegionHorseVirtue** (1)

- `03A299`: `TestHorseSkeleton` → `ImpLegionHorseVirtue`

**ImpLegionHorseWell** (1)

- `03A791`: `TestHorseSkeleton` → `ImpLegionHorseWell`

**ImpLegionHorseWellspring** (1)

- `0052D0`: `TestHorseSkeleton` → `ImpLegionHorseWellspring`

**WeapAncientMithrilBattleAxe** (1)

- `00DE71`: `WeapIronBattleAxe` → `WeapAncientMithrilBattleAxe`

**WeapAncientMithrilBow** (1)

- `00DE72`: `WeapSteelBowFine` → `WeapAncientMithrilBow`

**WeapAncientMithrilDagger** (1)

- `00DE74`: `WeapSteelDaggerFine` → `WeapAncientMithrilDagger`

**WeapAncientMithrilLongSword** (1)

- `00DE75`: `WeapSteelLongswordFine` → `WeapAncientMithrilLongSword`

**WeapAncientMithrilMace** (1)

- `00DE76`: `WeapSteelMaceFine` → `WeapAncientMithrilMace`

**WeapAncientMithrilShortSword** (1)

- `00DE77`: `WeapSteelShortswordFine` → `WeapAncientMithrilShortSword`

**WeapAncientMithrilWarAxe** (1)

- `00DE78`: `WeapSteelWarAxeFine` → `WeapAncientMithrilWarAxe`

**WeapAncientMithrilWarHammer** (1)

- `00DE79`: `WeapSteelWarhammerFine` → `WeapAncientMithrilWarHammer`

**WeapHeavensFuryLongsword** (1)

- `007AE7`: `MS13Thornblade25` → `WeapHeavensFuryLongsword`

**WeapShadowscaleBattleAxe** (1)

- `00DE6D`: `WeapObsidianBattleAxe` → `WeapShadowscaleBattleAxe`

**WeapShadowscaleBow** (1)

- `00DE6F`: `WeapObsidianBow` → `WeapShadowscaleBow`

**WeapShadowscaleClaymore** (1)

- `00DE6A`: `WeapObsidianClaymore` → `WeapShadowscaleClaymore`

**WeapShadowscaleDagger** (1)

- `00DE68`: `WeapObsidianDagger` → `WeapShadowscaleDagger`

**WeapShadowscaleLongSword** (1)

- `00DE69`: `WeapObsidianLongsword` → `WeapShadowscaleLongSword`

**WeapShadowscaleMace** (1)

- `00DE6B`: `WeapObsidianMace` → `WeapShadowscaleMace`

**WeapShadowscaleShortSword** (1)

- `00DE67`: `WeapObsidianShortsword` → `WeapShadowscaleShortSword`

**WeapShadowscaleWarAxe** (1)

- `00DE6C`: `WeapObsidianWarAxe` → `WeapShadowscaleWarAxe`

**WeapShadowscaleWarHammer** (1)

- `00DE6E`: `WeapObsidianWarhammer` → `WeapShadowscaleWarHammer`

### Added (10)

- `00126A`: `CreatureSeducer`
- `00DE9C`: `CreatureHellHound`
- `00DE9D`: `CreatureHellHound`
- `00DE9E`: `CreatureHellHound`
- `00DE9F`: `CreatureHellHound`
- `00DEA4`: `ClutterPotionRecipe02`
- `00DEA6`: `TentRoofJoined01`
- `014789`: `CreatureSeducer`
- `01478B`: `CreatureSeducer`
- `01478C`: `CreatureSeducer`

## MagicLoader changes

Display-name (`FullNames`) changes in the MagicLoader JSON exports.

### `Oscuro's_Oblivion_Overhaul_ARMO.json` — +6 -6 ~0

- + `LOC_FN_UniqueShadowscaleBootsOOO` = "Shadowscale Boots"
- + `LOC_FN_UniqueShadowscaleCuirassOOO` = "Shadowscale Cuirass"
- + `LOC_FN_UniqueShadowscaleGauntletsOOO` = "Shadowscale Gauntlets"
- + `LOC_FN_UniqueShadowscaleGreavesOOO` = "Shadowscale Greaves"
- + `LOC_FN_UniqueShadowscaleHelmetOOO` = "Shadowscale Helmet"
- + `LOC_FN_UniqueShadowscaleShieldOOO` = "Shadowscale Shield"
- − `LOC_FN_UniqueHarbingerBootsOOO` = "Ancient Harbinger Boots"
- − `LOC_FN_UniqueHarbingerCuirassOOO` = "Ancient Harbinger Cuirass"
- − `LOC_FN_UniqueHarbingerGauntletsOOO` = "Ancient Harbinger Gauntlets"
- − `LOC_FN_UniqueHarbingerGreavesOOO` = "Ancient Harbinger Greaves"
- − `LOC_FN_UniqueHarbingerHelmetOOO` = "Ancient Harbinger Helmet"
- − `LOC_FN_UniqueHarbingerShieldOOO` = "Ancient Harbinger Shield"

## Map cell changes since `alpha93`

Each OOO cell layers TES4-injected OOO content over UE5-baked remaster geometry; these reconcile the two so each object renders from exactly one layer. Sourced from MapClone configs (baseline `b6e85978dfeb`).

- **TES4 REFR suppression** — disable OOO REFRs that *duplicate* UE5-baked architecture (drop the TES4 twin, keep the UE5 copy).
- **UE5-layer ghost suppression (static)** — remove UE5-baked actors with *no* TES4 counterpart (drop the UE5 ghost, keep TES4). Applied at build time by MapClone's static patcher and baked into the map paks; the Begone UE4SS mod no longer suppresses anything at runtime.
- **Position overrides** — re-seat OOO REFRs (chests/furniture) left floating once a supporting STAT was disabled.

### UE5-layer ghost suppression (static, baked into map paks)

net +8 entries (1363 → 1371; 46 → 46 cells)

- **L_DrownedHopesCa**: +8 (total 133)

### Exterior foliage fixes

- **ArcticCamp1** *(new)*
- **ArcticCamp3** *(new)*
- **HiddenCamp** *(new)*
- **MarlekCamp** *(new)*
- **MarshPunkCamp** *(new)*
- **MelusGrave** *(new)*
- **Narind** *(new)*
- **NayonCamp** *(new)*
- **NayonCampNorth** *(new)*
- **SeranCamp** *(new)*
- **SmokeHoleCamp** *(new)*
- **StridRiverCamp** *(new)*
- **VykaCamp** *(new)*
- **Yeleri** *(new)*

## ESP changes — `Oscuro's_Oblivion_Overhaul.esp`

### Armor (ARMO) — +0 -0 ~6

**Changed:**

- `UniqueShadowscaleBootsOOO` (FormID `00DE56`) — "LOC_FN_UniqueShadowscaleBootsOOO" — `edid`: `'UniqueHarbingerBootsOOO'` → `'UniqueShadowscaleBootsOOO'`; `full`: `'LOC_FN_UniqueHarbingerBootsOOO'` → `'LOC_FN_UniqueShadowscaleBootsOOO'`; `modl`: `'Armor\\Glass\\M\\Boots.NIF'` → `None`
- `UniqueShadowscaleCuirassOOO` (FormID `00DE57`) — "LOC_FN_UniqueShadowscaleCuirassOOO" — `edid`: `'UniqueHarbingerCuirassOOO'` → `'UniqueShadowscaleCuirassOOO'`; `full`: `'LOC_FN_UniqueHarbingerCuirassOOO'` → `'LOC_FN_UniqueShadowscaleCuirassOOO'`; `modl`: `'Armor\\Glass\\M\\Cuirass.NIF'` → `None`
- `UniqueShadowscaleGauntletsOOO` (FormID `00DE58`) — "LOC_FN_UniqueShadowscaleGauntletsOOO" — `edid`: `'UniqueHarbingerGauntletsOOO'` → `'UniqueShadowscaleGauntletsOOO'`; `full`: `'LOC_FN_UniqueHarbingerGauntletsOOO'` → `'LOC_FN_UniqueShadowscaleGauntletsOOO'`; `modl`: `'Armor\\Glass\\M\\Gauntlets.NIF'` → `None`
- `UniqueShadowscaleGreavesOOO` (FormID `00DE59`) — "LOC_FN_UniqueShadowscaleGreavesOOO" — `edid`: `'UniqueHarbingerGreavesOOO'` → `'UniqueShadowscaleGreavesOOO'`; `full`: `'LOC_FN_UniqueHarbingerGreavesOOO'` → `'LOC_FN_UniqueShadowscaleGreavesOOO'`
- `UniqueShadowscaleHelmetOOO` (FormID `00DE5A`) — "LOC_FN_UniqueShadowscaleHelmetOOO" — `edid`: `'UniqueHarbingerHelmetOOO'` → `'UniqueShadowscaleHelmetOOO'`; `full`: `'LOC_FN_UniqueHarbingerHelmetOOO'` → `'LOC_FN_UniqueShadowscaleHelmetOOO'`; `modl`: `'Armor\\Glass\\Helmet.NIF'` → `None`
- `UniqueShadowscaleShieldOOO` (FormID `00DE5B`) — "LOC_FN_UniqueShadowscaleShieldOOO" — `edid`: `'UniqueHarbingerShieldOOO'` → `'UniqueShadowscaleShieldOOO'`; `full`: `'LOC_FN_UniqueHarbingerShieldOOO'` → `'LOC_FN_UniqueShadowscaleShieldOOO'`; `modl`: `'Armor\\Glass\\Shield.NIF'` → `None`

### Book (BOOK) — +1 -0 ~0

**Added:**

- `ZLetterOcheevaShadowscale` (FormID `00DEA4`) — "LOC_FN_ZLetterOcheevaShadowscale"

### Creature (CREA) — +8 -0 ~10

**Added:**

- `DaedraSeducer` (FormID `00126A`) — "LOC_FN_DaedraSeducer"
- `CreatureHellHoundGreaterOOO` (FormID `00DE9C`) — "LOC_FN_CreatureHellHoundOOO"
- `CreatureHellHoundGreaterOOO1` (FormID `00DE9D`) — "LOC_FN_CreatureHellHoundGreaterOOO1"
- `CreatureHellHoundGreaterOOO2` (FormID `00DE9E`) — "LOC_FN_CreatureHellHoundGreaterOOO2"
- `CreatureHellHoundGreaterOOO3` (FormID `00DE9F`) — "LOC_FN_CreatureHellHoundGreaterOOO3"
- `DaedraSeducer1` (FormID `014789`) — "LOC_FN_DaedraSeducer1"
- `DaedraSeducer2` (FormID `01478B`) — "LOC_FN_DaedraSeducer2"
- `DaedraSeducer3` (FormID `01478C`) — "LOC_FN_DaedraSeducer3"

**Changed:**

- `OOOSEOrderedPasswallCitizenArgon1` (FormID `0039BA`) — "LOC_FN_OOOSEOrderedPasswallCitizenArgon1" — `full`: `'Dead Citizen of Passwall'` → `'LOC_FN_OOOSEOrderedPasswallCitizenArgon1'`
- `OOOSEOrderedPasswallCitizenArgon2` (FormID `0039BB`) — "LOC_FN_OOOSEOrderedPasswallCitizenArgon2" — `full`: `'Dead Citizen of Passwall'` → `'LOC_FN_OOOSEOrderedPasswallCitizenArgon2'`
- `OOOSEOrderedPasswallCitizenArgon3` (FormID `0039BC`) — "LOC_FN_OOOSEOrderedPasswallCitizenArgon3" — `full`: `'Dead Citizen of Passwall'` → `'LOC_FN_OOOSEOrderedPasswallCitizenArgon3'`
- `OOOSEOrderedPasswallCitizenArgon4` (FormID `0039BD`) — "LOC_FN_OOOSEOrderedPasswallCitizenArgon4" — `full`: `'Dead Citizen of Passwall'` → `'LOC_FN_OOOSEOrderedPasswallCitizenArgon4'`
- `OOOSEOrderedPasswallCitizenOrc1` (FormID `0139BE`) — "LOC_FN_OOOSEOrderedPasswallCitizenOrc1" — `full`: `'Dead Citizen of Passwall'` → `'LOC_FN_OOOSEOrderedPasswallCitizenOrc1'`
- `OOOSEOrderedPasswallCitizenHuman1` (FormID `0939B7`) — "LOC_FN_OOOSEOrderedPasswallCitizenHuman1" — `full`: `'Dead Citizen of Passwall'` → `'LOC_FN_OOOSEOrderedPasswallCitizenHuman1'`
- `OOOSEOrderedPasswallCitizenHuman2` (FormID `0939B8`) — "LOC_FN_OOOSEOrderedPasswallCitizenHuman2" — `full`: `'Dead Citizen of Passwall'` → `'LOC_FN_OOOSEOrderedPasswallCitizenHuman2'`
- `OOOSEOrderedPasswallCitizenHuman3` (FormID `0939B9`) — "LOC_FN_OOOSEOrderedPasswallCitizenHuman3" — `full`: `'Dead Citizen of Passwall'` → `'LOC_FN_OOOSEOrderedPasswallCitizenHuman3'`
- `OOOSEOrderedPasswallCitizenOrc2` (FormID `0939BF`) — "LOC_FN_OOOSEOrderedPasswallCitizenOrc2" — `full`: `'Dead Citizen of Passwall'` → `'LOC_FN_OOOSEOrderedPasswallCitizenOrc2'`
- `OOOSEOrderedPasswallCitizenOrc3` (FormID `0939C0`) — "LOC_FN_OOOSEOrderedPasswallCitizenOrc3" — `full`: `'Dead Citizen of Passwall'` → `'LOC_FN_OOOSEOrderedPasswallCitizenOrc3'`

### Leveled Creature List (LVLC) — +1 -0 ~25

**Added:**

- `LL0HellHoundGreater100` (FormID `00DEA0`)

**Changed:**

- `KvatchExteriorCreature` (FormID `008BFD`) — + entry: level 5 × 1 → `01478D`; + entry: level 7 × 1 → `01478D`
- `LL1DaedricBeastOlivionGate100` (FormID `00BAA3`) — + entry: level 17 × 1 → `01478D`
- `KvatchCountsChamberCreature` (FormID `032DA2`) — + entry: level 4 × 1 → `01478D`
- `KvatchCastleCreature` (FormID `032DA4`) — + entry: level 4 × 1 → `01478D`
- `LL1Daedra100` (FormID `034097`) — + entry: level 8 × 1 → `00E6AD`; + entry: level 9 × 1 → `01478D`; + entry: level 14 × 1 → `01478D`; + entry: level 22 × 1 → `01478D`; + entry: level 23 × 1 → `00DEA0`; + entry: level 27 × 1 → `00DEA0`; + entry: level 30 × 1 → `01478D`; - entry: level 23 × 1 → `00E6AD`
- `LL1DaedraBossLvl100` (FormID `03409B`) — + entry: level 12 × 1 → `01478D`; + entry: level 20 × 1 → `00DEA0`
- `LL1DaedricBeast100` (FormID `03ECF1`) — + entry: level 7 × 1 → `00E6AD`; + entry: level 9 × 1 → `01478D`; + entry: level 14 × 1 → `01478D`
- `LL1DaedricBeastLvl100` (FormID `03ECF5`) — + entry: level 14 × 1 → `01478D`
- `LL1DaedraLvl100` (FormID `03ECFD`) — + entry: level 14 × 1 → `01478D`
- `LL1ConjurerDaeda100` (FormID `03EE6A`) — + entry: level 14 × 1 → `01478D`; + entry: level 22 × 3 → `01478D`
- `MS48RespawningCreatureLvl100` (FormID `090AB6`) — + entry: level 7 × 1 → `01478D`
- `KvatchTownCreature` (FormID `09226C`) — + entry: level 6 × 1 → `01478D`; + entry: level 8 × 1 → `01478D`
- `MS48FinalBattleCreatureLvl100` (FormID `0C891C`) — + entry: level 8 × 1 → `01478D`
- `LL1ConjurerDaeda100Pack2` (FormID `009478`) — + entry: level 14 × 1 → `01478D`
- `LL1ConjurerDaeda50A` (FormID `00947A`) — + entry: level 14 × 1 → `01478D`
- `LL1ConjurerDaeda75A` (FormID `00947B`) — + entry: level 14 × 1 → `01478D`
- `LL1ConjurerDaedaLvl100A` (FormID `00947C`) — + entry: level 14 × 1 → `01478D`
- `LL1Daedra100Pack2` (FormID `00949D`) — + entry: level 10 × 1 → `01478D`; + entry: level 14 × 1 → `01478D`; + entry: level 22 × 1 → `01478D`; + entry: level 23 × 1 → `00DEA0`; + entry: level 27 × 1 → `00DEA0`; + entry: level 30 × 1 → `01478D`; - entry: level 23 × 1 → `00E6AD`
- `LL1Daedra100Pack3` (FormID `00949E`) — + entry: level 7 × 1 → `00E6AD`; + entry: level 8 × 1 → `01478D`
- `LL1Daedra25A` (FormID `00949F`) — + entry: level 1 × 1 → `034097`; + entry: level 5 × 1 → `012028`; + entry: level 8 × 1 → `012028`; + entry: level 9 × 1 → `01478D`; + entry: level 13 × 1 → `012028`; + entry: level 14 × 1 → `01478D`; + entry: level 22 × 1 → `01478D`; + entry: level 23 × 1 → `00DEA0`; + entry: level 27 × 1 → `00DEA0`; + entry: level 30 × 1 → `01478D`

_…5 more changed omitted (see JSON for full list)_

### Leveled Item List (LVLI) — +0 -0 ~2

**Changed:**

- `ValenShirt100` (FormID `004E1B`) — - entry: level 1 × 1 → `01C884`; - entry: level 1 × 1 → `01C887`; - entry: level 1 × 1 → `0352BA`
- `OOOViDropHellHound` (FormID `06EA4B`) — + entry: level 1 × 1 → `044E62`

### Static Object (STAT) — +1 -0 ~0

**Added:**

- `OOOTentRoofJoined01` (FormID `00DEA6`)

### Weapon (WEAP) — +0 -0 ~9

**Changed:**

- `WeapShadowscaleShortswordOOO` (FormID `00DE67`) — "LOC_FN_WeapShadowscaleShortswordOOO" — `edid`: `'WeapHarbingerShortswordOOO'` → `'WeapShadowscaleShortswordOOO'`; `full`: `'LOC_FN_WeapHarbingerShortswordOOO'` → `'LOC_FN_WeapShadowscaleShortswordOOO'`
- `WeapShadowscaleDaggerOOO` (FormID `00DE68`) — "LOC_FN_WeapShadowscaleDaggerOOO" — `edid`: `'WeapHarbingerDaggerOOO'` → `'WeapShadowscaleDaggerOOO'`; `full`: `'LOC_FN_WeapHarbingerDaggerOOO'` → `'LOC_FN_WeapShadowscaleDaggerOOO'`
- `WeapShadowscaleLongswordOOO` (FormID `00DE69`) — "LOC_FN_WeapShadowscaleLongswordOOO" — `edid`: `'WeapHarbingerLongswordOOO'` → `'WeapShadowscaleLongswordOOO'`; `full`: `'LOC_FN_WeapHarbingerLongswordOOO'` → `'LOC_FN_WeapShadowscaleLongswordOOO'`
- `WeapShadowscaleClaymoreOOO` (FormID `00DE6A`) — "LOC_FN_WeapShadowscaleClaymoreOOO" — `edid`: `'WeapHarbingerClaymoreOOO'` → `'WeapShadowscaleClaymoreOOO'`; `full`: `'LOC_FN_WeapHarbingerClaymoreOOO'` → `'LOC_FN_WeapShadowscaleClaymoreOOO'`
- `WeapShadowscaleMaceOOO` (FormID `00DE6B`) — "LOC_FN_WeapShadowscaleMaceOOO" — `edid`: `'WeapHarbingerMaceOOO'` → `'WeapShadowscaleMaceOOO'`; `full`: `'LOC_FN_WeapHarbingerMaceOOO'` → `'LOC_FN_WeapShadowscaleMaceOOO'`
- `WeapShadowscaleWarAxeOOO` (FormID `00DE6C`) — "LOC_FN_WeapShadowscaleWarAxeOOO" — `edid`: `'WeapHarbingerWarAxeOOO'` → `'WeapShadowscaleWarAxeOOO'`; `full`: `'LOC_FN_WeapHarbingerWarAxeOOO'` → `'LOC_FN_WeapShadowscaleWarAxeOOO'`
- `WeapShadowscaleBattleAxeOOO` (FormID `00DE6D`) — "LOC_FN_WeapShadowscaleBattleAxeOOO" — `edid`: `'WeapHarbingerBattleAxeOOO'` → `'WeapShadowscaleBattleAxeOOO'`; `full`: `'LOC_FN_WeapHarbingerBattleAxeOOO'` → `'LOC_FN_WeapShadowscaleBattleAxeOOO'`
- `WeapShadowscaleWarhammerOOO` (FormID `00DE6E`) — "LOC_FN_WeapShadowscaleWarhammerOOO" — `edid`: `'WeapHarbingerWarhammerOOO'` → `'WeapShadowscaleWarhammerOOO'`; `full`: `'LOC_FN_WeapHarbingerWarhammerOOO'` → `'LOC_FN_WeapShadowscaleWarhammerOOO'`
- `WeapShadowscaleBowOOO` (FormID `00DE6F`) — "LOC_FN_WeapShadowscaleBowOOO" — `edid`: `'WeapHarbingerBowOOO'` → `'WeapShadowscaleBowOOO'`; `full`: `'LOC_FN_WeapHarbingerBowOOO'` → `'LOC_FN_WeapShadowscaleBowOOO'`

### Worldspace (WRLD) — +1 -0 ~0

**Added:**

- `?` (FormID `011F7C`)

## ESP changes — `OOO_DeluxeEdition.esp`

### Armor (ARMO) — +0 -12 ~0

**Removed:**

- `HeavenFuryBootsGold` (FormID `004C84`) — "LOC_FN_HeavenFuryBootsGold"
- `HeavenFuryCuirassGold` (FormID `004C85`) — "LOC_FN_HeavenFuryCuirassGold"
- `HeavenFuryGauntletsGold` (FormID `004C86`) — "LOC_FN_HeavenFuryGauntletsGold"
- `HeavenFuryGreavesGold` (FormID `004C87`) — "LOC_FN_HeavenFuryGreavesGold"
- `HeavenFuryHelmetGold` (FormID `004C88`) — "LOC_FN_HeavenFuryHelmetGold"
- `HeavenFuryShieldGold` (FormID `004C8A`) — "LOC_FN_HeavenFuryShieldGold"
- `UniqueHarbingerBootsOOO` (FormID `00DE56`) — "LOC_FN_UniqueHarbingerBootsOOO"
- `UniqueHarbingerCuirassOOO` (FormID `00DE57`) — "LOC_FN_UniqueHarbingerCuirassOOO"
- `UniqueHarbingerGauntletsOOO` (FormID `00DE58`) — "LOC_FN_UniqueHarbingerGauntletsOOO"
- `UniqueHarbingerGreavesOOO` (FormID `00DE59`) — "LOC_FN_UniqueHarbingerGreavesOOO"
- `UniqueHarbingerHelmetOOO` (FormID `00DE5A`) — "LOC_FN_UniqueHarbingerHelmetOOO"
- `UniqueHarbingerShieldOOO` (FormID `00DE5B`) — "LOC_FN_UniqueHarbingerShieldOOO"

## ESP changes — `OOO_NoSeducers.esp`

_Initial inventory (no prior version to compare against)._

- **Leveled Creature List (LVLC):** 25 records

## ESP changes — `OOO_OOMC_Compatibility_Patch.esp`

_No record-level changes detected._

## ESP changes — `OOO_UnlimitedRingsReduxPatch.esp`

_No record-level changes detected._

## ESP changes — `OOO_UORP.esp`

### Worldspace (WRLD) — +1 -0 ~0

**Added:**

- `?` (FormID `00003C`)

