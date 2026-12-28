# Release process

End-to-end procedure for publishing a new release — or re-publishing an existing one. This is the v2 runbook (current architecture). For the architecture rationale see [`v2-design.md`](v2-design.md).

`alphaNN` in the commands stands for any tag, for example `beta2`. How beta1 went, with its problems: [`beta1-release-record.md`](beta1-release-record.md).

## TL;DR

```powershell
# 1. Edit release/ in place. Drop new binaries (paks, ESPs, DLLs) into the
#    correct release/OblivionRemastered/... paths. Update text files (JSON,
#    INI, Lua, etc.) directly. The repo is the staging tree.

# 2. Cut the release end-to-end (checks SyncMap drift, hashes, parses ESPs,
#    updates co-files, writes per-release diff doc, commits, tags, packages,
#    pushes, creates the GitHub Release).
py -3 scripts/release.py alphaNN --latest --for-real

# 3. Update the GitHub Pages site BY HAND. Every OBR page in devnull is marked
#    DO-NOT-REGENERATE, so sync_pages.py --apply writes nothing.
#    See "Updating the GitHub Pages site" below.

# 4. Nexus Mods: two archives, the page text and the requirements.
#    See docs/nexus/README.md.
```

---

## Staging a release over several sessions

You do not have to gather everything at once. Every step before `release.py` is
safe to repeat, and the working tree keeps what you staged between sessions.

| Stage | Command | Repeatable? |
|-------|---------|-------------|
| 1. Devlog | hand-edit `X:\dev\devnull\docs\OOO\OBR\devlog.html` (`sync_pages.py` never touches it) | yes |
| 2. Gather plan | `py -3 scripts/gather_live.py` (dry run; tag defaults to the next tag in the newest series, e.g. `beta2` after `beta1`; pass `--tag` to start a series) | yes |
| 3. Gather copy | `py -3 scripts/gather_live.py --apply [--only GLOB ...]` | yes |
| 4. Hand edits | edit text files in `release/` directly; resolve any `stale-mtime` rows | yes |
| 5. Removals | delete `orphan` paks the gather reports (it never deletes), but first read *The live install holds pak sets* below | once |
| 6. Audit | compare the staged files with the projects' own builds, see *Audit before the pak sets* below | after the **last** gather `--apply` |
| 7. SyncMap | 3-gate workflow: `diff-show` → `sync-content` → `apply-swap` | after the **last** gather `--apply` |
| 8. Highlights | write `docs/release-highlights/alphaNN.md` (hand-written headline notes; optional). The user reads them before stage 11 | yes |
| 9. Pak sets | `py -3 scripts/build_pakset.py` (about a minute): merges the staged containers into `OOO_Maps_P`, `OOO_Items_P` and `OOO_Creatures_P`, all gates | after the **last** gather `--apply` |
| 10. Install test | `release.py beta1 --test-archive` builds `dist/beta1-test.7z` (no commit, tag or notes). See *The install test* below | yes |
| 11. Build | `release.py alphaNN --dry-run`, then `release.py alphaNN`, then inspect | see below |
| 12. Publish | push + `gh release create`, then hand-update the devnull pages + commit, then Nexus ([`nexus/README.md`](nexus/README.md)) | once |

Rules that keep staging safe:

- **The dry-run report is the to-do list.** Whatever `gather_live.py` still lists
  as `added` / `updated` is not staged yet. `--apply` copies only files whose live
  copy is newer *and* different, and keeps the live mtime, so a re-run picks up
  only what changed since.
- **A new pak is staged only if a ship-list source names it.** The sources are
  listed in [`toolchain.md`](toolchain.md) (*External resources*). A pak that is
  installed but appears in no source is never reported, so compare the live
  `~mods` folder with `release/` when a release adds new content. A creature
  tracker generated on a SpawnClone branch behind `main` misses main's newer
  creatures; the gather then warns and reads main's registry itself.
