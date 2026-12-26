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
OPT = "OblivionRemastered/alpha92_test_optional"
BEGONE = f"{OPT}/Binaries/Win64/ue4ss/Mods/Begone/Scripts/main.lua"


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
    monkeypatch.setattr(bp, "stage_install", lambda dest, tools: (dest.mkdir(parents=True), tools.mkdir(parents=True), 5)[-1])
    return tmp_path


def test_full_archive_packs_the_install_tree(staged, seven):
    out = release.step_package("beta1", dry=False)
    cmd, _ = seven[0]
    assert cmd[-1] == f"{(staged / 'pakset/install').as_posix()}/*"
    assert out[0] == staged / "dist/beta1.7z"


def test_the_test_mods_get_an_archive_of_their_own(staged, seven):
    out = release.step_package("beta1.1", dry=False)
    assert out == [staged / "dist/beta1.1.7z", staged / "dist/beta1.1_debugging_tools.7z"]
    assert seven[1][0][-1] == f"{(staged / 'pakset/debugging_tools').as_posix()}/*"


def test_install_tree_holds_no_test_mod(monkeypatch, tmp_path):
    """Mod Organizer 2 installs every ue4ss/Mods folder it finds in an archive (beta1, Begone)."""
    rel = tmp_path / "release"
    rax = "OblivionRemastered/Binaries/Win64/ue4ss/Mods/RAX/enabled.txt"
    settings = f"{OPT}/logging/light/Mods/RAX/spawnlog.json"
    for f in (rax, BEGONE, settings):
        (rel / f).parent.mkdir(parents=True)
        (rel / f).write_text("x", encoding="utf-8")
    monkeypatch.setattr(bp, "RELEASE", rel)
    monkeypatch.setattr(bp, "GROUPS", {})
    monkeypatch.setattr(bp, "problems", lambda: [])
    monkeypatch.setattr(bp, "old_pak_files", lambda: [])
    main, tools = tmp_path / "install", tmp_path / "tools"
    bp.stage_install(main, tools)

    def tree(d):
        return sorted(p.relative_to(d).as_posix() for p in d.rglob("*") if p.is_file())
    assert tree(main) == [rax, bp.OLD_PAKS]
    assert tree(tools) == sorted([BEGONE, settings])


def test_patch_keeps_the_test_mods_out_of_the_main_archive(staged, seven):
    out = release.step_package("beta1.2", dry=False, only=["OblivionRemastered/a.ini", BEGONE])
    assert (staged / "dist/beta1.2.filelist.txt").read_text(encoding="utf-8") == "OblivionRemastered/a.ini\n"
    assert out[1:] == [staged / "dist/beta1.2_debugging_tools.7z"]


def test_patch_without_a_test_mod_change_has_one_archive(staged, seven):
    assert len(release.step_package("beta1.2", dry=False, only=["OblivionRemastered/a.ini"])) == 1


def test_publish_attaches_every_archive(capsys):
    release.step_publish("beta1.1", True, False, [Path("a.7z"), Path("b.7z")], Path("n.md"), for_real=False)
    assert "gh release create beta1.1 a.7z b.7z --title beta1.1" in capsys.readouterr().out


def test_patch_archive_lists_whole_sets(staged, seven):
    release.step_package("beta1.1", dry=False, only=[f"{MODS}/WargCreature.ucas"])
    cmd, kw = seven[0]
    assert kw["cwd"] == staged / "pakset/install"
    names = (staged / "dist/beta1.1.filelist.txt").read_text(encoding="utf-8").split("\n")
    assert names[:3] == [f"{MODS}/OOO_Creatures_P{e}" for e in (".pak", ".ucas", ".utoc")]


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
