# Search for odd weird numbers

This is the core argument for the [current search](README.md). The bounds here describe the earlier implementation. Read the [changes](extension30.md) and [arithmetic at the final height](review.md) for the version in this repository.

## Exact reduction

Write s = σ(m), U = s − m and D = m − U. Write A(m) for subset sums of
distinct proper positive divisors, including 0, and S(m) for the corresponding
sums with m allowed. Both sets are symmetric about half their respective totals.
For abundant n, complementing a subset shows that representing n is equivalent
to representing the positive excess t = σ(n) − 2n in A(n).

If any odd weird number exists below a bound X, take the least. Every proper
divisor must be deficient. A perfect divisor represents itself, a smaller
abundant divisor represents itself by minimality, and scaling such a representation
by the complementary factor represents n with distinct proper divisors. In
particular if n = m p^a with p prime, a ≥ 1 and p not dividing m, then

    t = s − p D(m p^(a−1)) < s.

This applies to each exact prime power independently. The terminal filter
t ≤ floor(σ(n)/max p^a) is weaker and hence safe. Prefixes in this search
consist of whole prime powers ordered by their underlying primes.

## Interval certificates

A certificate (L,G,E) for a deficient m guarantees

* A(m) contains [L,U−L], with L positive.
* Consecutive members of A(m) differ by at most G.
* All missing positive values below L belong to E, which may overestimate them.

The implementation tracks a neighbor flag. In fact every member has a neighbor at distance 1 whenever m > 1, simply by toggling the proper divisor 1.
To initialize, sort proper divisors and form exact unions of integer intervals
for the subset sums of an initial segment. An odd count of maximal intervals
gives a central interval [L,T−L] by symmetry, where T is the sum so far.
Use L at least 1. If each remaining divisor d satisfies d ≤ T−2L+1 at its
insertion, the interval and its translate by d meet or abut. The central
interval expands and every earlier low sum survives. Symmetry at the new
total therefore preserves the old gap bound. The neighbor flag follows if
each initial interval has length at least two, since subsequent sets are
unions of translates. Caps on interval count or edge list length discard
the proposed shortcut only. The general enumeration still runs.

Let W = U−2L+1. All interval endpoints below are inclusive.

### Ordinary propagation

If pG ≤ W and (p+1)U−2L+1 ≥ m, the certificate works for m p^a at every
positive exponent. First combine A(m) with p A(m), then p² A(m) and so on to
p^a A(m). Before adding p^j A(m) the covered interval has length at least
p^(j−1) W, so translated intervals overlap or abut. The only missing divisor
weights are m,mp,…,mp^(a−1). Even the largest is at most the interval length
by the second hypothesis. This yields the full central interval. The same G
and E work by symmetry and retention of A(m). The neighbor flag is preserved.
A new prime p may remove t from E if t−p is known to belong to A(m), since
the added divisor p is distinct from all divisors of m.

### Stronger propagation for a simple prime

Suppose the neighbor flag holds, D+2L ≤ p ≤ W and pG ≤ s−2L+1.
Then the certificate works for mp. Indeed A(mp) = S(m) + p A(m).
For x in A(m), the shift by px gives [L,U−L] and [m+L,s−L] relative
to px. If x+1 belongs to A(m), the first interval shifted by p fills the
intervening gap. If x−1 belongs, the second interval shifted by −p fills it.
Thus every [px+L,px+s−L] is covered. The bound on pG joins these intervals.
Dropping the upper restriction on p can lose real missing sums.

There is a further simplification for larger heights. The same conclusion
holds at every exponent. At stage j combine S(m p^(j−1)) with p^j A(m).
Apply the same two-shift argument because D(m p^(j−1))+2L ≤ p^j ≤ W(m p^(j−1)).
These inequalities follow from D(m p^(j−1)) ≤ p^(j−1)D and
W(m p^(j−1)) ≥ p^(j−1)W. The shifts overlap because
p^j G ≤ σ(m p^(j−1))−2L+1. This proves the induction. The executable
uses only the simple-prime version and so retains a conservative cubic
height check.

### All possible final primes

Call the following the large-prefix conditions.

    s even, 2W ≥ m, floor(W/G) ≥ 8G+2L, m ≥ 14G+5L.

For any minimal candidate n = m p^a, its excess must lie in E. To prove this,
if pG ≤ W, ordinary propagation applies because 2W ≥ m. The upper edge
cannot matter since t = U(n)−n and n ≥ L. Otherwise p > W/G and abundance
implies D < s/(p−1), by the strict bound p/(p−1) on the prime-power
abundancy. Since W ≥ m/2 and m ≥ 14G+5L, this gives D < 5G.
Consequently p ≥ D+2L. If p ≤ W then adding the single divisor p bridges
the gap between [L,U−L] and [m+L,s−L]. We have t ≤ s−p ≤ s−L by
minimality. If p > W, the earlier deficiency D(m p^(a−1)) is positive
and even, so t ≤ s−2p ≤ U−L. The last inequality follows from
2(W+1) ≥ m+L using D < 5G. This proves the assertion in all cases.

