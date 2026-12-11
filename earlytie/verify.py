"""Verify files and reproduce the reciprocal cutoff calculation."""
import argparse
import hashlib
from pathlib import Path
import re
import subprocess
import sys

if not __debug__:
    raise RuntimeError("Assertions required")
parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument("--quick", action="store_true", help="skip replay")
args = parser.parse_args()
root = Path(__file__).resolve().parent
manifest = root / "MANIFEST.sha256"
files = sorted(p for p in root.rglob("*") if p.is_file() and p != manifest)
expected = "".join(f"{hashlib.sha256(p.read_bytes()).hexdigest()}  {p.relative_to(root)}\n"
                   for p in files)
assert manifest.read_text() == expected
for p in root.glob("*.md"):
    for link in re.findall(r"\]\(([^)\n]+)\)", p.read_text()):
        target = (p.parent / link).resolve()
        assert target in files, (p, link)
print(f"Matched {len(files)} files and all local links.", flush=True)
if not args.quick:
    result = subprocess.check_output([sys.executable, "-IB", "through.py", "30"], cwd=root)
    assert result == (root / "through.log").read_bytes()
    print("Exact replay matched every byte.")
