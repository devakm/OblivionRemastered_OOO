# Toolchain reference

The scripts, inputs and rules behind the release tracker. For the step-by-step
procedure of cutting a release, see [`release-process.md`](release-process.md).
For the architecture and the reasons behind it, see [`v2-design.md`](v2-design.md).

## Scripts

| Script | Role |
|--------|------|
| `scripts/release.py` | **The release command.** End-to-end: check SyncMap drift → hash → parse ESPs → update co-files → write the release notes → commit + tag → build `.7z` → optionally push + `gh release create`. `--patch` builds a delta-only archive for a patch release (`alphaNN.M`); see *Patch releases* in [`release-process.md`](release-process.md). Aborts when the pak sets are out of date with `release/`. `--test-archive` only builds `dist/<tag>-test.7z` for an install test. A `--patch` ships the whole pak set of a changed container. |
| `scripts/gather_live.py` | **Staging planner.** Dry-run by default: plans which live-install files to add or update in `release/` (the ship-list comes from the ItemClone, MapClone and SpawnClone trackers and configs: item sets, data files such as `Data/EffectIcons/<plugin>.ini`, dungeon maps, exterior fixes, camp ground paint, the NPC navmesh, the extra map paks MapClone lists separately, creatures). A new optional plugin is only reported until `--only` names it. `--apply` copies; `--only GLOB` stages a subset. Safe to repeat. See *Staging a release over several sessions* in [`release-process.md`](release-process.md). |
| `scripts/build_pakset.py` | **The three OOO pak sets (passed in game 2026-12-24, beta1).** Merges the `release/…/~mods` containers into `OOO_Maps_P`, `OOO_Items_P` and `OOO_Creatures_P` under `work/pakset/<set>/out/`. Each chunk is copied byte for byte; only the container header is written new. Gates per set: chunk IDs, content hash, store entry, full unpack byte compare, `retoc verify`, and one container ID in the `.utoc`, the header chunk's ID and the header chunk's body (if they differ, the game mounts the set with an empty header and shows no error); across the sets: no chunk twice, none missing. An asset that two containers of one set both carry is kept once if the copies are identical; a difference stops the build. Then makes the player tree `work/pakset/install/` that `release.py` archives, and `old_pak_files.txt`, the loose files an upgrade must delete. A container name that no `GROUPS` rule matches stops the build. |
| `scripts/build_staff_chests_patch.py` | Builds `OOO_StaffChests.esp`: puts two classic OOO chests and their defensive staves back (Marie Elena lower deck, Glowing Tiny Key; Arch-Mage's Quarters, Glowing Key) and gives Hannibal Traven his key again (Exquisite Drawers, Exquisite Jewelry Box), with the two SyncMap rows and the two name lines that they need. Reads the installed plugin, writes only to `dist/staff-chests/`, reads its own output back and stops on any difference. `--installed` checks, read-only, that all parts are in the game (merged into the OOO plugin, or the patch active after it) and names a later plugin whose own Traven record hides the key. Records that are merged already are built again the same. |
| `scripts/sync_syncmap.py` | Generates the two SyncMap variants (default + Deluxe) from the OOO_SyncGen source INI through the 3-gate workflow (`diff-show` → `sync-content` → `apply-swap`). Rows listed in `scripts/syncmap_release_excludes.txt` (content still in test whose resources the release leaves out) ship commented out in both variants; the source and the live install keep them active. `release.py` only runs its read-only `diff-check` and aborts on drift. |
| `scripts/sync_pages.py` | Diff-only by default: shows what it would render for the OBR pages in the devnull Pages repo. `--apply` skips pages marked `DO-NOT-REGENERATE`, which is currently all of them, so the site is updated by hand. Never commits or pushes. |
| `scripts/publish_github.py` | Standalone `gh release create / upload` driver for publishing a single tag. Dry-run by default; `--for-real` to publish. |
| `scripts/fetch_binary.py` | Downloads a historical binary from a GitHub Release, using its `.md` co-file as the URL index. Caches the `.7z` at `work/_release_cache/<tag>.7z` and verifies the SHA-256. |
| `scripts/backfill_v2.py` | One-shot historical rebuild from the source release folders. Already run for the alpha lineage; rerun only to redo history. |
| `scripts/build_records.py` | Standalone ESP inventory writer (used by `release.py` / `backfill_v2.py`). |
| `scripts/diff_records.py` | Standalone ESP-inventory diff renderer; produces the ESP-changes sections of the release notes. |
| `scripts/mapclone_changes.py` | Summarizes MapClone per-cell map changes (REFR suppression, position overrides, static ghost suppression, exterior fixes) for the release notes. |
| `scripts/update_cofile.py` | Standalone per-binary `.md` co-file appender; can re-stamp a single row. |
| `scripts/tes4_parser.py` | Wrye Bash adapter: `parse_esp(path)` → loaded `ModFile`. |
| `scripts/_wrye_bootstrap.py` | Bootstraps Wrye Bash as a library (skips the desktop-app start-up). |

## Repo layout

| Path | Role |
|------|------|
| `release/` | Working tree of the latest release, mirroring the install layout. Text files and co-files are committed; binaries are gitignored but physically present at staging time. |
| `manifests/<tag>.json` | SHA-256 + size of every file (text + binary) per release. The integrity record. |
| `manifests/paksets/<tag>.json` | beta1 onward: which loose containers each shipped pak set holds, with the set's SHA-256 and size. |
| `docs/per-release/<tag>.md` | Release notes generated by `release.py` (also the GitHub Release body). |
| `docs/release-highlights/<tag>.md` | Optional hand-written headline notes; `release.py` puts them at the top of the release notes. |
| `docs/beta1-release-record.md` | How beta1 and beta1.1 were released: files and checksums, timeline, what went wrong and what changed, bug reports, what waits for the next release. |
| `docs/nexus/` | The Nexus Mods page: description (`page.bbcode`), title, summary, tags and gallery order (`meta.json`), and how to build the preview and the two Nexus archives (`README.md`). |
| `dist/` | **Gitignored.** Per-tag `.7z` archives, uploaded to GitHub Releases. |
| `work/` | **Gitignored.** Scratch, gather reports, the `fetch_binary` cache. |
| `program/` | **OOO Hub** (program dashboard): `py -3 -m program.build_dashboard` writes `program/dashboard.html` (gitignored) — a filterable directory of every OOO-project page (registry + on-disk discovery in `program/collect/pages.py`), then release status. Generated pages carry a project-coded tab title + favicon (`IC`/`MR`/`OOO`/`RAX`; `tab_id.py` per repo). |

## What gets committed per release

| Pattern | Committed? | Notes |
|---------|------------|-------|
| `*.json`, `*.ini`, `*.lua`, `*.md`, `*.txt`, `*.html`, `*.css`, `*.py`, `*.cfg`, `*.xml`, `*.csv`, `*.yaml`, `*.yml`, `*.toml` | yes | Text source files in `release/` |
| `*.esp.records/**/*.json`, `*.esm.records/**/*.json` | yes | ESP inventory bundle |
| `*.<binary-ext>.md` | yes | Per-binary release tracking co-files |
| `*.esp`, `*.esm` | **no** | Replaced by `.records/` for diffing and `.md` for tracking |
| `*.pak`, `*.ucas`, `*.utoc` | no | IoStore binaries |
| `*.dll`, `*.exe` | no | Native binaries |
| `*.dds`, `*.tga`, `*.png`, `*.jpg`, `*.jpeg`, `*.webp` | no | Image binaries |
| `*.uasset`, `*.uexp`, `*.umap`, `*.bsa` | no | UE asset blobs |
| `manifests/<tag>.json` | yes | Full file-level integrity record |
| `manifests/paksets/<tag>.json` | yes | Which loose containers each pak set holds (beta1 onward) |
| `docs/per-release/<tag>.md` | yes | Generated release notes |

`.md` co-files and `.records/` directories are left out of `dist/<tag>.7z`; they are
repo metadata, not release content. Any other `*.md` under `release/` is left out
of the archive as well.

## Rules

| Rule | Detail |
|------|--------|
| **Game install is read-only** | Tooling reads from the Oblivion Remastered install but never writes to it. |
| **Source release folders are read-only** | `X:\games\Oscuro\` is read only by `backfill_v2.py`. |
| **No publish without explicit approval** | `release.py --for-real`, `git push`, `gh release create` are run deliberately, never as a side effect. |
| **Dry-run by default** | Anything with external side effects defaults to dry-run. |
| **No Git LFS** | Binaries stay out of git; they are distributed as GitHub Release assets. |
| **One commit per release** | Subject = release name; `git log` is the release history. |
| **Tag every release** | Lightweight tag matching the release name; `gh release` finds the artifact by tag. |
| **Debug settings ship only in the options folder** | Two ready-made sets, `release/OblivionRemastered/alpha92_test_optional/logging/light/` and `logging/heavy/`, each laid out like the UE4SS `Mods` folder (RAX `*.json`, Begone and OOO_REFRFix `settings.json`). Nothing of them is in the default tree or in the optional `Mods/` folders. MapClone owns them (`ue4ss_mods/diagnostics/`): copy them again when they change there; `gather_live.py` lists them as `no-source`. |
| **Test mods ship in an archive of their own** | `release.py` packs `alpha92_test_optional/` (Begone, OOO_REFRFix, log settings) into `dist/<tag>_debugging_tools.7z`, never into `dist/<tag>.7z`: Mod Organizer 2 moves every `ue4ss\Mods` folder in an archive into the mod, so it installed them from beta1. |
| **Heavy logging off by default, with a warning** | The release ships no RAX JSON file in the default tree and no `settings.json` in the optional `Mods/Begone/` or `Mods/OOO_REFRFix/`. Every text that tells a player how to turn a log on warns that the game may crash more often while it is on: the README, `docs/installation.md`, `READ-FIRST-logging-warning.txt` in the options folder, and the website. Never ship `formsplit.json` from the live install. |
| **Release notes and player texts: name the thing, no exact stats** | Say which item, spell, message or place. No loose reference such as "those of the shards", "that mod", "both" or "a few pieces", and no exact armor or weapon numbers. |
| **RAX leveled-spell log lines stay on** | The `[RAX][LVSP]` lines are on in the default install and have no switch, by design: they show the leveled-spell fix at work and are the first thing to check if it goes wrong. A logging audit does not propose gating them. |
| **RAX slot fix stays on** | RAX's single-slot equip fix (`slot_fix`) is required and on by default in the shipped build; do not propose turning it off or removing it. It corrects an NPC that shows a shirt over a worn cuirass. |
| **Three pak sets, one per group** | The download installs `OOO_Maps_P`, `OOO_Items_P` and `OOO_Creatures_P` (`build_pakset.py`), never the loose containers. `release/` keeps the loose ones. |
| **BlueGlass replaces BGlass, Drakefired replaces RGlass** | Never pack an old set beside its replacement. ItemClone `dist/` still holds the old `BGlass*` and `RGlass*` paks: do not stage them. `build_pakset.py` stops if one is in `release/`. |
| **Edit in place** | The repo is the source of truth for text and metadata; no wipe-and-refill. |
| **Stable formats** | Manifests: keys sorted, 2-space indent. Inventories: each `<TYPE>.json` sorted by FormID. Paths in JSON are relative POSIX. |
| **Merges** | Always a merge commit (`merge.ff = false`); no squash or rebase merges. |

## External dependencies

| Dep | Why | Install |
|-----|-----|---------|
| `chardet`, `wxPython`, `lz4`, `pyyaml` | Wrye Bash transitive deps (listed in `requirements.txt`) | `py -3 -m pip install -r requirements.txt` |
| Wrye Bash checkout | TES4 parsing (GPL v3, hence this repo's licence) | `git clone https://github.com/wrye-bash/wrye-bash X:\dev\wrye-bash` (dev branch); set `WRYE_BASH_MOPY` if elsewhere |
| 7-Zip | Packaging | `winget install 7zip.7zip` |
| retoc | IoStore containers (`build_pakset.py`) | Expected at `X:\mod-tools\retoc\retoc.exe` |
| `gh` CLI | GitHub Releases | `winget install GitHub.cli` |

## External inputs

| Path | Role |
|------|------|
| `C:\games\Steam\steamapps\common\Oblivion Remastered\` | Live game install; the source `gather_live.py` stages from (read-only). |
| `X:\mod-tools\OOO_SyncGen\SyncGen\Overrides\Oscuro's_Oblivion_Overhaul_Overrides.ini` | SyncMap source of truth (Deluxe variant), read by `sync_syncmap.py`. |
| `X:\dev\OblivionRemastered_ItemClone\docs\item-tracker.html` | Item-set ship-list for `gather_live.py`, and its ship-list of data files that are neither a pak nor a plugin (table *Release data files*, such as `Data/EffectIcons/Oscuro's_Oblivion_Overhaul.ini`). |
| `X:\dev\OblivionRemastered_MapClone\ooo_clone_config.json` and `ooo_exterior_foliage_config.json` | Dungeon-map ship-list for `gather_live.py`; MapClone configs also feed `mapclone_changes.py`. |
| `X:\dev\OblivionRemastered_MapClone\ooo_exterior_camps_config.json` | Camp ground-paint ship-list for `gather_live.py`: every camp with `paint` or `landscape_ops` ships `<camp>Landscape_P`. |
| `X:\dev\OblivionRemastered_MapClone\build_exterior_navmesh.py` | NPC navmesh ship-list for `gather_live.py`: its default `--name` (`OOOExteriorNavmesh_P`) is the one combined Tamriel navmesh pak. |
| `X:\dev\OblivionRemastered_MapClone\ooo_release_extra_paks.json` | Extra map ship-list for `gather_live.py`: paks that no other MapClone source names (camp height paks, the shared `OOO_CampAssets` pak). An entry ships when its `status` is `ready`; MapClone sets that after the in-game test. |
| `X:\dev\OblivionRemastered_SpawnClone\work\pub\creature-tracker.json` | Creature ship-list for `gather_live.py`: the paks of every creature marked `ready_for_release` or `released`. SpawnClone regenerates it (`tools/gen_creature_tracker.py`). When the JSON lacks creatures that SpawnClone `main`'s `docs/creatures.toml` registers (it was generated on a branch behind main), `gather_live.py` warns and runs SpawnClone's own collector on main's registry instead (read-only). |
| `X:\dev\wrye-bash\` | Wrye Bash checkout used by `tes4_parser.py`. |
| `X:\dev\devnull\` | GitHub Pages repo (`devakm/devnull` → <https://devakm.github.io/devnull/>). OBR pages under `docs/OOO/OBR/` are hand-maintained. |
| `X:\games\Oscuro\` | Historical source release folders (backfill only). |
