# Oscuro's Oblivion Overhaul Remastered FULL — Release Tracker

> These instructions are ALWAYS active. Domain docs live in `docs/` and should only be loaded when working on that domain. The full v2 architecture rationale lives in [`docs/v2-design.md`](docs/v2-design.md).

## Project Goal

Track every alpha / beta / release version of **Oscuro's Oblivion Overhaul Remastered FULL** ("OOORS Full") in a single git repository so we can:

1. **Edit in place** — `release/` is the working tree of the latest release. You edit small files (text, configs, Lua, etc.) directly in the repo, drop binaries (paks, ESPs, DLLs) in physically when staging a release, and `release.py` packages everything.
2. **See what changed between any two releases** at the **record level**, not just the file level — every ESP gets a `.records/` directory of structured per-record-type JSON files; `git diff <tagA>..<tagB> -- '*.records/'` shows added/removed/modified armor, weapons, leveled lists, cells, etc.
3. **Track every binary's history** via per-binary `.md` co-files that record which release shipped which SHA + GitHub Release URL.
4. **Distribute** install archives via **GitHub Releases** attached to each tag.
5. **Publish** install info + changelogs to <https://devakm.github.io/devnull/> by writing into the sibling repo at `X:\dev\devnull\`.

## Architecture (v2 — current)

The repo is the source of truth for **text content + metadata**. Binary content lives only in `dist/<tag>.7z` (gitignored, uploaded as a GitHub Release asset).

For every binary file in `release/`, two sibling artifacts live next to it:

```
…/Oscuro's_Oblivion_Overhaul.esp           ← gitignored binary, present at staging time
…/Oscuro's_Oblivion_Overhaul.esp.md        ← committed: per-release tracking table
…/Oscuro's_Oblivion_Overhaul.esp.records/  ← committed (ESPs only): per-record-type inventory
    _meta.json                              ← TES4 header + masters + record types present
    ARMO.json                               ← array of {formid, edid, full, modl}
    WEAP.json
    LVLI.json                               ← leveled list entries
    CELL.json                               ← cell headers + ref counts
    QUST.json                               ← stage indices
    DIAL.json                               ← INFO summary
    ... (one file per record type the ESP defines)
```

