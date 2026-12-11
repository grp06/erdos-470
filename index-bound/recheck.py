"""Reconstruct the group certificates without skipping t or trusting the interval routines."""

import runpy
from fractions import Fraction as F
from functools import cache
from itertools import pairwise, product
from math import prod
from pathlib import Path

base = Path(__file__).resolve().parent
ns = runpy.run_path(str(base / "finite.py"))
P = ns["PRIMES"]
group = ns["group"]


@cache
def tails(i, left):
    rest = P[i : i + left]
    factors = [F(1)]
    squares = F(1)
    for p in rest:
        factors.append(factors[-1] * F(p, p - 1))
        squares *= F(p * p, p * p - 1)
    return factors, squares


@cache
def outside(y, k):
    B = F(y, y - k) if y > k else None
    out = [p for p in P if p > y][:k] if y < P[-1] else []
    if len(out) == k:
        fac = prod(F(p, p - 1) for p in out)
        B = min(fac, B) if B else fac
    assert B
    return B


# distinct implementation: try the full range from t=0..left for each cut on all positive calls
def rows_interval(rows, depth):
    total = 0
    bits = 1
    for j, d in enumerate(rows):
        if j >= depth or d > 20000:
            break
        bits = bits | (bits << d)
        total += d
    else:
        j = len(rows)
    # left end by binary search for the longest central covered interval
    top = total // 2
    a, b = 0, top + 1
    while a < b:
        c = (a + b) // 2
        if ((bits >> c) & ((1 << (top - c + 1)) - 1)) == (1 << (top - c + 1)) - 1:
            b = c
        else:
            a = c + 1
    h = a
    for d in rows[j:]:
        if d > total - 2 * h + 1:
            return
        total += d
    return h, total - 2 * h


def test(parts, i, C, bound):
    left = 78 - len(parts)
    rest = P[i : i + left]
    factors, squares = tails(i, left)
    assert C == prod(
        F(pp[1], pp[1] - 1)
        if pp[1] != 2 and pp[-1] * pp[1] > 383
        else F(sum(pp), pp[-1])
        for pp in parts
    )
    assert parts[-1][1] == P[i - 1]
    assert all(pp[1] % 2 == 1 for pp in parts[1:])
    for cut in range(1, min(len(parts) - 1, 6)):
        primes = [pp[1] for pp in parts[cut:]]
        small = [prod(z) for z in product(*parts[:cut])]
        s = sorted(small)
        if s[-1] > 10**6:
            break
        K = sum(s)
        gap = max(x - sum(s[:a]) for a, x in enumerate(s))
        D = C * prod(F(p, p + 1) for p in primes) * squares
        if D * F(K + gap, K) > bound:
            continue
        if any(q * gap > p * K for p, q in pairwise(primes)):
            continue
        rows = sorted(a * b for a in s for b in [1] + primes)
        middle = rows_interval(rows, 28 if len(primes) < 5 else 72)
        if not middle:
            continue
        h, W = middle
        if h > prod(primes) or W < primes[-1] * gap:
            continue
        X = min(W + 1, K * primes[-1]) // gap
        for t in range(left + 1):
            y = max(X, K * rest[t - 1] // gap) if t else X
            B = outside(y, left - t)
            if C * factors[t] * B <= bound:
                continue
            width = W + K * sum(rest[:t])
            first = next(
                (
                    prod(primes[:j])
                    for j in range(1, len(primes) + 1)
                    if prod(primes[:j]) * gap > width
                ),
                None,
            )
            if not first:
                if not t:
                    continue  # Then U is itself within the width.
                first = max(prod(primes) * rest[0], width // gap + 1)
            if D * B * (1 + (gap + F(2 * h, first)) / K) > bound:
                break
        else:
            return True
    return False


sn = 0


def instrument(*args):
    global sn
    got = group(*args)
    if got:
        sn += 1
        assert test(*args), args
        if sn % 50000 == 0:
            print("through", sn, flush=True)
    return got


ns["verify"].__globals__["group"] = instrument
ns["verify"](False, F(2048, 1000), 6144, 383)
assert sn == 8399
print(f"{sn} odd group certificates reconstructed")
sn = 0
ns["verify"](True, F(2099, 1000), 8192, 383)
assert sn == 627957
print(f"{sn} even group certificates reconstructed")
