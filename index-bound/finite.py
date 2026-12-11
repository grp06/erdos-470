"""Exact prime and exponent search for the two inputs in transfer.md."""

from bisect import bisect_right
from collections import Counter
from fractions import Fraction as F
from functools import cache
from itertools import pairwise
from math import isqrt, prod

if not __debug__:
    raise RuntimeError("Run with assertions enabled.")

LIMIT = 78
PRIMES = [
    p for p in range(3, 12000, 2) if all(p % j for j in range(3, isqrt(p) + 1, 2))
]
FACTORS = [F(1)]
SQUARES = [F(1)]
for prime in PRIMES:
    FACTORS.append(FACTORS[-1] * F(prime, prime - 1))
    SQUARES.append(SQUARES[-1] * F(prime**2, prime**2 - 1))


@cache
def euler(i, count):
    assert count >= 0
    return FACTORS[i + count] / FACTORS[i]


def interval(weights, stop):
    """Return endpoint loss, width, maximum step for the rows used."""
    bits = 1
    total = gap = used = 0
    for d in weights:
        if used == stop or d > 20000:
            break
        bits |= bits << d
        gap = max(gap, d - total)
        total += d
        used += 1
    h = ((~bits) & ((1 << (total // 2 + 1)) - 1)).bit_length()
    for d in weights[used:]:
        if d > total - 2 * h + 1:
            break
        total += d
    return h, total - 2 * h, gap


def direct(ds, excess):
    if not 0 <= excess <= 100000:
        return False
    bits = 1
    for d in ds[:-1]:
        if d > excess:
            break
        bits |= bits << d
    return bool((bits >> excess) & 1)


def scaled(ds, largest, loss, left, ceiling, target):
    b = ds[-1]
    for stop in (24, 48, 96):
        h, width, gap = interval(ds[:-1], stop)
        if h <= b and width * largest >= b:
            break
    else:
        return False
    x = (width + 1) // gap
    if (ceiling and x < ceiling) or x <= left:
        return False
    threshold = 2 * b
    acc = 0
    for r in ds:
        if r * width >= b:
            break
        acc += b // r
        threshold = max(threshold, acc + b // r)
    return F(threshold + 2 * h, b) * loss * F(x, x - left) <= target


def group(parts, i, cap, target):
    """Second test in finite.md. We need at least two known primes after m."""
    left = LIMIT - len(parts)
    small = [1]
    for cut in range(1, min(len(parts) - 1, 6)):
        small = sorted(d * v for d in small for v in parts[cut - 1])
        if small[-1] > 10**6:
            break
        ps = [powers[1] for powers in parts[cut:]]
        k = gap = 0
        for d in small:
            gap = max(gap, d - k)
            k += d
        correction = (
            cap * F(prod(ps), prod(p + 1 for p in ps)) * SQUARES[i + left] / SQUARES[i]
        )
        if correction * (1 + F(gap, k)) >= target:
            continue
        if any(gap * q > k * p for p, q in pairwise(ps)):
            continue
        rows = sorted(d * v for d in small for v in [1] + ps)
        h, width, _ = interval(rows, 28 if len(ps) < 5 else 72)
        if width + 2 * h != k * (1 + sum(ps)) or width < gap * ps[-1] or h > prod(ps):
            continue
        x = min(width + 1, k * ps[-1]) // gap
        # t is a lower bound on the number of new bases in U.
        t = 0
        while t <= left:
            y = x if t == 0 else max(x, k * PRIMES[i + t - 1] // gap)
            start = min(bisect_right(PRIMES, y), len(PRIMES) - left + t)
            outside = euler(start, left - t)
            if y > left - t:
                outside = min(outside, F(y, y - left + t))
            width_t = width + k * sum(PRIMES[i : i + t])
            first = 1
            for p in ps:
                first *= p
                if first * gap > width_t:
                    break
            else:
                first = max(first * PRIMES[i], width_t // gap + 1)
            if correction * outside * (1 + (gap + F(2 * h, first)) / k) <= target:
                return True
            # Jump over consecutive counts ruled out by the Euler product alone.
            limit = target * FACTORS[i] / (outside * cap)
            new = bisect_right(FACTORS, limit, i + t, i + left + 1) - i
            if new == t:
                break
            t = new
        else:
            return True
    return False


def verify(even, target, cutoff, power_limit, smooth=False):
    end = bisect_right(PRIMES, cutoff)
    assert end + LIMIT <= len(PRIMES)
    counts = Counter()

    def visit(ds, sigma, parts, cap, i):
        w = len(parts)
        b = ds[-1]
        assert w <= LIMIT and len(ds) <= 2**18, (parts, counts)
        counts["nodes"] += 1
        left = 0 if smooth else LIMIT - w
        if direct(ds, sigma - 2 * b):
            counts["direct"] += 1
            return
        if w > int(even) and scaled(
            ds, PRIMES[i - 1], cap * b / sigma, left, cutoff if smooth else 0, target
        ):
            counts["scaled"] += 1
            return
        if not smooth and group(parts, i, cap, target):
            counts["group"] += 1
            return
        assert cap * euler(end, left) <= target, (parts, counts)
        if w == LIMIT:
            assert not smooth
            return
        for j in range(i, end):
            span = end - j if smooth else left
            if cap * euler(j, span) <= target:
                break
            p = PRIMES[j]
            if p == 7 and b % 10 == 0:
                continue
            pp = [1, p]
            while True:
                last = pp[-1] * p > power_limit
                factor = F(p, p - 1) if last else F(sum(pp), pp[-1])
                upper = cap * factor
                if upper * euler(j + 1, span - 1) > target:
                    child = sorted(d * v for d in ds for v in pp)
                    visit(child, sigma * sum(pp), parts + [pp.copy()], upper, j + 1)
                if last:
                    break
                pp.append(pp[-1] * p)

    if even:
        for a in range(1, 14):
            v = 2**a
            i = bisect_right(PRIMES, 2 * v - 1)
            if (smooth and i >= end) or (
                not smooth and 2 * euler(i, LIMIT - 1) <= target
            ):
                break
            powers = [1 << e for e in range(a + 1)]
            visit(powers, 2 * v - 1, [powers], F(2 * v - 1, v), i)
            print("through exponent", a, counts["nodes"], flush=True)
        else:
            raise AssertionError("No bound on the power of two")
    else:
        visit([1], 1, [], F(1), 0)
    print(
        "even" if even else "odd",
        target,
        "smooth" if smooth else "78 primes",
        dict(counts),
        flush=True,
    )


if __name__ == "__main__":
    verify(False, F(201, 100), 173, 1024, True)
    verify(True, F(201, 100), 173, 1024, True)
    verify(False, F(2048, 1000), 6144, 383)
    verify(True, F(2099, 1000), 8192, 383)
