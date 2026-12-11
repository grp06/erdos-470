# When several large primes work together

Take an odd abundant n and divide by its largest prime q. Suppose
the result M is deficient and divisible by 315, 1155 or 1365.
Write E=σ(n)−2n for the amount the proper divisors overshoot n.
Leaving out a selection worth E would give n exactly.

1. [Deleting q](quarter.md) works for E/M in [23/910,88/91] or that interval shifted up by one.
2. [In the gap](gap.md) where all the proper divisors of M together give less than E, but M itself is too big, the full list on n always succeeds.
3. If n is weird and E≥23M/910, it needs [at least 2,861,414,590 distinct prime factors](gap.md). This count also uses a [finite computation](../earlytie/README.md).

The proofs have no bound on the sizes, number or exponents of the
primes. They are written proofs. They do not settle whether an odd
weird number exists or whether some prime deletion always works.

## The signed sum theorem

Let K≥150 be an integer. On each positive divisor of an odd number
put an independent integer coefficient from −K through K. We say
the list has radius R if these weighted sums include every integer
of absolute value at most R.

**If Σ K/p over the distinct prime divisors of an odd Q exceeds
.928, there is a divisor U>1 with gcd(U,Q/U)=1 whose divisors
have radius KU.** Thus U keeps either all or none of the copies of
each prime. The [application](quarter.md) converts signed coefficients
to sums of distinct positive divisors.

### Start on squarefree products

A prime p≤2K+1 suffices by itself, since successive powers fit
starting at 1. Assume all primes exceed 2K+1. Keep an initial
segment of their increasing list just long enough to pass .928.
Its mass Σ K/p is below 1.43. For a squarefree product C of primes
from this list write R for a radius on its proper divisors alone.
We seek R/C≥1/2.

Suppose no such product exists. By [the pair and triple bounds](blocks.md)
every pair weighs less than .70 and every triple less than .78.
Split at ratios greater than 2K. A group is productive if we can
obtain R/C at least its mass, with 2R at least the square of
its largest prime.

If the first two primes x,y weigh at least 1/2, use the last
construction in [the block proof](blocks.md). It makes the first
group productive unless one of two things happens.

* The third prime is absent or exceeds .30xy. Set aside the pair.
  Any remaining prime exceeds 2.4K² since xy≥(2K/.70)².
* Otherwise the fourth prime is absent or exceeds 2Ky. Set aside
  the triple. Any remaining prime exceeds 4K².

Restart grouping after the set-aside terms. If the first group was
productive, process only the later groups by the following test.
If the first pair weighs less than 1/2, or there is no pair,
use the test on all groups.

### Test each group

In a group put aᵢ=pᵢ/K. Call the first index i before its end with

    2K Σⱼ₌₁ⁱ min(aⱼ, j(j+1)−aⱼ) ≥ aᵢ₊₁

a success. A group with no success is called unsuccessful.
By [the block proof](blocks.md), success gives productivity,
with just one possible exception. Every tested pair weighs less
than 1/2, so i≥3. At i=3, if the first three weigh less than 1/2
and the fifth prime is absent or exceeds 2K times the third,
set aside the first four. Their mass is below 2/3 since the fourth
weighs less than 1/6.

This requires pᵢ<12K, so can happen only at the beginning.
Restart grouping after these four primes. The first remaining
prime exceeds 4K². Treat any set-aside terms as a single group.
Their internal ratios are at most 2K. No further exception is possible.

### Combine the groups

Take the rightmost productive group. Prepend smaller primes in
decreasing order while R/C≥1/(2p) for the prime p being added.
The [extension argument](blocks.md) increases R/C by at least K/p
and preserves the squared bound. In particular it always consumes
an entire group once entered. Every step across a ratio at most
2K is possible.

If this stops just after a prime p that cannot be prepended, discard
the consumed portion, charging less than 1/(2p) for its combined
mass. Repeat on the prefix ending at p. Keep all untouched unsuccessful
groups for the final count. Each blocked boundary has ratio above
2K, so consecutive charged primes differ by a factor above 2K.
All charges together sum to less than 1/(2(2K−1)).

Now apply [the estimates for unsuccessful lists](mass.md).

* If a productive group reaches the beginning, its consumed portion
  weighs less than 1/2 by assumption. Later unsuccessful groups start
  above 4K² and weigh at most 3.15/√(4K).
* If a set-aside group survives, bound it and the following
  unsuccessful groups by .70+3.15/√(2.4K) for a pair, or
  .78+3.15/√(4K) otherwise.
* If neither happens, the remaining unsuccessful groups have mass
  below .925. Deleting intervening groups has kept the separating
  ratios above 2K. Their first pair weighs less than 1/2, since
  either the original pair did, or the group containing that
  pair was consumed and the surviving list starts above 2.4K².

In all cases, including charges, the total is below .928. This
contradicts our choice of the initial segment.

### Restore arbitrary powers

Adjoin the top of the successful product. The full radius divided
by the product is now at least K+1/2. Restore the selected primes
to their exponents in Q. At a current product C with pᵃ exactly
dividing C, multiply by p. Use p times the full list for multiples
of p. For the other terms, choose a representative of the required
residue modulo p from the original interval and erase all its terms
divisible by p. This leaves a valid sum bounded in absolute value
by Kσ(C/pᵃ), on a disjoint list. Thus the normalized radius
decreases by at most K I(C/pᵃ)/pᵃ⁺¹ where I(w)=σ(w)/w.

For the final U, the Euler product and initial mass cutoff give
I(U)≤1/(1−1.43/K)<1.01. All decreases together are bounded by

    K I(U) Σ_{p|U} 1/(p(p−1)) ≤ I(U) Σ_{p|U} 1/(2p) < .005.

There is therefore always enough radius to supply the required
residues, and the normalized radius stays above K. This proves
the theorem.

The external ingredients are [Balandraud's theorem](https://arxiv.org/pdf/1702.06419#page=2)
and Cauchy–Davenport. In this directory run

    python3 -IB check.py
    python3 -IB constants.py
    python3 -IB example.py
    python3 -IB ../earlytie/verify.py

The first three check the seeds, numerical inequalities and two
examples. The fourth replays the calculation through 2³⁰ used
only for the prime count. The mathematical arguments themselves
are not formalized in Lean.
