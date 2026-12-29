#!/usr/bin/env python3
"""Build OOO_StaffChests.esp: put two classic OOO chests and their defensive staves back.

Classic OOO 1.37 placed two locked chests that the remaster left out, so two keys that players
still find opened nothing (player report, 2026-12-29):

  Marie Elena, lower deck      Glowing Tiny Key   ChestDefStaffLower1   Kelum Mor Dwemer
  Arch-Mage's Quarters         Glowing Key        ChestDefStaffUpper2   Arch-Mage's Defence

The staves are shield-slot armor. Their classic art is not in the remaster, so they are drawn as the
Dwarven and the Orcish shield (rows that the SyncMap already has).

The plugin holds six records, all with FormIDs of the OOO plugin, so xEdit "Copy as override into"
keeps them when the user merges:

  CONT x2   overrides: base-game chest model and sounds, a LOC_FN_ name key, the staff in the lower chest
  CELL x2   the OOO plugin's own cell records, byte for byte (a REFR needs its cell)
  REFR x2   new: classic FormID, place, lock, key and owner, plus the UE5 pairing (XAAG, XACN)

Classic's trap script on both chests is left out, as on OOO's other chests in the remaster.

Everything goes into <out>/ (default dist/staff-chests/), never into the game:

  OOO_StaffChests.esp
  Oscuro's_Oblivion_Overhaul_Overrides.ini                  the SyncGen source plus two chest rows
  ADD_TO_Oscuro's_Oblivion_Overhaul_CONT.json.txt           two name lines to paste

The two SyncMap rows are not optional: a container with no row stops the game.

Usage: py -3 scripts/build_staff_chests_patch.py [--plugin ESP] [--syncmap INI] [--out DIR]
       py -3 scripts/build_staff_chests_patch.py --installed    are all parts in the game? (read only)
"""
from __future__ import annotations

import argparse
import hashlib
import re
import struct
import sys
import uuid
import zlib
from pathlib import Path

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8")

sys.path.insert(0, str(Path(__file__).resolve().parent))
from gather_live import DEFAULT_GAME_ROOT, REPO_ROOT  # noqa: E402

OOO = "Oscuro's_Oblivion_Overhaul.esp"
PATCH = "OOO_StaffChests.esp"
AUTHOR = "devakm"
DESCRIPTION = "Puts two classic OOO chests with defensive staves back: Marie Elena lower deck, Arch-Mage's Quarters."
DEFAULT_PLUGIN = DEFAULT_GAME_ROOT / "Content/Dev/ObvData/Data" / OOO
DEFAULT_SYNCMAP = Path(r"X:\mod-tools\OOO_SyncGen\SyncGen\Overrides\Oscuro's_Oblivion_Overhaul_Overrides.ini")
CONTAINER_FORM = "/Game/Forms/worldobjects/container/"
COMPRESSED = 0x00040000
PERSISTENT = 0x00000400

# Object IDs belong to the OOO plugin, except "cell" and "owner" (Oblivion.esm). "data" = classic OOO 1.37 place and rotation.
CHESTS = [
    {
        "name": "Marie Elena, lower deck",
        "cont": 0x0025A9, "edid": "ChestDefStaffLower1", "text": "Chest",
        "staff": 0x002593, "staff_edid": "DefStaffUnique1OOO",
        "model": r"clutter\lowerclass\lowerclasschest01.nif", "form": "DungBanditChest01",
        "refr": 0x048F6F, "cell": 0x02AE53, "level": "L_ICWaterfrontMarieElenaLowerDeck",
        "key": 0x0246CC, "key_edid": "DwemerRodChestKeyOOO", "lock": 100, "lock_tail": "04504900",
        "owner": 0x025299,
        "data": bytes.fromhex("dcc1c4c30c3dc641968313c2000000000000000000000000"),
        "expect": (-393.51, 24.78, -36.88, 0.0, 0.0, 0.0),
    },
    {
        "name": "Arch-Mage's Quarters",
        "cont": 0x0025A7, "edid": "ChestDefStaffUpper2", "text": "Chest",
        "staff": 0x00259B, "staff_edid": "DefStaffUnique2OOO",
        "model": r"clutter\upperclass\upperchest02.nif", "form": "ChestClutterUpper02",
        "refr": 0x0025C2, "cell": 0x049CF8, "level": "L_ICArcaneUniversityArchMagesQuarters",
        "key": 0x026733, "key_edid": "HannibalTravenKey2OOO", "lock": 100, "lock_tail": "00504900",
        "owner": None,
        "data": bytes.fromhex("175a0744f5c117403bbf80c30000000000000000e7846040"),
        "expect": (541.41, 2.37, -257.49, 0.0, 0.0, 3.5081),
    },
]


