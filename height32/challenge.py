"""Test failures that a saved audit or a positive arithmetic control must detect."""

import argparse
from pathlib import Path
import shutil
import subprocess
import sys
from tempfile import TemporaryDirectory

H = Path(__file__).resolve().parent
sys.path.insert(0, str(H))
import audit  # noqa: E402


def expect_failure(fn):
    try:
        fn()
    except ValueError:
        return
    raise RuntimeError("corruption accepted")


def saved(d):
    src = H / "21"
    audit.audit(src, 21)
    hits = []
    # Change both public digests so a mere hash check would accept each log.
    for name, problem in (
        ("part0", "diagnostic"),
        ("sub1", "wrong inner signature"),
        ("sub2", "missing owner"),
        ("sub3", "wrong outer signature"),
        ("sub0", "unknown"),
        ("part7", "bad exit"),
    ):
        dst = d / name
        shutil.copytree(src, dst)
        path = dst / (name + ".log")
        rows = path.read_text().splitlines()
        if problem == "diagnostic":
            rows.insert(0, "runtime error")
        elif problem == "unknown":
            rows[-3] = rows[-3].replace("unknown 0", "unknown 1")
        elif problem != "bad exit":
            i = -1 if "outer" in problem else -4
            j = -2 if "owner" in problem else -1
            fields = rows[i].split()
            fields[j] = str(int(fields[j]) - 1)
            rows[i] = " ".join(fields)
        path.write_text("\n".join(rows) + "\n")
        stamp = path.with_suffix(".json")
        data = audit.read(stamp)
        if problem == "bad exit":
            data["exit"] = 1
        data.get("result", data)["log"] = audit.sha(path)
        stamp.write_text(audit.encode(data))
        pin = dst / "run.json"
        data = audit.read(pin)
        for f in (path, stamp):
            data["files"][f.name] = audit.sha(f)
        pin.write_text(audit.encode(data))
        expect_failure(lambda: audit.audit(dst, 21))
        hits.append(problem)
    print("rejected", ", ".join(hits))


def compiled(d):
    text = (H / "repeat32.cpp").read_text()
    key = "edges(m, s, i, a.E, a.E, true);"
    audit.need(text.count(key) == 1, "handoff changed")
    (d / "repeat32.cpp").write_text(text.replace(key, key.replace("true", "false")))
    shutil.copy(H / "route.cpp", d)
    subprocess.run(["c++", *audit.FLAGS, "route.cpp", "-o", "route"], cwd=d, check=True)
    bad = subprocess.run(["./route"], cwd=d, capture_output=True)
    audit.need(bad.returncode == 7 and not bad.stdout and not bad.stderr, "mutation escaped")
    print("rehashing the mode switch loses the edge visit as predicted")


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--compile", action="store_true")
    p.add_argument("--only-compile", action="store_true")
    args = p.parse_args()
    with TemporaryDirectory() as tmp:
        root = Path(tmp)
        if not args.only_compile:
            saved(root)
        if args.compile or args.only_compile:
            compiled(root)
