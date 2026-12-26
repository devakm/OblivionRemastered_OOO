"""build_pakset.py: pak groups, the merged header, and the player install tree."""
import importlib.util
import json
import struct
import sys
from pathlib import Path

import pytest

SCRIPTS = Path(__file__).resolve().parent.parent / "scripts"
sys.path.insert(0, str(SCRIPTS))
spec = importlib.util.spec_from_file_location("build_pakset", SCRIPTS / "build_pakset.py")
bp = importlib.util.module_from_spec(spec)
spec.loader.exec_module(bp)

MODS = "OblivionRemastered/Content/Paks/~mods"


@pytest.mark.parametrize("stem, group", [
    ("ValenItems", "OOO_Items_P"),
    ("ValenMaterials", "OOO_Items_P"),
    ("HeavensFuryActivators", "OOO_Items_P"),
    ("OOOWallNotices", "OOO_Items_P"),
    ("WargCreature", "OOO_Creatures_P"),
    ("GolemCreatures", "OOO_Creatures_P"),
    ("OOOWispColours", "OOO_Creatures_P"),
    ("L_Cehan_Map", "OOO_Maps_P"),
    ("SeranCampExterior_P", "OOO_Maps_P"),
    ("SeranLandscape_P", "OOO_Maps_P"),
    ("OOOExteriorNavmesh_P", "OOO_Maps_P"),
    ("OOO_CampAssets", "OOO_Maps_P"),
])
def test_group_of(stem, group):
    assert bp.group_of(stem) == group


def test_unknown_container_stops_the_build():
    with pytest.raises(SystemExit, match="MysteryPak"):
        bp.group_of("MysteryPak")


@pytest.mark.parametrize("old, new", [("BGlass", "BlueGlass"), ("RGlass", "Drakefired")])
@pytest.mark.parametrize("kind", ["Items", "Materials"])
def test_a_set_that_another_replaced_is_never_packed(old, new, kind):
    with pytest.raises(SystemExit, match=f"{old}{kind}: replaced by {new}{kind}"):
        bp.group_of(old + kind)
    assert bp.group_of(new + kind) == "OOO_Items_P"


def test_every_group_name_outranks_the_base_game():
    assert all(name.endswith("_P") for name in bp.GROUPS)


def test_every_staged_container_has_a_group():
    for utoc in bp.MODS.glob("*.utoc"):
        assert bp.group_of(utoc.stem) in bp.GROUPS


def test_header_round_trip():
    pids = [bytes([i]) * 8 for i in (1, 2, 3)]
    entries = [([pids[1]], []), ([], [b"s" * 20]), ([pids[0], pids[2]], [])]
    cid = bp.container_id("OOO_Maps_P")
    assert bp.parse_header(bp.build_header(cid, pids, entries), "t") == (cid, pids, entries)


def test_container_ids_differ_between_groups():
    assert len({bp.container_id(n) for n in bp.GROUPS}) == len(bp.GROUPS)


@pytest.mark.parametrize("name, toc_id", [          # read from .utoc files that `retoc pack-raw` wrote
    ("OOO_Maps_P", "23a0bbdb22260418"),
    ("OOO_Items_P", "4c224ade356e1ca0"),
    ("OOO_Creatures_P", "b9ac3a9d75bb3c5c"),
    ("OOO_P", "8d6543a88bddbf93"),
])
def test_container_id_is_the_one_retoc_writes(name, toc_id):
    assert bp.container_id(name).hex() == toc_id


def test_container_id_of_every_loose_container():
    utocs = sorted(bp.MODS.glob("*.utoc"))
    if not utocs:
        pytest.skip("the release binaries are not here")
    wrong = [u.stem for u in utocs if bp.container_id(u.stem) != u.read_bytes()[56:64]]
    assert not wrong


@pytest.mark.parametrize("name", ["abc", "x" * 33])
def test_container_id_stops_on_a_name_length_it_cannot_hash(name):
    with pytest.raises(SystemExit, match="4 to 32"):
        bp.container_id(name)