class BuildError(Exception):
    """The plugin or the SyncMap is not in the state that this build is made for."""


# --- TES4 records -------------------------------------------------------------

def subrecords(data: bytes):
    """(tag, data) of each subrecord; XXXX sizes are resolved."""
    i, big = 0, None
    while i + 6 <= len(data):
        tag, size = data[i:i + 4], struct.unpack_from("<H", data, i + 4)[0]
        i += 6
        if tag == b"XXXX":
            big = struct.unpack_from("<I", data, i)[0]
            i += size
            continue
        if big is not None:
            size, big = big, None
        yield tag, data[i:i + size]
        i += size


def pack_subrecords(subs) -> bytes:
    return b"".join(tag + struct.pack("<H", len(d)) + d for tag, d in subs)


def pack_record(tag: bytes, fid: int, subs, flags: int = 0) -> bytes:
    body = pack_subrecords(subs)
    return tag + struct.pack("<IIII", len(body), flags, fid, 0) + body


def pack_group(label: bytes, kind: int, children: bytes) -> bytes:
    return b"GRUP" + struct.pack("<I", 20 + len(children)) + label + struct.pack("<II", kind, 0) + children


def walk(blob: bytes):
    """(tag, FormID, flags, raw record, groups) of every record; groups = [(kind, label bytes)] from the top."""
    stack = [(0, len(blob), ())]
    while stack:
        pos, end, groups = stack.pop()
        while pos + 20 <= end:
            tag = blob[pos:pos + 4]
            size, a, b = struct.unpack_from("<III", blob, pos + 4)
            if tag == b"GRUP":
                stack.append((pos + 20, pos + size, groups + ((b, blob[pos + 8:pos + 12]),)))
                pos += size
                continue
            yield tag, b, a, blob[pos:pos + 20 + size], groups
            pos += 20 + size


def body_of(raw: bytes) -> bytes:
    body = raw[20:]
    return zlib.decompress(body[4:]) if struct.unpack_from("<I", raw, 8)[0] & COMPRESSED else body


def first(subs, tag: bytes) -> bytes | None:
    return next((d for t, d in subs if t == tag), None)


def text(d: bytes | None) -> str:
    return (d or b"").rstrip(b"\0").decode("cp1252")


def pairing_id(fid: int) -> bytes:
    """XAAG for a new OOO reference: MapClone's rule (fix_ooo_exterior_camps.pairing_id), the same in every build."""
    return uuid.uuid5(uuid.NAMESPACE_OID, f"OOO_CampFix:{fid:08X}").bytes


# --- Build --------------------------------------------------------------------

def read_plugin(blob: bytes) -> dict:
    """What the build needs from the OOO plugin, in one pass."""
    out = {"used": set(), "xaag": set(), "cells": {}, "conts": {}, "edids": {}}
    want_cells = {c["cell"] for c in CHESTS}
    for tag, fid, flags, raw, groups in walk(blob):
        if tag == b"TES4":
            out["masters"] = [text(d) for t, d in subrecords(raw[20:]) if t == b"MAST"]
            continue
        out["used"].add(fid)
        if tag == b"CONT":
            out["conts"][fid] = (flags, list(subrecords(body_of(raw))))
        elif tag in (b"ARMO", b"KEYM"):
            out["edids"][fid] = text(first(list(subrecords(body_of(raw))), b"EDID"))
        elif tag == b"CELL" and fid in want_cells:
            kinds = dict(groups)
            out["cells"][fid] = (raw, kinds[2], kinds[3])
        elif tag == b"REFR":
            x = first(list(subrecords(body_of(raw))), b"XAAG")
            if x:
                out["xaag"].add(x)
    return out


