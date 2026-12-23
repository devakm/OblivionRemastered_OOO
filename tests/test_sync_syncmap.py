"""sync_syncmap.py release exclusions: rows the release ships commented out."""
import importlib.util
import sys
from pathlib import Path

_SPEC = importlib.util.spec_from_file_location(
    "sync_syncmap", Path(__file__).resolve().parent.parent / "scripts" / "sync_syncmap.py")
sync_syncmap = importlib.util.module_from_spec(_SPEC)
sys.modules["sync_syncmap"] = sync_syncmap   # dataclasses look their module up here
_SPEC.loader.exec_module(sync_syncmap)

SOURCE = (
    "; EditorID: DaedraSeducer | Name: Seducer\r\n"
    "00126A=/Game/Forms/actors/creature/CreatureSeducer.CreatureSeducer\r\n"
    "\r\n"
    "; EditorID: HeavenFuryBootsGold\r\n"
    ";0098F3=/Game/Forms/items/armor/NDArmorLightBoots5.NDArmorLightBoots5\r\n"
    "0098F3=/Game/Forms/items/armor/DEAHeavyBootsOrder6.DEAHeavyBootsOrder6\r\n"
    "\r\n"
    "001202=/Game/Forms/items/armor/WornDwemerBoots.WornDwemerBoots\r\n"
)


def test_read_excludes_skips_comments_and_blanks(tmp_path):
    p = tmp_path / "ex.txt"
    p.write_text("# Seducer: not released\n00126a   # DaedraSeducer\n\n014789\n", encoding="utf-8")
    assert sync_syncmap.read_excludes(p) == {"00126A", "014789"}


def test_read_excludes_missing_file_is_empty(tmp_path):
    assert sync_syncmap.read_excludes(tmp_path / "none.txt") == set()


def test_apply_excludes_comments_only_listed_active_rows():
    out, hit = sync_syncmap.apply_excludes(SOURCE, {"00126A", "ABCDEF"})
    lines = out.splitlines(keepends=True)
    assert lines[1] == ";00126A=/Game/Forms/actors/creature/CreatureSeducer.CreatureSeducer\r\n"
    assert lines[7] == SOURCE.splitlines(keepends=True)[7]
    assert hit == {"00126A"}
    assert len(lines) == len(SOURCE.splitlines(keepends=True))


def _setup(tmp_path, excludes):
    src = tmp_path / "source.ini"
    src.write_bytes(SOURCE.encode("utf-8"))
    ex = tmp_path / "ex.txt"
    ex.write_text("\n".join(excludes), encoding="utf-8")
    return src, ex, tmp_path / "release"


def test_sync_then_swap_has_no_drift_and_keeps_rows_commented(tmp_path):
    src, ex, target = _setup(tmp_path, ["00126A"])
    assert sync_syncmap.cmd_sync_content(src, target, ex) == 0
    assert sync_syncmap.cmd_apply_swap(target) == 0
    assert sync_syncmap.cmd_diff_check(src, target, ex) == 0
    for rel in (sync_syncmap.REL_DELUXE, sync_syncmap.REL_DEFAULT):
        text = (target / rel).read_text(encoding="utf-8")
        assert ";00126A=" in text and "\n00126A=" not in text
    assert "0098F3=/Game/Forms/items/armor/NDArmorLightBoots5" in \
        (target / sync_syncmap.REL_DEFAULT).read_text(encoding="utf-8").replace(";0098F3=/Game/Forms/items/armor/NDArmorLightBoots5", "")


def test_drift_when_release_copy_still_has_excluded_row_active(tmp_path):
    src, ex, target = _setup(tmp_path, [])
    sync_syncmap.cmd_sync_content(src, target, ex)
    sync_syncmap.cmd_apply_swap(target)
    ex.write_text("00126A", encoding="utf-8")
    assert sync_syncmap.cmd_diff_check(src, target, ex) == 1


def test_no_diff_fix_advice_left():
    text = Path(sync_syncmap.__file__).read_text(encoding="utf-8")
    assert "diff-fix" not in text
