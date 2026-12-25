# Gloom Way entrance: the player lands in the room below (2026-12-24)

Written by the beta1 release session (OOO release tracker) for whoever fixes it. The fix belongs in MapClone.

**State: fixed and confirmed in game on 2026-12-24.** MapClone built fix A of section 8 (test label GWCENT-T1-v1, navmesh in the entry tunnel, one level changed).
User: "Gloom Way works now, stage it and rebuild OOO_Maps_P." The release session staged it at 15:35 and rebuilt `OOO_Maps_P`. How it was built and tested:
MapClone `investigations/gloomway-entrance/README.md`. Sections 1 to 9 below describe the state before the fix.

**How to read it.** *Measured* = read from a file or a log. *Inferred* = a conclusion. Positions are Unreal units (UE), 100 UE = 1 m.
TES4 to UE5: factor 1.42875, Y negated. FormIDs are written with the plugin's own prefix `0A`; in the user's load order it is `11`.
"z1" is `L_GloomWayCaveXX`, "z2" is `L_GloomWayCave02`. Both are in the container `L_GloomWayCaveXX_Map`.

## 1. Summary

| Question | Answer | Confidence |
|---|---|---|
| What happens? | The outside door puts the player in the room under the entry tunnel, 8.8 m from the door's landing point | Measured, both entries |
| Why? | The game moves the player to navmesh. OOO's entry tunnel has none, and the nearest connected piece is in the room below | About 90 %. Section 4 lists what does not fit yet |
| Since when? | The z1 level of 2026-12-20, which restored the door to z2 | The level change is measured, that it is the trigger is inferred |
| Does alpha93 (last public release) have it? | No, by calculation. No in-game check of that exact file | Inferred |
| Merged pak sets, OOO_REFRFix, door link? | Not the cause | Section 5 |
| Is the player trapped? | No. The room leads on into the cave | Measured in the track |
| Rocks at the entrance | Unchanged since alpha93 and unrelated to the drop. Which rocks the user means is open | Section 7 |
| Recommended fix | Navmesh in the entry tunnel, connected to the cave | Section 8 |

## 2. What the user saw

User, 2026-12-24, about 13:00, second test of the beta1 test download:

> GloomWay outside entrance has a bunch of new/moved rocks (maybe added intentionally to help the escaped slaves?) but when the first zone
> loads it dumps me down into a lower room below with a wine cask in it. The room seems to be directly below the entrance. REFRfix glitch or
> navmesh problem? Maybe unrelated to the packing, but I didn't notice any problem like this when we tested the zone.

The run: 12:33 to 12:58, level 15, RAX with debug files, Begone v1.6.1 with logging, OOO_REFRFix v2.55.0 with its log off (the default since
that version, so it left no record). z1 loaded at 12:51:20 and again at 12:57:03.

## 3. Measurements

### 3.1 The door link is correct

| Record | Position (UE) | Leads to | Landing point (UE, feet) |
|---|---|---|---|
| `0A01E12E`, outside door | (206945, 113072, -73) | `0A01E79B` | **(-69, 649, 24)** in z1 |
| `0A01E79B`, inside door | (-147, 696, 169) | `0A01E12E` | (207066, 113047, -129) outside |

The landing point is in the entry tunnel that OOO adds to the cave.

### 3.2 Where the player arrives

From `track_20261224_183359.csv` (UTC, local time is 6 hours earlier). The position is the centre of the player, not the feet.

| Event | First logged position | Distance from the landing |
|---|---|---|
| z1 load 12:51:20, first row 12:51:21 | (-940, 780, 66) | 881 UE in plan |
| z1 load 12:57:03, first row 12:57:04 | (-940, 780, 66) | the same place |

- The game places the player there within about one second. It is not a walk or a slide.
- (-940, 780) is exactly a vertex of the navmesh: (-940, 780, -106), tile (0,-1), layer 1, the floor of the lower room.
- **Height:** the centre is 172 UE above that navmesh. On the same floor the walking player is normally 73 to 107 UE above it. So the player appears
  about 0.7 to 1 m over the floor, both times at the same height. Probable reason, not proven: the player floats.
  The room is under water: Begone gives an apparent surface at 57 to 60 there today, and at 41 on 2026-12-22.
- An actor `BP_LowerBarrelKeg01_C_0` stands at (-837, 848, -46), 1.2 m from the arrival point (read from the shipped level). It is probably the user's "wine cask".

