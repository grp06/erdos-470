"""Small seeds and exact checks of the constants used in the proof."""
from fractions import Fraction as F
from math import isqrt


def divisors(m):
    low = [t for t in range(1, isqrt(m) + 1) if m % t == 0]
    return low + [m // t for t in reversed(low) if t * t != m]


def sigma(m):
    return sum(divisors(m))


def seed(m, radius, fixed):
    ds = divisors(m)
    s = sum(ds)
    assert s < 2 * m and s % 4 == 0
    c = s // 4
    bits = 1
    for d in ds[:-1]:
        bits |= bits << d
    assert (bits >> (c - radius)) % (1 << (2 * radius + 1)) == (1 << (2 * radius + 1)) - 1
    if m in (315, 1155, 1365):
        full = bits | (bits << m)
        assert all(full >> k & 1 for k in range(3, 622, 6))
    for p in fixed:
        assert m % p == 0 and sigma(m * p) > 2 * m * p
    print(m, s, c, radius, "covered", c - radius, c + radius)


def main():
    if not __debug__:
        raise RuntimeError("Enable assertions")
    seed(105, 21, [])
    seed(315, 150, [3, 5, 7])
    seed(1155, 550, [3, 5, 7, 11])
    seed(1365, 648, [3, 5, 7])
    seed(17745, 8450, [3, 5, 7])
    alpha = F(648, 1365)
    assert F(1, 2) - alpha == F(23, 910)
    assert F(672, 1365) + alpha == F(88, 91)
    assert 21 * alpha > F(10, 7) == 3 * F(10, 21)
    assert F(10, 7) - F(928, 1000) == F(438, 875) > F(1, 2)
    assert F(925, 1000) + F(1, 598) < F(928, 1000)
    assert F(315, 100) ** 2 < 600 * F(15, 100) ** 2
    assert 1 / (1 - F(143, 15000)) < F(101, 100)
    assert F(101, 100) * F(143, 30000) < F(5, 1000)
    print("Numerical constants passed")


if __name__ == "__main__":
    main()