- **A new data file is staged only if the item tracker names it.** A data file is a config file that a mod
  reads and that is neither a pak nor a plugin, for example `Data/EffectIcons/Oscuro's_Oblivion_Overhaul.ini`,
  the icons of OOO's script effects for RAX. ItemClone lists such a file in the table *Release data files* of
  its item tracker, with its SHA-256 and what it needs. The gather then shows it as `added`, and after
  that it refreshes the file like the others. Stage it together with what it needs: the icon file needs RAX
  build `55dfd55` or later, and that RAX shows no icons without the file. The gather reads the tracker of
  ItemClone `main`, so an entry on a branch is not seen. The first release with a new kind of file also
  needs it in the player texts: `README.md`, `overview.md`, `dependencies.md`, `installation.md`.
- **A new optional plugin is staged by name.** An installed plugin such as
  `OOO_NoSeducers.esp` can be a test version. While it is not in `release/`, the
  gather only reports it (`not-staged`). When the version is final, run
  `gather_live.py --apply --only OOO_NoSeducers.esp`; a wildcard does not count.
  After that the gather refreshes it like the other optional plugins.
- **`--only GLOB`** (repeatable, case-insensitive, matches the release-relative
  path or the file name) stages a subset, e.g. `--only '*.esp' --only 'WornSteel*'`.
  Everything else is reported as `held`.
- **Gather before SyncMap.** The gather copies the Deluxe SyncMap ini from the live
  install; `sync_syncmap.py` checks both variants against the SyncGen source. Run
  the SyncMap gates after the last gather, or the gather overwrites them.
- **Content in test stays out of the SyncMap too.** When the live install carries
  rows for content the release does not ship (its paks are held back), list their
  FormIDs in `scripts/syncmap_release_excludes.txt`, with the reason. `sync-content`
  writes both variants with those rows commented out (`;`), and `diff-check` expects
  that. Never edit the release ini by hand: `release.py` would abort on drift.
- **Staged binaries are invisible to git** (gitignored). Text edits in `release/`
  stay uncommitted until `release.py` commits them as the release commit. While
  committing unrelated work in between, do not use `git commit -a`, `git stash`,
  or switch branches — they would sweep up or hide the staged `release/` edits.
- `release.py` accepts uncommitted changes under `release/`, `manifests/`,
  `docs/per-release/` and `docs/release-highlights/` only; commit any other work first.
- **Highlights.** The generated notes are a file/record-level diff. Put what players
  need to know first (new requirements, install changes, headline features) in
  `docs/release-highlights/<tag>.md`; step 5 places it under `## Highlights` at the
  top of `docs/per-release/<tag>.md`, which is also the GitHub release body.

### The live install holds pak sets

Since beta1 the game folder holds `OOO_Maps_P`, `OOO_Items_P` and `OOO_Creatures_P`, not the loose
containers. `gather_live.py` compares loose containers, so for the paks its report is not the to-do list:

- **A rebuilt container shows as `no-source`,** the same as one that did not change. For maps, use MapClone's
  hand-over: `X:\dev\OblivionRemastered_MapClone\docs\ooo-release-handoff.md`. For items and creatures, compare
  with `dist/` (next section).
- **`orphan` can be wrong.** The four water maps (`L_OOOR1waterCave_Map`, `L_OOOR2waterCave02_Map`,
  `L_OOORCastleInterior_Map`, `L_OscuroWaterCellCHMGWell0_Map`) are in no ship-list, but they ship in `OOO_Maps_P`.
  Do not delete them. Before you delete an orphan, look for it in `manifests/paksets/<last tag>.json`.
- **A loose container in the game folder can be a test build.** `--apply` without `--only` stages it. Name the
  files with `--only`.

### Audit before the pak sets

`gather_live.py` compares `release/` with the live install, never with the projects' `dist/`
folders. A finished build that nobody installed is invisible to it: beta1 had an older Light of
Dawn and a faulty Blue Glass pack staged until the audit found them.

