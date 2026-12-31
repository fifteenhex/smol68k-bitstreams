#!/usr/bin/env python3
"""Add one archived build to the repository, or regenerate README.md.

  add-image.py BUILD_DIR --machine KEY [--board BOARD] --label TEXT --cpu CPU --status STATUS
               [--name NAME] [--min-host COMMIT] [--notes TEXT]
  add-image.py --readme          sort manifest.tsv, rewrite the table in README.md
  add-image.py --check-readme    fail if README.md is not what --readme writes

BUILD_DIR is a build output directory (smol68k.bin,
SHA256SUMS, timing.rpt, remote-job.log).  A bootstrap directory
(bootslop.bin) is accepted with --status bootstrap and --build-id.
"""
import argparse, hashlib, lzma, os, re, sys, time

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
MANIFEST = os.path.join(ROOT, "manifest.tsv")
README = os.path.join(ROOT, "README.md")
COLS = ["file", "machine", "board", "label", "build_id", "smol68k_commit", "cpu", "mhz",
        "date", "sha256", "status", "min_host", "notes"]
TABLE_COLS = ["machine", "board", "label", "build_id", "cpu", "mhz", "date", "status", "notes"]
BEGIN, END = "<!-- table -->", "<!-- /table -->"


def read_manifest():
    if not os.path.exists(MANIFEST):
        return []
    with open(MANIFEST) as f:
        lines = f.read().splitlines()
    if lines[0].split("\t") != COLS:
        sys.exit("manifest.tsv: unexpected header")
    return [dict(zip(COLS, l.split("\t"))) for l in lines[1:] if l]


def order(rows):
    return sorted(rows, key=lambda r: (r["label"].lower(), r["board"], r["file"]))


def write_manifest(rows):
    with open(MANIFEST, "w") as f:
        f.write("\t".join(COLS) + "\n")
        for r in order(rows):
            f.write("\t".join(r[c] for c in COLS) + "\n")


def table(rows):
    cells = [TABLE_COLS] + [[r[c] for c in TABLE_COLS] for r in order(rows)]
    w = [max(len(row[i]) for row in cells) for i in range(len(TABLE_COLS))]
    fmt = lambda row: "| " + " | ".join(c.ljust(w[i]) for i, c in enumerate(row)) + " |"
    out = [fmt(cells[0]), "| " + " | ".join("-" * x for x in w) + " |"]
    out += [fmt(r) for r in cells[1:]]
    return "\n".join(out)


def readme_text(rows):
    with open(README) as f:
        t = f.read()
    a, b = t.index(BEGIN) + len(BEGIN), t.index(END)
    return t[:a] + "\n" + table(rows) + "\n" + t[b:]


def sha256(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for c in iter(lambda: f.read(1 << 20), b""):
            h.update(c)
    return h.hexdigest()


def wns(path):
    t = open(path, errors="replace").read()
    m = re.search(r"Design Timing Summary.*?\n\s+-+\s.*?\n\s+(-?\d+\.\d+)\s", t, re.S)
    if not m:
        sys.exit("%s: no WNS found" % path)
    return float(m.group(1))


def build_log(d):
    """The build log: remote-job.log (vc.py), build.log (plain run) or vivado.log."""
    for n in ("remote-job.log", "build.log", "vivado.log"):
        if os.path.exists(os.path.join(d, n)):
            return open(os.path.join(d, n), errors="replace").read()
    return ""


def wns_of(d):
    """Setup WNS from timing.rpt, else the build's POST-ROUTE line."""
    if os.path.exists(os.path.join(d, "timing.rpt")):
        return wns(os.path.join(d, "timing.rpt"))
    m = re.findall(r"POST-ROUTE: setup WNS (-?\d+\.\d+) ns", build_log(d))
    if not m:
        sys.exit("%s: no timing.rpt and no POST-ROUTE WNS in the build log" % d)
    return float(m[-1])


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("dir", nargs="?")
    ap.add_argument("--readme", action="store_true")
    ap.add_argument("--check-readme", action="store_true")
    ap.add_argument("--machine"); ap.add_argument("--label"); ap.add_argument("--cpu")
    ap.add_argument("--status", choices=["tested", "untested", "bootstrap"])
    ap.add_argument("--name"); ap.add_argument("--min-host", default="")
    ap.add_argument("--notes", default=""); ap.add_argument("--build-id")
    ap.add_argument("--mhz"); ap.add_argument("--board", default="AS02MC04")
    a = ap.parse_args()
    rows = read_manifest()
    if a.readme:
        write_manifest(rows)
        txt = readme_text(rows); open(README, "w").write(txt); return
    if a.check_readme:
        if open(README).read() != readme_text(rows):
            sys.exit("README.md table is stale: run tools/add-image.py --readme")
        if [r["file"] for r in rows] != [r["file"] for r in order(rows)]:
            sys.exit("manifest.tsv is not sorted: run tools/add-image.py --readme")
        return
    if not (a.dir and a.machine and a.label and a.cpu and a.status):
        ap.error("need ARCHIVE_DIR --machine --label --cpu --status")
    d = a.dir.rstrip("/")
    bs = a.status == "bootstrap"
    src = os.path.join(d, "bootslop.bin" if bs else "smol68k.bin")
    sums = dict(l.split()[::-1] for l in open(os.path.join(d, "SHA256SUMS")) if l.strip())
    h = sha256(src)
    if sums.get(os.path.basename(src)) != h:
        sys.exit("%s: sha256 differs from the archive SHA256SUMS" % src)
    w = wns_of(d)
    if w < 0:
        sys.exit("%s: timing not met (WNS %.3f)" % (d, w))
    if bs:
        bid, commit, mhz = a.build_id, a.build_id[:8], a.mhz or ""
    elif a.build_id:
        if not a.mhz:
            sys.exit("--build-id needs --mhz")
        bid, commit, mhz = a.build_id, a.build_id[:7], a.mhz
    else:
        log = build_log(d)
        bid = re.findall(r"^(?:\s*\|\s*)?smol68k: BUILD_ID ([0-9a-f]{16})$", log, re.M)[-1]
        div = int(re.findall(r"BUILD_CFG [0-9a-f]+\s+\(\d+ core\(s\), div (\d+)\)", log)[-1])
        commit, mhz = bid[:7], a.mhz or "%.1f" % (1000.0 / div)
    name = a.name or os.path.basename(d).replace("smol68k-as02-", "")
    rel = "images/%s.bin.xz" % name
    with open(src, "rb") as f, lzma.open(os.path.join(ROOT, rel), "wb", preset=9 | lzma.PRESET_EXTREME) as o:
        for c in iter(lambda: f.read(1 << 20), b""):
            o.write(c)
    row = dict(file=rel, machine=a.machine, board=a.board, label=a.label, build_id=bid,
               smol68k_commit=commit, cpu=a.cpu, mhz=mhz,
               date=time.strftime("%Y-%m-%d", time.gmtime(os.path.getmtime(src))),
               sha256=h, status=a.status, min_host=a.min_host, notes=a.notes)
    # one image per target (machine, board, label): the new one replaces the old
    key = (row["machine"], row["board"], row["label"])
    for r in rows:
        if r["file"] != rel and (r["machine"], r["board"], r["label"]) == key:
            os.remove(os.path.join(ROOT, r["file"]))
            print("replaces %s" % r["file"])
    rows = [r for r in rows if (r["machine"], r["board"], r["label"]) != key] + [row]
    write_manifest(rows)
    txt = readme_text(rows); open(README, "w").write(txt)
    print("added %s (%s, WNS %+.3f)" % (rel, bid, w))


main()
