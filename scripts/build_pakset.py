#!/usr/bin/env python3
"""build_pakset.py -- merge the release's ~mods IoStore containers into one pak set.

beta1 onward installs OOO as one pak triplet (default name ``OOO_P``) instead of
one triplet per item set, creature, dungeon map and camp. ``release/`` keeps the
loose containers (gather_live.py refreshes them one by one from the live
install); this script packs them into one set at build time.

Method: raw chunks, one rebuilt container header. Every chunk (package export
data, bulk data) is copied byte for byte; only the ContainerHeader chunk -- the
package list and each package's imports -- is written new, as the union of the
input headers. Nothing is converted, so nothing can change in conversion.

  Rejected (2026-12-05 test): ``retoc to-legacy`` -> ``to-zen``. It dropped all
  768 bulk-data chunks and rewrote the imports of 1,212 packages (to-legacy can
  only name an imported base-game package when the base game's container is in
  its input). ``retoc pack-raw`` alone copies each input's own header chunk
  instead of merging them.

Pipeline (under ``work/pakset/<name>/``):

  1. unpack   ``retoc unpack-raw`` each ~mods container into ``raw/<stem>/``
  2. merge    hard-link every non-header chunk into ``merged/chunks/``, union the
              chunk-path manifests, write the merged ContainerHeader chunk
  3. pack     ``retoc pack-raw merged/ out/<name>.utoc``; copy the .pak stub
  4. gates    (a) chunk IDs and types: every input chunk present, no extras
              (also catches a truncated pack, ItemClone key-learning #54);
              (b) content hash of every chunk (``retoc list --hash``) equal;
              (c) package-store entry of every package (``retoc list --store``) equal;
              (d) ``retoc unpack`` of the merged set equals the union of the
                  inputs' unpacks, file for file, byte for byte (skip: --quick).

Priority: the name must end in ``_P``. The camp and landscape paks replace
vanilla cells, and only a ``_P`` pak outranks the base game (knowledge OB-24).

Header format handled: signature ``IoCn``, version 3 (NoExportInfo, UE 5.3),
no optional segments, empty name map, no localized packages or redirects (an
all-zero tail of 24 or 32 bytes). Any other input header stops the build.

Output stops at ``work/`` (or ``--out``). Nothing is written to the game install.

Usage:
  py -3 scripts/build_pakset.py                 # full build + all gates
  py -3 scripts/build_pakset.py --quick         # skip gate (d)
  py -3 scripts/build_pakset.py --gates-only    # re-run the gates on an existing build
"""
from __future__ import annotations

import argparse
import filecmp
import hashlib
import json
import os
import re
import shutil
import struct
import subprocess
import sys
import time
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")

REPO_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(REPO_ROOT / "scripts"))
import gather_live  # noqa: E402  (MODS_DIR)

MODS = REPO_ROOT / "release" / "OblivionRemastered" / Path(gather_live.MODS_DIR)
RETOC = Path(r"X:\mod-tools\retoc\retoc.exe")
HEADER_TYPE = "ContainerHeader"
PAK_EXTS = (".utoc", ".ucas", ".pak")
HEADER_SIG = 0x496F436E           # "IoCn"
HEADER_VERSION = 3                 # EIoContainerHeaderVersion::NoExportInfo
# Empty optional segments, name map, localized packages, redirects. retoc builds
# write this all-zero tail as 24 or 32 bytes (131 beta1 inputs: 67 and 64; both
# load in game). The merged header writes the longer form: the engine reads the
# header from the front, and every field in the tail is a zero count.
HEADER_TAIL = bytes(32)
HEADER_TAILS_OK = (bytes(24), bytes(32))
ENTRY_SIZE = 16                    # 2 x (int32 count, uint32 offset-from-field)
LIST_RE = re.compile(r"^(\S+)\s+([0-9a-f]{24})\s+(\S+)\s*(.*)$")


# ---------------------------------------------------------------- retoc helpers

def retoc(args: list, log: Path | None = None) -> str:
    r = subprocess.run([str(RETOC)] + [str(a) for a in args], capture_output=True,
                       text=True, encoding="utf-8", errors="replace")
    if log:
        log.write_text(r.stdout + "\n--- stderr ---\n" + r.stderr, encoding="utf-8")
    if r.returncode != 0:
        sys.exit(f"FAILED: retoc {args[0]} {args[1] if len(args) > 1 else ''}\n{r.stderr[-2000:]}")
    return r.stdout


