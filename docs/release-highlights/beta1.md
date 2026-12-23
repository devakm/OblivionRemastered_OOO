**OOORF is feature complete.** It replicates or expands on every major feature of
classic OOO with minimal Remastered issues. However, it has only been tested by a
small group of players so far. Our hope is that a beta test period with a larger
audience will help to reveal any minor issues we missed during the 1.5 years of
continuous refinement (there were 93 alpha versions) it took to get here.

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

### New creature art

OOO creatures that borrowed a vanilla creature's look now have their own. Thirteen
groups are new in beta1:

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

Blood Golems are now named **Blood Golem**; they showed as Flesh Golem.

**Known quirk:** a Blood Golem that has been hit can keep a fire-and-shock vapour
around it for up to a minute, including after it dies.

### New armor and weapon sets

- **Heaven's Fury** armor (6 pieces) now has its own models and materials, with or
  without the Deluxe Edition patch. In alpha93 it used the Deluxe Edition models
  with Deluxe, and borrowed light armor without it. The **Heaven's Fury Longsword**
  gets its own model: a polished silver blade with a ruby in place of the
  Thornblade's green gem. The **Heaven's Fury Claymore** uses the Ancient Mithril
  Claymore.
- **Ancient Mithril** weapons get their own look for the first time: 9 weapons in
  the same style as the Heaven's Fury armor, with glowing gems, dragon eyes on
  the mace, war axe and warhammer, and their own inventory icons. In alpha93 these
  weapons used the Deluxe Edition Order weapons with Deluxe, and iron and steel
  weapons without it.
- **Worn Iron**, **Durable Iron** and **Worn Dwemer** armor (6 pieces each) get their
  own look. They used the plain Iron and Dwarven armor before. Vanilla Iron and
  Dwarven armor are unchanged.
- **Shadowscale** (the set called Ancient Harbinger in alpha93) gets its own black armor and
  weapons with blood-red glowing gems: 6 armor pieces and 9 weapons, with or without
  the Deluxe Edition patch. In alpha93 it used the Deluxe Edition Cataclysm models
  with Deluxe, and other armor and weapons without it.
- **Goblin Tribal Shields**: the seven OOO goblin shields get their own look and
  inventory icons. They used the leather shield before.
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
- Ancestral gauntlets: the silver trim is cleaned up.

### Quest objects

- **Path of Iron (Melus Petilius):** the two Heaven's Fury swords stand upright in
  the altar instead of falling over as loose items. The grave slab of Vena, Melus
  Petilius's wife, is weathered stone like its gravestone, and a dead bush no
  longer grows out of the middle of it.
- **Wall notices:** OOO's 35 wall notices in the cities and roadside inns sit flat
  on their walls. All 35 were checked in game.

### RAX: NPCs wear the right armor

- **Torso fix (new, on by default):** an NPC asleep in a one-piece outfit and woken
  by combat, for example OOO's Bosmer rangers, put on greaves, gauntlets and boots
  but no cuirass, and fought bare-chested until their sleep package ended, although
  their inventory showed the cuirass equipped. The game started loading the
  cuirass, then cancelled the load when it took the outfit off. RAX now re-sends
  the cancelled equip. To turn it off, create `equipwatch.json` in
  `OblivionRemastered\Binaries\Win64\ue4ss\Mods\RAX\` containing
  `{ "torso_fix": false }`.
- **Slot fix (new, on by default):** an NPC could show one item while the game had
  put on another, for example a shirt drawn where the NPC wears a cuirass. RAX sends
  the newest equip request again, so the NPC shows what it wears. The fix covers one
  body slot at a time. An outfit that covers several, such as a robe, could still
  replace a cuirass, so OOO's Sylvan enemies no longer carry such outfits. To turn
  the fix off, use `{ "slot_fix": false }` in the same file.
- **Test settings in the options folder:** beta1 ships RAX's test settings files in
  `OblivionRemastered\alpha92_test_optional\Binaries\Win64\ue4ss\Mods\RAX\`; copy a
  file into the `Mods\RAX\` folder to turn its log on. As in alpha93, the default
  install has no RAX config file, so every fix is on and every debug log is off.
  The README documents each file and every key.
- **Two new debug logs for testers:** `equipwatch.json` records what nearby NPCs
  equip and wear, for bare or wrongly dressed NPCs, and `streamwatch.json` records
  the game's map-streaming list, to trace a crash in map streaming.

RAX still needs **"UE4SS new" (v3.0.1-1164)**.

### Camps

The Remastered ground no longer follows the ground OOO shaped for its camps, so
camps could float, sink into slopes, or have grass growing through them. Beta1
fits the OOO camps to the Remastered ground:

- **Strid River** Sylvan Ranger camp moves onto the Remastered ground, with tents
  and bedrolls following the slope, and clear of a border wall that crossed it. The
  **West Kvatch** camp, moved onto the Remastered ground in alpha93, is moved again.
- **Campfires burn** at Smoke Hole, Strid River, West Kvatch, Ice Dragon Clan and
  Arctic Wolves' Clan camps, and at the Skyrim bandit camp east of Hidden Camp. An
  OOO campfire showed only logs before.
- **Ground under the tents:** soil and no grass under the tents and bedrolls at Smoke
  Hole, Strid River, West Kvatch, Nayon and Marsh-Punk camps, and around the fires at
  the first three.
- **Snow camps:** snow covers the tents at the four Skyrim bandit camps, and the snow
  on the ground comes up to them.
- **Arctic Wolves' Clan Camp:** Vyka's clan lives in the camp. In alpha93 it gathered
  at the camp's old site, about 55 m up the mountain. Two rocks and the bushes that
  stood in the tents are gone, and the roof over Vyka's alchemy table is covered in
  snow.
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
  side of the slave pen, and NPCs no longer walk into the cliff beside the pen.

### Dungeons

All 17 OOO dungeons are rebuilt:

- **NPCs open the inner doors and gates.** They stopped at them before.
- **No more doubled objects:** many lights, bridges and walls stood twice in the same
  place.
- **Rosulas:** leaving the ruin puts you on the walkway in front of the door, not above
  the roof of the entrance, and the ground under the entrance is raised to support the
  walkway.
- **Cehani:** the ground meets the paving at the entrance, so the Bosmer rangers of the
  Smoke Hole camp no longer get stuck there, and they go inside to fight. The treasury
  chest sits on its shelf.
- **Arondar and Barastas:** the Sylvan enemies start inside the ruins. Many started far
  above them, outside the walls.
- **Gloom Way Cave:** a missing campfire burns, an oversized bonfire is now a glowing
  woodpile with one low flame that burns you, two bedrolls that were buried in the rock
  or too close to the fire stand on platforms, barrels and crates rest on the rock, and
  the Argonians sit down to eat at their bench.
- **Drowned Hopes Cave:** two leftover base-game traps, whose planks penned in the
  Argonians, are gone.
- **Deep Cover Cave:** two bedrolls move out of the mud and the rock.
- **Red Gill Cave:** the campfire burns you from both sides, not only from the east.

<!-- TODO: dungeon navmesh (NPCs walk around OOO furniture inside dungeons). Add the
line when MapClone confirms it in game; it is planned for beta1. -->

### NPC travel

- **NPCs walk around OOO objects in Tamriel.** The navigation data under OOO's
  camps, dungeon entrances and clutter is rebuilt, so NPCs path around tents and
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
- **Blood Clot Cave:** the bonfires in the last chamber are far too tall.
- **Strid River and West Kvatch camps:** one or two rangers float slightly above their
  bedrolls when they sleep.
