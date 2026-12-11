"""Check short, arbitrary lists and compare with direct sums to the original target."""

import sys
from bisect import bisect_right
from fractions import Fraction
from itertools import pairwise
from math import prod
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import finite as search


def sums(weights):
    found = {0}
    for w in weights:
        found.update([v + w for v in found])
    return found


trials = 0
for mask in range(1, 1 << 13):
    weights = [j + 1 for j in range(13) if mask >> j & 1]
    for stop in (1, 3, 5, 24):
        h, width, gap = search.interval(weights, stop)
        used = []
        for w in weights:
            used.append(w)
            if sum(used) >= width + 2 * h:
                break
        assert sum(used) == width + 2 * h
        found = sorted(sums(used))
        assert max(b - a for a, b in pairwise(found)) == gap
        assert set(range(h, h + width + 1)).issubset(found)
        trials += 1
print("List and stopping-point pairs", trials)

limit = 12000
lists = [[] for _ in range(limit + 1)]
for d in range(1, limit + 1):
    for multiple in range(d, limit + 1, d):
        lists[multiple].append(d)
weird = []
for n, ds in enumerate(lists[1:], 1):
    excess = sum(ds) - 2 * n
    assert excess <= 100000
    # The target here is n itself. Stop after the first hit.
    found = {0}
    for w in reversed(ds[:-1]):
        found.update([x + w for x in found if x + w <= n])
        if n in found:
            break
    assert search.direct(ds, excess) == (n in found)
    if n in found or excess <= 0:
        continue
    weird.append(n)
    parts = []
    for p in [2] + search.PRIMES:
        if n % p:
            continue
        pp = [1, p]
        while n % (pp[-1] * p) == 0:
            pp.append(pp[-1] * p)
        parts.append(pp)
    for length in range(2, len(parts) + 1):
        prefix = parts[:length]
        b = prod(pp[-1] for pp in prefix)
        largest = prefix[-1][1]
        target = Fraction(sum(ds) - 1, n)
        assert not search.scaled(lists[b], largest, 1, len(parts) - length, 0, target)
        assert not search.group(
            prefix,
            bisect_right(search.PRIMES, largest),
            Fraction(sum(lists[b]), b),
            target,
        )
assert 70 in weird and 836 in weird and 945 not in weird and 8925 not in weird
print("Direct checks", limit, "weird inputs", weird)