def chest_record(src: dict, own: int, c: dict) -> tuple[list, list]:
    """(new subrecords, old subrecords) of one chest: a base-game chest's art, the name key, the staff."""
    fid = own | c["cont"]
    flags, old = src["conts"][fid]
    if text(first(old, b"EDID")) != c["edid"] or flags:
        raise BuildError(f"{fid:08X} is not the unchanged {c['edid']}")
    # The art comes from an OOO chest that already works in the remaster with the same UE5 form.
    donor = next((s for f, (_, s) in sorted(src["conts"].items())
                  if f & 0xFF000000 == own and text(first(s, b"MODL")).lower() == c["model"]), None)
    if donor is None:
        raise BuildError(f"no OOO container uses {c['model']}")
    art = {t: d for t, d in donor if t in (b"MODL", b"MODB", b"MODT", b"SNAM", b"QNAM")}
    staff = struct.pack("<Ii", own | c["staff"], 1)
    items = [d for t, d in old if t == b"CNTO"]
    if staff not in items:
        items.append(staff)
    new = [(b"EDID", first(old, b"EDID")), (b"FULL", f"LOC_FN_{c['edid']}".encode() + b"\0")]
    new += [(t, art[t]) for t in (b"MODL", b"MODB", b"MODT") if t in art]
    new += [(b"CNTO", d) for d in items] + [(b"DATA", first(old, b"DATA"))]
    new += [(t, art[t]) for t in (b"SNAM", b"QNAM") if t in art]
    return new, old


def reference_record(own: int, c: dict) -> list:
    """The subrecords of one new REFR, in the order of OOO's own locked chests in the remaster."""
    fid = own | c["refr"]
    subs = [(b"NAME", struct.pack("<I", own | c["cont"])),
            (b"XLOC", struct.pack("<B3xI", c["lock"], own | c["key"]) + bytes.fromhex(c["lock_tail"]))]
    if c["owner"]:
        subs.append((b"XOWN", struct.pack("<I", c["owner"])))
    return subs + [(b"XAAG", pairing_id(fid)), (b"XACN", c["level"].encode().ljust(128, b"\0")),
                   (b"DATA", c["data"])]


def build(blob: bytes) -> tuple[bytes, list]:
    """(plugin bytes, report rows)."""
    src = read_plugin(blob)
    own = len(src["masters"]) << 24
    conts, cells, rows = b"", {}, []
    for c in sorted(CHESTS, key=lambda c: c["cont"]):
        for obj, edid in ((c["staff"], c["staff_edid"]), (c["key"], c["key_edid"])):
            if src["edids"].get(own | obj) != edid:
                raise BuildError(f"{own | obj:08X} is not {edid}")
        fid = own | c["refr"]
        if fid in src["used"]:
            raise BuildError(f"{fid:08X} is already in the OOO plugin (merged, or used by something else)")
        if pairing_id(fid) in src["xaag"]:
            raise BuildError(f"{fid:08X}: the pairing ID is in use")
        new, old = chest_record(src, own, c)
        conts += pack_record(b"CONT", own | c["cont"], new)
        ref = reference_record(own, c)
        raw, block, sub = src["cells"][c["cell"]]
        cells[(block, sub, c["cell"])] = raw, pack_record(b"REFR", fid, ref, PERSISTENT)
        rows.append((c, new, old, ref))
    tree: dict = {}
    for (block, sub, cell), (raw, refs) in sorted(cells.items()):
        label = struct.pack("<I", cell)
        tree.setdefault(block, {}).setdefault(sub, b"")
        tree[block][sub] += raw + pack_group(label, 6, pack_group(label, 8, refs))
    blocks = b"".join(pack_group(b, 2, b"".join(pack_group(s, 3, v) for s, v in subs.items()))
                      for b, subs in tree.items())
    body = pack_group(b"CONT", 0, conts) + pack_group(b"CELL", 0, blocks)
    count = sum(1 for _ in walk(body)) + body.count(b"GRUP")
    header = [(b"HEDR", struct.pack("<fII", 1.0, count, 0x800)), (b"CNAM", AUTHOR.encode() + b"\0"),
              (b"SNAM", DESCRIPTION.encode() + b"\0")]
    for name in src["masters"] + [OOO]:
        header += [(b"MAST", name.encode() + b"\0"), (b"DATA", bytes(8))]
    return pack_record(b"TES4", 0, header) + body, rows