def list_chunks(utoc: Path, flag: str | None = None) -> dict[str, tuple[str, str]]:
    """chunk id -> (type, extra) from ``retoc list [--hash|--store]``.

    plain:   <container> <id> <type>
    --hash:  <container> <id> <hash> <type>      (hash comes BEFORE the type)
    --store: <container> <id> <type> "<entry>"
    """
    out: dict[str, tuple[str, str]] = {}
    for line in retoc(["list", utoc] + ([flag] if flag else [])).splitlines():
        m = LIST_RE.match(line)
        if not m:
            continue
        if flag == "--hash":
            out[m.group(2)] = (m.group(4).strip(), m.group(3))
        else:
            out[m.group(2)] = (m.group(3), m.group(4).strip())
    return out


# ------------------------------------------------------------ container header

def parse_header(data: bytes, where: str) -> tuple[bytes, list[bytes], list[tuple[list[bytes], list[bytes]]]]:
    """-> (container id bytes, package ids, [(imported package ids, shader map hashes)])."""
    sig, ver = struct.unpack_from("<II", data, 0)
    if sig != HEADER_SIG or ver != HEADER_VERSION:
        sys.exit(f"{where}: unsupported container header (sig {sig:#x}, version {ver})")
    cid = data[8:16]
    (n,) = struct.unpack_from("<i", data, 16)
    pos = 20
    pids = [data[pos + 8 * i: pos + 8 * i + 8] for i in range(n)]
    pos += 8 * n
    (store_len,) = struct.unpack_from("<i", data, pos)
    pos += 4
    store = data[pos: pos + store_len]
    pos += store_len
    if data[pos:] not in HEADER_TAILS_OK:
        sys.exit(f"{where}: header has optional segments / names / localized packages / "
                 f"redirects ({len(data) - pos} tail bytes); merge not supported")
    entries = []
    for i in range(n):
        views = []
        for k, width in ((0, 8), (8, 20)):                  # imports: FPackageId, shaders: FSHAHash
            field = i * ENTRY_SIZE + k
            count, off = struct.unpack_from("<iI", store, field)
            start = field + off
            views.append([store[start + width * j: start + width * j + width] for j in range(count)])
        entries.append((views[0], views[1]))
    return cid, pids, entries


def build_header(cid: bytes, pids: list[bytes], entries: list[tuple[list[bytes], list[bytes]]]) -> bytes:
    n = len(pids)
    table = bytearray(n * ENTRY_SIZE)
    blob = bytearray()
    for i, views in enumerate(entries):
        for k, items in zip((0, 8), views):
            field = i * ENTRY_SIZE + k
            off = (n * ENTRY_SIZE + len(blob) - field) if items else 0
            struct.pack_into("<iI", table, field, len(items), off)
            blob += b"".join(items)
    store = bytes(table) + bytes(blob)
    return (struct.pack("<II", HEADER_SIG, HEADER_VERSION) + cid + struct.pack("<i", n)
            + b"".join(pids) + struct.pack("<i", len(store)) + store + HEADER_TAIL)


def container_id(name: str) -> bytes:
    """Stable 64-bit container ID for the merged set (any unique value works: the
    engine reads it from the .utoc, and the header chunk is keyed by it)."""
    return hashlib.sha1(f"OOO pak set {name}".encode()).digest()[:8]


# ---------------------------------------------------------------------- steps

def inputs() -> list[Path]:
    utocs = sorted(MODS.glob("*.utoc"))
    for u in utocs:
        for ext in (".ucas", ".pak"):
            if not u.with_suffix(ext).exists():
                sys.exit(f"incomplete triplet: {u.with_suffix(ext).name} missing")
    return utocs


def unpack(utocs: list[Path], raw: Path) -> None:
    if raw.exists():
        shutil.rmtree(raw)
    raw.mkdir(parents=True)
    for u in utocs:
        retoc(["unpack-raw", u, raw / u.stem])
    print(f"  {len(utocs)} containers unpacked")


