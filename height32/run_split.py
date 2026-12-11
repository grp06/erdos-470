"""Run each secondary part and bind its exit status to the binary, input and output."""

import argparse
from concurrent.futures import ThreadPoolExecutor
from hashlib import sha256
import json
from pathlib import Path
import subprocess


def digest(path):
    return sha256(Path(path).read_bytes()).hexdigest()


def run(j):
    args = ["./split", str(a.height), "8", "2", str(j)]
    f = a.dest / f"sub{j}.log"
    pin = {k: digest(k) for k in ("split", "split.cpp", "generate.py", "repeat32.cpp", "run_split.py")}
    with f.open("xb") as out:
        p = subprocess.run(args, stdout=out, stderr=subprocess.STDOUT)
    if p.returncode or not all(digest(k) == v for k, v in pin.items()):
        raise RuntimeError(f"subpart {j} failed")
    f.with_suffix(".json").write_text(
        json.dumps(dict(source=pin, log=digest(f), exit=p.returncode, args=args), sort_keys=True, indent=2)
        + "\n"
    )
    print("finished", j, flush=True)


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("dest", type=Path)
    p.add_argument("--height", type=int, default=32)
    p.add_argument("--workers", type=int, default=1)
    a = p.parse_args()
    a.dest.mkdir()
    with ThreadPoolExecutor(a.workers) as pool:
        list(pool.map(run, range(4)))
