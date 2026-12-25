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
- **Arctic Bears** get a cream arctic coat instead of the brown bear's.
- **Gargoyles** get horns, a stone hide, and eyes that turn to stone when they die.
- **Hell Hounds** burn: an undead body wrapped in atronach fire, with flames in the
  eye sockets. The new **Greater Hell Hounds** get the same look.
- **Golems** stop sharing one body: Blood, Ebony, Glass, Gold, Iron, Magma, Mithril,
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