def verify(patch: bytes, blob: bytes) -> None:
    """Read the finished plugin back. Any record, group or field that is not planned stops the build."""
    src, back = read_plugin(blob), read_plugin(patch)
    own = len(src["masters"]) << 24
    if back["masters"] != src["masters"] + [OOO]:
        raise BuildError("masters differ")
    want = {own | c["cont"] for c in CHESTS} | {own | c["refr"] for c in CHESTS} | {c["cell"] for c in CHESTS}
    if back["used"] != want:
        raise BuildError(f"records differ: {sorted(hex(f) for f in back['used'] ^ want)}")
    for c in CHESTS:
        if back["cells"][c["cell"]] != src["cells"][c["cell"]]:
            raise BuildError(f"cell {c['cell']:06X} is not the OOO record in the same groups")
        old = [d for t, d in src["conts"][own | c["cont"]][1] if t == b"CNTO"]
        new = [d for t, d in back["conts"][own | c["cont"]][1] if t == b"CNTO"]
        staff = struct.pack("<Ii", own | c["staff"], 1)
        if new.count(staff) != 1 or [d for d in new if d != staff] != [d for d in old if d != staff]:
            raise BuildError(f"{c['edid']}: contents differ from OOO's plus one staff")
    refs = {f: (fl, groups, list(subrecords(body_of(raw)))) for t, f, fl, raw, groups in walk(patch) if t == b"REFR"}
    for c in CHESTS:
        flags, groups, subs = refs[own | c["refr"]]
        label = struct.pack("<I", c["cell"])
        if flags != PERSISTENT or groups[-2:] != ((6, label), (8, label)):
            raise BuildError(f"{c['name']}: the reference is in the wrong group")
        place = struct.unpack("<6f", first(subs, b"DATA"))
        if any(abs(a - b) > 0.01 for a, b in zip(place, c["expect"])):
            raise BuildError(f"{c['name']}: place {place}")
        if struct.unpack_from("<I", first(subs, b"NAME"))[0] != own | c["cont"] \
                or struct.unpack_from("<I", first(subs, b"XLOC"), 4)[0] != own | c["key"]:
            raise BuildError(f"{c['name']}: wrong chest or key")


# --- SyncMap rows and name lines ------------------------------------------------

def add_rows(ini: bytes) -> bytes:
    """The SyncMap with the two chest rows, in the order of EditorIDs of its CONT section. All other bytes stay."""
    nl = b"\r\n" if b"\r\n" in ini else b"\n"
    lines = ini.split(nl)
    for c in sorted(CHESTS, key=lambda c: c["edid"], reverse=True):
        if any(ln.lstrip(b"; ").upper().startswith(b"%06X=" % c["cont"]) for ln in lines):
            raise BuildError(f"the SyncMap already has a row for {c['cont']:06X}")
        start = lines.index(b";; ===== CONT =====")
        end = next(i for i in range(start + 1, len(lines)) if lines[i].startswith(b";; ====="))
        at = next((i for i in range(start, end) if lines[i].startswith(b"; EditorID: ")
                   and lines[i].split()[2].lower() > c["edid"].lower().encode()), end)
        form = c["form"]
        if not any(ln.endswith(f"={CONTAINER_FORM}{form}.{form}".encode()) for ln in lines):
            raise BuildError(f"no other row uses {form}")
        lines[at:at] = [f"; EditorID: {c['edid']} | Name: LOC_FN_{c['edid']}".encode(),
                        f"{c['cont']:06X}={CONTAINER_FORM}{form}.{form}".encode(), b""]
    return nl.join(lines)


