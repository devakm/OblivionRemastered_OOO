#!/usr/bin/env python3
"""build_pakset.py -- merge the release's ~mods IoStore containers into three pak sets.

beta1 onward installs OOO as three pak triplets instead of one triplet per item
set, creature, dungeon map and camp:

  OOO_Maps_P       dungeon maps, camp exteriors, camp ground, NPC navmesh, camp assets
  OOO_Items_P      armor, weapon and object art
  OOO_Creatures_P  creature art

One set per group (user, 2026-12-22): a map fix rebuilds, tests and ships the map
set only. ``release/`` keeps the loose containers (gather_live.py refreshes them
one by one from the live install); this script packs them at build time, and
release.py packs the player install tree that ``stage_install`` makes from them.

Method: raw chunks, one rebuilt container header per set. Every chunk (package
export data, bulk data) is copied byte for byte; only the ContainerHeader chunk --
the package list and each package's imports -- is written new, as the union of the
input headers. Nothing is converted, so nothing can change in conversion.

  Rejected (2026-12-05 test): ``retoc to-legacy`` -> ``to-zen``. It dropped all
  768 bulk-data chunks and rewrote the imports of 1,212 packages (to-legacy can
  only name an imported base-game package when the base game's container is in
  its input). ``retoc pack-raw`` alone copies each input's own header chunk
  instead of merging them.

Pipeline for each set (under ``work/pakset/<name>/``):

  1. unpack   ``retoc unpack-raw`` each of its containers into ``raw/<stem>/``
  2. merge    hard-link every non-header chunk into ``merged/chunks/``, union the
              chunk-path manifests, write the merged ContainerHeader chunk. A chunk
              in two containers is kept once when its bytes and its store entry are
              identical; any difference stops the build
  3. pack     ``retoc pack-raw merged/ out/<name>.utoc``; copy the .pak stub
  4. gates    (a) chunk IDs and types: every input chunk present, no extras
              (also catches a truncated pack, ItemClone key-learning #54);
              (b) content hash of every chunk (``retoc list --hash``) equal;
              (c) package-store entry of every package (``retoc list --store``) equal;
              (d) ``retoc unpack`` of the merged set equals the union of the
                  inputs' unpacks, file for file, byte for byte (skip: --quick);
              (e) ``retoc verify``;
              (f) one container ID in all three places: the .utoc header, the
                  header chunk's ID and the header chunk's body. The engine takes
                  the ID from the .utoc and looks up the header chunk under it. When
                  they differ it mounts the set with an empty header and logs no
                  error; in game the ground was wrong and it crashed (2026-12-24).
                  retoc does not compare the IDs, so (a) to (e) all passed on those
                  sets. ``problems()`` repeats (f) on the built files.
Then across the sets: no chunk in two sets, and together they hold every chunk of
every release container.

Priority: each name must end in ``_P``. The camp and landscape paks replace
vanilla cells, and only a ``_P`` pak outranks the base game (knowledge OB-24).
The three sets share one priority, which is safe because no chunk is in two sets.
An old loose ``_P`` pak left in ~mods has the SAME priority as OOO_Maps_P, so an
upgrade must delete the loose paks (``old_pak_files.txt``).

Header format handled: signature ``IoCn``, version 3 (NoExportInfo, UE 5.3),
no optional segments, empty name map, no localized packages or redirects (an
all-zero tail of 24 or 32 bytes). Any other input header stops the build.

Output stops at ``work/pakset/``. Nothing is written to the game install.

Usage:
  py -3 scripts/build_pakset.py                      # build all three sets, all gates
  py -3 scripts/build_pakset.py --group OOO_Maps_P   # build one set
  py -3 scripts/build_pakset.py --quick              # skip gate (d); not releasable
  py -3 scripts/build_pakset.py --gates-only         # re-run the gates on existing builds
  py -3 scripts/build_pakset.py --stage              # only make work/pakset/install/ and debugging_tools/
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
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")

REPO_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(REPO_ROOT / "scripts"))
import gather_live  # noqa: E402  (MODS_DIR)

RELEASE = REPO_ROOT / "release"
MODS_REL = f"OblivionRemastered/{gather_live.MODS_DIR}"
MODS = RELEASE / MODS_REL
WORK = REPO_ROOT / "work" / "pakset"
MANIFESTS = REPO_ROOT / "manifests"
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
# Set name -> file-name rule of the containers it holds. A name no rule matches
# stops the build, so a new kind of pak cannot land in the wrong set unseen.
GROUPS = {
    "OOO_Maps_P": re.compile(r"_Map$|(Exterior|Landscape|Navmesh)_P$|^OOO_CampAssets$"),
    "OOO_Items_P": re.compile(r"(Items|Materials|Activators)$|^OOOWallNotices$"),
    "OOO_Creatures_P": re.compile(r"Creatures?$|^OOOWispColours$"),
}
# Item sets that ItemClone renamed (2026-06-12): old name -> the set that replaced it.
# ItemClone dist/ still holds the old paks, and their names fit the items rule, so
# one in release/ stops the build (user, 2026-12-24: "Don't pack both").
REPLACED = {"BGlass": "BlueGlass", "RGlass": "Drakefired"}
OLD_PAKS = "old_pak_files.txt"      # archive root: loose paks an upgrade deletes
# The options folder (Begone, OOO_REFRFix, log settings) ships as an archive of its own from beta1.1. Mod Organizer 2
# moves every ue4ss/Mods folder in an archive into the mod, so players of beta1 got the test mods without choosing them.
TOOLS_RE = re.compile(r"^OblivionRemastered/alpha\d+_test_optional/")
UNPACK_JOBS = 4                    # retoc processes at a time for one set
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


def city_hash64(s: bytes) -> int:
    """CityHash64 (Google CityHash 1.1, the version in Unreal) for 8 to 64 bytes."""
    m64 = (1 << 64) - 1
    k0, k1, k2 = 0xC3A5C85C97CB3127, 0xB492B66FBE98F273, 0x9AE16A3B2F90404F
    n = len(s)
    if not 8 <= n <= 64:
        raise ValueError(f"{n} bytes")
    mul = k2 + n * 2

    def at(i: int) -> int:
        return int.from_bytes(s[i:i + 8], "little")

    def rot(v: int, r: int) -> int:
        v &= m64
        return (v >> r) | (v << (64 - r)) & m64

    def mix(v: int) -> int:
        v &= m64
        return v ^ (v >> 47)

    def swap(v: int) -> int:
        return int.from_bytes((v & m64).to_bytes(8, "little"), "big")

    def join(u: int, v: int) -> int:
        a = mix(((u ^ v) & m64) * mul)
        return mix(((v ^ a) & m64) * mul) * mul & m64

    if n <= 16:
        a, b = at(0) + k2, at(n - 8)
        return join(rot(b, 37) * mul + a, (rot(a, 25) + b) * mul)
    if n <= 32:
        a, b, c, d = at(0) * k1, at(8), at(n - 8) * mul, at(n - 16) * k2
        return join(rot(a + b, 43) + rot(c, 30) + d, a + rot(b + k2, 18) + c)
    a, b, c, d = at(0) * k2, at(8), at(n - 24), at(n - 32)
    e, f, g, h = at(16) * k2, at(24) * 9, at(n - 8), at(n - 16) * mul
    u = rot(a + g, 43) + (rot(b, 30) + c) * 9
    v = ((a + g & m64) ^ d) + f + 1
    w = swap((u + v) * mul) + h
    x = rot(e + f, 42) + c
    y = (swap((v + w) * mul) + g) * mul
    z = e + f + c
    a = swap((x + z) * mul + y) + b
    return (mix((z + a) * mul + d + h) * mul + x) & m64


def container_id(name: str) -> bytes:
    """The container ID that ``retoc pack-raw`` writes in the header of ``<name>.utoc``:
    CityHash64 of the lower-case file name in UTF-16LE, as Unreal's FIoContainerId.
    retoc takes no ID as input, and the engine looks up the header chunk under the
    .utoc's ID, so the merged header must carry this value and no other (gate f)."""
    try:
        return city_hash64(name.lower().encode("utf-16-le")).to_bytes(8, "little")
    except ValueError:
        sys.exit(f"{name}: a pak set name must have 4 to 32 characters")


