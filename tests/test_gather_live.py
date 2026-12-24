"""gather_live.py ship-list sources and default tag."""
import importlib.util
import json
import os
from pathlib import Path

import pytest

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


SHE = "SeducerCreature"
BIKINI = "SeducerCreature_Bikini_P"
BIKINI_OPT = "beta1_optional/SeducerBikini/Content/Paks/~mods/OOO_SeducerBikini_2_P"
MODS = "Content/Paks/~mods"
EXTS = (".pak", ".ucas", ".utoc")


def _with_option(paks, readiness="ready_for_release"):
    return {"schema": 1, "creatures": [
        {"id": "x", "readiness": readiness, "facts": {"paks": paks, "esps": []}}]}


def _shiplist(tmp_path, paks, **kw):
    missing = tmp_path / "missing"
    return gather_live.build_shiplist(missing, missing, missing,
                                      _write(tmp_path, _with_option(paks, **kw)))


def test_optional_pak_goes_to_its_options_folder_not_to_mods(tmp_path):
    shiplist, prov = _shiplist(tmp_path, [{"name": SHE}, {"name": BIKINI, "optional": True}])
    assert set(shiplist) == {f"{MODS}/{SHE}{e}" for e in EXTS} | {f"{BIKINI_OPT}{e}" for e in EXTS}
    assert prov["creature"] == {SHE} and prov["optional"] == {BIKINI}


def test_mapped_optional_pak_never_goes_to_mods_when_the_tracker_lost_the_flag(tmp_path):
    shiplist, _ = _shiplist(tmp_path, [{"name": SHE}, {"name": BIKINI}])
    assert not [r for r in shiplist if r.startswith(f"{MODS}/{BIKINI}")]
    assert f"{BIKINI_OPT}.ucas" in shiplist


def test_optional_pak_without_a_release_name_stops(tmp_path):
    with pytest.raises(SystemExit, match="GolemHats_P.*OPTIONAL_PAKS"):
        _shiplist(tmp_path, [{"name": "GolemHats_P", "optional": True}])


def test_optional_pak_of_an_unready_creature_does_not_ship_or_stop(tmp_path):
    shiplist, _ = _shiplist(tmp_path, [{"name": "GolemHats_P", "optional": True}], readiness="planning")
    assert shiplist == {}


def test_no_rule_matches_by_the_creature_name_alone(tmp_path):
    """The NPC version of the Seducer is not built: only the exact mapped name is an option."""
    shiplist, prov = _shiplist(tmp_path, [{"name": "SeducerNPCItems"}])
    assert prov["optional"] == set()
    assert set(shiplist) == {f"{MODS}/SeducerNPCItems{e}" for e in EXTS}


@pytest.fixture
def trees(tmp_path, monkeypatch):
    """Empty release and game trees, and a writer for files in them."""
    release, game = tmp_path / "release", tmp_path / "game"
    release.mkdir()
    game.mkdir()
    monkeypatch.setattr(gather_live, "RELEASE_ROOT", release)

    def put(root, rel, text, age=0):
        p = root / rel
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_text(text, encoding="utf-8")
        os.utime(p, (1_800_000_000 - age, 1_800_000_000 - age))
        return p
    return release, game, put


def test_optional_pak_is_copied_from_its_installed_name(tmp_path, trees):
    release, game, put = trees
    for e in EXTS:
        put(game, f"{MODS}/{BIKINI}{e}", f"new{e}")
    put(release, f"{BIKINI_OPT}.ucas", "old", age=60)
    shiplist, _ = _shiplist(tmp_path, [{"name": BIKINI, "optional": True}])

    _, counts = gather_live.gather(game, apply=True, shiplist=shiplist)

    assert (counts["added"], counts["updated"]) == (2, 1)
    got = {p.relative_to(release).as_posix(): p.read_text(encoding="utf-8")
           for p in release.rglob("*") if p.is_file()}
    assert got == {f"{BIKINI_OPT}{e}": f"new{e}" for e in EXTS}


NOSED = "Content/Dev/ObvData/Data/OptionalPatches/OOO_NoSeducers.esp"
NOSED_LIVE = "Content/Dev/ObvData/Data/OOO_NoSeducers.esp"


def test_optional_plugin_that_does_not_exist_yet_is_silent(trees):
    _, game, _ = trees
    entries, counts = gather_live.gather(game, apply=False, shiplist={})
    assert entries == [] and not any(counts.values())


def test_new_optional_plugin_is_reported_but_not_copied(trees):
    """An installed plugin can be a test version, so a plain --apply leaves it out."""
    release, game, put = trees
    put(game, NOSED_LIVE, "test version")
    for only in (None, ["*.esp"]):
        entries, counts = gather_live.gather(game, apply=True, shiplist={}, only=only)
        assert [(e["rel"], e["state"]) for e in entries] == [(NOSED, "not-staged")]
        assert counts["not-staged"] == 1 and counts["added"] == 0
    assert not (release / NOSED).exists()


def test_new_optional_plugin_is_staged_when_named(trees):
    release, game, put = trees
    put(game, NOSED_LIVE, "final")
    _, counts = gather_live.gather(game, apply=True, shiplist={}, only=["ooo_noseducers.esp"])
    assert counts["added"] == 1 and counts["not-staged"] == 0
    assert (release / NOSED).read_text(encoding="utf-8") == "final"


def test_staged_optional_plugin_is_refreshed_like_the_others(trees):
    release, game, put = trees
    put(release, NOSED, "final 1", age=60)
    put(game, NOSED_LIVE, "final 2")
    _, counts = gather_live.gather(game, apply=True, shiplist={})
    assert counts["updated"] == 1 and (release / NOSED).read_text(encoding="utf-8") == "final 2"


def test_report_names_the_options_only_when_there_are_any(trees, capsys):
    _, game, put = trees
    prov = {k: set() for k in ("item", "map", "exterior", "creature", "optional")}

    def report(provenance):
        entries, counts = gather_live.gather(game, apply=False, shiplist={})
        gather_live.print_report(entries, counts, False, provenance, [])
        return capsys.readouterr().out
    out = report(prov)
    assert "optional" not in out and "not-staged" not in out
    put(game, NOSED_LIVE, "x")
    out = report({**prov, "optional": {BIKINI}})
    assert "1 optional paks" in out and "--only OOO_NoSeducers.esp" in out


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