ID, OTHER = b"\x11" * 8, b"\x22" * 8


def _container(utoc, toc=ID, chunks=(ID,), body=ID, method=0):
    """A small .utoc and .ucas pair: one package chunk, then one container header chunk per ID in chunks."""
    datas = [(b"\x01" * 8 + b"\0\0\0\x01", b"package" * 10)]
    datas += [(c + b"\0\0\0\x06", bp.build_header(body, [b"\x01" * 8], [([], [])])) for c in chunks]
    offsets = blocks = ucas = b""
    for i, (_, data) in enumerate(datas):               # each chunk starts a new 64 KiB block, as retoc packs
        offsets += (i * 0x10000).to_bytes(5, "big") + len(data).to_bytes(5, "big")
        blocks += len(ucas).to_bytes(5, "little") + len(data).to_bytes(3, "little") * 2 + bytes([method])
        ucas += data + bytes(-len(data) % 16)
    head = b"-==--==--==--==-" + struct.pack("<BBH9I", 5, 0, 0, 144, len(datas), len(datas), 12, 0, 32,
                                              0x10000, 0, 1)
    head += toc + bytes(16) + struct.pack("<BBHIQI", 8, 0, 0, 0, 2 ** 64 - 1, 0)
    utoc.write_bytes(head.ljust(144, b"\0") + b"".join(c for c, _ in datas) + offsets + blocks)
    utoc.with_suffix(".ucas").write_bytes(ucas)
    return utoc


def test_id_fault_accepts_equal_ids(tmp_path):
    assert bp.id_fault(_container(tmp_path / "A_P.utoc")) is None


@pytest.mark.parametrize("ids", [
    {"toc": OTHER},                                     # the 2026-12-24 crash
    {"chunks": (OTHER,)},
    {"body": OTHER},
    {"chunks": ()},
    {"chunks": (ID, OTHER)},
    {"method": 1},                                      # compressed: the body cannot be read, so not proven
])
def test_id_fault_rejects_a_header_the_engine_cannot_find(tmp_path, ids):
    assert bp.id_fault(_container(tmp_path / "A_P.utoc", **ids))


def test_id_fault_rejects_a_missing_or_truncated_file(tmp_path):
    utoc = _container(tmp_path / "A_P.utoc")
    whole = utoc.read_bytes()
    for size in (0, 60, 150, len(whole) - 12):
        utoc.write_bytes(whole[:size])
        assert bp.id_fault(utoc)
    utoc.write_bytes(whole)
    utoc.with_suffix(".ucas").write_bytes(b"")
    assert bp.id_fault(utoc)
    utoc.unlink()
    assert bp.id_fault(utoc)


def test_id_fault_accepts_every_loose_container():
    utocs = sorted(bp.MODS.glob("*.utoc"))
    if not utocs:
        pytest.skip("the release binaries are not here")
    assert {u.stem: bp.id_fault(u) for u in utocs if bp.id_fault(u)} == {}


@pytest.mark.parametrize("toc, passed", [(ID, True), (OTHER, False)])
def test_gates_fail_on_an_id_mismatch_that_retoc_accepts(tmp_path, monkeypatch, toc, passed):
    monkeypatch.setattr(bp, "list_chunks", lambda utoc, flag=None: {})
    monkeypatch.setattr(bp, "retoc", lambda args, log=None: "verified")
    report = {}
    utoc = _container(tmp_path / "OOO_Maps_P.utoc", toc=toc)
    assert bp.gates([], utoc, tmp_path, False, report) is passed
    assert report["gate_ids"]["passed"] is passed
    assert report["gate_verify"]["passed"]