def id_fault(utoc: Path) -> str | None:
    """Gate (f): why the engine cannot use this container's header, or None when the
    .utoc, the header chunk's ID and the header chunk's body hold one container ID."""
    try:
        toc = utoc.read_bytes()
        head, n = struct.unpack_from("<2I", toc, 20)
        (block_size,) = struct.unpack_from("<I", toc, 44)
        (toc_id,) = struct.unpack_from("8s", toc, 56)
        seeds, _, overflow = struct.unpack_from("<IQI", toc, 84)
        ids = [struct.unpack_from("12s", toc, head + 12 * i)[0] for i in range(n)]
        found = [i for i, c in enumerate(ids) if c[11] == 6]
        if len(found) != 1:
            return f"{len(found)} container header chunks, expected 1"
        spans = head + 12 * n                              # per chunk: 5-byte offset, 5-byte length
        blocks = spans + 10 * n + 4 * (seeds + overflow)   # per block: file offset (5), sizes (3 + 3), method
        offset = int.from_bytes(struct.unpack_from("5s", toc, spans + 10 * found[0])[0], "big")
        (block,) = struct.unpack_from("12s", toc, blocks + 12 * (offset // block_size))
        if block[11]:
            return "the container header chunk is compressed, its ID cannot be read"
        with open(utoc.with_suffix(".ucas"), "rb") as f:
            f.seek(int.from_bytes(block[:5], "little") + offset % block_size)
            sig, _, body_id = struct.unpack("<II8s", f.read(16))
    except (OSError, struct.error) as e:
        return f"container not readable ({e})"
    if sig != HEADER_SIG:
        return "no container header where the .utoc points"
    if ids[found[0]] != toc_id + bytes.fromhex("00000006") or body_id != toc_id:
        return (f"container IDs differ (.utoc {toc_id.hex()}, header chunk {ids[found[0]].hex()}, "
                f"header body {body_id.hex()}): the engine would mount it with an empty header")
    return None


# ---------------------------------------------------------------------- steps

def group_of(stem: str) -> str:
    """The pak set that holds this loose container."""
    for old, new in REPLACED.items():
        if stem.startswith(old):
            sys.exit(f"{stem}: replaced by {new}{stem.removeprefix(old)}; delete its files from release/")
    hits = [name for name, rule in GROUPS.items() if rule.search(stem)]
    if len(hits) != 1:
        sys.exit(f"{stem}: matches {hits or 'no'} pak group; add a rule to GROUPS")
    return hits[0]


def inputs(name: str | None = None) -> list[Path]:
    """Loose containers of release ~mods (of one set, when named)."""
    utocs = sorted(MODS.glob("*.utoc"))
    for u in utocs:
        for ext in (".ucas", ".pak"):
            if not u.with_suffix(ext).exists():
                sys.exit(f"incomplete triplet: {u.with_suffix(ext).name} missing")
    return [u for u in utocs if name is None or group_of(u.stem) == name]


def sha256(p: Path) -> str:
    with open(p, "rb") as f:
        return hashlib.file_digest(f, "sha256").hexdigest()


def input_hashes(utocs: list[Path]) -> dict[str, str]:
    files = [u.with_suffix(e) for u in utocs for e in PAK_EXTS]
    with ThreadPoolExecutor(8) as ex:
        return dict(zip((f.name for f in files), ex.map(sha256, files)))


def output_hashes(out_dir: Path) -> dict[str, dict]:
    return {p.name: {"bytes": p.stat().st_size, "sha256": sha256(p)} for p in sorted(out_dir.iterdir())}


def unpack(utocs: list[Path], raw: Path) -> None:
    if raw.exists():
        shutil.rmtree(raw)
    raw.mkdir(parents=True)
    with ThreadPoolExecutor(UNPACK_JOBS) as ex:
        list(ex.map(lambda u: retoc(["unpack-raw", u, raw / u.stem]), utocs))
    print(f"  {len(utocs)} containers unpacked")


def merge(utocs: list[Path], raw: Path, merged: Path, name: str, report: dict) -> bytes:
    if merged.exists():
        shutil.rmtree(merged)
    (merged / "chunks").mkdir(parents=True)
    paths: dict[str, str] = {}
    version = mount = None
    store: dict[bytes, tuple] = {}                          # package id -> store entry
    owner: dict[str, str] = {}
    shared: list[str] = []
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
        headers, own = [], set()
        for f in sorted((src / "chunks").iterdir()):
            if f.name.endswith("06"):
                headers.append(f)
                continue
            own.add(f.name)
            if f.name in owner:
                # An asset that several paks carry (BP_OOOGrassExclusion) is kept once.
                if not filecmp.cmp(f, merged / "chunks" / f.name, shallow=False):
                    sys.exit(f"chunk {f.name} in both {owner[f.name]} and {u.stem}, with different content")
                shared.append(f"{f.name} ({owner[f.name]}, {u.stem})")
                continue
            owner[f.name] = u.stem
            os.link(f, merged / "chunks" / f.name)
        if len(headers) != 1:
            sys.exit(f"{u.stem}: expected 1 container header chunk, found {len(headers)}")
        hcid, pids, entries = parse_header(headers[0].read_bytes(), u.stem)
        if hcid.hex() != headers[0].name[:16]:
            sys.exit(f"{u.stem}: header container id {hcid.hex()} != chunk id {headers[0].name}")
        exports = {f[:16] for f in own if f.endswith("01")}
        if {p.hex() for p in pids} != exports:
            sys.exit(f"{u.stem}: header package list does not match its export chunks")
        for pid, entry in zip(pids, entries):
            if store.setdefault(pid, entry) != entry:
                sys.exit(f"{u.stem}: package {pid.hex()} has another store entry than in an earlier container")
    all_pids, all_entries = list(store), list(store.values())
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
                       "header_bytes": len(header), "container_id": cid.hex(), "shared": shared}
    print(f"  {len(owner)} chunks, {len(all_pids)} packages, header {len(header):,} B, "
          f"container id {cid.hex()}")
    for s in shared:
        print(f"  identical in two containers, kept once: {s}")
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
        with ThreadPoolExecutor(UNPACK_JOBS) as ex:
            list(ex.map(lambda u: retoc(["unpack", u, a]), utocs))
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
    verified = "verified" in retoc(["verify", merged_utoc])
    ok &= verified
    report["gate_verify"] = {"passed": verified}
    print(f"  gate verify  {'PASS' if verified else 'FAIL'}")
    fault = id_fault(merged_utoc)
    ok &= fault is None
    report["gate_ids"] = {"passed": fault is None, "fault": fault}
    print(f"  gate ids     {'FAIL: ' + fault if fault else 'PASS'}")
    return ok


def cross_gate(report: dict) -> bool:
    """No chunk in two sets, and the sets together hold every release chunk."""
    want = {c for u in inputs() for c, v in list_chunks(u).items() if v[0] != HEADER_TYPE}
    owner: dict[str, str] = {}
    shared = []
    for name in GROUPS:
        for c, v in list_chunks(WORK / name / "out" / f"{name}.utoc").items():
            if v[0] != HEADER_TYPE:
                if c in owner:
                    shared.append(f"{c} ({owner[c]}, {name})")
                owner[c] = name
    missing, extra = want - set(owner), set(owner) - want
    ok = bool(want) and not (shared or missing or extra)
    report["cross_gate"] = {"passed": ok, "chunks": len(want), "shared": shared[:10],
                            "missing": len(missing), "extra": len(extra)}
    print(f"cross gate {'PASS' if ok else 'FAIL'}: {len(want)} release chunks, in two sets "
          f"{len(shared)}, missing {len(missing)}, extra {len(extra)}")
    return ok


# ------------------------------------------------------- player install tree

def problems() -> list[str]:
    """Why the built sets cannot ship: not built, gates not all passed, container IDs
    that differ, or a release container changed since the build. Empty when they are
    current. The IDs are read from the files: a report from before gate (f) says
    "passed" for a set that fails it."""
    out = []
    for name in GROUPS:
        rep = WORK / name / "report.json"
        if not rep.is_file():
            out.append(f"{name}: not built")
            continue
        r = json.loads(rep.read_text(encoding="utf-8"))
        if not (r.get("passed") and r.get("deep")):
            out.append(f"{name}: its last build did not pass every gate")
        fault = id_fault(WORK / name / "out" / f"{name}.utoc")
        if fault:
            out.append(f"{name}: {fault}")
        now, then = input_hashes(inputs(name)), r.get("input_sha256", {})
        changed = sorted({Path(f).stem for f in set(now) | set(then) if now.get(f) != then.get(f)})
        if changed:
            out.append(f"{name}: release changed since the build: {', '.join(changed)}")
        if output_hashes(WORK / name / "out") != r.get("outputs"):
            out.append(f"{name}: the built files differ from its report")
    return out


def is_loose_pak(rel: str) -> bool:
    return rel.startswith(MODS_REL + "/") and rel.endswith(PAK_EXTS)


def to_sets(rels: list[str]) -> list[str]:
    """Release paths -> player paths: a loose container becomes its whole set."""
    out = set()
    for rel in rels:
        if is_loose_pak(rel):
            out |= {f"{MODS_REL}/{group_of(Path(rel).stem)}{e}" for e in PAK_EXTS}
        else:
            out.add(rel)
    return sorted(out)


def is_tool(rel: str) -> bool:
    """A file of the options folder: it goes in the debugging tools archive."""
    return bool(TOOLS_RE.match(rel))


def stage_install(dest: Path, tools: Path) -> int:
    """Make the two trees that ship. dest: what a player installs, release/ without
    repo metadata and test mods, with the three sets (hard links) in place of the
    loose containers. tools: the options folder. Returns the file count of dest."""
    bad = problems()
    if bad:
        sys.exit("pak sets are not current, run scripts/build_pakset.py:\n  " + "\n  ".join(bad))
    for d in (dest, tools):
        if d.exists():
            shutil.rmtree(d)
        d.mkdir(parents=True)
    n = 0
    files = [(p, p.relative_to(RELEASE).as_posix()) for p in RELEASE.rglob("*") if p.is_file()]
    todo = [(p, rel) for p, rel in files
            if p.suffix != ".md" and p.name != ".gitkeep" and ".records/" not in rel and not is_loose_pak(rel)]
    todo += [(p, f"{MODS_REL}/{p.name}") for name in GROUPS for p in sorted((WORK / name / "out").iterdir())]
    for p, rel in todo:
        out = (tools if is_tool(rel) else dest) / rel
        out.parent.mkdir(parents=True, exist_ok=True)
        if is_loose_pak(rel):
            os.link(p, out)                 # the sets are GBs, and only work/ holds them
        else:
            shutil.copy2(p, out)            # a link would let an edit here change release/
        n += not is_tool(rel)
    (dest / OLD_PAKS).write_text("\n".join(old_pak_files()) + "\n", encoding="utf-8")
    return n + 1


def old_pak_files() -> list[str]:
    """Every loose ~mods file an OOO release or this staging tree has held: what an
    upgrade to the three sets must delete."""
    names = {f"{u.stem}{e}" for u in inputs() for e in PAK_EXTS}
    for m in MANIFESTS.glob("*.json"):
        names |= {k.rsplit("/", 1)[1] for k in json.loads(m.read_text(encoding="utf-8"))
                  if "/~mods/" in k and k.endswith(PAK_EXTS)}
    return sorted(names - {f"{g}{e}" for g in GROUPS for e in PAK_EXTS}, key=str.lower)


def build_group(name: str, a: argparse.Namespace) -> int:
    root = WORK / name
    out_dir = root / "out"
    merged_utoc = out_dir / f"{name}.utoc"
    (root / "logs").mkdir(parents=True, exist_ok=True)
    utocs = inputs(name)
    if not utocs:
        sys.exit(f"{name}: no input containers")
    report: dict = {"name": name, "inputs": [u.stem for u in utocs], "retoc": str(RETOC),
                    "method": "raw chunks + merged container header", "deep": not a.quick,
                    "input_sha256": input_hashes(utocs)}
    print(f"{name}: {len(utocs)} input containers from release ~mods")

    if not a.gates_only:
        t0 = time.time()
        print("[1/4] unpack-raw"); unpack(utocs, root / "raw")
        print("[2/4] merge"); merge(utocs, root / "raw", root / "merged", name, report)
        print("[3/4] pack-raw")
        if out_dir.exists():
            shutil.rmtree(out_dir)
        out_dir.mkdir(parents=True)
        retoc(["pack-raw", root / "merged", merged_utoc], root / "logs" / "pack-raw.log")
        stubs = {sha256(u.with_suffix(".pak")) for u in utocs}
        if len(stubs) != 1:
            sys.exit(f"input .pak stubs differ ({len(stubs)} variants); cannot pick one")
        shutil.copy2(utocs[0].with_suffix(".pak"), out_dir / f"{name}.pak")
        report["build_seconds"] = round(time.time() - t0)
        if not a.keep_intermediate:
            shutil.rmtree(root / "raw"); shutil.rmtree(root / "merged")

    if not merged_utoc.exists():
        sys.exit(f"no merged container at {merged_utoc}")
    print("[4/4] gates")
    ok = gates(utocs, merged_utoc, root, not a.quick, report)
    report["passed"] = ok
    report["outputs"] = output_hashes(out_dir)
    report["inputs_ucas_bytes"] = sum(u.with_suffix(".ucas").stat().st_size for u in utocs)
    (root / "report.json").write_text(json.dumps(report, indent=2, sort_keys=True) + "\n",
                                      encoding="utf-8")
    for n, v in report["outputs"].items():
        print(f"  {n:22s} {v['bytes']:>15,d} B  sha256 {v['sha256'][:16]}")
    print(f"  inputs .ucas total {report['inputs_ucas_bytes']:,} B")
    print(f"{name}: {'ALL GATES PASS' if ok else 'GATES FAILED'}")
    return 0 if ok else 1


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--group", choices=list(GROUPS), help="build one set (default: all three, in parallel)")
    ap.add_argument("--gates-only", action="store_true", help="skip the build, re-run the gates")
    ap.add_argument("--quick", action="store_true", help="skip the full unpack-and-compare gate (not releasable)")
    ap.add_argument("--keep-intermediate", action="store_true", help="keep raw/ and merged/")
    ap.add_argument("--stage", action="store_true", help="only make the player install tree")
    a = ap.parse_args()
    WORK.mkdir(parents=True, exist_ok=True)

    if a.group:
        return build_group(a.group, a)
    if not a.stage:
        # One process per set: the sets share no file, and each waits on its own retoc.
        flags = [f for f, on in (("--gates-only", a.gates_only), ("--quick", a.quick),
                                 ("--keep-intermediate", a.keep_intermediate)) if on]
        for u in inputs():
            group_of(u.stem)
        runs = {n: subprocess.Popen([sys.executable, __file__, "--group", n] + flags, text=True,
                                    encoding="utf-8", stdout=subprocess.PIPE, stderr=subprocess.STDOUT)
                for n in GROUPS}
        with ThreadPoolExecutor(len(runs)) as ex:
            outs = dict(zip(runs, ex.map(lambda p: p.communicate()[0], runs.values())))
        for n in runs:
            print(outs[n])
        if any(p.returncode for p in runs.values()):
            return 1
        cross: dict = {}
        ok = cross_gate(cross)
        (WORK / "cross_gate.json").write_text(json.dumps(cross, indent=2) + "\n", encoding="utf-8")
        if not ok:
            return 1
    if a.quick:
        print("--quick: gate (d) skipped, install tree not made")
        return 0
    n = stage_install(WORK / "install", WORK / "debugging_tools")
    print(f"install tree: {n} files in {WORK / 'install'}; test mods in {WORK / 'debugging_tools'}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
