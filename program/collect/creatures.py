"""SpawnClone's Creature Tracker, read from its JSON (schema 1).

SpawnClone owns the data: tools/gen_creature_tracker.py writes
work/pub/creature-tracker.json in its main checkout from docs/creatures.toml
plus measured facts. The hub never runs that generator; it shows the JSON's
age and prints the command instead.
"""
import json
from datetime import datetime
from pathlib import Path

from . import envelope

SC = Path(r"X:\dev\OblivionRemastered_SpawnClone")
TRACKER_JSON = SC / "work/pub/creature-tracker.json"
TRACKER_HTML = SC / "work/pub/creature-tracker.html"
REGEN = "python tools/gen_creature_tracker.py   (in OblivionRemastered_SpawnClone)"
SCHEMA = 1


def summarize(data: dict, now: datetime | None = None) -> dict:
    now = now or datetime.now()
    try:
        age = round((now - datetime.fromisoformat(data["generated_at"])).total_seconds() / 86400, 1)
    except (KeyError, ValueError):
        age = None
    rows = [{"id": c["id"], "name": c["name"], "stage": c["stage"], "status": c.get("status", ""),
             "readiness": c.get("readiness", ""), "ruling_date": c.get("ruling_date", ""),
             "next": c.get("next", ""), "flags": c.get("flags", []),
             "merged": c.get("merged"), "in_release": c.get("in_release")}
            for c in data.get("creatures", [])]
    return {"age_days": age, "generated_at": data.get("generated_at"),
            "stage_counts": data.get("stage_counts", {}),
            "readiness_counts": data.get("readiness_counts", {}),
            "creatures": rows, "url": TRACKER_HTML.as_uri(), "regen": REGEN}


def collect(path: Path = TRACKER_JSON, now: datetime | None = None) -> dict:
    if not path.exists():
        return envelope(None, source="creatures.collect", ok=False,
                        error=f"{path} not found -- run: {REGEN}")
    try:
        data = json.loads(path.read_text(encoding="utf-8"))
    except (OSError, ValueError) as exc:
        return envelope(None, source="creatures.collect", ok=False, error=str(exc))
    if data.get("schema") != SCHEMA:
        return envelope(None, source="creatures.collect", ok=False,
                        error=f"creature tracker schema {data.get('schema')!r}, hub reads {SCHEMA}")
    return envelope(summarize(data, now), source="creatures.collect")
