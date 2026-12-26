# beta1.1 — release notes

_Compared against `beta1`._

## Highlights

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

- **ESP records:** see ESP changes section(s) below

## File-level changes

- Added: 0
- Removed: 0
- Changed: 1

### Changed (1)

- `OblivionRemastered/alpha92_test_optional/Binaries/Win64/ue4ss/Mods/Begone/Scripts/main.lua`

## ESP changes — `Oscuro's_Oblivion_Overhaul.esp`

_No record-level changes detected._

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

