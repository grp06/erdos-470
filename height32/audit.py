"""Audit recorded parts or rebuild and repeat the arithmetic into a new directory."""

import argparse
import concurrent.futures as cf
import hashlib
import json
import os
from pathlib import Path
import re
import shlex
import shutil
import subprocess
import sys

H = Path(__file__).resolve().parent
sys.path.insert(0, str(H))
import drive
import generate

SOURCE = "repeat32.cpp generate.py drive.py run_split.py small.cpp route.cpp audit.py".split()
FLAGS = "-O3 -std=c++17 -fsanitize=undefined -fno-sanitize-recover=undefined".split()
FIELDS = "general edge dense fast prune ends small modular checked unknown raw maxidx".split()
SMALL = "validated certificates 671 neighbor flags 671 exact target checks 63300\n"
ROUTE = (
    "CUT\ngeneral 1 edge 1 dense 1 fast 1 prune 0 ends 0 small 0 modular 0 checked 0 unknown 0 raw 0 maxidx 0\n"
    " 9 7 11 19 148035889 block 4\n"
)
PARTS = [f"part{i}" for i in range(8) if i != 2] + [f"sub{i}" for i in range(4)]


def need(test, why):
    if not test:
        raise ValueError(why)


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def hashes(d, names):
    return {k: sha(d / k) for k in names}


def encode(data):
    return json.dumps(data, sort_keys=True, indent=2, allow_nan=False) + "\n"


def read(path):
    text = path.read_bytes()
    value = json.loads(text)
    need(encode(value).encode() == text, f"noncanonical or duplicate JSON in {path}")
    return value


def match(x, y, why):
    need(encode(x) == encode(y), why)


def logrows(path, power, name):
    # Reject all unexpected output, including any diagnostic or nonzero unknown.
    raw = path.read_bytes()
    need(raw.endswith(b"\n") and b"\r" not in raw, "malformed lines")
    lines = raw.decode("ascii").split("\n")[:-1]
    sub = name.startswith("sub")
    i = int(name[-1])
    end = re.fullmatch(rf"COMPLETE {10**power} 8 {2 if sub else i} ([0-9]+) ([0-9]+) ([0-9]+)", lines.pop())
    need(end and "COMPLETE" not in "\n".join(lines), f"missing or duplicate end for {name}")
    outer = tuple(map(int, end.groups()))
    need(lines[-1] == f" block {outer[0]}", "last block")
    inner = None
    if sub:
        mark = re.fullmatch(rf"SUB 4 {i} ([0-9]+) ([0-9]+) ([0-9]+)", lines.pop(-3))
        need(mark, f"missing subpart {name}")
        inner = tuple(map(int, mark.groups()))
    stats = dict.fromkeys(FIELDS, 0)
    block = pos = 0
    pattern = " ".join(k + " ([0-9]+)" for k in FIELDS)
    while pos < len(lines):
        if re.fullmatch(r"cpu [0-9]+[.][0-9] (node|copy|edges) [0-9]+", lines[pos]):
            pos += 1
        row = re.fullmatch(pattern, lines[pos])
        where = re.fullmatch(r"( [0-9]+)* block ([0-9]+)", lines[pos + 1])
        need(row and where, f"unexpected output in {name} near line {pos + 1}")
        new = dict(zip(FIELDS, map(int, row.groups())))
        need(new["unknown"] == 0 and all(new[k] >= stats[k] for k in FIELDS), "counters")
        need(int(where[2]) >= block, "block regression")
        block = int(where[2])
        stats = new
        pos += 2
    need(stats["general"] > 0 and stats["edge"] > 0, "empty")
    return outer, inner, stats


def coverage(rows):
    n, _, sig = rows[0]
    need(n > 0 and 0 <= sig < 2**64, "invalid cut")
    need(all(a == n and 0 < b <= n and c == sig for a, b, c in rows), "disagreeing cuts")
    need(sum(b for _, b, _ in rows) == n, "ownership")
    return dict(calls=n, signature=sig, owned=[b for _, b, _ in rows])


