"""release/: every JSON file we ship parses with a strict JSON reader.

MagicLoader accepts a raw tab inside a string, so the game does not show the fault. Other readers
stop at it: JSON editors and validators, and RAX, which skips the whole file without a message.
"""
import json
from pathlib import Path

import pytest

RELEASE = Path(__file__).resolve().parent.parent / "release"
FILES = sorted(p for p in RELEASE.rglob("*.json")
               if not any(part.endswith(".records") for part in p.relative_to(RELEASE).parts))


def _text(path):
    raw = path.read_bytes()
    try:
        return raw.decode("utf-8-sig")
    except UnicodeDecodeError:  # the BOOK and CREA string files hold some cp1252 characters
        return raw.decode("cp1252")


def test_release_has_json_files():
    assert FILES


@pytest.mark.parametrize("path", FILES, ids=lambda p: p.relative_to(RELEASE).as_posix())
def test_json_is_strictly_valid(path):
    try:
        json.loads(_text(path))
    except json.JSONDecodeError as e:
        pytest.fail(f"{path.name}: {e}")
