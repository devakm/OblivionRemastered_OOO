# Nexus Mods page

The text of the [OOORF page on Nexus Mods](https://www.nexusmods.com/oblivionremastered/mods/5928), and how to build what gets uploaded.

| File | Role |
|------|------|
| `page.bbcode` | The description, exactly as it goes into Nexus, with the real picture addresses. The only copy: edit this file. |
| `meta.json` | Title, version, summary, tags, header picture, and the gallery pictures in their order. |
| `urls.json` | The address of each picture on Nexus (mod 5928, stored as hidden images). |
| `changelog-<tag>.txt` | The entries for the changelog of the Nexus page, one in each line. |

**State on 2026-12-28, 21:44, beta2 is complete:** the user uploaded `OOORF_beta2.7z` as "OOORF Beta2" at 19:06 (file version "2") and put the page text and the changelog
online. Checked on the public page: the text equals `page.bbcode`, the page version is `beta2`, all nine changelog entries and 28 pictures are there.
The optional file stays `OOORF_beta1_debugging_tools_2.7z`, because the debugging tools did not change. Checksums: [`../beta2-staging.md`](../beta2-staging.md),
for beta1 [`../beta1-release-record.md`](../beta1-release-record.md).
The three requirements of the Beta2 file were added at 19:12, equal to Beta1.
The virus scan says "Safe to use", and Beta2 can be downloaded. Beta1 is in *Old files*.

**Page text checked again on 2026-12-29:** the public page equals `page.bbcode`, with the steps for the Standard Edition with Vortex and with
Mod Organizer 2.

**beta2.1 (2026-12-29), the file is on Nexus:** a patch with one file. The user uploaded `dist/nexus/OOORF_beta2.1_patch.7z` (the same bytes as `dist/beta2.1.7z`, SHA-256 `75739a3f64d1d140`) at 13:45. It is under **Optional files** (user, 2026-12-29), and the debugging tools are under **Miscellaneous files** since then. Name
"OOORF Beta2.1 Patch", version `beta2.1`. The page version is `beta2.1` too. `OOORF_beta2.7z` stays the main file. The texts name the file, not its category.
Page text and changelog are online and checked on the public page (2026-12-29, 14:10). The changelog is on the edit page `edit/documents`. A closed row on the Files tab hides the download buttons: open it before you say that they are missing.
**Changed after that, not yet on Nexus:** one sentence at the end of the entry "Does the game crash each time you come near the same place?" The patch works with a save that already has the fault (a player confirmed it, 2026-12-29). The user pastes it.

The pictures and the tools that make them are local, in `work/nexus_page/` (not in git):

- `tools/prep_images.py` makes the page pictures, the banners and the gallery crops. Its tables name the original and the crop of each picture.
- `tools/build_preview.py` checks the BBCode and writes `page/preview.html`, a self-contained preview. It reads the files in this folder.

## Changing the description

1. Edit `docs/nexus/page.bbcode`, for example in Notepad++.
2. Optional: run `py -3 work/nexus_page/tools/build_preview.py` and open the preview.
3. Select all, copy, and paste it over the description in the Nexus editor, in its BBCode (source) view. Save.

A new picture: upload it on Nexus first, then put its address in the text and in `urls.json`. Until then, write it as
`[img]{{name}}[/img]`; the preview tool says that the page is not ready to paste.

## A new release on Nexus

The user signs in, uploads the main file and publishes. An agent can do the rest in the user's Chrome.

1. Build the two archives (next section) and check them.
2. **Main file:** the user adds it on the page's *Files* step, category Main, display name `OOORF <tag>`, **version `<tag>`**. The
   browser tools of an agent stop at 10 MB, so an agent cannot upload it. The beta1 upload was saved as version "1", and
   Nexus copied that to the page: check the page version after each upload.
3. **Debugging tools:** miscellaneous file, below a patch in *Optional*, with "not needed to play" in the name. Move the old file to *Old files*.
4. **Requirements of the main file:** UE4SS (the file "UE4SS new"), MagicLoader 2, and the **Steam** file of TesSyncMapInjector. Never the Game Pass file.
   They belong to the file, not to the page, and a new file starts with none (Beta2, 2026-12-28). Set them again for each main file, in the user's
   Chrome: `https://www.nexusmods.com/games/oblivionremastered/mods/5928/edit/requirements`, *Add requirement*:

   | Mod | File | Min. version | Max. version |
   |---|---|---|---|
   | UE4SS for OblivionRemastered | UE4SS | 3.0.1-1164 | 3.0.1-1164 (not the default "Latest") |
   | MagicLoader 2 (VibrantLGBT) | MagicLoader 2.9b | 2.9b | Latest |
   | UE4SS TesSyncMapInjector (GodschildGaming) | Steam | 0.1.8 | Latest |

5. **Description:** first compare the live text with `page.bbcode`. The user sometimes corrects a word on Nexus directly; copy that into the file
   before you paste. Paste in the BBCode view.
6. Set `version` in `meta.json`.
7. **When the virus scan is done** (beta2: under three hours; no download before): move the old main file to *Old files*. On the *Files* step, its
   menu, *Edit*, category *Old*. *Archive* would hide it from the players. **This save also sets the page version to the file version of the
   primary file** ("2"), although "Update mod version" is off. Set *Mod version* on the *General* step to `<tag>` again.
8. Look at the page signed out: text, pictures, requirements, version, virus scan.

**Settled by the user, do not ask again:** "AI Assisted" is ticked for the mod, "AI-Generated" under Media stays unticked. The Seducer is
not adult content. The Frost Titan is the header picture. Mod managers should work but are not tested and not required.

**Signing in:** the built-in browser cannot pass the Nexus sign-in check. Use the user's Chrome. The public page, its files and its bug
reports can be read in the built-in browser without signing in.

## Changing the gallery

1. Add the picture to the CROPS table in `tools/prep_images.py` and run it with the picture's name. Gallery pictures are 16:9, 1920 x 1080. Add the
   name to `gallery` in `meta.json`, at its place.
2. Open `https://www.nexusmods.com/games/oblivionremastered/mods/5928/edit/media` in the user's Chrome and add the file. A new picture lands at the end.
3. Drag it to its place. Hover over the picture first, or the drag does nothing. It moves about two rows per drag. Then save.
4. Compare the order on the public page with `meta.json`.

Pictures in the description are separate: they are uploaded as hidden images, and their addresses go into `page.bbcode` and `urls.json`.

## Archives

Both are built from the published archives in `dist/`, never from `release/`, and go to `dist/nexus/` (not in git).

| Archive | Contents | Place on Nexus |
|---------|----------|----------------|
| `OOORF_<tag>.7z` | The release without `OblivionRemastered\alpha92_test_optional\` and without the installer picture | Main file |
| `OOORF_<tag>_debugging_tools.7z` | Only `OblivionRemastered\alpha92_test_optional\`: Begone, OOO_REFRFix, the two sets of log settings and the crash warning | Optional file |

`old_pak_files.txt` stays in the main file: the install guide tells players who upgrade from an alpha to use it.

From beta1.1 on, `release.py` makes the debugging tools archive itself, so only the installer picture is taken out of the main file. In a Bash
shell, from the repo root:

```bash
cp dist/<tag>.7z dist/nexus/OOORF_<tag>.7z
7z d dist/nexus/OOORF_<tag>.7z -mx=9 -m0=lzma2 -ms=on 'OOOInstallerFloydian1.jpg'
cp dist/<tag>_debugging_tools.7z dist/nexus/OOORF_<tag>_debugging_tools.7z
```

beta1 still had the test mods in its archive, so its commands were:

```bash
cp dist/beta1.7z dist/nexus/OOORF_beta1.7z
7z d dist/nexus/OOORF_beta1.7z -mx=9 -m0=lzma2 -ms=on 'OblivionRemastered\alpha92_test_optional' 'OOOInstallerFloydian1.jpg'

7z x dist/beta1.7z -owork/nexus_page/debugging_tools 'OblivionRemastered\alpha92_test_optional'
(cd work/nexus_page/debugging_tools && 7z a -t7z -mx=9 ../../../dist/nexus/OOORF_beta1_debugging_tools.7z OblivionRemastered)
```

Then compare the file list and the CRCs (`7z l -slt`) with `dist/<tag>.7z`, and run `7z t` on both.

### A new debugging tools file between two releases

Begone and OOO_REFRFix can get a new version without a new OOORF release. This is the one archive that is not built from
`dist/<tag>.7z` alone:

1. Copy the new script from MapClone (`ue4ss_mods/`) into `release/OblivionRemastered/alpha92_test_optional/` and commit it, so the
   next release ships it too.
2. Copy `work/nexus_page/debugging_tools/` to `work/nexus_page/debugging_tools_<n>/`, replace only that script, and pack it as
   `dist/nexus/OOORF_<tag>_debugging_tools_<n>.7z`. Never overwrite the file that is on Nexus.
3. Compare the CRCs with the file it replaces: only the changed scripts may differ.

| File | Change |
|------|--------|
| `OOORF_beta1_debugging_tools_2.7z` | Begone v1.6.2: one clear line on an old UE4SS |

The beta1 archive on GitHub keeps Begone v1.6.1. beta1.1 has v1.6.2 in `beta1.1_debugging_tools.7z`, with the same files as `OOORF_beta1_debugging_tools_2.7z`.

## Rules

- The upload, and every change to the live page, needs the user's word.
- The page describes the current release. It does not list changes since the alphas; the release notes do that.
- The AI statement at the end is the user's own text. Change it only on their word.