`.md` co-files and `.records/` directories are EXCLUDED from `dist/<tag>.7z` (they're repo metadata, not release content).

## Repo layout

| Path | Role |
|------|------|
| `release/` | Working tree of the latest release. Mirrors the install layout: `release/OblivionRemastered/Content/...`, `release/Content/...` (early alphas), etc. Text files + co-files are committed; binaries are gitignored but physically present at staging time. |
| `manifests/<tag>.json` | SHA-256 + size for every file (text + binary) per release, loose containers included. Used for fast file-level diffs and as the integrity record. |
| `manifests/paksets/<tag>.json` | beta1 onward: which loose containers each shipped pak set holds, with the set's SHA-256 + size. |
| `dist/` | **Gitignored.** Per-tag `.7z` archives produced by `release.py`. Uploaded to GitHub Releases. |
| `docs/v2-design.md` | The architecture rationale (read this first). |
| `docs/toolchain.md` | Public toolchain reference (scripts, layout, commit rules, deps, inputs). The README points here. |
| `docs/release-process.md` | The runbook for cutting a new release. |
| `docs/beta1-release-record.md` | How beta1 and beta1.1 were released: files and checksums, timeline, what went wrong and what changed, bug reports, what waits for the next release. |
| `docs/overview.md` | What OOORS Full bundles. |
| `docs/dependencies.md` | OBSE / UE4SS / MagicLoader / TesSyncMapInjector — what users install separately. |
| `docs/installation.md` | Install steps. |
| `docs/changelog.md` | Rolling top-level changelog index. |
| `docs/per-release/<tag>.md` | Auto-generated per-release notes (file-level diff + ESP content diff). |
| `docs/release-highlights/<tag>.md` | Optional hand-written headline notes; `release.py` puts them at the top of the per-release notes. Committed with the release. |
| `docs/nexus/` | The Nexus Mods page: description (`page.bbcode`), title, summary, tags and gallery order (`meta.json`), and how to build the preview and the two Nexus archives (`README.md`). |
| `scripts/` | Tooling — see *Tooling* below. |
| `work/` | **Gitignored.** Scratch / experiments / `_release_cache/` for fetch_binary. |
| `program/` | **OOO Hub (program dashboard).** `py -3 -m program.build_dashboard` regenerates `program/dashboard.html` (gitignored) — first a filterable directory of every dashboard/tracker/guide/report across the OOO projects (registry `PAGES` + discovery of unregistered pages in `program/collect/pages.py`; register a new page there), then milestones, branches, in-flight runs, sessions. Project tab identity (code + colour favicon) is `tab_id.py`, copied per repo — keep the code/colour table in step with `pages.PROJECTS`. Static; opens via `file://`; never runs a generator. Declared state lives in `program/program.yaml`. |

## Tooling

| Script | Role |
|--------|------|
| `scripts/release.py` | **The release command.** End-to-end: check SyncMap drift → hash → parse ESPs → update co-files → diff doc → commit + tag → build .7z → optionally push + `gh release create`. Aborts when the pak sets are out of date with `release/`. `--test-archive`: only builds `dist/<tag>-test.7z` for an install test (no commit, tag or notes). `--patch`: delta-only `.7z` for `alphaNN.M` patch releases; a changed container ships its whole pak set. |
| `scripts/gather_live.py` | **Staging planner.** Dry-run by default: plans which live-install files to add/update in `release/` (ship-list from the ItemClone, MapClone and SpawnClone trackers and configs: item sets, data files such as `Data/EffectIcons/<plugin>.ini` (item tracker, table *Release data files*), dungeon maps, exterior fixes, camp ground paint `<camp>Landscape_P`, the NPC navmesh `OOOExteriorNavmesh_P`, the extra map paks with status `ready` in MapClone `ooo_release_extra_paks.json`, creatures — the creature list falls back to SpawnClone main's registry when its JSON was generated on a branch behind main). A new optional plugin is only reported until `--only` names it. `--apply` copies; `--only GLOB` stages a subset. Repeatable — see *Staging a release over several sessions* in `docs/release-process.md`. |
| `scripts/backfill_v2.py` | One-shot historical rebuild from source folders. Already run for the 89 alpha lineage; rerun only if you need to redo history. |
| `scripts/fetch_binary.py` | Download a historical binary from a GitHub Release using its `.md` co-file as the URL index. Caches `.7z` at `work/_release_cache/<tag>.7z`. |
| `scripts/build_pakset.py` | **The three OOO pak sets (passed in game 2026-12-24, beta1).** Merges the `release/…/~mods` containers into `OOO_Maps_P`, `OOO_Items_P` and `OOO_Creatures_P` under `work/pakset/<set>/out/`: raw chunks copied byte for byte, one merged container header (v3) per set written new. Gates per set: chunk IDs, `retoc list --hash`, `--store`, full unpack byte compare, `retoc verify`, one container ID in the `.utoc`, the header chunk and its body; across sets: no chunk twice, none missing. An asset in two containers of one set (`BP_OOOGrassExclusion` in the Marsh-Punk and Melus grave paks) is kept once if the copies are identical; a difference stops the build. Then makes the player tree `work/pakset/install/` that `release.py` archives, and `old_pak_files.txt` (loose files an upgrade must delete). A container name no `GROUPS` rule matches stops the build. The retoc `to-legacy`→`to-zen` round trip is rejected (dropped all bulk data, rewrote imports). Lesson OB-56. |
| `scripts/build_staff_chests_patch.py` | Builds `OOO_StaffChests.esp`: puts two classic OOO chests and their defensive staves back (Marie Elena lower deck, Glowing Tiny Key; Arch-Mage's Quarters, Glowing Key) and gives Hannibal Traven his key again (Exquisite Drawers, Exquisite Jewelry Box), with the two SyncMap rows and the two name lines that they need. Reads the installed plugin, writes only to `dist/staff-chests/`, reads its own output back and stops on any difference. `--installed` checks, read-only, that all parts are in the game (merged into the OOO plugin, or the patch active after it) and names a later plugin whose own Traven record hides the key. Records that are merged already are built again the same. |
| `scripts/sync_syncmap.py` | Generate the two SyncMap variants (default + Deluxe) from the OOO_SyncGen source-of-truth INI via the 3-gate workflow (`diff-show` → `sync-content` → `apply-swap`). Rows listed in `scripts/syncmap_release_excludes.txt` (content in test whose resources the release leaves out) ship commented out in both variants; the source and live install keep them. `release.py` only runs its read-only `diff-check` and aborts on drift. |
| `scripts/sync_pages.py` | Diff-only by default: shows what it would render for the OBR pages in `X:\dev\devnull\docs\OOO\OBR\`. `--apply` skips pages marked `DO-NOT-REGENERATE` — currently all of them, so the site is **updated by hand** (checklist in `docs/release-process.md`). Never commits or pushes. |
| `scripts/publish_github.py` | Standalone `gh release create / upload` driver for ad-hoc publishing of a single tag. Defaults to dry-run; needs `--for-real`. |
| `scripts/build_records.py` | Standalone ESP inventory writer. Used by `release.py`/`backfill_v2.py` internally; can also be invoked directly for testing. |
| `scripts/diff_records.py` | Standalone ESP-inventory diff renderer. Used by `release.py`/`backfill_v2.py` to produce the ESP-changes section of `docs/per-release/<tag>.md`. |
| `scripts/update_cofile.py` | Standalone per-binary `.md` co-file appender. Used by `release.py`/`backfill_v2.py`; can also be invoked directly to re-stamp a row. |
| `scripts/tes4_parser.py` | Wrye Bash adapter: `parse_esp(path)` → loaded `ModFile`. |
| `scripts/_wrye_bootstrap.py` | Bootstraps Wrye Bash as a library (skips desktop-app init). |

## What gets committed per release

| Pattern | Committed? | Notes |
|---------|------------|-------|
| `*.json`, `*.ini`, `*.lua`, `*.md`, `*.txt`, `*.html`, `*.css`, `*.py`, `*.cfg`, `*.xml`, `*.csv`, `*.yaml`, `*.yml`, `*.toml` | yes | Text source files (in `release/`) |
| `*.esp.records/**/*.json`, `*.esm.records/**/*.json` | yes | ESP inventory bundle |
| `*.<binary-ext>.md` | yes | Per-binary release tracking co-files |
| `*.esp`, `*.esm` | **no** | Replaced by `.records/` for diffing + `.md` for tracking |
| `*.pak`, `*.ucas`, `*.utoc` | no | IoStore binaries |
| `*.dll`, `*.exe` | no | Native binaries |
| `*.dds`, `*.tga`, `*.png`, `*.jpg`, `*.jpeg`, `*.webp` | no | Image binaries |
| `*.uasset`, `*.uexp`, `*.umap`, `*.bsa` | no | UE asset blobs |
| `manifests/<tag>.json` | yes | Full file-level integrity record |
| `manifests/paksets/<tag>.json` | yes | Which loose containers each pak set holds (beta1 onward) |
| `docs/per-release/<tag>.md` | yes | Per-release notes (auto-generated) |

## Source of truth

The release source folders are at `X:\games\Oscuro\Oscuro's_..._alphaNN\` — **read-only** for Claude (hook-enforced by the user-level workspace guard (`X:\dev\workspace-guard`)). Going forward they're only used by `backfill_v2.py` when rebuilding historical state. For new releases, you edit `release/` directly — no separate source folder needed.

| Tag pattern | Branch |
|-------------|--------|
| `alpha00-premerge` | `main` (initial release commit) |
| `alpha01` … `alpha90` | `main` (one commit each) |
| `alpha32nex` | `variants/alpha32nex` (forked off `alpha32`) |

## Constraints

| Rule | Detail |
|------|--------|
| **Game install is READ-ONLY** | `C:\games\Steam\steamapps\common\Oblivion Remastered\` and below — never written to. Hook-enforced. |
| **Source release folders are READ-ONLY** | `X:\games\Oscuro\` — read for backfill only. |
| **No publish without explicit approval** | `release.py --for-real`, `git push`, `gh release create` are user-initiated. |
| **No Git LFS** | The repo deliberately does not use LFS. Binaries stay out of git entirely (gitignored), distributed via GitHub Release assets. |
| **One commit per release** | `git log` is the canonical release history. Subject = release name. |
| **Tag every release** | Lightweight tag matching the release name. Tags are how `gh release` finds the artifact. |
| **Debug settings ship only in the options folder** | Two ready-made sets, `release/OblivionRemastered/alpha92_test_optional/logging/light/` and `logging/heavy/`, each laid out like the UE4SS `Mods` folder (RAX `*.json`, Begone and OOO_REFRFix `settings.json`). Nothing of them is in the default tree or in the optional `Mods/` folders. MapClone owns them (`ue4ss_mods/diagnostics/`): copy them again when they change there; `gather_live.py` lists them as `no-source`. The README's RAX section documents easy setup and every key. User 2026-11-19: "I want to keep my RAX debug settings running but I don't want them to be in the default install. We have an options folder for things like this." User 2026-12-23: "Swap the three RAX files for the light and heavy sets, and update the docs" |
| **Test mods ship in an archive of their own** | `release.py` packs `alpha92_test_optional/` (Begone, OOO_REFRFix, log settings) into `dist/<tag>_debugging_tools.7z`, never into `dist/<tag>.7z`: Mod Organizer 2 moves every `ue4ss\Mods` folder in an archive into the mod, so it installed them from beta1. User 2026-12-26: "We should probably go ahead and fix the github Release to beta1.1 without Begone and REFRfix since MO2 automatically installs them. A lot of players use MO2 and it makes them less likely to read the instructions." |
| **Heavy logging off by default, with a warning** | No RAX JSON file in the default tree, no `settings.json` in the optional `Mods/Begone/` (Begone script v1.6.0 or later) or `Mods/OOO_REFRFix/` (v2.55.0 or later), never `formsplit.json` from the live install. Every text that tells a player how to turn a log on carries the crash warning: README, `docs/installation.md`, `READ-FIRST-logging-warning.txt` in the options folder (a `.txt`, because `release.py` leaves `.md` out), website. User 2026-12-22: "In the release version we need to make sure all the heavy logging is turned off in RAX and Begone by default and we give clear warnings for anyone who needs to enable them that they may encounter more frequent crashes while logging is enabled." Source rules: MapClone `ue4ss_mods/diagnostics/README.md`. |
| **Release notes and player texts: name the thing, no exact stats** | Say which item, spell, message or place. No loose reference such as "those of the shards", "that mod", "both" or "a few pieces", and no exact armor or weapon numbers. Use the `asd-ste100` skill, and look up the fact behind a vague sentence before you rewrite it. The user's own sentences stay. User 2026-12-28: "you make very vague statements like "those of the shards" that I would never write and STE refuses" and "we do not need to put exact armor and weapon stats in the release notes" |
| **RAX leveled-spell log lines stay on** | The `[RAX][LVSP]` lines (`PreDefer`, `Apply`, `Spell: from=…`) are on in the default install with no switch, by design; a logging audit does not propose gating them. User 2026-12-19: "The lines are already minimal useful information if something goes wrong with that fix process. It shows that RAX is working and it is not much bloat compared to the amount of things fixed" |
| **RAX slot fix stays on** | RAX's single-slot equip fix (`slot_fix`) is required and on by default in the shipped build; do not propose turning it off or removing it. User 2026-12-22: "it does fix single-slot issues like NPCs wearing shirts when they have a cuirass; the only case it does not solve is when there is a slot mismatch like a robe and a cuirass; we solved that problem with a list change, but the single-slot fix is still required." |
| **Three pak sets, one per group** | The download installs `OOO_Maps_P`, `OOO_Items_P` and `OOO_Creatures_P` (`build_pakset.py`), never the loose containers. `release/` keeps the loose ones. User 2026-12-22: "we may want to consider if there are advantages to making one per group, like maps, items, creatures; this will make it easier to test and patch. we definitely do not want 154." |
| **BlueGlass replaces BGlass, Drakefired replaces RGlass** | Never pack an old set beside its replacement. ItemClone `dist/` still holds the old `BGlass*` and `RGlass*` paks: do not stage them. `build_pakset.py` stops if one is in `release/`. User 2026-12-24: "note that BlueGlass replaces BGlass. Don't pack both." and "Drakefired replaces RGlass" |

## Implementation rules

| Rule | Detail |
|------|--------|
| **Edit in place** | The repo IS the source of truth for text + metadata. Don't reintroduce wipe-and-refill patterns. |
| **Dry-run by default** | Anything with external side effects (push, gh, Pages commit) defaults to dry-run; `--for-real` to commit. |
| **Manifest format is stable** | Keys sorted alphabetically; values pretty-printed with 2-space indent. |
| **Inventory format is stable** | Each `.records/<TYPE>.json` sorted by FormID. |
| **Cross-platform paths in JSON** | Manifests + inventories store relative POSIX paths. |
| **Commit authorship** | Claude Code is a tool, not a co-author. NEVER add a `Co-Authored-By: Claude ...` trailer or a `Generated with Claude Code` line to any commit message or pull-request description. A `commit-msg` git hook strips these automatically as a backstop, but do not write them in the first place. |
| **UTF-8 everywhere** | All scripts that print to stdout call `sys.stdout.reconfigure(encoding="utf-8")` to render arrows / em-dashes correctly on Windows cp1252 consoles. |

## External dependencies

| Dep | Why | Install |
|-----|-----|---------|
| `chardet` | Wrye Bash transitive | `py -3 -m pip install chardet` |
| `wxPython` | Wrye Bash transitive (via patcher imports) | `py -3 -m pip install wxPython` |
| `lz4` | Wrye Bash transitive (BSA handling) | `py -3 -m pip install lz4` |
| `pyyaml` | Wrye Bash transitive (LOOT parser) | `py -3 -m pip install pyyaml` |
| `7-Zip` | Packaging | `winget install 7zip.7zip` (or have it on PATH) |
| `retoc` | IoStore containers (`build_pakset.py`) | `X:\mod-tools\retoc\retoc.exe` |
| `gh` CLI | GitHub Releases | `winget install GitHub.cli` |
| Wrye Bash checkout | TES4 parsing | `git clone https://github.com/wrye-bash/wrye-bash X:\dev\wrye-bash` (dev branch); set `WRYE_BASH_MOPY` env var if elsewhere |

`requirements.txt` lists the four pip deps. The license is **GPL v3** because we use Wrye Bash directly (see [`LICENSE`](LICENSE) and [`docs/v2-design.md`](docs/v2-design.md) decision #8).

## Critical files

| File | Role |
|------|------|
| `LICENSE` | GNU GPL v3.0. |
| `.gitattributes` | Only `eol=lf` rules. No LFS routing. |
| `.gitignore` | Excludes `dist/`, `work/`, `*.7z`, all binary extensions, `.claude/settings.local.json`. |
| `.claude/settings.json` | Permissions. Committed. Write limits: the user-level workspace guard (`X:\dev\workspace-guard`). |
| `.claude/settings.local.json` | Per-user allow list. **Not** committed. |
| `requirements.txt` | Python deps for the parser adapter. |

## External resources

| Path | Role |
|------|------|
| `X:\games\Oscuro\` | Source release folders (read-only; only used for backfill). |
| `X:\dev\wrye-bash\` | Wrye Bash checkout (dev branch). Used by `tes4_parser.py`. |
| `X:\dev\devnull\` | GitHub Pages site (`devakm/devnull` → <https://devakm.github.io/devnull/>). The OBR pages under `docs/OOO/OBR/` are hand-maintained (`DO-NOT-REGENERATE`). |
| `X:\mod-tools\OOO_SyncGen\SyncGen\Overrides\Oscuro's_Oblivion_Overhaul_Overrides.ini` | SyncMap source-of-truth (Deluxe variant). Read by `sync_syncmap.py`. |
| `C:\games\Steam\steamapps\common\Oblivion Remastered\` | Game install. **Read-only**, hook-enforced. |

## Publishing a release

The full runbook lives in **[`docs/release-process.md`](docs/release-process.md)**. Read it before doing anything that touches `git push`, `gh release`, or the devnull Pages repo.

## Documentation discipline

After any meaningful change to the toolchain or repo layout: ask "does any `docs/*.md` need updating?" If yes, the doc update is part of the same commit. Undocumented findings are lost between sessions.

The *Tooling*, *Repo layout*, *What gets committed*, *Constraints*, *External dependencies* and *External resources* sections here are mirrored for human readers in `docs/toolchain.md`. Change both together. The README must not link to or mention this file.

## Migration history

This repo went through two architectures:

- **v1 (LFS)** — binaries committed via Git LFS. ~1.6 GB of LFS objects, exceeded GitHub's 1 GB free quota.
- **v1.5 (Releases-for-Assets, no LFS)** — binaries excluded from git, manifests + small text files only. Solved the LFS problem but the repo was a passive snapshot store, not an editing surface.
- **v2 (current)** — edit-in-place, per-binary `.md` co-files, per-ESP `.records/` inventories. Diff + tag-vs-tag changelogs work natively via `git diff`. Designed in [`docs/v2-design.md`](docs/v2-design.md).

The historical v1 commits were dropped during the v2 cutover (Phase 8 of the migration). The 89 alpha tags now point at v2-shaped commits; the GitHub Releases stay intact (they reference tag names, not SHAs, and the `.7z` assets were uploaded earlier).
