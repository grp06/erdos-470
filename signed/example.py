"""Recover a literal sum for the six new primes in quarter.md."""
from math import isqrt, prod


def prime(p):
    return p > 1 and all(p % a for a in range(2, isqrt(p) + 1))


def main():
    if not __debug__:
        raise RuntimeError("Enable assertions")
    m, gap_prime = 35595, 659
    proper = {w for w in range(1, m) if m % w == 0}
    assert prime(gap_prime) and m % gap_prime
    gap_excess = (m + sum(proper)) * (gap_prime + 1) - 2 * m * gap_prime
    assert sum(proper) == 35541 < gap_excess == 35550 < m
    keep = (proper - {1, 21, 63, 565}) | {gap_prime}
    assert sum(keep) == gap_excess and all(m * gap_prime % w == 0 for w in keep)
    print("Gap example", m, gap_prime, sum(proper), gap_excess)

    primes = [631, 641, 643, 647, 653, 659]
    q = 2221
    assert all(prime(p) for p in primes + [q])
    assert primes == sorted(set(primes)) and 624 < primes[0] < primes[-1] < q
    scales = [1]
    for p in primes:
        scales += [p * v for v in scales]
    scales.sort()
    h = 315 * prod(primes)
    s = 624 * sum(scales)
    n = h * q
    excess = s * (q + 1) - 2 * n
    assert s < 2 * h and h <= 2 * excess and 30 * excess <= 29 * h
    assert all((2 * n + excess) * (v - 1) < 2 * n * v
               for v in (13, 6, 8, *(p + 1 for p in primes), q + 1))
    # Coefficients from −150 through 150 on the four smallest scales.
    choices = []
    bits = 1
    start = scales[:4]
    for d in start:
        for a in (1, 2, 4, 8, 16, 32, 64, 128, 45):
            choices.append((bits, a, d))
            bits |= bits << (a * d)
    center = 150 * sum(start)
    upper = bits >> center
    radius = ((upper + 1) & -(upper + 1)).bit_length() - 2
    assert radius >= 0
    assert ((bits >> (center - radius)) + 1) % (1 << (2 * radius + 1)) == 0
    print("First scales", start, "radius", radius)
    rest = []
    for d in scales[4:]:
        assert d <= 2 * radius + 1
        rest.append((d, radius))
        radius += 150 * d
    target = excess - s // 4
    assert abs(target) <= radius
    signed = {d: -150 for d in start}
    for d, before in reversed(rest):
        coeff = min(150, (target + before) // d)
        target -= d * coeff
        assert -150 <= coeff <= 150 and abs(target) <= before
        signed[d] = coeff
    target += center
    for old, a, d in reversed(choices):
        if not (old >> target) & 1:
            signed[d] += a
            target -= a * d
            assert (old >> target) & 1
    assert target == 0
    # Expand every coefficient to distinct proper divisors of 315.
    representations = {0: ()}
    for t in range(1, 315):
        if 315 % t == 0:
            representations.update({x + t: terms + (t,) for x, terms in representations.items()})
    terms = [d * w for d in scales for w in representations[156 + signed[d]]]
    assert all(1 <= w < h and h % w == 0 for w in terms)
    assert len(terms) == len(set(terms)) and sum(terms) == excess
    print("n", n, "removed", q, "H", h, "terms", len(terms), "excess", excess)
    print("Coefficients in increasing divisor order", *(156 + signed[d] for d in scales))


if __name__ == "__main__":
    main()
