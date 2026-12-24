"""release.py: the archive holds the merged pak sets, never the loose containers."""
import importlib.util
import json
import sys
from pathlib import Path

import pytest

SCRIPTS = Path(__file__).resolve().parent.parent / "scripts"
sys.path.insert(0, str(SCRIPTS))


def _load(name):
    spec = importlib.util.spec_from_file_location(name, SCRIPTS / f"{name}.py")
    mod = importlib.util.module_from_spec(spec)
    sys.modules[name] = mod
    spec.loader.exec_module(mod)
    return mod


bp = _load("build_pakset")
release = _load("release")
fetch = _load("fetch_binary")
MODS = "OblivionRemastered/Content/Paks/~mods"


@pytest.fixture
def seven(monkeypatch):
    calls = []

    def run(cmd, **kw):
        calls.append((cmd, kw))
        Path(cmd[-2]).write_bytes(b"7z")
        return type("R", (), {"returncode": 0, "stdout": "", "stderr": ""})()
    monkeypatch.setattr(release.shutil, "which", lambda n: "7z")
    monkeypatch.setattr(release.subprocess, "run", run)
    return calls


@pytest.fixture
def staged(monkeypatch, tmp_path):
    monkeypatch.setattr(release, "DIST_DIR", tmp_path / "dist")
    monkeypatch.setattr(bp, "WORK", tmp_path / "pakset")
    monkeypatch.setattr(bp, "stage_install", lambda dest: dest.mkdir(parents=True) or 5)
    return tmp_path


def test_full_archive_packs_the_install_tree(staged, seven):
    out = release.step_package("beta1", dry=False)
    cmd, _ = seven[0]
    assert cmd[-1] == f"{(staged / 'pakset/install').as_posix()}/*"
    assert out == staged / "dist/beta1.7z"


def test_patch_archive_lists_whole_sets(staged, seven):
    release.step_package("beta1.1", dry=False, only=[f"{MODS}/WargCreature.ucas"])
    cmd, kw = seven[0]
    assert kw["cwd"] == staged / "pakset/install"
    names = (staged / "dist/beta1.1.filelist.txt").read_text(encoding="utf-8").split("\n")
    assert names[:3] == [f"{MODS}/OOO_Creatures_P{e}" for e in (".pak", ".ucas", ".utoc")]


OPTION = "OblivionRemastered/beta1_optional/SeducerBikini/Content/Paks/~mods/OOO_SeducerBikini_2_P"


def test_patch_archive_keeps_an_optional_pak_at_its_place(staged, seven):
    release.step_package("beta1.1", dry=False, only=[f"{OPTION}.ucas"])
    names = (staged / "dist/beta1.1.filelist.txt").read_text(encoding="utf-8").split()
    assert f"{OPTION}.ucas" in names and not [n for n in names if n.startswith(MODS)]


def test_notes_summary_does_not_count_an_optional_pak_as_a_map_asset():
    added = [f"{OPTION}.ucas", f"{MODS}/SeranLandscape_P.ucas"]
    text = release.render_summary_section(added, [], [], None, [], None)
    assert "Map assets added (1):** SeranLandscape_P" in text and "Bikini" not in text


def test_fetch_binary_finds_an_optional_pak_in_the_archive_itself(monkeypatch, tmp_path):
    monkeypatch.setattr(fetch, "PAKSETS_DIR", tmp_path)
    (tmp_path / "beta1.json").write_text(json.dumps(
        {"OOO_Creatures_P": {"inputs": ["SeducerCreature"], "outputs": {}}}), encoding="utf-8")
    assert fetch.merged_into(f"{OPTION}.ucas", "beta1") is None


def test_stale_sets_stop_the_release(monkeypatch):
    monkeypatch.setattr(bp, "problems", lambda: ["OOO_Maps_P: not built"])
    with pytest.raises(SystemExit, match="OOO_Maps_P: not built"):
        release.step_check_paksets()


def test_pakset_record_and_notes(monkeypatch, tmp_path):
    monkeypatch.setattr(release, "MANIFEST_DIR", tmp_path)
    monkeypatch.setattr(bp, "WORK", tmp_path / "pakset")
    monkeypatch.setattr(bp, "old_pak_files", lambda: ["ValenItems.pak"])
    for name in bp.GROUPS:
        (tmp_path / "pakset" / name).mkdir(parents=True)
        (tmp_path / "pakset" / name / "report.json").write_text(json.dumps({
            "inputs": ["ValenItems"], "outputs": {f"{name}.ucas": {"bytes": 2 ** 20, "sha256": "ab"}}}),
            encoding="utf-8")
    sets = release.step_record_paksets("beta1", dry=False)
    assert json.loads((tmp_path / "paksets/beta1.json").read_text(encoding="utf-8")) == sets
    text = release.render_paksets_section(sets)
    assert "OOO_Maps_P" in text and "ValenItems.pak" in text


def test_fetch_binary_explains_a_merged_container(monkeypatch, tmp_path, capsys):
    monkeypatch.setattr(fetch, "PAKSETS_DIR", tmp_path)
    (tmp_path / "beta1.json").write_text(json.dumps(
        {"OOO_Items_P": {"inputs": ["ValenItems"], "outputs": {}}}), encoding="utf-8")
    assert fetch.merged_into(f"{MODS}/ValenItems.ucas", "beta1") == "OOO_Items_P"
    assert fetch.merged_into(f"{MODS}/ValenItems.ucas", "alpha93") is None
    assert fetch.merged_into("OblivionRemastered/x.esp", "beta1") is None
