"""Exact finite checks for the paired-prime argument. Python 3.9+, no dependencies."""

from fractions import Fraction as Q
from functools import lru_cache
from math import gcd, isqrt


def small_prime(n):
    return n >= 2 and all(n % d for d in range(2, isqrt(n) + 1))


def proper(k, q, r):
    return sorted((1 << i) * b for i in range(k + 1) for b in (1, q, r, q * r))[:-1]


def can_make(divisors, target):
    bits = 1
    mask = (1 << (target + 1)) - 1
    for d in divisors:
        if d > target:
            break
        bits |= (bits << d) & mask
        if bits >> target:
            return True
    return False


def check_deficiency(k, q, r, ds):
    n = (1 << k) * q * r
    for p in (2, q, r):
        b = n // p
        assert sum(d for d in ds if b % d == 0) < 2 * b


def small(k, expected):
    s = (2 << k) - 1
    # All abundant candidates with s<q<r, since (q-s)(r-s)<s(s+1).
    primes = [p for p in range(s + 2, s + s * (s + 1) // 2 + 1, 2) if small_prime(p)]
    counts = [0, 0, 0]
    for i, q in enumerate(primes):
        if q >= 2 * s:
            break
        for r in primes[i + 1 :]:
            e = s * (1 + q + r) - q * r
            if e <= 0:
                break
            counts[0] += 1
            ds = proper(k, q, r)
            n = (1 << k) * q * r
            assert sum(ds) - n == e and e < q * r and e < s * q
            weird = not can_make(ds, e)
            if k <= 4:
                assert weird == (not can_make(ds, n))
            j = e // r
            gap = r * j + s < e < q * (j + 1)
            assert not gap or weird
            if r - q <= s + 1:
                assert gap == weird
            if weird:
                check_deficiency(k, q, r, ds)
                counts[1] += 1
                counts[2] += gap
    assert counts[1] == expected
    print(f"k={k}: abundant={counts[0]} weird={counts[1]} gap={counts[2]}")


# Candidates are screened by Fermat. Actual primality is proved recursively
# by exhibiting a unit of order n-1 modulo n, using full factorization of n-1.
def factor(n):
    if n == 1:
        return []
    for p in (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37):
        if n % p == 0:
            return [p] + factor(n // p)
    if prime(n):
        return [n]
    for c in range(1, 50):
        a = b = 2
        d = 1
        for _ in range(100000):
            a = (a * a + c) % n
            b = (b * b + c) % n
            b = (b * b + c) % n
            d = gcd(a - b, n)
            if d > 1:
                break
        if 1 < d < n:
            return factor(d) + factor(n // d)
    raise ArithmeticError(n)


@lru_cache(None)
def prime(n):
    if n < 10**6:
        return small_prime(n)
    if n % 2 == 0 or any(pow(a, n - 1, n) != 1 for a in (2, 3, 5)):
        return False
    fs = factor(n - 1)
    rem = n - 1
    for p in fs:
        assert prime(p) and rem % p == 0
        rem //= p
    assert rem == 1
    for a in range(2, 1000):
        if pow(a, n - 1, n) == 1 and all(pow(a, (n - 1) // p, n) != 1 for p in set(fs)):
            return True
    raise ArithmeticError("no generator found", n)


def large(k):
    s = (2 << k) - 1
    x = 2 * s
    # Simultaneously enclose H for all 0 < delta <= 10^-6 and X < 2^64.
    # (1+1/20000)^15000 > 2 by just the first three binomial terms.
    assert x < 2**64 and 64 * 15000 < 10**6
    assert 1 + Q(15000, 20000) + Q(15000 * 14999, 2 * 20000**2) > 2
    den = 10**6
    lo, hi = 0, x * den
    while hi - lo > 1:
        u = (lo + hi) // 2
        if u**3 <= x * den**3:
            lo = u
        else:
            hi = u
    h0, h1 = Q(lo, den), Q(hi, den) * Q(20001, 20000)
    assert h0**3 <= x < (h1 * Q(20000, 20001)) ** 3
    A0, A1 = x / h1, x / h0
    rho = Q(1, 100000)
    # Invert F near an interior phase, then search for q,r in the windows.
    F = lambda t: Q(t * t, 2 * (s - t))
    start = int(F(int(A1 * 3 / 2)))
    for period in range(start, start + 2000):
        z = 4 * period + 1
        a0 = (isqrt(z * z + 8 * s * z) - z) // 4
        for a in range(a0 | 1, a0 + 500, 2):
            f = F(a) - period
            if f > Q(27, 100):
                break
            q = x - a
            if f < Q(23, 100) or not prime(q):
                continue
            low, high = (x + a + 2 * F(a) - Q(3, 160) * h for h in (h1, h0))
            for r in range(int(high - rho * h0) + 1, int(low + rho * h0) + 1):
                if not prime(r):
                    continue
                assert Q(6, 5) * A1 < a < Q(9, 5) * A0 and s < q < r
                assert max(abs(r - low), abs(r - high)) <= rho * h0
                assert max(a, high - x) < 4 * A0
                c = (r - x - a) // 2
                assert r == x + a + 2 * c
                T = F(a) - c
                assert h1 / 160 <= T <= h0 / 80
                j = period - c
                e = s * (1 + q + r) - q * r
                assert e == s + 2 * (s - a) * T == q * j + s + q * f - a * T
                assert j > 0 and r * j + s < e < q * (j + 1) < q * r
                ds = proper(k, q, r)
                assert sum(ds) - (1 << k) * q * r == e
                check_deficiency(k, q, r, ds)
                # Independent exact test: for every y with ry <= E, take
                # the largest possible x, and check that z still exceeds s.
                assert all((e - y * r) % q > s for y in range(e // r + 1))
                print(
                    f"k={k}: q={q} r={r} E={e} j={j} lower_margin={e - r * j - s} upper_margin={q * (j + 1) - e}"
                )
                # Control: keep q but decrease r by 2b until the excess
                # admits the explicit representation q*(j+b)+z with z <= s.
                minimum = (e - q * j - s + a - 1) // a
                for b in range(minimum, minimum + 1000):
                    r2 = r - 2 * b
                    if not prime(r2):
                        continue
                    e2 = s * (1 + q + r2) - q * r2
                    z2 = e2 - q * (j + b)
                    assert q < x < r2 and 0 < e2 < q * r2
                    assert 0 <= z2 <= s and 0 <= j + b <= s
                    ds2 = proper(k, q, r2)
                    check_deficiency(k, q, r2, ds2)
                    removed = {
                        v * (1 << i)
                        for v, amount in ((1, z2), (q, j + b))
                        for i in range(k + 1)
                        if (amount >> i) & 1
                    }
                    assert removed <= set(ds2) and sum(removed) == e2
                    assert sum(set(ds2) - removed) == (1 << k) * q * r2
                    print(f"  semiperfect control r={r2} E={e2} = q*{j + b} + {z2}")
                    return
                raise ArithmeticError("no control found", k)
    raise ArithmeticError("no pair found", k)


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("run without -O")
    for k, expected in enumerate([1, 1, 5, 3, 10, 23, 29], 1):
        small(k, expected)
    for k in [46, 54, 61]:
        large(k)