### 3.3 The navmesh of z1

- 176 tiles, 5,247 polygons. Its hash (`317cc4b62184f906`) is the same in the base-game donor `L_CrayfishCave05`, in alpha92/alpha93 and in beta1.
  Nobody ever added navmesh for OOO's additions to z1.
- **The tunnel has none.** The nearest polygon to the landing is 587 UE away in plan, at (-600, 400, -86).
- **The gap to close:** at floor height the main, connected navmesh starts at **(960, 600, -126)**, the east end of the tunnel. That is 1,030 UE from the landing, just outside
  the largest search box. The room below, 762 UE to the west, is therefore the nearest connected navmesh. The missing strip runs from x = -69 to x = 960 at y about 650, and the
  floor falls from z 24 to about -126 on the way (the end heights are measured, the floor between them is not). The small polygons at z 174 over the east end are not the floor.
- The room below is tile (0,-1), layer 1: 49 m2 of its own. It joins the main navmesh (about 1,990 m2) only through the off-mesh link of the hinged door.
- The interior-navmesh inventory rated z1 "none needed". It looked for objects that block existing navmesh, not for floors that have no navmesh.

### 3.4 What changed in the z1 level

Extracted from each build and compared export by export (`diffmap.py`):

| Build of `L_GloomWayCaveXX_Map.ucas` | SHA-256 | File date | Shipped in |
|---|---|---|---|
| May | `48669f05bad6` | 2026-05-16 | alpha90, alpha91 |
| September | `83d9ac31a8b0` | 2026-09-07 | alpha92, **alpha93** |
| Pairing build | `cc086064c09a` | 2026-12-20 09:57 | not released |
| beta1, staged | `3e9e75069ede` | 2026-12-22 18:09 | the test download |

- **alpha93 to 2026-12-20:** 36 actors that were removed are back, and 263 `VTESObjectRefComponent` records changed. Two of the 36 are doors: `BP_CDoor03_C_0`
  (the door to z2) and `BP_CDoor02_C_0` (the hinged door above). This is the general pairing work, candidate C-MC-085, now lesson OB-50.
- **2026-12-20 to beta1:** no difference in the z1 level. The later work in this container is in z2.
- Both teleport markers, `VDoorTeleportMarker_0` and `_1`, are in every build. Each one hangs on a door actor: `_0` on `BP_CDoor03_C_0`, `_1` on
  `BP_CDoor03_C_1` (the base-game cave mouth, still removed).

## 4. The cause

### 4.1 The rule of the game

Decoded from the exe in MapClone `investigations/narind-drop-cause/README.md`, section 1.2 (`FindNavigableTeleportSpot`, `0x14497E050`):

1. Look for navmesh in a box of 50 x 50 x 135 UE (half sizes) round the feet. Accept it only if it connects to a landmark.
2. If that fails, search boxes of 200, 500 and 1000 UE round the capsule centre. The nearest accepted polygon in plan wins.
3. If there is none, the pawn stays.

Landmarks inside a cave are the `VDoorTeleportMarker` actors.

### 4.2 The rule applied to Gloom Way

| Build | Landmark on navmesh? | Result for the landing (-69, 649) |
|---|---|---|
| alpha93: both doors removed | No. Without its door the marker ends near the level origin, where there is no navmesh (inferred) | Nothing is accepted: **the player stays in the tunnel** |
| beta1: `BP_CDoor03_C_0` restored | Yes, at (-3458, 3933, -138), on the main navmesh | The main navmesh is accepted. Through the hinged door it includes the room below: **the player is moved there** |

This works only if off-mesh links count as a connection. Without them the room is a separate piece, nothing is within 1000 UE, and the player would stay.

### 4.3 What does not fit yet

1. **The exact place.** The rule gives (-830, 610, -106). The log says (-940, 780): the same room and floor, but 2 m further.
2. **The code path.** The same README says that the pass at the end of a load screen is off for interiors. So it is not known which caller moves the player here.
3. **The trigger is not isolated.** The build of 2026-12-20 restored 36 actors, among them both doors. The calculation points to the z2 door. No test separates them.
4. **The height** in section 3.2.

A fix that puts navmesh under the landing does not depend on these points: step 1 of the rule then succeeds.

## 5. What it is not

