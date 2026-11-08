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


def test_next_tag_follows_newest_series():
    assert gather_live.next_tag(["alpha92", "alpha92.1", "alpha93", "alpha32nex"]) == "alpha94"
    assert gather_live.next_tag(["alpha93", "beta1"]) == "beta2"
    assert gather_live.next_tag(["alpha93", "beta1", "beta2", "beta1.1"]) == "beta3"
