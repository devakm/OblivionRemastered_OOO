"""build_pakset.py: pak groups, the merged header, and the player install tree."""
import importlib.util
import json
import re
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
    ("SeducerCreature", "OOO_Creatures_P"),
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


@pytest.mark.parametrize("stem", [n for name, dest in bp.gather_live.OPTIONAL_PAKS.items()
                                  for n in (name, Path(dest).name)])
def test_optional_pak_left_in_mods_stops_the_build(stem):
    with pytest.raises(SystemExit, match=stem):
        bp.group_of(stem)


def test_every_group_name_outranks_the_base_game():
    assert all(name.endswith("_P") for name in bp.GROUPS)


def test_optional_pak_names_outrank_the_sets():
    """Two plain _P paks have no defined winner: an option needs a patch number (OB-24)."""
    assert all(re.search(r"_[1-9]\d*_P$", dest) for dest in bp.gather_live.OPTIONAL_PAKS.values())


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
        utocs = [u for u in bp.inputs() if bp.group_of(u.stem) == name]
        (work / name / "report.json").write_text(json.dumps({
            "passed": True, "deep": True, "input_sha256": bp.input_hashes(utocs),
            "outputs": bp.output_hashes(out)}), encoding="utf-8")
    return release, work


def test_stage_install_swaps_loose_containers_for_sets(tmp_path, monkeypatch):
    _tree(tmp_path, monkeypatch)
    dest = tmp_path / "install"
    bp.stage_install(dest)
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
        bp.stage_install(tmp_path / "install")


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


OPTION = "OblivionRemastered/beta1_optional/SeducerBikini/Content/Paks/~mods/OOO_SeducerBikini_2_P"


def test_optional_pak_ships_at_its_options_place_and_in_no_set(tmp_path, monkeypatch):
    release, _ = _tree(tmp_path, monkeypatch)
    before = [u.name for u in bp.inputs()]
    for ext in bp.PAK_EXTS:
        p = release / f"{OPTION}{ext}"
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_bytes(b"bikini" + ext.encode())
    (release / f"{OPTION}.pak.md").write_text("co-file", encoding="utf-8")

    assert [u.name for u in bp.inputs()] == before and bp.problems() == []
    dest = tmp_path / "install"
    bp.stage_install(dest)
    got = {p.relative_to(dest).as_posix() for p in dest.rglob("*") if p.is_file()}
    assert {r for r in got if "_optional/" in r} == {f"{OPTION}{e}" for e in bp.PAK_EXTS}
    assert (dest / f"{OPTION}.ucas").read_bytes() == b"bikini.ucas"
    assert sorted(p.stem for p in (dest / MODS).glob("*.ucas")) == sorted(bp.GROUPS)


def test_optional_pak_in_a_patch_stays_one_file():
    assert bp.to_sets([f"{OPTION}.ucas"]) == [f"{OPTION}.ucas"]


def test_old_pak_list_never_names_a_shipped_option(tmp_path, monkeypatch):
    """The release after beta1 reads beta1's manifest: the option in it is not an old loose pak."""
    _tree(tmp_path, monkeypatch)
    monkeypatch.setattr(bp, "MANIFESTS", tmp_path / "manifests")
    bp.MANIFESTS.mkdir()
    (bp.MANIFESTS / "beta1.json").write_text(json.dumps(
        {f"{OPTION}.ucas": {}, f"{MODS}/OldGlassItems.ucas": {}}), encoding="utf-8")
    old = bp.old_pak_files()
    assert "OldGlassItems.ucas" in old and "OOO_SeducerBikini_2_P.ucas" not in old


def test_old_pak_list_names_the_test_name_of_an_option(tmp_path, monkeypatch):
    """A tester's loose copy has the priority of the sets, so an upgrade deletes it."""
    _tree(tmp_path, monkeypatch)
    old = bp.old_pak_files()
    assert {f"SeducerCreature_Bikini_P{e}" for e in bp.PAK_EXTS} <= set(old)


def test_patch_files_name_the_whole_set_once():
    delta = [f"{MODS}/WargCreature.ucas", f"{MODS}/WargCreature.utoc", f"{MODS}/L_Cehan_Map.ucas",
             "OblivionRemastered/Content/Dev/ObvData/Data/O.esp"]
    assert bp.to_sets(delta) == sorted(
        [f"{MODS}/{n}{e}" for n in ("OOO_Creatures_P", "OOO_Maps_P") for e in bp.PAK_EXTS]
        + ["OblivionRemastered/Content/Dev/ObvData/Data/O.esp"])