1. Compare the hash of each staged container with the same file in the `dist/` folder of ItemClone,
   MapClone and SpawnClone. A difference is a question, not a fault: `dist/` can also hold a build
   in test, or an old set that another one replaced.
2. When the newer build is the approved one, the user installs it and looks at it in game. Then
   gather it. The one exception is a build that was tested under another name, such as a `_1_P`
   file: copy that from `dist/`.
3. Compare the main plugin with the last release: no record lost that was not removed on purpose,
   and every approved patch plugin merged.
4. Look for texts that no longer match: the highlights, the README, `docs/`, the website.

### The install test

The checks of `build_pakset.py` compare files. They do not replace the game: the first beta1
sets passed every check and crashed.

- **Install as a player does:** delete the old loose paks (`old_pak_files.txt`), no `.json` file in
  `Mods\RAX\`, no `Begone`, no `OOO_REFRFix`.
- **At least one place or item from each set:** maps, items, creatures. For beta1: Seran Camp and
  Marsh-Punk, Blue Glass and Light of Dawn, the Seducer in Darkfathom Cave.
- **One clean run**, then read `UE4SS.log`: the RAX start lines that the README lists, no error, a normal exit.
- **A fix for one map** is tested beside the installed set as a small set `<Name>_1_P`, which wins over
  `OOO_Maps_P`. When it passes, stage the file from MapClone's `dist/`, where it has its real name, and
  rebuild the sets. The user then deletes the `_1_P` files.
- **Check a test item for scripts first.** Light of Dawn changes to the version for the quest
  progress; only `00DE98` to `00DE9B` stay as they are.
- **The list of tests is the one the user agreed to.** Do not add cases on your own.

---

## What `release.py` does, step by step

When you run `py -3 scripts/release.py alphaNN --latest --for-real`, in order:

| # | Step | Output |
|---|------|--------|
| 0 | **Check SyncMap drift** via `sync_syncmap.py diff-check`. Reads OOO_SyncGen source, compares to `release/`'s two SyncMap files. If drift detected it **aborts** (exit 2) and prints the 3-gate fix workflow to run — there is no auto-fix flag. Fix it by running the workflow yourself (`sync-content` → `apply-swap`, with a review between each) until `diff-check` returns 0, then re-run `release.py`. | Drift report on stderr; no files changed by this step. |
| 1 | Validate working tree — no uncommitted changes outside `release/`, `manifests/`, `docs/per-release/`. Aborts if the tag already exists (unless `--force`), or if a merged pak set is missing, failed a gate, has container IDs that differ (read from the built files, not from the report), or is older than a container in `release/` (run `build_pakset.py`). | (no output if clean) |
| 2 | Hash every file in `release/` (text + gitignored binaries; skips `*.md` co-files and `*.records/` directories), and record which containers each pak set holds. | `manifests/alphaNN.json`, `manifests/paksets/alphaNN.json` |
| 3 | Parse every ESP/ESM in `release/` via Wrye Bash. | `<esp>.records/_meta.json` + `<esp>.records/<TYPE>.json` for each record type. |
| 4 | For every binary in `release/`, append (or replace) its row in the sibling `<binary>.md` co-file with this tag's SHA + size + GitHub URLs. The `★` marker on each row is recomputed pairwise so it stays correct. | `<binary>.md` updated. |
| 5 | Diff vs the previous tag's manifest + `.records/` bundles. File-level changes (added / removed / changed paths) plus per-ESP content diff (added / removed / changed records, with leveled-list entry detail and cell ref-count deltas). | `docs/per-release/alphaNN.md` |
| 6 | `git add -A release/ manifests/ docs/per-release/`, commit (subject = `alphaNN`), tag. | new commit on `main`, tag `alphaNN`. |
| 7 | Build `dist/alphaNN.7z` from the player install tree `work/pakset/install/`: `release/` without `*.md` co-files and `*.records/`, with the three pak sets in place of the loose containers, plus `old_pak_files.txt`. The options folder `alpha92_test_optional/` (Begone, OOO_REFRFix, log settings) goes in an archive of its own, from beta1.1: Mod Organizer 2 installs every `ue4ss\Mods` folder it finds in an archive. | `dist/alphaNN.7z`, `dist/alphaNN_debugging_tools.7z` |
| 8 | (`--for-real` only) `git push origin main`, `git push origin alphaNN`, `gh release create alphaNN dist/alphaNN.7z dist/alphaNN_debugging_tools.7z --title alphaNN --notes-file docs/per-release/alphaNN.md --latest`. | New GitHub Release attached to `alphaNN`. |

## The three run modes — and where the `.7z` becomes inspectable

`release.py` has three levels of commitment. The difference is entirely in **what gets written and what leaves your machine**:

| Invocation | Local commit + tag | Builds `dist/<tag>.7z` | Pushes to GitHub |
|---|---|---|---|
| `release.py <tag> --dry-run` | ✗ prints only | ✗ prints only | ✗ |
| `release.py <tag> --test-archive` | ✗ | `dist/<tag>-test.7z` only | ✗ |
| `release.py <tag>` *(no flags)* | ✅ **real** | ✅ **real** | ✗ (step 8 skipped) |
| `release.py <tag> --latest --for-real` | ✅ real | ✅ real | ✅ push + `gh release create` |

Key points:

- **`--dry-run`** is a pure rehearsal — it writes nothing (no manifest, no co-files, no `.7z`, no commit). Use it to sanity-check the plan.
- **No flags** runs steps 0–7 *for real*: it makes a real `<tag>` commit + tag on `main` and builds the actual `dist/<tag>.7z`, but step 8 is **skipped entirely** (you didn't pass `--latest`/`--prerelease`), so **nothing reaches GitHub**. This is the mode that produces an inspectable archive.
- **`--for-real`** (with `--latest` or `--prerelease`) additionally runs step 8: pushes the commit + tag and creates the GitHub Release.

So the safe, inspect-before-publish flow is **two phases**: build locally → inspect → publish.

### Phase 1 — build locally

```powershell
py -3 scripts/release.py alphaNN
```

This commits + tags `alphaNN` and writes `dist/alphaNN.7z`. Nothing is pushed.

### Phase 2 — inspect the archive + notes

```powershell
7z l dist/alphaNN.7z                 # list contents — confirm expected paks/ESPs are IN
7z l dist/alphaNN.7z | findstr /I ".md .records"   # should print NOTHING (metadata must be excluded)
7z l dist/alphaNN.7z | findstr /I "~mods"          # the three OOO_*_P sets, 9 files, nothing else
7z l dist/alphaNN.7z | findstr /I "test_optional Begone REFRFix"   # should print NOTHING (they are in _debugging_tools.7z)
```

Also eyeball `docs/per-release/alphaNN.md` (the generated notes) and spot-check a couple of new `<binary>.md` co-files. Optionally extract a copy and drop it into a test install to smoke-test in-game.

### Phase 3 — publish

The commit, tag, and `.7z` already exist, so the cleanest publish is to run step 8's three commands directly (this is exactly what `--for-real` would run):

```powershell
git push origin main
git push origin alphaNN
gh release create alphaNN dist/alphaNN.7z dist/alphaNN_debugging_tools.7z --title alphaNN `
  --notes-file docs/per-release/alphaNN.md --latest
```

