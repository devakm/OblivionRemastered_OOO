"""gather_live.py ship-list sources and default tag."""
import importlib.util
import json
from pathlib import Path

_SPEC = importlib.util.spec_from_file_location(
    "gather_live", Path(__file__).resolve().parent.parent / "scripts" / "gather_live.py")
gather_live = importlib.util.module_from_spec(_SPEC)
_SPEC.loader.exec_module(gather_live)


def _creature(cid, readiness, paks):
    return {"id": cid, "readiness": readiness,
            "facts": {"paks": [{"name": p} for p in paks], "esps": []}}


TRACKER = {"schema": 1, "creatures": [
    _creature("snowleopard", "ready_for_release", ["SnowLeopardCreature"]),
    _creature("golems", "released", ["GolemCreatures"]),
    _creature("seducer", "planning", []),
    _creature("wip", "in_progress", ["WipCreature"]),
    _creature("old", "parked", ["ParkedCreature"]),
]}


def _write(tmp_path, data, name="creature-tracker.json"):
    p = tmp_path / name
    p.write_text(json.dumps(data), encoding="utf-8")
    return p


def test_creature_stems_take_ready_and_released(tmp_path):
    stems = gather_live.parse_creature_pak_stems(_write(tmp_path, TRACKER))
    assert stems == {"SnowLeopardCreature", "GolemCreatures"}


def test_creature_tracker_missing_gives_empty(tmp_path, capsys):
    assert gather_live.parse_creature_pak_stems(tmp_path / "nope.json") == set()
    assert "creature tracker not found" in capsys.readouterr().err


def test_creature_tracker_wrong_schema_refused(tmp_path):
    p = _write(tmp_path, {"schema": 2, "creatures": TRACKER["creatures"]})
    try:
        gather_live.parse_creature_pak_stems(p)
    except SystemExit as e:
        assert "schema" in str(e)
    else:
        raise AssertionError("schema 2 was accepted")


def test_build_shiplist_includes_creature_triplets(tmp_path):
    missing = tmp_path / "missing"
    shiplist, prov = gather_live.build_shiplist(
        missing, missing, missing, _write(tmp_path, TRACKER))
    assert prov["creature"] == {"SnowLeopardCreature", "GolemCreatures"}
    for ext in (".pak", ".ucas", ".utoc"):
        assert shiplist[f"Content/Paks/~mods/SnowLeopardCreature{ext}"] == "SnowLeopardCreature"
    assert not any("WipCreature" in k for k in shiplist)


def test_stale_creature_tracker_recomputed_from_main(tmp_path, monkeypatch, capsys):
    """A tracker generated on a SpawnClone branch behind main lacks main's newer
    creatures; the gather then takes SpawnClone's own collector on main's registry."""
    monkeypatch.setattr(gather_live, "_spawnclone_main_registry_ids",
                        lambda root: {"snowleopard", "golems", "seducer", "wip", "old", "leopard"})
    fresh = {"schema": 1, "creatures": TRACKER["creatures"] + [
        _creature("leopard", "ready_for_release", ["LeopardCreature"])]}
    monkeypatch.setattr(gather_live, "_spawnclone_collect_main", lambda root: fresh)
    stems = gather_live.parse_creature_pak_stems(_write(tmp_path, TRACKER))
    assert stems == {"SnowLeopardCreature", "GolemCreatures", "LeopardCreature"}
    assert "leopard" in capsys.readouterr().err


def test_current_creature_tracker_used_as_is(tmp_path, monkeypatch):
    monkeypatch.setattr(gather_live, "_spawnclone_main_registry_ids",
                        lambda root: {"snowleopard", "golems"})

    def boom(root):
        raise AssertionError("recomputed a current tracker")
    monkeypatch.setattr(gather_live, "_spawnclone_collect_main", boom)
    stems = gather_live.parse_creature_pak_stems(_write(tmp_path, TRACKER))
    assert stems == {"SnowLeopardCreature", "GolemCreatures"}


def test_stale_creature_tracker_falls_back_when_collect_fails(tmp_path, monkeypatch, capsys):
    monkeypatch.setattr(gather_live, "_spawnclone_main_registry_ids",
                        lambda root: {"snowleopard", "golems", "leopard"})

    def fail(root):
        raise RuntimeError("no collector")
    monkeypatch.setattr(gather_live, "_spawnclone_collect_main", fail)
    stems = gather_live.parse_creature_pak_stems(_write(tmp_path, TRACKER))
    assert stems == {"SnowLeopardCreature", "GolemCreatures"}
    assert "no collector" in capsys.readouterr().err


CAMPS = {"_comment": "x", "WestKvatch": {"paint": {}}, "Marlek": {"landscape_ops": []},
         "Vyka": {"add_refs": []}}


def test_camp_landscape_stems_take_painted_camps(tmp_path):
    p = _write(tmp_path, CAMPS, "camps.json")
    assert gather_live.parse_camp_landscape_stems(p) == {
        "WestKvatchLandscape_P", "MarlekLandscape_P"}