def _raw(root, stem, packages):
    """One `retoc unpack-raw` folder. packages: {package id byte: (export bytes, [imported id bytes])}."""
    chunks = root / stem / "chunks"
    chunks.mkdir(parents=True)
    pids = [bytes([i]) * 8 for i in packages]
    entries = [([bytes([j]) * 8 for j in imports], []) for _, imports in packages.values()]
    for pid, (data, _) in zip(pids, packages.values()):
        (chunks / f"{pid.hex()}00000001").write_bytes(data)
    cid = bp.container_id(stem)
    (chunks / f"{cid.hex()}00000006").write_bytes(bp.build_header(cid, pids, entries))
    (root / stem / "manifest.json").write_text(json.dumps({
        "version": 8, "mount_point": "../../../",
        "chunk_paths": {f"{p.hex()}00000001": f"P{p.hex()}.uasset" for p in pids}}), encoding="utf-8")
    return Path(f"{stem}.utoc")


def test_identical_asset_in_two_containers_is_merged_once(tmp_path):
    raw = tmp_path / "raw"
    utocs = [_raw(raw, "CampA_P", {1: (b"map a", [9]), 9: (b"shared blueprint", [])}),
             _raw(raw, "CampB_P", {9: (b"shared blueprint", []), 2: (b"map b", [9])})]
    report = {}
    cid = bp.merge(utocs, raw, tmp_path / "merged", "OOO_Maps_P", report)
    chunks = tmp_path / "merged" / "chunks"
    assert {f.name for f in chunks.iterdir() if f.name.endswith("01")} == {
        bytes([i]).hex() * 8 + "00000001" for i in (1, 2, 9)}
    _, pids, entries = bp.parse_header((chunks / f"{cid.hex()}00000006").read_bytes(), "merged")
    assert dict(zip(pids, entries)) == {
        b"\x01" * 8: ([b"\x09" * 8], []), b"\x09" * 8: ([], []), b"\x02" * 8: ([b"\x09" * 8], [])}
    assert len(pids) == 3
    assert report["merge"]["shared"] == ["090909090909090900000001 (CampA_P, CampB_P)"]


def test_same_chunk_with_other_content_stops_the_merge(tmp_path):
    raw = tmp_path / "raw"
    utocs = [_raw(raw, "CampA_P", {9: (b"cell, version 1", [])}),
             _raw(raw, "CampB_P", {9: (b"cell, version 2", [])})]
    with pytest.raises(SystemExit, match="CampA_P and CampB_P"):
        bp.merge(utocs, raw, tmp_path / "merged", "OOO_Maps_P", {})


def test_same_package_with_other_store_entry_stops_the_merge(tmp_path):
    raw = tmp_path / "raw"
    utocs = [_raw(raw, "CampA_P", {9: (b"same", [1])}), _raw(raw, "CampB_P", {9: (b"same", [2])})]
    with pytest.raises(SystemExit, match="store entry"):
        bp.merge(utocs, raw, tmp_path / "merged", "OOO_Maps_P", {})


def _tree(tmp_path, monkeypatch):
    """A small release tree with one loose container per group and built sets."""
    release, work = tmp_path / "release", tmp_path / "pakset"
    mods = release / MODS
    mods.mkdir(parents=True)
    for stem in ("ValenItems", "WargCreature", "L_Cehan_Map"):
        for ext in bp.PAK_EXTS:
            (mods / f"{stem}{ext}").write_bytes(f"{stem}{ext}".encode())
        (mods / f"{stem}.pak.md").write_text("co-file", encoding="utf-8")
    data = release / "OblivionRemastered/Content/Dev/ObvData/Data"
    (data / "O.esp.records").mkdir(parents=True)
    (data / "O.esp").write_bytes(b"esp")
    (data / "O.esp.md").write_text("co-file", encoding="utf-8")
    (data / "O.esp.records/ARMO.json").write_text("[]", encoding="utf-8")
    monkeypatch.setattr(bp, "RELEASE", release)
    monkeypatch.setattr(bp, "MODS", mods)
    monkeypatch.setattr(bp, "WORK", work)
    for name in bp.GROUPS:
        out = work / name / "out"
        out.mkdir(parents=True)
        for ext in bp.PAK_EXTS:
            (out / f"{name}{ext}").write_bytes(name.encode())
        _container(out / f"{name}.utoc")
        utocs =[u for u in bp.inputs() if bp.group_of(u.stem) == name]
        (work / name / "report.json").write_text(json.dumps({
            "passed": True, "deep": True, "input_sha256": bp.input_hashes(utocs),
            "outputs": bp.output_hashes(out)}), encoding="utf-8")
    return release, work