def merge(utocs: list[Path], raw: Path, merged: Path, name: str, report: dict) -> bytes:
    if merged.exists():
        shutil.rmtree(merged)
    (merged / "chunks").mkdir(parents=True)
    paths: dict[str, str] = {}
    version = mount = None
    all_pids: list[bytes] = []
    all_entries: list = []
    owner: dict[str, str] = {}
    for u in utocs:
        src = raw / u.stem
        man = json.loads((src / "manifest.json").read_text(encoding="utf-8"))
        if version is None:
            version, mount = man["version"], man["mount_point"]
        elif (man["version"], man["mount_point"]) != (version, mount):
            sys.exit(f"{u.stem}: manifest version/mount point differs: {man['version']} {man['mount_point']}")
        for cid, p in man["chunk_paths"].items():
            if paths.get(cid, p) != p:
                sys.exit(f"chunk path conflict {cid}: {paths[cid]} vs {p}")
            paths[cid] = p
        headers = []
        for f in sorted((src / "chunks").iterdir()):
            if f.name.endswith("06"):
                headers.append(f)
                continue
            if f.name in owner:
                sys.exit(f"chunk {f.name} in both {owner[f.name]} and {u.stem}")
            owner[f.name] = u.stem
            os.link(f, merged / "chunks" / f.name)
        if len(headers) != 1:
            sys.exit(f"{u.stem}: expected 1 container header chunk, found {len(headers)}")
        hcid, pids, entries = parse_header(headers[0].read_bytes(), u.stem)
        if hcid.hex() != headers[0].name[:16]:
            sys.exit(f"{u.stem}: header container id {hcid.hex()} != chunk id {headers[0].name}")
        exports = {f[:16] for f, o in owner.items() if o == u.stem and f.endswith("01")}
        if {p.hex() for p in pids} != exports:
            sys.exit(f"{u.stem}: header package list does not match its export chunks")
        all_pids += pids
        all_entries += entries
    if len(set(all_pids)) != len(all_pids):
        sys.exit("duplicate package id across containers")
    cid = container_id(name)
    header = build_header(cid, all_pids, all_entries)
    # self-check: the merged header parses back to exactly what went in
    if parse_header(header, "merged") != (cid, all_pids, all_entries):
        sys.exit("merged header does not round-trip")
    (merged / "chunks" / (cid.hex() + "00000006")).write_bytes(header)
    (merged / "manifest.json").write_text(json.dumps(
        {"chunk_paths": paths, "version": version, "mount_point": mount}, indent=2) + "\n",
        encoding="utf-8")
    report["merge"] = {"chunks": len(owner), "packages": len(all_pids),
                       "header_bytes": len(header), "container_id": cid.hex()}
    print(f"  {len(owner)} chunks, {len(all_pids)} packages, header {len(header):,} B, "
          f"container id {cid.hex()}")
    return cid


