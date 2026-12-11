"""Decide weirdness for a small integer by exact subset sums."""

import argparse
from math import isqrt


def proper_divisors(n):
    pairs = ((d, n // d) for d in range(1, isqrt(n) + 1) if n % d == 0)
    return sorted({x for pair in pairs for x in pair if x < n})


def classify(n):
    divisors = proper_divisors(n)
    total = sum(divisors)
    excess = total - n
    if excess <= 0:
        return total, "perfect" if excess == 0 else "deficient"

    # The chosen divisors sum to n iff the rest sum to the excess.
    # Bit i says whether a subset of the divisors seen so far makes i.
    target = min(excess, n)
    bits = 1
    mask = (1 << (target + 1)) - 1
    for d in divisors:
        if d > target:
            break
        bits |= (bits << d) & mask
        if bits >> target:
            return total, "semiperfect"
    return total, "weird"


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("numbers", nargs="*", type=int, default=[12, 70, 8925, 3963968])
    numbers = parser.parse_args().numbers
    if any(not 1 <= n <= 10_000_000 for n in numbers):
        parser.error("For the bitset demo, enter integers between 1 and 10,000,000.")
    for n in numbers:
        total, answer = classify(n)
        print(f"{n:,} is {answer}. Proper divisors total {total:,} ({total - n:+,}).")