def test_stage_install_swaps_loose_containers_for_sets(tmp_path, monkeypatch):
    _tree(tmp_path, monkeypatch)
    dest = tmp_path / "install"
    bp.stage_install(dest, tmp_path / "tools")
    got = {p.relative_to(dest).as_posix() for p in dest.rglob("*") if p.is_file()}
    assert got == {f"{MODS}/{n}{e}" for n in bp.GROUPS for e in bp.PAK_EXTS} | {
        "OblivionRemastered/Content/Dev/ObvData/Data/O.esp", "old_pak_files.txt"}
    # a file edited in the install tree must not change release/
    assert (dest / "OblivionRemastered/Content/Dev/ObvData/Data/O.esp").stat().st_nlink == 1
    old = (dest / "old_pak_files.txt").read_text(encoding="utf-8").split()
    assert "WargCreature.ucas" in old and not [f for f in old if Path(f).stem in bp.GROUPS]


def test_changed_input_makes_a_set_stale(tmp_path, monkeypatch):
    release, _ = _tree(tmp_path, monkeypatch)
    assert bp.problems() == []
    (release / MODS / "WargCreature.ucas").write_bytes(b"rebuilt")
    assert [p for p in bp.problems() if "OOO_Creatures_P" in p and "WargCreature" in p]
    with pytest.raises(SystemExit, match="OOO_Creatures_P"):
        bp.stage_install(tmp_path / "install", tmp_path / "tools")


def test_new_input_and_failed_or_quick_gates_block_the_install(tmp_path, monkeypatch):
    release, work = _tree(tmp_path, monkeypatch)
    for ext in bp.PAK_EXTS:
        (release / MODS / f"NewCreature{ext}").write_bytes(b"new")
    assert any("NewCreature" in p for p in bp.problems())
    rep = work / "OOO_Items_P/report.json"
    d = json.loads(rep.read_text(encoding="utf-8"))
    rep.write_text(json.dumps({**d, "deep": False}), encoding="utf-8")
    assert any("OOO_Items_P" in p for p in bp.problems())
    rep.unlink()
    assert any("OOO_Items_P" in p and "not built" in p for p in bp.problems())


def test_a_set_built_before_the_id_gate_cannot_ship(tmp_path, monkeypatch):
    """Its report says that every gate passed, so problems() must look at the file."""
    _, work = _tree(tmp_path, monkeypatch)
    out = work / "OOO_Maps_P/out"
    _container(out / "OOO_Maps_P.utoc", toc=OTHER)
    rep = work / "OOO_Maps_P/report.json"
    d = json.loads(rep.read_text(encoding="utf-8"))
    rep.write_text(json.dumps({**d, "outputs": bp.output_hashes(out)}), encoding="utf-8")
    (found,) = bp.problems()
    assert found.startswith("OOO_Maps_P: ") and OTHER.hex() in found
    with pytest.raises(SystemExit, match="OOO_Maps_P"):
        bp.stage_install(tmp_path / "install", tmp_path / "tools")


def test_patch_files_name_the_whole_set_once():
    delta = [f"{MODS}/WargCreature.ucas", f"{MODS}/WargCreature.utoc", f"{MODS}/L_Cehan_Map.ucas",
             "OblivionRemastered/Content/Dev/ObvData/Data/O.esp"]
    assert bp.to_sets(delta) == sorted(
        [f"{MODS}/{n}{e}" for n in ("OOO_Creatures_P", "OOO_Maps_P") for e in bp.PAK_EXTS]
        + ["OblivionRemastered/Content/Dev/ObvData/Data/O.esp"])
