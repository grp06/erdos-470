"""Small divisors and all fixed inequalities in transfer.md and cut.md."""

from fractions import Fraction as F
from itertools import product
from math import comb, isqrt, lcm, prod

if not __debug__:
    raise RuntimeError("Run with assertions enabled.")

primes = [p for p in range(2, 380) if all(p % k for k in range(2, isqrt(p) + 1))]
assert len(primes) == 75 and primes[-1] == 379


def powers(p):
    b = sigma = 1
    while b <= 46:
        yield b, sigma
        b *= p
        sigma = p * sigma + 1


small = [p for p in primes if p <= 46]
L = lcm(*range(1, 47))
peak = count = 0
for terms in product(*(powers(p) for p in small)):
    count += 1
    n = prod(v for v, _ in terms)
    if 1000 * prod(s for _, s in terms) > 2010 * n:
        continue
    if any(n % p == 0 and p < 2 * terms[0][0] for p in small[1:]):
        continue
    total = 0
    for v in range(1, 47):
        if n % v == 0:
            total += L // v
            if total + L // v > peak:
                peak = total + L // v
                argmax = (n, v)
assert count == 147456 and F(peak, L) == F(1681, 836) < F(2011, 1000)
print("Small divisor patterns", count, "maximum", F(peak, L), "at", argmax)

X = 576 * 2**11
k, t, ell = 75, 4, 11
b, h = k * ell, F(2 * k * ell, 5)
N = 2**k
B = prod(primes)
assert B > X ** (4 * t) and B > (10**6 * N * X**t) ** 2
assert X < 2 ** (2 * ell) and comb(k, t) >= X
assert 4 * k * (k + 1) * (X + 1) ** 2 * h + h * (16 * X) ** 2 < F(N, 4 * b)
assert F(8, 3) ** 5 > 2**7 and F(12, 100) * b > k + 10
assert 2**20 < X < 2**21
assert 2 ** (4 * 21) > 2**19 * 21**6 and F(22, 21) ** 6 < 2**4
assert 4 * 8 * 8 * (4 * 8 * 9 * 4 + 256) < 2**19
assert 2 ** (2 * 21 * (21 - 5)) > 10**6
print("Cube constants verified")

u = F(1000001, 1000000)
ratio = F(378, 379)
assert 1 - F(21, X) > ratio**3
assert F(11 * 21, X - 1) / (1 - F(2, X + 1)) < F(2, 10000)
for num, cost, p, m, goal in [(2048, 2010, 173, 1, 2050), (2099, 2010, 173, 2, 2100)]:
    d, c = F(num, 1000), F(cost, 1000)
    a = d * ratio**3
    y = F(p - 1, p)
    z = 46 * p**m
    assert a * y**m > F(2011, 1000) + u - 1
    assert a * y ** (m - 1) > c + u / 46
    assert a * ratio > 2 * u and a - u / z > 2
    assert F(3 * z, 2 * z - 1) + u / 2 < F(201, 100)
    result = d / (1 - F(402, 100 * z) - F(2, 10000))
    assert result < F(goal, 1000)
    print("Cutoff", z, "upper bound", result, "approximately", float(result))
