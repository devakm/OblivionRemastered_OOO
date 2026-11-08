"""The hub reads SpawnClone's Creature Tracker JSON; it never regenerates it."""
import json
from datetime import datetime

from program.collect import creatures

DATA = {"schema": 1, "generated_at": "2026-11-05T12:00:00",
        "stage_counts": {"accepted": 1, "recon": 1},
        "readiness_counts": {"ready_for_release": 1, "planning": 1},
        "creatures": [
            {"id": "snowleopard", "name": "Snow Leopard", "stage": "accepted", "status": "ok",
             "readiness": "ready_for_release", "flags": [], "merged": True, "in_release": False},
            {"id": "seducer", "name": "Seducer", "stage": "recon", "status": "recon",
             "readiness": "planning", "flags": ["x"], "merged": False, "in_release": False}]}


def _write(tmp_path, data):
    p = tmp_path / "t.json"
    p.write_text(json.dumps(data), encoding="utf-8")
    return p


def test_reads_rows_and_age(tmp_path):
    env = creatures.collect(_write(tmp_path, DATA), now=datetime(2026, 11, 7, 12))
    assert env["ok"]
    d = env["data"]
    assert d["age_days"] == 2.0
    assert [c["id"] for c in d["creatures"]] == ["snowleopard", "seducer"]
    assert d["creatures"][1]["flags"] == ["x"]


def test_missing_file_says_how_to_regenerate(tmp_path):
    env = creatures.collect(tmp_path / "none.json")
    assert not env["ok"] and "gen_creature_tracker" in env["error"]


def test_schema_mismatch_fails_loudly(tmp_path):
    env = creatures.collect(_write(tmp_path, {**DATA, "schema": 2}))
    assert not env["ok"] and "schema" in env["error"]