| Suspect | Why it is excluded |
|---|---|
| The merged pak sets | The container's content is byte-identical in the merged set and as a loose pak. No run with loose paks and the same z1 level shows a clean arrival or a clean drop (section 6), so test 1 in section 9 with loose paks would be the direct proof |
| The container ID fault of the first test build | Fixed before this run (`7549439`). All installed containers have matching IDs |
| OOO_REFRFix | Its player move works from a table of 5 levels: `L_Arondar`, `L_Baras`, `L_BloodClotCave`, `L_NarindXXX`, `L_Narid02XXXX`. The script does not name Gloom Way or its donor cave anywhere |
| Wrong door link | Section 3.1. The door and tunnel records are the same as in alpha93 |
| No floor in the tunnel (a fall) | A fall ends under the landing, not 8.8 m to the side within a second. The user stood in the tunnel in August (section 6), and the tunnel records have not changed since. **Not measured:** the floor collision at the landing point in today's build. The user's positions in the tunnel at 12:54 to 12:56 today prove nothing, they look like a walk with collision off |

## 6. When it started

| When | Build | What the log says | Source (MapClone) |
|---|---|---|---|
| 2026-08-23 13:55:54 | May (alpha90/91) | Outside, 1.2 m from the door: X=207055 Y=113109 | `docs/phase9-unify-dry.log`, line 1421 |
| 2026-08-23 13:56:35 | the same | 41 s later **in the tunnel**: X=437 Y=693 Z=5. The use of the door is inferred from the two positions | the same, line 1422 |
| 2026-09-05 09:31:02 | not checked | 12 s after a load, **in the tunnel**: X=302 Y=608 Z=31. How the user got in is not logged | `docs/phase3-water-begone-trace.log`, lines 22760, 22761 |
| 2026-12-22 00:10:46 | pairing build | 10 s after a load, **in the room below**: X=-893 Y=577 Z=-36. **Weak evidence:** the test step was `player.moveto 1101E79B` and then to walk about 17 m west to the hinged door, so the user may have walked there. The log does not show the command | `work/navmesh_conn/navtrace_logs/Begone_PAIRGEN-T2-v1_GWC_full.log`, lines 6040, 6043; `investigations/npc-ooo-doors/water-caves/README.md`, line 244 |
| 2026-12-24 12:51 and 12:57 | beta1 | In the room below, twice (section 3.2) | `run2\` (section 12) |

The z1 level has the same door state in the May build and in alpha93. So the August entry speaks for alpha93 too, but it is not a test of that file.

Most Gloom Way tests used `player.moveto` into z2. No logged use of the outside door was found between 2026-08-23 and 2026-12-24.

## 7. The rocks outside

- **Nothing changed there since alpha93.** The 16 OOO records within 30 m of the door are the same as in alpha93's plugin. OOO moves no base-game rock there.
- **Not for the escaped prisoners.** They go to Deep Cover Cave, not to Gloom Way.
- **Not doubled by merging.** The rock that the user's cast hit is in a base-game world cell that no MapClone container holds.
- **The nearest rocks are OOO's own**, part of its entrance since the classic mod:

| Record | Rock | Distance | Position (UE) |
|---|---|---|---|
| `0A01E130` | RockGreatForest560Moss | 6.5 m | (206297, 113045, -124) |
| `0A01E136` | RockGreatForest085Moss | 7.8 m | (207450, 113664, -20) |
| `0A01E135` | RockGreatForest085Moss | 9.0 m | (207461, 113804, 10) |
| `0A01E12F` | RockGreatForest390Moss | 9.3 m | (207163, 113971, 158) |
| `0A01E138` | RockGreatForest085Moss | 11.5 m | (207414, 114119, 109) |

- 34 base-game rocks (TES4 records) are within 30 m. The nearest is `0018B83E` (RockWater970), 5.8 m in plan but 6 m lower. The others within 15 m are 6 to 8 m lower or
  more than 10 m higher.
- **Open:** rocks that exist only as UE5 foliage are not in these lists. MapClone has had them on its list since May 2026: "Entrance rocks (no label): Blood Clot (3 doors), Gloom Way (2),
  Red Gill (1)", not built, nobody checked it in game (`docs/test-locations.md`, `docs/phase9-unify-exterior.md`). A screenshot at the door decides which
  rocks the user means.

## 8. Fix

| Option | What it does | For | Against |
|---|---|---|---|
| **A. Navmesh in the entry tunnel (recommended)** | Bake tiles for the tunnel floor and join them to the main navmesh at (960, 600, -126) (section 3.3), with the method of `investigations/interior-navmesh` | Works whichever caller moves the player. NPCs can use the tunnel too | More work. The new piece must connect to a landmark, or step 1 of the rule rejects it |
| B. Remove `VDoorTeleportMarker_0` from z1 | No landmark: the player stays, as in alpha93. The restored door stays | Small | Rests on the inferred trigger. NPCs still cannot use the tunnel. Effect on other arrivals in z1 not checked |

Neither option needs a change in the plugin or in OOO_REFRFix.

**Do not break the other door:** the door from z2 (`0A01E8C2` to `0A01E79A`, landing (-3496, 3948, -100)) has connected navmesh at the feet and is fine today.

## 9. Tests

1. **Now, without a build** (outside, any save): `player.moveto 1101E79B`. Prediction: the player ends in the room with the cask. It confirms the move, not the trigger.
2. **With the fix:** `player.moveto 1101E131`, walk about 8 m south-west, use the door. Pass: the player stands in the tunnel, and the first track row is near (-69, 649), not
   (-940, 780).
3. Same visit: a screenshot of the rocks at the door. Then go to z2 and back once, to check the other door.

Exterior places only with `player.moveto`, not with `coc`.

## 10. Other doors

All 71 door landings in the built zones were run through the same rule (extracts of 2026-12-22, before some navmesh builds).

| Result | Doors |
|---|---|
| Connected navmesh at the feet, player stays | 68 |
| **Moved to a wrong place** | 1: Gloom Way `0A01E12E` |
| No navmesh at the feet, stays only because no landmark works | 1: **Varastal** `0A003D59`, landing (-732, 6757, 218). **Tested in game 2026-12-24, works.** User: "I also tested and verified Varastal since it has a similar added entry hall, but it works fine (there is no room below it)". MapClone's log check (VARDOOR-T1) has the player at the door after `player.moveto`. Its landmark door is still removed: before anyone restores it, bake navmesh at the landing |
| Navmesh only 7.3 m lower | 1: Blood Clot z2 to z1, `0A016ECD`, landing (6689, 3719, 1621). Predicted to drop straight down. **Tested in game 2026-12-24, works.** User: "Blood Clot inner door works fine." |

## 11. For beta1

- It was a regression against alpha93 that no public release has, so the release notes do not mention it.
- Done 2026-12-24: the new `L_GloomWayCaveXX_Map` (`.ucas` `517087a86192cde0`) is staged from MapClone's `dist/`, and `OOO_Maps_P` is rebuilt with it.
- The test used the same files under the name `L_GloomWayCaveXX_Map_1_P`, which wins over `OOO_Maps_P`. Those three files must leave `~mods` when the new `OOO_Maps_P` is
  installed, or they hide each later version of this cave. They are never staged.

## 12. Evidence

Everything is on the user's PC under `X:\dev\OblivionRemastered_OOO\work\beta1_test_2026-12-24\` (not in git):

| Path | Content |
|---|---|
| `run2\` | Logs of the run: `UE4SS_130612.log`, `Begone.log`, `track_*.csv`, `spawnlog_*.csv`, and the save made outside at 12:56:57 |
| `gloomway\landmark_test.py` | The rule of section 4 on alpha93, beta1 and the base game |
| `gloomway\nav.py`, `tile.py`, `height.py`, `gap.py` | Navmesh near the landing, the room below, the height of the player, the gap in the tunnel |
| `gloomway\diffmap.py` | Compares two builds of the level: `py -3 diffmap.py <a.umap> <b.umap>` |
| `gloomway\screen_doors.py`, `screen_doors.txt` | The 71 landings |
| `gloomway\rocks.py` | The rock list: `py -3 rocks.py <plugin> [<older plugin>]` |
| `gloomway\in\`, `legacy\` | The four builds of the map, packed and extracted |

The scripts import MapClone's `investigations/interior-navmesh/01-writer/interior_navmesh.py`. Run them from the `gloomway` folder.
In MapClone: `investigations/narind-drop-cause/README.md` (the rule), `investigations/interior-navmesh/` (the bake), lesson OB-50 in `X:\dev\knowledge\domains\obr-modding.md` (the pairing).