### Certifying an entire remaining subtree

Put y = floor(X/m), q the smallest allowed next prime and b = floor(W/G).
Under the large-prefix conditions, a non-final new prime p ≤ b propagates
the certificate at every exponent. Set B = b unless the neighbor flag holds,
D+2L ≤ b+1 and (b+1)^3 > y. In that special case set

    B = min(W, floor((s−2L+1)/G)).

A non-final prime b < p ≤ B necessarily has exponent one, and the stronger
propagation applies. To ensure all non-final primes satisfy p ≤ B it suffices
that floor(sqrt(y)) ≤ B. Alternatively let h be the largest integer with
(B+1)^h ≤ y. For a suffix starting at p > B there are at most h distinct
prime factors. Their abundancy product is at most

    ∏_{j=0}^{h−1} (p+j)/(p+j−1) = 1 + h/(p−1).

Hence abundance requires p < 1+hs/D. It is safe to exclude this suffix
when 1+floor(hs/D) ≤ B.

After the first non-final step W' ≥ p^a W, the large-prefix conditions
persist and the new remaining height ratio is at most floor(y/q). If
floor(sqrt(floor(y/q))) ≤ bq, ordinary propagation works at all subsequent
non-final steps. The final-prime lemma now forces the original excess
into E throughout the subtree. Only the edge equations remain.

## Exhausting the edges and the general tree

For n = mz, coprime m,z, a target t must satisfy

    s σ(z) = 2mz+t,   D z ≡ −t (mod s).

Thus g = gcd(s,2m) divides t. If 4 divides s, also t ≡ 2 (mod 4).
For the modular shortcut, solve the displayed linear congruence in z after
dividing by g, and enumerate the entire residue class through y. For a
candidate z, one further necessary check uses q, the smallest permitted prime,
and b = σ(z) as forced by the equation. The same telescoping bound gives at
least h = ceil((b−z)(q−1)/z) distinct prime factors. Their total multiplicity
is at most K = floor(log base q of z). Reject h > K. At least 2h−K exponents
are odd, since each even exponent uses an extra factor. Each odd exponent
contributes an even prime-power sum. Thus 2^max(0,2h−K) divides b.
For remaining candidates, trial-divide by primes through the cube root of the shrinking
residual and divide the required σ(z) by the exact prime-power sums.
The last residual x has at most two prime factors counted with multiplicity.
Its required sum b must therefore be 1 for x=1, x+1 for a prime,
x+1+sqrt(x) for a prime square, or x+1+k where k²−4x is a nonnegative
square for two distinct primes. These necessary checks can pass composites
spuriously. The final resolver factors surviving z fully, checks the
equation and tests proper sums exactly. Sieve exhaustion is fatal when
coverage would be in doubt. In the modular route y < 128s/g ≤ 256m, so
y² < 256X. At X ≤ 10^28 the cube root is below 117000 and the square
root below 40000000, both within the sieve. A single linear prime candidate
is ≤ min(2m,X/m), hence also within the factoring range after taking its
square root.

Without this shortcut a simple final prime is forced to be (s−t)/D.
Any composite suffix has smallest prime p ≤ sqrt(y), with p > s/D
since mp must be deficient. Enumerate each such prime and each power,
checking a terminal higher power directly and recursing only at deficient
prefixes. For an edge target t already known to be attained after adding
p, discarding it is safe. A test using the original E at the start of the
edge subtree remains valid because a new p was absent there.

In the general tree, if the large-prefix conditions hold, all simple
final primes above sqrt(y) are likewise handled by the linear equation.
Otherwise extend the prime loop to include every simple final prime with
Dp < s. Each exponent loop stops at the first nondeficient product by
minimality. Without a certificate the terminal check uses exact inclusion
or exclusion of each divisor, replacing the target by its complement when
smaller. The greedy abundance bound multiplies the consecutive smallest
available prime ratios p/(p−1) until their product of primes would exceed
y, rounding the scaled numerator upward at every step. Any admissible
suffix uses at most that many distinct primes and cannot have higher
abundancy. When the bound fails, increasing the first available prime
cannot make a valid completion possible.

## Large prefixes with odd divisor sum

At depth five or more we can allow y ≤ W in place of even s. The only use of parity above is the final prime p > W, impossible if y ≤ W. This condition persists because y decreases and W increases. The basic congruence does not need even s.
