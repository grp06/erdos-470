"""Exact finite inequalities and prime-pair checks for seventy.md. Standard library."""

from fractions import Fraction as F
from math import isqrt

if not __debug__:
    raise RuntimeError("Run with assertions enabled.")


def prime(n):
    return n >= 2 and all(n % d for d in range(2, isqrt(n) + 1))


def dilate(a, p):
    # Add 0 through 134 copies by shifts totaling 127+7.
    for j in (1, 2, 4, 8, 16, 32, 64, 7):
        a |= a << (p * j)
    return a


def pair(p, q, L):
    bits = dilate(dilate((1 << 135) - 1, p), q)
    mid = 67 * (1 + p + q)
    # By symmetry only check the left half of the central interval.
    h = ((~bits) & ((1 << (mid + 1)) - 1)).bit_length()
    return 2 * (mid - h) >= L * (p + q)


def y(i):
    return 68 if i == 1 else 1 + 33 * i * i


def run():
    rows = {0}
    for d in range(1, 71):
        if 70 % d == 0:
            rows |= {d + x for x in rows}
    assert rows == set(range(145)) - {4, 140}
    assert 69 == 35 + 14 + 10 + 7 + 2 + 1
    for n, ds in [
        (140, [7, 28, 35, 70]),
        (350, [1, 5, 14, 35, 50, 70, 175]),
        (490, [2, 5, 7, 14, 49, 70, 98, 245]),
    ]:
        assert sum(ds) == n and len(ds) == len(set(ds))
        assert all(0 < d < n and n % d == 0 for d in ds)
    B = 2500
    P = [p for p in range(149, B + 1) if prime(p)]
    f = F(74, 134)
    s = F(134, 60)
    # Upper bound on weighted deficit from i>k.
    tail = {400: F(268, 132 * 400) / f}
    for i in range(400, 0, -1):
        p = max(B, 2 * y(i))
        tail[i - 1] = tail[i] + F(268 * (p - y(i)), p * p) / f
    for lim, L in [(1500, 85), (B, 60)]:
        V = [p for p in P if p <= lim]
        fail = {p: {q for q in V if p < q and not pair(p, q, L)} for p in V}
        count = 0
        best = (F(-1), ())

        def visit(C, seq=(), mass=F(0), excess=F(0), loss=L, graph=fail):
            nonlocal best, count
            count += 1
            k = len(seq)
            value = mass
            if loss == 60:
                value += 134 * max(0, excess) / (f * B * B) + tail[k]
            best = max(best, (value, seq))
            for p in C:
                visit(
                    C & graph[p],
                    seq + (p,),
                    mass + F(134, p),
                    excess + 2 * max(0, p - y(k + 1)) - f * p,
                )

        visit(set(V))
        # Recursion only enters increasing cliques, since fail[p] has only q>p.
        upper = (best[0] * 10**6) // 1 + 1
        assert count == (4967 if L == 85 else 23727)
        print(
            "limit",
            lim,
            "L",
            L,
            "primes",
            len(V),
            "failed pairs",
            sum(map(len, fail.values())),
            "cliques",
            count,
            "worst prefix",
            best[1],
            "bound <",
            f"{upper // 10**6}.{upper % 10**6:06}",
            flush=True,
        )
        assert best[0] < (F(1572, 1000) if L == 85 else F(221, 100))
    assert F(1572, 1000) < F(134, 85) and F(221, 100) < s
    assert F(77, 10) ** 2 < 60
    overhead = F(16, 1000) * 60 / 59 + 2 * s / 59
    assert F(16, 1000) > s / 149
    for base, Y in [(F(134, 85), 60 * 149), (s, 60 * 1500)]:
        total = base + overhead + F(536, isqrt(132 * Y)) / f * F(77, 67)
        print("Y", Y, "total upper bound", str(total), "approx", float(total))
        assert total < F(27, 10)
    print("abundancy upper bound", F(72, 35) * 134 / (134 - F(27, 10)))
    assert F(72, 35) * 134 / (134 - F(27, 10)) < F(21, 10)


if __name__ == "__main__":
    run()
