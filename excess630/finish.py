"""Independent rational verification of the signed prefix records."""

from collections import Counter
from sys import stdin

if not __debug__:
    raise RuntimeError("Run with assertions enabled")
assert 105 * 2**62 < 32865 * 631**5 * 150
assert 105 * 2**62 < 32865 * 631**6
assert 32656 * 631 * 641 * 643 * 647 < 32865 * 630 * 640 * 642 * 646
c = Counter()


def check(a, b, h, k, lower, ray, depth):
    c[depth] += 1
    if a >= b:
        return
    # w + 1/sigma(w^(f-1)) is between U/V and k/(k-h).
    U = b - 105
    V = b - a
    if h < k:
        q = k // (k - h)
        if q < lower:
            return
        if U > q * V:
            # w=q is forced. Necessarily sigma(w^(f-1))<=V/(U-qV).
            s = 1
            while (U - q * V) * s <= V:
                if k - h <= (k - q * (k - h)) * s:
                    break
                s = q * s + 1
            else:
                return
    # Split by broadest unfixed factor. No base left to split means failure.
    if not ray:
        raise ArithmeticError(("unresolved", z, a, b, h, k))
    p, t = min(ray.items(), key=lambda it: it[1] * it[0])
    d = p * t
    rest = ray.copy()
    del rest[p]
    check(a, b, h * (d - 1), k * d, lower, rest, depth + 1)
    rest[p] = d
    check(
        a // ((d - 1) // (p - 1)) * ((p * d - 1) // (p - 1)),
        b * p,
        h,
        k,
        lower,
        rest,
        depth + 1,
    )


for line in stdin:
    z = list(map(int, line.split()))
    assert len(z) == 10 and all(630 < p < q for p, q in zip(z[::2], z[2::2]))
    a = h = 32656
    b = k = 32865
    ray = {}
    for p, e in zip(z[::2], z[1::2]):
        assert e
        t = p ** abs(e)
        g = (t * p - 1) // (p - 1)
        a *= g
        b *= t
        if e > 0:
            h *= p
            k *= p - 1
            ray[p] = t
        else:
            h *= g
            k *= t
    check(a, b, h, k, z[-2] + 1, ray, 0)
assert c[0] == 303273 and sum(c.values()) == 1119605
print(c[0], "boxes,", sum(c.values()), "exact calls, depth", max(c))
