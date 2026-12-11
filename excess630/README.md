# The excess-630 construction needs at least seven new primes

**No multiplier with six or fewer distinct primes works.** This includes arbitrary powers. The [ProofAtlas question](https://www.proofatlas.ai/collaboration/odd-weird-numbers/) singles out five and six primes with repetitions. Seven or more remain open here.

Let every prime divisor of u exceed 630. The equation in question is

    32656 σ(u) − 32865 u = 105.

Indeed 98595 = 315·313, σ(315) = 624, and σ(98595) = 195936.
This equation makes σ(98595u) − 2·98595u equal to 630. The divisors
at most 630 consist of the divisors of 315, and 313. Omitting 313
leaves total 624. Including it requires 317 from the other divisors.
Those below 315 sum to 309, and 315 would leave 2, also impossible.
Hence 630 cannot be a sum of distinct proper divisors. Complementing
inside the proper divisors proves that a solution would be weird.

## Reproduce the calculation

Run [`sh check.sh`](check.sh) in this directory with a C++17 compiler
supporting 128-bit integers and undefined-behavior checks, and Python 3.10
or later. The first two rows
of [the log](check.log) give the number of bases, then cumulative counts
of visited prefixes, recursive calls and records passed to Python.
Of the 46,774,846 prefixes, none from the five-prime case needed
the exact finish. The six-prime case left 303,273 records.

Write R(v) = 32656 σ(v)/(32865 v) and X = 2^62. For at most four bases
R(u) is bounded above by the product of 32656/32865 and p/(p−1) for the
first four allowable primes 631, 641, 643, 647. This is less than one.
For five or six bases a solution has 1 < R(u) < 1+err/X where err
is 150 for five bases and 1 for six, since
105 X < 32865·631^k·err for k = 5, 6.

### Integer sieve

L and H enclose X R(v) for all powers of the prefix under consideration.
All divisions round down on positive integers. Start with the floor and
the next integer. Appending a base p with arbitrary positive exponent
multiplies the lower ratio by (p+1)/p and the upper by p/(p−1), rounding
outward. With r new bases still required, the least new p must satisfy

    H/X > (1−1/p)^r ≥ 1−r/p.

Before the penultimate base H<X, checked at runtime. The sieve of
Eratosthenes includes the entire required interval, also checked.
If L>X+err there can be no solution by the bound above.

A positive entry e means every exponent at least e. A negative entry
−e fixes the exponent at e. To fix a power from a ray, multiply the upper
bound by 1−1/p^(e+1), rounding up. To raise the minimum from e to e+1,
multiply the lower bound by 1+1/(p σ(p^e)), rounding down. These are
the two recursive calls in rays. If no remaining split is convenient
in machine integers, write the whole box to the Python stage.

Suppose the remaining base is w with power f, s = 1+w+…+w^f.
Set D = X(1−w^f/s). For a solution the prefix satisfies

    X−H ≤ D ≤ X−L+err,     X−wD = X/s,     X/(w+1) ≤ D < X/w.

When H<X, take q = floor(X/(X−H)), optionally rounded down to the
previous prime, inclusive. Thus w≤q. Above the sieve limit using
the integer q itself is safe. The first test rejects q no larger than
the previous base or (X−L+err)(q+1)<X. If d = X−q(X−L+err)>0,
then w<q is impossible, since w+1≤q would imply D>X−L+err.
Now require

    d·s ≤ X ≤ [X−q(X−H)]·s.

Increase s from q+1 via s←qs+1 to the first value meeting the
right inequality. If s would exceed X, the positive integer d
makes the left inequality impossible. Otherwise test that inequality.
No upper bound on f is imposed.

The 64-bit ratios never approach 2X, since
32656/32865·(631/630)^6 < 1.01 and there are fewer than 100 rounding
steps on any one path. A split uses v=p^(e+1)<X/p, so its factors fit.
The products involving q or s can use signed 128-bit integers since
q≤X, s≤X+1, and q(X−H)≤X. In particular the guard s>X/q is checked
before qs+1. The sieve checks primes up to two million and treats
larger possible last bases as arbitrary integers.

The successive upper bounds for a new base, up to the penultimate
one, are at most 943, 1045, 1239, 1791 and 15490. Use the six-prime case with
the smallest primes at every step, since each update increases with the
old upper bound and decreases with the new prime. This also bounds
the arithmetic before the sieve assertion.

### Exact finish

Use A/B for the minimum prefix ratio and H/K for its geometric upper bound,
with B equal to 32865 times the minimum product. For the actual prefix ratio
x and actual denominator b ≥ B, let s = 1+w+...+w^(f−1), where the last base
is w and its exponent f ≥ 1. Multiplying out the equation gives exactly

    (1−x)(w+1/s) = 1−105/(bs).

Consequently A ≥ B is impossible. When H < K we must have

    (B−105)/(B−A) ≤ w+1/s ≤ K/(K−H).

Set q = floor(K/(K−H)). Then w ≤ q. If the left endpoint exceeds q, the
only possible w is q since 1/s ≤ 1. Test s=1, qs+1, ... as long as
(B−105−q(B−A))s ≤ B−A. Each can work only if (K−H) ≤ (K−q(K−H))s.
If none works, reject. In every other unresolved case split an open prefix
exponent into its minimum and the remaining ray, updating the exact integer
products. At a fixed prefix with no rejection, stop with an error. The
calculation eliminates every record with 1,119,605 visits, maximum depth 19.
It does not require primality tests, a last-exponent cap or a last-prime loop.