def name_lines() -> str:
    return "".join(f'    "LOC_FN_{c["edid"]}": "{c["text"]}",\n' for c in sorted(CHESTS, key=lambda c: c["edid"]))


def missing_parts(data: Path, patch: bytes) -> list[str]:
    """What is not in the game yet (the game's Data folder is only read). Empty = ready for the in-game test."""
    out = []
    plugins = [ln.strip() for ln in (data / "Plugins.txt").read_text("utf-8", "replace").splitlines() if ln.strip()]
    if not (data / PATCH).is_file() or (data / PATCH).read_bytes() != patch:
        out.append(f"{PATCH}: not in the Data folder, or another build")
    if PATCH not in plugins or OOO not in plugins or plugins.index(PATCH) < plugins.index(OOO):
        out.append(f"Plugins.txt: {PATCH} is not active after {OOO}")
    ini = (data / "SyncMap" / "Oscuro's_Oblivion_Overhaul.ini").read_bytes().decode("ascii", "replace")
    rows = dict(re.findall(r"(?m)^([0-9A-Fa-f]{6})=(\S+)", ini))
    names = (data / "MagicLoader" / "Oscuro's_Oblivion_Overhaul_CONT.json").read_bytes().decode("utf-8-sig")
    for c in CHESTS:
        if rows.get(f"{c['cont']:06X}") != f"{CONTAINER_FORM}{c['form']}.{c['form']}":
            out.append(f"SyncMap: no row for {c['cont']:06X} ({c['edid']}). Do not enter the cell: the game would stop")
        if not re.search(rf'"LOC_FN_{c["edid"]}"\s*:\s*"{c["text"]}"', names):
            out.append(f"MagicLoader CONT file: no name line for {c['edid']}")
    return out


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--plugin", type=Path, default=DEFAULT_PLUGIN, help="OOO plugin to build from (default: the installed one)")
    ap.add_argument("--syncmap", type=Path, default=DEFAULT_SYNCMAP, help="SyncMap to add the rows to (default: the SyncGen source)")
    ap.add_argument("--out", type=Path, default=REPO_ROOT / "dist" / "staff-chests")
    ap.add_argument("--installed", action="store_true", help="check that all parts are in the game; write nothing")
    a = ap.parse_args()
    if a.installed:
        gone = missing_parts(DEFAULT_PLUGIN.parent, (a.out / PATCH).read_bytes())
        print("\n".join(gone) or "Plugin, SyncMap rows and names are installed. Run MagicLoader once before the test.")
        return 1 if gone else 0
    blob = a.plugin.read_bytes()
    patch, rows = build(blob)
    verify(patch, blob)
    ini = a.syncmap.read_bytes()
    new_ini = add_rows(ini)
    a.out.mkdir(parents=True, exist_ok=True)
    for name, data in ((PATCH, patch), (DEFAULT_SYNCMAP.name, new_ini),
                       ("ADD_TO_Oscuro's_Oblivion_Overhaul_CONT.json.txt", name_lines().encode())):
        (a.out / name).write_bytes(data)
        print(f"{name}  {len(data)} bytes  sha256 {hashlib.sha256(data).hexdigest()[:16]}")
    print(f"built from {OOO} sha256 {hashlib.sha256(blob).hexdigest()[:16]}")
    for c, new, old, ref in rows:
        place = struct.unpack("<6f", first(ref, b"DATA"))
        print(f"\n{c['name']}: CONT {c['cont']:06X} {c['edid']}, REFR {c['refr']:06X} at "
              + ", ".join(f"{v:.2f}" for v in place[:3]) + f", turned {place[5]:.4f} rad")
        for tag in (b"FULL", b"MODL"):
            print(f"  {tag.decode()}  {text(first(old, tag))!r} -> {text(first(new, tag))!r}")
        print("  contents", [f"{struct.unpack_from('<I', d)[0]:08X}" for t, d in old if t == b"CNTO"], "->",
              [f"{struct.unpack_from('<I', d)[0]:08X}" for t, d in new if t == b"CNTO"])
    return 0


if __name__ == "__main__":
    try:
        sys.exit(main())
    except BuildError as e:
        sys.exit(f"STOP: {e}")