(Use `--prerelease` instead of `--latest` for backfills/variants — see [Latest vs Pre-release](#latest-vs-pre-release).)

Afterwards compare the size and SHA-256 that GitHub reports with the local archive
(`gh release view alphaNN --json assets`). Do not run `release.py` again for a public tag.

### Correcting the notes after the release

The tag keeps the old text; `main` and the GitHub page get the new one.

1. Change `docs/release-highlights/alphaNN.md` and the same lines in `docs/per-release/alphaNN.md` on a
   branch, and commit.
2. `gh release edit alphaNN --notes-file docs/per-release/alphaNN.md`
3. Change the same words on the website and in `docs/nexus/page.bbcode`.

A line that exists only on GitHub is lost at the next `gh release edit`, so write it into
`docs/per-release/` too.

> **Caveat — backing out a local build.** Unlike `--dry-run`, the local run is a real mutation: it creates the `alphaNN` commit and tag. If inspection turns up a problem, undo before re-running:
>
> ```powershell
> git tag -d alphaNN
> git reset --soft HEAD~1
> ```
>
> Then fix the staging tree and re-run Phase 1. (Re-running `release.py … --for-real --force` instead also works — `--force` deletes and recreates the tag — but it rebuilds the `.7z` unnecessarily.)

## Common patterns

### Brand-new alpha, becomes the current build

```powershell
py -3 scripts/release.py alpha91 --latest --for-real
```

`--latest` flips the new release into the displayed Latest slot on the GitHub Releases page (auto-demoting whatever was previously Latest to a regular release).

### Backfilling an old alpha that pre-dates the current Latest

```powershell
py -3 scripts/release.py alpha75-fixup --prerelease --for-real
```

`--prerelease` keeps GitHub from auto-promoting it to Latest.

### Re-running an already-tagged release (e.g. after a bug fix)

```powershell
py -3 scripts/release.py alphaNN --latest --for-real --force
```

`--force` deletes the local tag, re-runs the pipeline, re-creates the tag at the new commit. Step 8 then force-pushes the tag and uses `gh release upload --clobber` to replace the asset.

### Local-only dry build (no push, no GitHub Release)

```powershell
py -3 scripts/release.py alphaNN
```

No `--for-real` — produces commit + tag + `dist/alphaNN.7z` locally, then prints what step 8 *would* do. Inspect `dist/alphaNN.7z` before deciding to publish.

### Plan-only inspection (no FS or git changes)

```powershell
py -3 scripts/release.py alphaNN --dry-run
```

Walks every step and prints what it would do. Useful for sanity-checking before a real run.

---

## Patch releases (`alphaNN.M`)

A patch ships only what changed since the previous release, for extracting over it
(e.g. `alpha92.1` over `alpha92`).

1. Stage just the files the patch is for: `gather_live.py --tag alphaNN.M --apply --only GLOB ...`.
   Leave any other live changes for the next full release.
2. Write `docs/release-highlights/alphaNN.M.md`: say what the patch fixes, how small
   it is, and that it installs over the previous release.
3. `release.py alphaNN.M --patch --dry-run`, then `release.py alphaNN.M --patch`.

What `--patch` changes:

| Step | Full release | `--patch` |
|------|--------------|-----------|
| Manifest, `.records/`, commit, tag | full tree | full tree (unchanged) |
| Co-file rows (step 4) | every binary | only binaries in the patch |
| Notes (step 5) | file/record diff | same, plus a *Patch release* notice naming the base release |
| Archive (step 7) | the whole install tree | only files added or changed since the previous tag; a changed container brings its whole pak set (a map fix ships `OOO_Maps_P`, about 760 MB before compression) |

`--patch` aborts if anything was removed since the previous tag (extracting a patch
cannot delete files) or if nothing changed. Publish with `--prerelease` unless the
patch should be the Latest download: GitHub's *Latest* button would then hand new
players an archive that is not a full install.

---

## A full install without new game files (`beta1.1`)

When the archive itself was wrong and the game files are right. `--patch` cannot do this: it
aborts when files are removed, and a patch is not a full install for new players.

1. Work on a branch, `claude/<tag>`. Check that `release/` differs from the last release only where
   you mean it: `git diff <last tag> -- release/`, and the hashes in the manifest. For beta1.1 git had
   changed the line endings of one JSON file, so its original bytes were put back first.
2. Write `docs/release-highlights/<tag>.md`. Say first that the game files are the same, and who
   needs the new download.
3. `py -3 scripts/release.py <tag>` commits and tags on the branch.
4. Compare the archive with the last one, file by file (`7z l -slt`, CRC). Only the intended files may differ.
5. On the user's word: merge the branch (no fast-forward), push `main` and the tag, `gh release create`
   with both archives and `--latest`.
6. Put a line at the top of the older release that points to the new one, on GitHub and in its
   `docs/per-release/` file. Do not remove the old download.
7. Website as for any release. Nexus only if the main file there had the fault too.

---

## Variants (`alpha32nex`-style branches)

Variants live on `variants/<tag>` branches off their parent tag. To ingest a new variant:

```powershell
git checkout -b variants/alpha95nex alpha95
py -3 scripts/release.py alpha95nex --prerelease --for-real
git checkout main
```

`publish_github.py` (which `release.py` invokes internally for step 8) automatically falls back to `git show <tag>:docs/per-release/<tag>.md` when the notes file isn't in the working tree — so variant branches that don't have other tags' notes locally work without manual intervention.

---

## Latest vs Pre-release

| Situation | Flag |
|-----------|------|
| New alpha just shipped, becomes the current build | `--latest` |
| Hot-fix re-issue of the current alpha | `--latest` (replaces existing) |
| Backfilling a historical alpha that pre-dates the current Latest | `--prerelease` |
| Variant branch (`alpha32nex` etc.) | `--prerelease` |
| Experimental side build for testers | `--prerelease` |

`--latest` and `--prerelease` are mutually exclusive in `gh release`. Always pass one or the other; otherwise GitHub picks based on tag ordering, which can be surprising.

---

## Skipping steps for special cases

| Flag | When to use |
|------|-------------|
| `--skip-syncmap` | Skip the SyncMap drift check entirely. Use only when you're sure (e.g. you've manually managed both files and don't want any check). Most of the time you don't want this — the drift check is read-only and harmless. There is no auto-fix flag: if drift is found, the release aborts and you run the 3-gate fix workflow (`sync-content` → `apply-swap`) yourself, then re-run. |
| `--skip-records` | You want to skip parsing ESPs entirely (e.g. the Wrye Bash checkout is broken and you want to ship anyway). The release will lack the per-ESP content diff in its notes; everything else still runs. |

---

## Updating the GitHub Pages site

The OBR pages in `X:\dev\devnull\docs\OOO\OBR\` are **hand-maintained**. Each of
`index.html`, `changelog.html`, `install.html`, `dependencies.html` and
`overview.html` contains the `DO-NOT-REGENERATE` marker, and `devlog.html` is
hand-written. So `scripts/sync_pages.py` does not update the site any more:

| Invocation | Effect |
|------------|--------|
| `py -3 scripts/sync_pages.py` | **Default: diff only, writes nothing.** Prints what it would render for each page and labels marked pages `[DO-NOT-REGENERATE - would be skipped by --apply]`. Useful as a reference for what changed in `docs/*.md`. |
| `py -3 scripts/sync_pages.py --apply` | Writes only pages that do **not** carry the marker. With every page marked, it writes nothing. |

It never commits or pushes devnull.

### Per-release checklist (by hand, after the GitHub Release exists)

| Page | Update |
|------|--------|
| `index.html` | Latest release = `alphaNN`, its download link and date. |
| `changelog.html` | New `alphaNN` entry at the top (take the headlines from `docs/release-highlights/alphaNN.md` and the summary in `docs/per-release/alphaNN.md`). |
| `install.html` / `dependencies.html` / `overview.html` | Carry over any change made to `docs/installation.md`, `docs/dependencies.md`, `docs/overview.md` this release (`git diff <prevtag>..alphaNN -- docs/*.md`). |
| `devlog.html` | The `id="alphaNN"` section (hand-written; usually drafted in `devnull/notes/`). |
| `spawn-danger/` | The release's map data: build RAX's heatmap with the release installed, then run devnull's `scripts/add_spawn_danger_release.py` (steps in `docs/OOO/OBR/CONTRIBUTING.md`; it needs the heatmap tool of RAX commit `54dc5ec`, a later one writes another format). Until then the page shows the previous release as latest. |
| `docs/index.html` (site home) | The announcement line: tag and date. |

Then `git grep -n TODO- -- docs` in devnull must print nothing for this release.

Then review and publish devnull:

```powershell
cd X:\dev\devnull
git status                        # only the pages you edited (and any notes you mean to keep)
git diff docs/OOO/OBR/
git add docs/OOO/OBR/
git commit -m "OOO/OBR: alphaNN release"
git push
```

GitHub Pages auto-rebuilds within ~1 minute. The new release is then visible at <https://devakm.github.io/devnull/OOO/OBR/>.

---

## Fetching a historical binary

For testing or comparison — pull a binary that shipped with a specific past release without downloading the whole `.7z` manually:

```powershell
# fetch one specific binary for a specific tag, default dest = work/historical/<tag>/...
py -3 scripts/fetch_binary.py --tag alpha75 release/.../Oscuro's_Oblivion_Overhaul.esp

# fetch every binary that has a .md co-file row for a tag
py -3 scripts/fetch_binary.py --tag alpha75 --all

# show what would be fetched, no downloads
py -3 scripts/fetch_binary.py --tag alpha75 --all --list

# fetch and overwrite the working-tree binary in place
py -3 scripts/fetch_binary.py --tag alpha75 release/.../Foo.pak --into-place
```

The `.7z` is cached at `work/_release_cache/<tag>.7z` so multiple fetches per tag re-use one download. SHA-256 is verified against the `.md` co-file's recorded value; mismatch aborts loudly.

---

## Common mistakes

| Mistake | Symptom | Fix |
|---------|---------|-----|
| Forgot to drop a binary into `release/` before running release.py | Binary's `.md` co-file gets no new row, archive missing the file | Drop the binary in, re-run with `--force` |
| Edited a tracked file in another part of the repo mid-release | release.py aborts: "working tree has uncommitted changes outside …" | Commit or stash unrelated edits first |
| Re-ran release.py without `--force` on an existing tag | Aborts: "tag X already exists" | Add `--force` |
| Force-pushed `main` instead of just the tag | Rewrites public history; collaborators have to re-clone | Use `git push origin <tag> --force-with-lease`, never `git push origin main --force` casually |
| Built `dist/<tag>.7z` from the wrong release/ contents | Manifest SHAs won't match the archive bytes | release.py builds atomically from current release/; always run as a single command, don't manually splice |
| Marked an old backfill as `--latest` instead of `--prerelease` | GitHub now shows an old build as "Latest" | `gh release edit <tag> --prerelease` to demote, then re-run release.py for the actual current with `--latest` |
| Pushed devnull pages before pushing the OOORS repo's tag | Pages links to a tag that doesn't exist on origin yet | Always: push the tag + create the GitHub Release → THEN update and push the devnull pages |
| Trusted the gather's "nothing new" | An older item build ships, because the newer one was never installed | Do the audit stage: compare with the projects' `dist/` folders |
| Built the final archive after the file checks only | A pak set can pass every check and still crash the game | Test the `--test-archive` download in game first |
| Expected `sync_pages.py` to update the site | Nothing changes in devnull: the default is diff-only, and every OBR page is `DO-NOT-REGENERATE` | Update the pages by hand (see *Updating the GitHub Pages site*) |
| Ran the SyncMap gates while the OOO_SyncGen source was behind the live ini | `sync-content` writes the older source over the reviewed Deluxe copy, reverting remappings | Before gate 2, confirm the SyncGen source, the live `Data\SyncMap\` ini and the staged Deluxe copy are identical |
