"""Independent integer check for the four examples in PrimeRanks.lean.

Run with Python 3.11 or newer. A mask selects positions among the sorted
divisors left after removing the given prime. The Lean proof encodes its
witnesses separately and verifies the impossibility tests in general.
"""
from itertools import combinations
from math import isqrt, prod

if not __debug__:
    raise RuntimeError("Run with assertions enabled")

EXAMPLES = [
    (271991567, 651971495359, 106375469231561831867, {
        5:  0x361052200080091040d600103000220d87a843054,
        7:  0x3a0840004000010427348010040061041f8d44457,
        11: 0x3f04401000001d0a061e1001040240ab1f2e048e7,
    }),
    (271893301, 4877077506121, 10332241251296775761, {
        5:   0xad7fadfffefefdff7fa6140805104803eaa1b9ffa9,
        547: 0x16f8c41608000084020a7ff9248042202840a844dfbe,
    }),
    (275429029, 21088583161, 5741335494797205491, {
        3: 0x1c003e882000a8284028a0080a082232110640007,
    }),
    (353431423, 1178251577, 638974561051285567, {
        638974561051285567: 0xfefef7fefeffffbd6fefdffff7fffdfffffffbffffefdffb7effdff7ffdfedf5,
    }),
]

# Full prime factorizations of x-1 and a unit of that order modulo x.
CERT = {
    638974561051285567: (5, [2, 3, 1931, 40787, 1352160613]),
    106375469231561831867: (6, [2, 2539651, 20942930589983]),
    20942930589983: (10, [2, 379, 1753, 15761093]),
    10332241251296775761: (3, [2, 2, 2, 2, 5, 129153015641209697]),
    129153015641209697: (3, [2, 2, 2, 2, 2, 23, 4933, 6637, 5359741]),
    5741335494797205491: (6, [2, 5, 11, 52193959043610959]),
    52193959043610959: (7, [2, 7, 3851, 36779, 26321993]),
}


def check_prime(x: int) -> None:
    """A unit of order x−1 forces x prime. Check the smaller factors recursively."""
    assert x >= 2
    if x not in CERT:
        assert all(x % j for j in range(2, isqrt(x) + 1))
        return
    g, factors = CERT[x]
    assert prod(factors) == x - 1 and pow(g, x - 1, x) == 1
    for f in set(factors):
        check_prime(f)
        assert pow(g, (x - 1) // f, x) != 1


def exclude(ds: list[int], e: int, p: int, r: int, q: int) -> str:
    # Each divisor can appear at most once. Those above the target cannot help.
    if sum(v for v in ds if v <= e) < e:
        return "insufficient total"

    # Write e = A + qB. Here A uses exactly the weights without q.
    cap = sum(v for v in ds if v % q)
    low = max(0, (e - cap + q - 1) // q)
    high = e // q
    if low > high:
        return "no possible B"

    # If B is smaller than r, writing B = X + pY reveals a gap between
    # successive p multiples. X can only use divisors without p, r or q.
    core = [v for v in ds if v % p and v % r and v % q]
    if high < r and high // p * p + sum(core) < low:
        return "gap between multiples of p"

    # In the remaining cases p was deleted. Then A = X + rY on the core.
    # Each possible X either exceeds the total, lies in the middle gap,
    # or would require the largest divisor plus an impossible sum of two.
    assert all(v % p for v in ds)
    m, total = core[-1], sum(core)
    assert m % 2 == 1 and total < 2 * m
    for b in range(low, high + 1):
        z = (e - q * b) % r
        assert z + r > total
        assert z > total or total - m < z < m or z == m + 2
    return f"all {high - low + 1} residues excluded"


def check(p: int, r: int, q: int, masks: dict[int, int]) -> set[int]:
    primes = [3, 5, 7, 11, 547, 1291, p, r, q]
    assert primes == sorted(set(primes)) and set(masks) <= set(primes)
    for x in primes:
        check_prime(x)
    n = prod(primes)
    ds = sorted(prod(u) for k in range(10) for u in combinations(primes, k))
    assert len(ds) == len(set(ds)) == 512 and ds[-1] == n
    e = sum(ds) - 2 * n
    assert e > 0 and n % 2 == 1
    print(f"n = {n}    excess = {e}")
    ranks = set()
    for rank, x in enumerate(primes, 1):
        remaining = [d for d in ds if d % x]
        assert sum(remaining) < 2 * (n // x)
        if x in masks:
            assert 0 <= masks[x] < 1 << len(remaining)
            w = {d for i, d in enumerate(remaining) if masks[x] >> i & 1}
            assert sum(w) == e and all((n // x) % d == 0 for d in w)
            assert sum(d for d in ds[:-1] if d not in w) == n
            ranks.add(rank)
            result = f"works with {len(w)} terms"
        else:
            result = exclude(remaining, e, p, r, q)
        print(f"  {rank}. {x}   {result}")
    assert ranks
    return ranks


if __name__ == "__main__":
    hits = [check(*row) for row in EXAMPLES]
    for k, expected in [(2, []), (3, [(1, 2, 9)])]:
        choices = list(combinations(range(1, 10), k))
        passed = [c for c in choices if all(row.intersection(c) for row in hits)]
        assert passed == expected
        print(f"{len(passed)} of {len(choices)} fixed choices work on all four inputs", passed)