def audit(d, power):
    manifest = read(d / "run.json")
    files = [name + ext for name in PARTS for ext in (".log", ".json")] + ["small.log", "route.log"]
    match(manifest["sources"], hashes(H, SOURCE), "source digest")
    match(manifest["files"], hashes(d, files), "run digest")
    need(manifest["height"] == 10**power and manifest["flags"] == FLAGS, "build settings")
    need(
        all(
            re.fullmatch("[0-9a-f]{64}", manifest["binaries"][k])
            for k in ("repeat32", "split", "small", "route")
        ),
        "missing binary identity",
    )
    match(manifest["controls"], {"small": 0, "route": 1}, "control exit")
    need(
        (d / "small.log").read_bytes() == SMALL.encode()
        and (d / "route.log").read_bytes() == ROUTE.encode(),
        "positive controls",
    )
    split_source = hashlib.sha256(generate.generated((H / "repeat32.cpp").read_text()).encode()).hexdigest()
    common = hashes(H, ["repeat32.cpp", "generate.py", "run_split.py"])
    common.update({"split.cpp": split_source, "split": manifest["binaries"]["split"]})
    outer, inner, total = {}, [], dict.fromkeys(FIELDS, 0)
    for name in PARTS:
        j = int(name[-1])
        log = d / (name + ".log")
        a, b, stats = logrows(log, power, name)
        stamp = read(d / (name + ".json"))
        if b is not None:
            need(outer.setdefault(2, a) == a, "primary cut changed between secondary parts")
            inner.append(b)
            expected = dict(
                source=common, log=sha(log), exit=0, args=["./split", str(power), "8", "2", str(j)]
            )
        else:
            outer[j] = a
            expected = dict(result=drive.receipt(d, 8, j, power), exit=0)
        match(stamp, expected, f"failed or inconsistent receipt {name}")
        for k in FIELDS:
            total[k] = max(total[k], stats[k]) if k == "maxidx" else total[k] + stats[k]
    return dict(
        through=10**power,
        solved=False,
        exits_checked=len(PARTS),
        primary=coverage([outer[i] for i in range(8)]),
        secondary=coverage(inner),
        counters_including_repeated_work=total,
    )


def controls(d):
    codes = {}
    for name in ("small", "route"):
        with (d / (name + ".log")).open("xb") as f:
            codes[name] = subprocess.run(
                ["./" + name], cwd=d, stdout=f, stderr=subprocess.STDOUT
            ).returncode
    need(
        codes == {"small": 0, "route": 1}
        and (d / "small.log").read_text() == SMALL
        and (d / "route.log").read_text() == ROUTE,
        "control",
    )
    return codes


def seal(d, power, codes, compiler, provenance):
    files = [name + ext for name in PARTS for ext in (".log", ".json")] + ["small.log", "route.log"]
    record = dict(
        sources=hashes(H, SOURCE),
        files=hashes(d, files),
        height=10**power,
        flags=FLAGS,
        binaries=hashes(d, ["repeat32", "split", "small", "route"]),
        controls=codes,
        compiler=compiler,
        provenance=provenance,
    )
    with (d / "run.json").open("x") as f:
        f.write(encode(record))
    return audit(d, power)


def repeat(d, power, jobs):
    d.mkdir(parents=True)
    for k in SOURCE:
        shutil.copy(H / k, d / k)
    (d / "split.cpp").write_text(generate.generated((d / "repeat32.cpp").read_text()))
    cc = shlex.split(os.environ.get("CXX", "c++"))
    compiler = subprocess.check_output(cc + ["--version"], text=True).splitlines()[0]
    for k in ("repeat32", "split", "small", "route"):
        subprocess.run(cc + FLAGS + [k + ".cpp", "-o", k], cwd=d, check=True)
    pins = hashes(d, SOURCE + ["repeat32", "split"])
    codes = controls(d)

    def job(name):
        j = int(name[-1])
        if name.startswith("part"):
            drive.unit(d, 8, j, power, d / "repeat32")
            return
        args = ["./split", str(power), "8", "2", str(j)]
        log = d / (name + ".log")
        with log.open("xb") as f:
            p = subprocess.run(args, cwd=d, stdout=f, stderr=subprocess.STDOUT, check=True)
        source = hashes(d, ["repeat32.cpp", "generate.py", "run_split.py", "split.cpp", "split"])
        log.with_suffix(".json").write_text(
            encode(dict(source=source, log=sha(log), exit=p.returncode, args=args))
        )

    with cf.ThreadPoolExecutor(jobs) as pool:
        list(pool.map(job, PARTS))
    need(pins == hashes(d, pins) and hashes(H, SOURCE) == hashes(d, SOURCE), "source or binary changed")
    return seal(d, power, codes, compiler, "Fresh run with audit.py")


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--run", type=Path, help="compile and repeat in this new directory")
    p.add_argument("--saved", type=Path, help="audit a different recorded directory")
    p.add_argument("--small", action="store_true", help="use the control height 10^21")
    p.add_argument("--workers", type=int, default=1)
    a = p.parse_args()
    need(not (a.run and a.saved) and 1 <= a.workers <= len(PARTS), "arguments")
    power = 21 if a.small else 32
    d = a.saved or H / str(power)
    result = repeat(a.run.resolve(), power, a.workers) if a.run else audit(d, power)
    print(encode(result), end="")
