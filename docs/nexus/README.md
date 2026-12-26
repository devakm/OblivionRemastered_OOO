# Nexus Mods page

The text of the [OOORF page on Nexus Mods](https://www.nexusmods.com/oblivionremastered/mods/5928), and how to build what gets uploaded.

| File | Role |
|------|------|
| `page.bbcode` | The description, exactly as it goes into Nexus, with the real picture addresses. The only copy: edit this file. |
| `meta.json` | Title, version, summary, tags, header picture, and the gallery pictures in their order. |
| `urls.json` | The address of each picture on Nexus (mod 5928, stored as hidden images). |

The pictures and the tools that make them are local, in `work/nexus_page/` (not in git):

- `tools/prep_images.py` makes the page pictures, the banners and the gallery crops. Its tables name the original and the crop of each picture.
- `tools/build_preview.py` checks the BBCode and writes `page/preview.html`, a self-contained preview. It reads the files in this folder.

## Changing the description

1. Edit `docs/nexus/page.bbcode`, for example in Notepad++.
2. Optional: run `py -3 work/nexus_page/tools/build_preview.py` and open the preview.
3. Select all, copy, and paste it over the description in the Nexus editor, in its BBCode (source) view. Save.

A new picture: upload it on Nexus first, then put its address in the text and in `urls.json`. Until then, write it as
`[img]{{name}}[/img]`; the preview tool says that the page is not ready to paste.

## Archives

Both are built from the published archives in `dist/`, never from `release/`, and go to `dist/nexus/` (not in git). From beta1.1,
`release.py` makes the debugging tools archive itself: copy `dist/<tag>_debugging_tools.7z`, and take only the installer picture out
of the main file. The commands below are for beta1.

| Archive | Contents | Place on Nexus |
|---------|----------|----------------|
| `OOORF_<tag>.7z` | The release without `OblivionRemastered\alpha92_test_optional\` and without the installer picture | Main file |
| `OOORF_<tag>_debugging_tools.7z` | Only `OblivionRemastered\alpha92_test_optional\`: Begone, OOO_REFRFix, the two sets of log settings and the crash warning | Optional file |

`old_pak_files.txt` stays in the main file: the install guide tells players who upgrade from an alpha to use it.

In a Bash shell, from the repo root:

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
