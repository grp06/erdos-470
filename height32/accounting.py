"""Recover the undivided control run exactly by subtracting repeated work."""

from pathlib import Path
import subprocess
import sys
from tempfile import TemporaryDirectory

H = Path(__file__).resolve().parent
sys.path.insert(0, str(H))
import audit  # noqa: E402


def run(d, name, source, args):
    (d / "check.cpp").write_text(source)
    subprocess.run(["c++", *audit.FLAGS, "check.cpp", "-o", "check"], cwd=d, check=True)
    lines = subprocess.check_output(["./check", "21", *args], cwd=d, text=True).splitlines()
    audit.need(lines[-1].startswith("COMPLETE " + str(10**21) + " "), name)
    fields = lines[-3].split()
    audit.need(fields[::2] == audit.FIELDS, name)
    result = dict(zip(fields[::2], map(int, fields[1::2])))
    audit.need(result["unknown"] == 0, name)
    print(name, lines[-1], result)
    return result


def limit(source, condition):
    audit.need(source.count(condition) == 1, "partition changed")
    return source.replace(condition, "if (true)")


def combine(parts, shared):
    return {
        k: max(x[k] for x in parts)
        if k == "maxidx"
        else sum(x[k] for x in parts) - (len(parts) - 1) * shared[k]
        for k in audit.FIELDS
    }


def main(d):
    logs = H / "21"
    audit.audit(logs, 21)
    stats = {n: audit.logrows(logs / (n + ".log"), 21, n)[2] for n in audit.PARTS}
    source = (H / "repeat32.cpp").read_text()
    split = audit.generate.generated(source)
    top = limit(source, "if (k % parts != static_cast<unsigned>(part))")
    sub = limit(split, "if (k % 4 != static_cast<unsigned>(subpart))")
    b = run(d, "shared inside primary 2", sub, ["8", "2", "0"])
    c = run(d, "primary 2 alone", source, ["8", "2"])
    audit.match(combine([stats[f"sub{i}"] for i in range(4)], b), c, "secondary totals differ")
    a = run(d, "shared across primary parts", top, ["8", "0"])
    all_parts = [c if i == 2 else stats[f"part{i}"] for i in range(8)]
    full = run(d, "undivided", source, ["1", "0"])
    audit.match(combine(all_parts, a), full, "primary totals differ")
    print("Both partitions reconstruct every counter exactly.")


if __name__ == "__main__":
    with TemporaryDirectory() as tmp:
        main(Path(tmp))