def test_navmesh_stem_read_from_build_script(tmp_path):
    p = tmp_path / "build_exterior_navmesh.py"
    p.write_text('    nm = sys.argv[sys.argv.index("--name") + 1] if "--name" in sys.argv '
                 'else "OOOExteriorNavmesh_P"\n', encoding="utf-8")
    assert gather_live.parse_navmesh_stems(p) == {"OOOExteriorNavmesh_P"}


def test_navmesh_stem_missing_name_warns(tmp_path, capsys):
    p = tmp_path / "build_exterior_navmesh.py"
    p.write_text("print('no name here')\n", encoding="utf-8")
    assert gather_live.parse_navmesh_stems(p) == set()
    assert "navmesh" in capsys.readouterr().err


def test_build_shiplist_includes_map_landscape_and_navmesh(tmp_path):
    missing = tmp_path / "missing"
    nav = tmp_path / "build_exterior_navmesh.py"
    nav.write_text('x = a if "--name" in sys.argv else "OOOExteriorNavmesh_P"\n',
                   encoding="utf-8")
    shiplist, prov = gather_live.build_shiplist(
        missing, missing, missing, missing,
        camps_config=_write(tmp_path, CAMPS, "camps.json"), navmesh_script=nav)
    assert prov["landscape"] == {"WestKvatchLandscape_P", "MarlekLandscape_P"}
    assert prov["navmesh"] == {"OOOExteriorNavmesh_P"}
    assert shiplist["Content/Paks/~mods/OOOExteriorNavmesh_P.utoc"] == "OOOExteriorNavmesh_P"


EXTRA_PAKS = {
    "_comment": "paks no other MapClone source names",
    "_rule": "status ready only after the user confirmed the pak in game",
    "ArcticCamp1Landscape_P": {"status": "ready", "build": "python build_height.py arctic1"},
    "OOO_CampAssets": {"status": "ready", "build": "python pack_assets.py"},
    "SnowRoofTest_P": {"status": "testing"},
    "_not_shipped": {"ArcticWolvesNavmesh_P": "Do not ship."},
}


def test_extra_pak_stems_take_ready_entries_only(tmp_path):
    p = _write(tmp_path, EXTRA_PAKS, "extra.json")
    assert gather_live.parse_extra_pak_stems(p) == {
        "ArcticCamp1Landscape_P", "OOO_CampAssets"}


def test_extra_pak_stems_missing_file_warns(tmp_path, capsys):
    assert gather_live.parse_extra_pak_stems(tmp_path / "missing.json") == set()
    assert "extra paks" in capsys.readouterr().err


def test_build_shiplist_includes_extra_paks(tmp_path):
    missing = tmp_path / "missing"
    shiplist, prov = gather_live.build_shiplist(
        missing, missing, missing, missing,
        extra_paks=_write(tmp_path, EXTRA_PAKS, "extra.json"))
    assert prov["extra"] == {"ArcticCamp1Landscape_P", "OOO_CampAssets"}
    assert shiplist["Content/Paks/~mods/OOO_CampAssets.ucas"] == "OOO_CampAssets"
    assert "Content/Paks/~mods/SnowRoofTest_P.pak" not in shiplist


RAX_OPT = "alpha92_test_optional/Binaries/Win64/ue4ss/Mods/RAX/equipwatch.json"
RAX_LIVE = "Binaries/Win64/ue4ss/Mods/RAX/equipwatch.json"


def test_options_folder_file_sourced_from_install_path(tmp_path):
    from pathlib import PurePosixPath
    src = gather_live.source_for(PurePosixPath(RAX_OPT), tmp_path)
    assert src == tmp_path / Path(RAX_LIVE)


def test_options_rax_config_refreshed_but_never_put_in_default_tree(tmp_path, monkeypatch):
    """RAX debug settings ride in the options folder: gather refreshes that copy from
    the live install and never adds one to the default install tree."""
    import os
    release, game = tmp_path / "release", tmp_path / "game"
    (release / RAX_OPT).parent.mkdir(parents=True)
    (release / RAX_OPT).write_text('{"enabled": false}', encoding="utf-8")
    (game / RAX_LIVE).parent.mkdir(parents=True)
    (game / RAX_LIVE).write_text('{"enabled": true}', encoding="utf-8")
    old = (release / RAX_OPT).stat().st_mtime
    os.utime(game / RAX_LIVE, (old + 60, old + 60))
    monkeypatch.setattr(gather_live, "RELEASE_ROOT", release)

    entries, counts = gather_live.gather(game, apply=True, shiplist={})

    assert counts["updated"] == 1 and entries[0]["rel"] == RAX_OPT
    assert (release / RAX_OPT).read_text(encoding="utf-8") == '{"enabled": true}'
    assert not (release / RAX_LIVE).exists()


def test_next_tag_follows_newest_series():
    assert gather_live.next_tag(["alpha92", "alpha92.1", "alpha93", "alpha32nex"]) == "alpha94"
    assert gather_live.next_tag(["alpha93", "beta1"]) == "beta2"
    assert gather_live.next_tag(["alpha93", "beta1", "beta2", "beta1.1"]) == "beta3"
