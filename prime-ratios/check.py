"""Check the endpoint test, the small counts and the large pairs with exact integers."""

from bisect import bisect_right
from decimal import Decimal
from math import isqrt
from pathlib import Path
from runpy import run_path

if not __debug__:
    raise RuntimeError("Run with assertions enabled")

HERE = Path(__file__).resolve().parent
base = run_path(str(HERE.parent / "primitive" / "check.py"))
EXPECTED = (1, 1, 5, 3, 10, 23, 29, 53, 115, 210, 394, 683, 1389, 3118)


def sieve(n):
    bits = bytearray([1]) * (n + 1)
    bits[:2] = bytes(2)
    for p in range(2, isqrt(n) + 1):
        if bits[p]:
            bits[p * p :: p] = bytes(1 + (n - p * p) // p)
    return bits


table = sieve(2**21)
primes = [p for p, v in enumerate(table) if v]


def prime_r(n):
    if n < len(table):
        return bool(table[n])
    assert n < len(table) ** 2
    for p in primes:
        if p * p > n:
            return True
        if n % p == 0:
            return False
    raise ArithmeticError(n)


def endpoint(s, q, r, e):
    d, j = q - s, e // r
    h = (r + q // 2) % q - q // 2
    u = (-d * r) % q
    yes = 0 < u < d and 0 < u - j * h < d
    assert yes == all((e - y * r) % q > s for y in range(j + 1))
    if yes:
        b, w = (r - h) // q, (d * r + u) // q
        assert w <= s and r == w * q // d
        assert abs(h) * d > s and j * abs(h) < d and j * j < 2 * d
        assert not d * (b + 1) <= q <= (d + j) * (b + 1)
    return yes


def small(k):
    s = (2 << k) - 1
    total = weird = 0
    for q in primes[bisect_right(primes, s) : bisect_right(primes, 2 * s)]:
        last = (s * (q + 1) - 1) // (q - s)
        assert last < len(table)
        for i in range(bisect_right(primes, q), bisect_right(primes, last)):
            r = primes[i]
            e = s * (q + 1) - (q - s) * r
            yes = endpoint(s, q, r, e)
            if k <= 7:
                ds = base["proper"](k, q, r)
                assert yes != base["can_make"](ds, e)
            weird += yes
            total += 1
    assert weird == EXPECTED[k - 1]
    return total


def by_index(k):
    s = (2 << k) - 1
    count = [0, 0]
    for q in primes[bisect_right(primes, s) : bisect_right(primes, 2 * s)]:
        d = q - s
        high = isqrt(2 * d - 1)
        # E/r < high+1 implies r > S(q+1)/(d+high+1), and w > dr/q.
        low = max(d + 1, s * (q + 1) * d // (q * (d + high + 1)) + 1)
        for w in range(low, s + 1):
            r = w * q // d
            if r <= q or not prime_r(r):
                continue
            e = s * (q + 1) - d * r
            if endpoint(s, q, r, e):
                count[e >= r] += 1
    assert sum(count) == EXPECTED[k - 1]
    print("k", k, "total", sum(count), "below r", count[0], "at least r", count[1])


def control(k, q, r):
    """Exhibit an actual nearby prime with a proper-divisor sum for the number."""
    s = (2 << k) - 1
    d = q - s
    b = (r + q // 2) // q
    a = s - b * d
    u = -d * r % q
    # At step r -> r - 2(b+1), the excess moves by -2a modulo q.
    # Cross the nearer endpoint in that direction, then test for primality.
    steps = (u if a > 0 else d - u) // (2 * abs(a)) + 1
    for j in range(steps, steps + 10000):
        other = r - 2 * (b + 1) * j
        assert other > q
        e = s * (1 + q + other) - q * other
        x, z = divmod(e, q)
        if not (0 <= x <= s and z <= s and base["prime"](other)):
            continue
        ds = set(base["proper"](k, q, other))
        omitted = {
            b << i for b, a in ((1, z), (q, x)) for i in range(k + 1) if (a >> i) & 1
        }
        assert omitted <= ds and sum(omitted) == e
        assert sum(ds - omitted) == (1 << k) * q * other
        assert not endpoint(s, q, other, e)
        print("  control", other, "excess =", x, "* q +", z)
        return
    raise ArithmeticError("No control found")


def examples():
    seen = set()
    for line in (HERE / "examples.txt").read_text().splitlines():
        k, b, q, r = map(int, line.split())
        assert base["prime"](q) and base["prime"](r)
        assert q % 10 == 1 and r % 10 == 9 and (q + r) % (b + 1) == 0
        s = (2 << k) - 1
        n = (1 << k) * q * r
        ds = base["proper"](k, q, r)
        base["check_deficiency"](k, q, r, ds)
        e = sum(ds) - n
        assert s < q < 2 * s and q < r and 0 < e < q * r
        assert e == s * (1 + q + r) - q * r and endpoint(s, q, r, e)
        assert 0 < abs(r - b * q) * 1000 < q
        assert (b, r > b * q) not in seen
        seen.add((b, r > b * q))
        print("k", k, "ratio", Decimal(r) / Decimal(q), "excess", e)
        control(k, q, r)
    assert seen == {(1, True)} | {
        (b, side) for b in (2, 3, 4, 5, 7, 11, 37, 100, 470) for side in (True, False)
    }


if __name__ == "__main__":
    counts = [small(k) for k in range(1, 11)]
    print("direct bitsets", sum(counts[:7]), "direct quotient checks", sum(counts))
    for k in range(1, 15):
        by_index(k)
    examples()
