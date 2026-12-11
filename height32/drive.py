"""Run all residue parts, checking terminal rows and pinning each success."""

import argparse
import concurrent.futures as cf
import hashlib
import json
import time
import subprocess
from pathlib import Path

H = Path(__file__).resolve().parent


def need(ok, why):
    if not ok:
        raise ValueError(why)


def sha(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()


def receipt(dest, n, i, e):
    p = dest / f"part{i}.log"
    lines = p.read_text().splitlines()
    stats = lines[-3].split()
    end = lines[-1].split()
    need(end[:4] == ["COMPLETE", str(10**e), str(n), str(i)] and len(end) == 7, "bad terminal record")
    count, own, sig = map(int, end[4:])
    need(lines[-2] == f" block {count}" and 0 <= own <= count, "bad part count")
    row = dict(zip(stats[::2], map(int, stats[1::2])))
    need(
        row.get("unknown") == 0 and all(x >= 0 for x in row.values()) and row.get("general", 0) > 0,
        "incomplete part",
    )
    return dict(
        exponent=e,
        parts=n,
        part=i,
        source=sha(H / "repeat32.cpp"),
        log=sha(p),
        cut=count,
        owned=own,
        signature=sig,
        counters=row,
    )


def read(dest, n, i, e):
    row = receipt(dest, n, i, e)
    stamp = json.loads((dest / f"part{i}.json").read_text())
    need(stamp["result"] == row and stamp["exit"] == 0, "unmatched record")
    return row


def unit(dest, n, i, e, exe):
    stamp = dest / f"part{i}.json"
    if stamp.exists():
        return read(dest, n, i, e)
    tmp = dest / f"part{i}.working"
    need(not tmp.exists(), "inspect interrupted work first")
    print("start", i, flush=True)
    with tmp.open("x") as f:
        r = subprocess.run([exe, str(e), str(n), str(i)], stdout=f, stderr=subprocess.STDOUT)
    need(r.returncode == 0, f"part {i} returned {r.returncode}")
    p = dest / f"part{i}.log"
    need(not p.exists(), "unexpected prior log")
    tmp.rename(p)
    row = receipt(dest, n, i, e)
    stamp.write_text(json.dumps(dict(result=row, exit=r.returncode), sort_keys=True, indent=2) + "\n")
    print("finished", i, row["owned"], flush=True)
    return row


def audit(dest, n, e):
    rows = [read(dest, n, i, e) for i in range(n)]
    need(len({(v["cut"], v["signature"]) for v in rows}) == 1, "partition boundaries differ")
    need(sum(v["owned"] for v in rows) == rows[0]["cut"], "partition incomplete")
    return dict(
        ok=True,
        solved=False,
        through=10**e,
        parts=n,
        cut=rows[0]["cut"],
        signature=rows[0]["signature"],
        unknown=0,
    )


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("dest", type=Path)
    p.add_argument("--parts", type=int, default=8)
    p.add_argument("--height-power", type=int, default=32)
    p.add_argument("--workers", type=int, default=1)
    p.add_argument("--limit", type=Path)
    p.add_argument("--exe", type=Path)
    a = p.parse_args()
    d = a.dest
    n = a.parts
    e = a.height_power
    need(1 <= e <= 32 and 1 <= a.workers <= n <= 256, "bad settings")
    if a.exe:
        d.mkdir(exist_ok=True, parents=True)
        rest = iter(range(n))
        active = set()
        all_sent = False
        with cf.ThreadPoolExecutor(a.workers) as pool:
            while active or not all_sent:
                limit = int(a.limit.read_text()) if a.limit else a.workers
                need(1 <= limit <= a.workers, "limit")
                while not all_sent and len(active) < limit:
                    i = next(rest, None)
                    if i is None:
                        all_sent = True
                        break
                    active.add(pool.submit(unit, d, n, i, e, a.exe.resolve()))
                if active:
                    finished, active = cf.wait(active, timeout=30, return_when=cf.FIRST_COMPLETED)
                    for f in finished:
                        f.result()
    print(json.dumps(audit(d, n, e), sort_keys=True))


if __name__ == "__main__":
    main()
