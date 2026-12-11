"""Replay finite checks with no network or private data. Run with Python 3.11+."""

import argparse
import difflib
import subprocess
import sys
from pathlib import Path
from time import monotonic

ROOT = Path(__file__).resolve().parent
PYTHON = [sys.executable, "-IB"]


def check(folder, scripts, reference=None):
    directory = ROOT / folder
    print(f"Checking {folder} ({', '.join(scripts)})", flush=True)
    start = monotonic()
    outputs = []
    for script in scripts:
        command = ["sh", script] if script.endswith(".sh") else [*PYTHON, script]
        outputs.append(subprocess.check_output(command, cwd=directory, text=True))
    output = "".join(outputs)
    if reference:
        expected = (directory / reference).read_text(encoding="utf-8")
        if expected != output:
            change = difflib.unified_diff(
                expected.splitlines(True), output.splitlines(True), reference, "replay"
            )
            raise SystemExit("Unexpected result\n" + "".join(change))
    else:
        print(output.rstrip().splitlines()[-1][:66])
    print(f"Passed in {monotonic() - start:.1f}s", flush=True)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--extended", action="store_true",
        help="Also replay the abundance, reciprocal and excess-630 calculations. Needs C++17.",
    )
    args = parser.parse_args()
    if sys.version_info < (3, 11):
        parser.error("Use Python 3.11 or later")
    check(".", ["demo.py"], "demo.log")
    check("primitive", ["check.py"], "check.log")
    check("prime-ratios", ["check.py"], "check.log")
    check("removal", ["ranks.py"], "ranks.log")
    for name in ("controls", "check", "seventy"):
        check("index-bound", [name + ".py"], name + ".log")
    check("height32", ["audit.py"], "32-summary.json")
    check("height32", ["checks.py"], "checks.log")
    if args.extended:
        for name in ("finite", "recheck"):
            check("index-bound", [name + ".py"], name + ".log")
        check("earlytie", ["verify.py"])
        check("excess630", ["check.sh"], "check.log")
    check("signed", ["check.py", "constants.py", "example.py"], "check.log")
    print("Finite checks passed. The analytic estimate for primes requires a mathematical proof.")