def gates(utocs: list[Path], merged_utoc: Path, root: Path, deep: bool, report: dict) -> bool:
    ok = True
    for flag, label in ((None, "chunks"), ("--hash", "hash"), ("--store", "store")):
        want: dict[str, tuple[str, str, str]] = {}
        for u in utocs:
            for cid, (typ, extra) in list_chunks(u, flag).items():
                if typ != HEADER_TYPE:
                    want[cid] = (typ, extra, u.stem)
        got = {c: v for c, v in list_chunks(merged_utoc, flag).items() if v[0] != HEADER_TYPE}
        missing = sorted(set(want) - set(got))
        extra = sorted(set(got) - set(want))
        differ = sorted(c for c in set(want) & set(got)
                        if want[c][0] != got[c][0] or (flag and want[c][1] != got[c][1]))
        passed = not (missing or extra or differ)
        ok &= passed
        report[f"gate_{label}"] = {
            "passed": passed, "inputs": len(want), "merged": len(got), "missing": len(missing),
            "extra": len(extra), "differ": len(differ),
            "examples": {"missing": [f"{c} ({want[c][2]})" for c in missing[:10]], "extra": extra[:10],
                         "differ": [f"{c} ({want[c][2]})" for c in differ[:10]]}}
        print(f"  gate {label:7s} {'PASS' if passed else 'FAIL'}: {len(want)} input chunks, "
              f"{len(got)} merged, missing {len(missing)}, extra {len(extra)}, differ {len(differ)}")
    if deep:
        a, b = root / "unpack_inputs", root / "unpack_merged"
        for d in (a, b):
            if d.exists():
                shutil.rmtree(d)
        for u in utocs:
            retoc(["unpack", u, a])
        retoc(["unpack", merged_utoc, b])
        # Paths compare case-insensitively: inputs spell one folder both ways
        # (weapons/Silver and weapons/silver); the merged directory index keeps
        # one spelling, and the engine keys packages by the lowercased path.
        ma = {p.relative_to(a).as_posix().lower(): p for p in a.rglob("*") if p.is_file()}
        mb = {p.relative_to(b).as_posix().lower(): p for p in b.rglob("*") if p.is_file()}
        fa, fb = set(ma), set(mb)
        differ = sorted(f for f in fa & fb if not filecmp.cmp(ma[f], mb[f], shallow=False))
        missing, extra = sorted(fa - fb), sorted(fb - fa)
        passed = bool(fa) and not (missing or extra or differ)
        ok &= passed
        report["gate_files"] = {"passed": passed, "inputs": len(fa), "merged": len(fb),
                                "missing": missing[:10], "extra": extra[:10], "differ": differ[:10]}
        print(f"  gate files   {'PASS' if passed else 'FAIL'}: {len(fa)} unpacked files from inputs, "
              f"{len(fb)} from merged, missing {len(missing)}, extra {len(extra)}, differ {len(differ)}")
        shutil.rmtree(a); shutil.rmtree(b)
    return ok


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--name", default="OOO_P", help="pak set name (must end in _P)")
    ap.add_argument("--out", type=Path, default=None, help="output dir (default work/pakset/<name>/out)")
    ap.add_argument("--gates-only", action="store_true", help="skip the build, re-run the gates")
    ap.add_argument("--quick", action="store_true", help="skip the full unpack-and-compare gate")
    ap.add_argument("--keep-intermediate", action="store_true", help="keep raw/ and merged/")
    a = ap.parse_args()
    if not a.name.endswith("_P"):
        sys.exit(f"--name {a.name!r} must end in _P (OB-24: camps/landscapes must outrank the base game)")

    root = REPO_ROOT / "work" / "pakset" / a.name
    out_dir = a.out or root / "out"
    merged_utoc = out_dir / f"{a.name}.utoc"
    (root / "logs").mkdir(parents=True, exist_ok=True)
    utocs = inputs()
    report: dict = {"name": a.name, "inputs": [u.stem for u in utocs], "retoc": str(RETOC),
                    "method": "raw chunks + merged container header"}
    print(f"{len(utocs)} input containers from release ~mods -> {merged_utoc}")

    if not a.gates_only:
        t0 = time.time()
        print("[1/4] unpack-raw"); unpack(utocs, root / "raw")
        print("[2/4] merge"); merge(utocs, root / "raw", root / "merged", a.name, report)
        print("[3/4] pack-raw")
        if out_dir.exists():
            shutil.rmtree(out_dir)
        out_dir.mkdir(parents=True)
        retoc(["pack-raw", root / "merged", merged_utoc], root / "logs" / "pack-raw.log")
        stubs = {hashlib.sha256(u.with_suffix(".pak").read_bytes()).hexdigest() for u in utocs}
        if len(stubs) != 1:
            sys.exit(f"input .pak stubs differ ({len(stubs)} variants); cannot pick one")
        shutil.copy2(utocs[0].with_suffix(".pak"), out_dir / f"{a.name}.pak")
        report["build_seconds"] = round(time.time() - t0)
        if not a.keep_intermediate:
            shutil.rmtree(root / "raw"); shutil.rmtree(root / "merged")

    if not merged_utoc.exists():
        sys.exit(f"no merged container at {merged_utoc}")
    print("[4/4] gates")
    ok = gates(utocs, merged_utoc, root, not a.quick, report)
    report["passed"] = ok
    report["outputs"] = {p.name: {"bytes": p.stat().st_size,
                                  "sha256": hashlib.sha256(p.read_bytes()).hexdigest()}
                         for p in sorted(out_dir.iterdir())}
    report["inputs_ucas_bytes"] = sum(u.with_suffix(".ucas").stat().st_size for u in utocs)
    (root / "report.json").write_text(json.dumps(report, indent=2, sort_keys=True) + "\n",
                                      encoding="utf-8")
    # The loose files this set replaces: an install with OOO_P must not also hold
    # these, or every asset loads from two containers.
    (root / "replaced_files.txt").write_text(
        "".join(f"{u.stem}{ext}\n" for u in utocs for ext in PAK_EXTS), encoding="utf-8")
    for n, v in report["outputs"].items():
        print(f"  {n:12s} {v['bytes']:>15,d} B  sha256 {v['sha256'][:16]}")
    print(f"  inputs .ucas total {report['inputs_ucas_bytes']:,} B")
    print(f"{'ALL GATES PASS' if ok else 'GATES FAILED'}  report: {root / 'report.json'}")
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
