"""Tests for scripts/build_staff_chests_patch.py on a small made-up OOO plugin.

The verify gate reads the finished plugin back. Each planted fault below must stop it.
"""
import struct
import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "scripts"))
import build_staff_chests_patch as b  # noqa: E402

MASTERS = ["Oblivion.esm", "AltarESPMain.esp"]
OWN = len(MASTERS) << 24
LOWER, UPPER = b.CHESTS


def z(s):
    return s.encode() + b"\0"


def cont(fid, edid, model, full="Chest", items=(), extra=()):
    subs = [(b"EDID", z(edid)), (b"FULL", z(full)), (b"MODL", z(model)), (b"MODB", bytes(4))]
    subs += [(b"CNTO", struct.pack("<Ii", i, 1)) for i in items] + [(b"DATA", bytes(5)), *extra]
    return b.pack_record(b"CONT", fid, subs)


def ooo_plugin(more_refs=b""):
    head = [(b"HEDR", bytes(12))]
    for m in MASTERS:
        head += [(b"MAST", z(m)), (b"DATA", bytes(8))]
    sound = [(b"SNAM", b"\1\0\0\0"), (b"QNAM", b"\2\0\0\0")]
    conts = cont(OWN | 1, "Donor1", LOWER["model"].upper(), extra=sound) + cont(OWN | 2, "Donor2", UPPER["model"], extra=sound)
    conts += cont(OWN | LOWER["cont"], LOWER["edid"], "harvest\\a.nif", items=[0x49D00])
    conts += cont(OWN | UPPER["cont"], UPPER["edid"], "harvest\\b.nif", items=[OWN | UPPER["staff"]])
    armo = b"".join(b.pack_record(b"ARMO", OWN | c["staff"], [(b"EDID", z(c["staff_edid"]))]) for c in b.CHESTS)
    keys = b"".join(b.pack_record(b"KEYM", OWN | c["key"], [(b"EDID", z(c["key_edid"]))]) for c in b.CHESTS)
    blocks = b""
    for c in b.CHESTS:
        label = struct.pack("<I", c["cell"])
        cell = b.pack_record(b"CELL", c["cell"], [(b"EDID", z(c["level"][2:]))])
        kids = b.pack_group(label, 6, b.pack_group(label, 9, more_refs)) if c is LOWER and more_refs else b""
        n = c["cell"] % 10
        blocks += b.pack_group(struct.pack("<I", n), 2, b.pack_group(struct.pack("<I", c["cell"] // 10 % 10), 3, cell + kids))
    return b.pack_record(b"TES4", 0, head) + b.pack_group(b"ARMO", 0, armo) + b.pack_group(b"KEYM", 0, keys) \
        + b.pack_group(b"CONT", 0, conts) + b.pack_group(b"CELL", 0, blocks)


def test_build_holds_exactly_the_six_records():
    blob = ooo_plugin()
    patch, _ = b.build(blob)
    b.verify(patch, blob)
    got = [(t, f) for t, f, *_ in b.walk(patch) if t != b"TES4"]
    assert sorted(got) == sorted([(b"CONT", OWN | c["cont"]) for c in b.CHESTS] + [(b"REFR", OWN | c["refr"]) for c in b.CHESTS]
                                 + [(b"CELL", c["cell"]) for c in b.CHESTS])


def test_header_counts_records_and_groups_and_names_the_author():
    patch, _ = b.build(ooo_plugin())
    head = list(b.subrecords(next(raw for t, _, _, raw, _ in b.walk(patch) if t == b"TES4")[20:]))
    assert struct.unpack("<fII", b.first(head, b"HEDR"))[1] == 6 + 10
    assert b.text(b.first(head, b"CNAM")) == "devakm"
    assert b".py" not in patch


def test_staff_is_in_each_chest_once_and_old_contents_stay():
    patch, _ = b.build(ooo_plugin())
    conts = b.read_plugin(patch)["conts"]
    ids = lambda c: [struct.unpack_from("<I", d)[0] for t, d in conts[OWN | c["cont"]][1] if t == b"CNTO"]
    assert ids(LOWER) == [0x49D00, OWN | LOWER["staff"]]
    assert ids(UPPER) == [OWN | UPPER["staff"]]


def test_a_merged_plugin_stops_the_build():
    ref = b.pack_record(b"REFR", OWN | LOWER["refr"], [(b"NAME", bytes(4)), (b"DATA", bytes(24))])
    with pytest.raises(b.BuildError, match="already in the OOO plugin"):
        b.build(ooo_plugin(ref))


@pytest.mark.parametrize("chest", b.CHESTS, ids=lambda c: c["edid"])
@pytest.mark.parametrize("fault", ["place", "key", "flags", "contents", "extra record"])
def test_verify_stops_on_a_planted_fault(chest, fault):
    blob = ooo_plugin()
    patch = bytearray(b.build(blob)[0])
    if fault == "place":
        i = patch.index(chest["data"]); patch[i:i + 4] = struct.pack("<f", 999.0)
    elif fault == "key":
        i = patch.index(struct.pack("<B3xI", chest["lock"], OWN | chest["key"])); patch[i + 4] ^= 1
    elif fault == "flags":
        i = patch.index(b"REFR", patch.index(struct.pack("<I", 6) + bytes(4), patch.index(struct.pack("<I", chest["cell"])))); patch[i + 8:i + 12] = bytes(4)
    elif fault == "contents":
        i = patch.index(b"CNTO\x08\x00" + struct.pack("<I", OWN | chest["staff"])); patch[i + 6] ^= 1
    else:
        patch += b.pack_group(b"KEYM", 0, b.pack_record(b"KEYM", OWN | 0x99, [(b"EDID", z("x"))]))
    with pytest.raises(b.BuildError):
        b.verify(bytes(patch), blob)


def syncmap(nl=b"\n"):
    row = lambda e, i, f: [f"; EditorID: {e} | Name: LOC_FN_{e}".encode(), f"{i:06X}={b.CONTAINER_FORM}{f}.{f}".encode(), b""]
    return nl.join([b"[Meshes]", b"", b";; ===== CONT =====", b"", *row("ChestAlawen", 1, "DungBanditChest01"),
                    *row("ChestJewelryNoble01OOO", 2, "ChestClutterUpper02"), b";; ===== DOOR =====", b""])


@pytest.mark.parametrize("nl", [b"\n", b"\r\n"])
def test_rows_go_in_editorid_order_and_nothing_else_changes(nl):
    old = syncmap(nl)
    new = b.add_rows(old)
    lines = new.split(nl)
    edids = [ln.split()[2] for ln in lines if ln.startswith(b"; EditorID")]
    assert edids == [b"ChestAlawen", b"ChestDefStaffLower1", b"ChestDefStaffUpper2", b"ChestJewelryNoble01OOO"]
    added = {ln for ln in lines if b"DefStaff" in ln or ln.startswith((b"0025A9=", b"0025A7="))}
    assert len(added) == 4
    assert [ln for ln in lines if ln and ln not in added] == [ln for ln in old.split(nl) if ln]


def install(tmp_path, plugins, ini, names):
    (tmp_path / "SyncMap").mkdir(); (tmp_path / "MagicLoader").mkdir()
    (tmp_path / b.PATCH).write_bytes(b"patch")
    (tmp_path / "Plugins.txt").write_text("\n".join(plugins), "utf-8")
    (tmp_path / "SyncMap/Oscuro's_Oblivion_Overhaul.ini").write_bytes(ini)
    (tmp_path / "MagicLoader/Oscuro's_Oblivion_Overhaul_CONT.json").write_text("{" + names + "}", "utf-8")


def test_installed_check_names_each_missing_part(tmp_path):
    install(tmp_path, [b.PATCH, b.OOO], syncmap(), "")
    gone = "\n".join(b.missing_parts(tmp_path, b"another build"))
    for word in ("not in the Data folder", "not active after", "no row for 0025A9", "no row for 0025A7",
                 "no name line for ChestDefStaffLower1", "no name line for ChestDefStaffUpper2"):
        assert word in gone


def test_installed_check_passes_when_all_is_there(tmp_path):
    install(tmp_path, [b.OOO, b.PATCH], b.add_rows(syncmap()), b.name_lines())
    assert b.missing_parts(tmp_path, b"patch") == []


def test_a_second_run_on_the_syncmap_stops():
    with pytest.raises(b.BuildError, match="already has a row"):
        b.add_rows(b.add_rows(syncmap()))
