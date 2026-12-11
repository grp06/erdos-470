# A finite search with no bound on the size of the number

Write I(n) = σ(n)/n. A divisor of a weird number cannot be the sum
of distinct proper divisors, since scaling would give such a sum on
the whole number. In particular every divisor with I ≥ 2 is weird.

The calculation proves the following bounds for weird inputs.

| Restriction | Odd | Even and not divisible by 70 |
|---|---:|---:|
| All prime bases ≤173 | I ≤ 2.01 | I ≤ 2.01 |
| At most 78 distinct bases | I ≤ 2.048 | I ≤ 2.099 |

The even column excludes multiples of 70 throughout. A divisor that
is odd uses the odd bound. A deficient divisor already has I below 2.

An input has either no factor 2, or a fixed power 2ᵃ. In the latter
case every odd prime p must exceed K = 2ᵃ⁺¹−1. Otherwise form p in
binary using 1,2,…,2ᵃ, then add p,2p,…,2ᵃ⁻¹p to make 2ᵃp. The
lists of powers here start at exponent zero and double each time.

## The search tree

Visit the smallest active odd primes in increasing order. At any node
b divides the unknown input n. Its prime bases are the first w bases
of n, including 2 if present. The powers in b are exact or lower
bounds. For a new odd prime p, branch on exponents starting at 1.
The first a with p^(a+1) above the chosen threshold stands for all
exponents at least a. Use the factor σ(pᵃ)/pᵃ in the exact cases
and p/(p−1) for the last case. The product C of these factors, with
the exact 2-part, bounds the index on the chosen bases.

If at most 78 bases are allowed, use the first 78−w eligible primes
to bound the rest by the product of q/(q−1). This upper bound
decreases as the next candidate increases. In a search with a fixed
prime ceiling, use all remaining primes through the ceiling. In
either case a branch stops when the upper bound is small enough.
The case with no more bases through the enumeration cutoff uses the
same calculation starting above the cutoff. If that upper bound is
too large and neither of the proofs below applies, the check fails.

For fixed a the same decreasing-product bound limits a itself.
Use 2 instead of I(2ᵃ) and the first 77 primes above K. With a
prime ceiling it suffices to reach K at least that large. A power of
2 alone is deficient. The odd run starts at b=1. Runs excluding
multiples of 70 simply skip 7 when 10 already divides b.

## Two ways to use consecutive sums

A mask initially containing only bit zero is replaced for each weight
d by its union with a copy shifted by d. Its set bits are precisely
the attainable sums. For the proper divisors of b it is enough to hit
σ(b)−2b when nonnegative, since the complementary sum is b.

For a list with total S, take h one above the last missing sum
through floor(S/2), or zero when none is missing. By complementing,
all sums in [h,S−h] occur if this interval is nonempty. A new weight
at most the current width plus one extends the interval by its weight.
Thus the code can stop building masks early. The maximum step between
subset sums of a nonempty list is at most the largest of

    d − (total of the preceding weights)

in increasing order. Indeed the old sums and their translate by d
can leave a larger gap only between their spans. Attaching a list
with maximum step g to an interval of width at least g−1 increases
the width by the full total of the list.

### 1. Scale one interval

Take an initial list L of proper divisors of b with total S, width
W = S−2h and maximum step at most g. Require h≤b and W times the largest
prime of b to be at least b. Set

    x = floor((W+1)/g)
    T = max(2b, max_{r|b, rW<b} (b/r + Σ_{v|b, v≤r} b/v)).

Let P contain all the full prime powers on new bases through x,
and put N=bP. The scaled lists fL for f|P are disjoint. Attach them
in increasing order, using the interval on the first. Successive
scales e<f satisfy f≤ex by deleting a prime from f. Maintain width plus one at least e(W+1) after scale e, true at
e=1. The step fg≤e(W+1) then fits. Adding fS increases width plus
one to at least f(g+S)≥f(W+1). This works even when h=0.

The width now is Sσ(P)−2h ≥ WP. Add all unused proper divisors of N
in order. A first failure d would satisfy d>WP, so r=N/d<b/W is
below the least new prime. The divisors through r are precisely
those of b. The total of all divisors smaller than d is

    N (I(N) − Σ_{v|b, v≤r} 1/v).

If I(N) ≥ (T+2h)/b, this is at least d+2h. Hence the width is at
least d, impossible. When all weights fit, the interval includes N
under the same hypothesis, since h≤b and T≥2b. This contradicts
weirdness by scaling. Therefore the index of n is below

    (T+2h)/b · C/I(b) · x/(x−(78−w)).

The last factor bounds the new primes above x by multiplying
(1−1/q) and using the lower bound 1−Σ 1/q, with x>78−w.
For a prime ceiling no last factor is needed when x reaches it.

### 2. Start with the rows for single primes

Choose an earlier cut m within b, let K=σ(m) and let g bound the
maximum step for all divisors of m. Some sum of proper divisors is
m−j with 1≤j≤g. Indeed the attainable sum just below m cannot use m.
Write p₁<…<pₖ for the remaining known bases, k≥2. A row at scale
d consists of d times all divisors of m. On the rows at 1 and these
k primes find a central interval [h,S−h] of width W and total
S=K(1+Σpᵢ), with h≤p₁⋯pₖ and W≥g pₖ. Put

    A = K/g,      X = min(floor((W+1)/g), floor(Apₖ)).

Require consecutive known prime ratios at most A. Begin U with the
squarefree product of these primes. Include every new base through
X once. If at least one was included, keep adjoining subsequent bases
while the next ratio is at most A. Attach these additional singleton
rows. The first fits by definition of X and each attached prime p gives
Kp=gAp of new width.

Suppose there are at least l additional bases in U. Let q₁,q₂,… be
all primes in order after pₖ. Our width is now at least

    Wₗ = W + K(q₁+⋯+qₗ).

Let Fₗ be the first product p₁⋯pᵢ above Wₗ/g. If none is above it use
max(floor(Wₗ/g)+1,p₁⋯pₖq₁). Assume

    K(I(U)−1) ≥ g + 2h/Fₗ.

Attach all remaining proper divisor scales d of U in order. A first
failure would be composite, above the largest prime of U, with gd>Wₗ.
If d skipped a prime p but included its immediate successor q, the
earlier composite row at dp/q would alone have added Kdp/q≥gd.
Otherwise d is a prefix product, so d≥Fₗ. By the
[prefix inequality](prefix.md) the width is at least

    K Σ_{c|U, c<d} c − 2h ≥ (g + 2h/Fₗ)d − 2h ≥ gd.

This is a contradiction. The final interval [h,K(σ(U)−U)−h] contains
jU. Indeed h≤U. If U≥Fₗ use the assumed bound at U itself, and
otherwise gU≤Wₗ since U is a prefix. Add (m−j)U from the last row.
This makes mU on distinct proper divisors, impossible.

### Counting the bases in U

Let t be the unknown number of additional bases in U, and a=78−w.
Given t≥l, each new base outside U is above X for l=0 and above
max(X,Aqₗ) for l>0. Let Bₗ bound their contribution using the first
a−l primes beyond that threshold. The checker may start the product
earlier if its prime list ends. It may also use y/(y−a+l) where y
is the integer part of the threshold and y>a−l.

Let D be C divided by the known factors ∏(1+1/pᵢ), multiplied by
∏ qᵢ²/(qᵢ²−1) through i=a. These extra factors allow the cost of
raising each further prime to any higher power in n. We overcount
this cost for bases outside U. The preceding contradiction gives
the first of these bounds, and direct multiplication gives the second.

    I(n) < D Bₗ (1 + (g+2h/Fₗ)/K)
    I(n) ≤ C Bₗ ∏_{i≤t} qᵢ/(qᵢ−1)

Start at l=0. If the first bound is within the target, this branch
is finished. Otherwise discard every t≥l whose second bound is within
the target. These form an initial segment, so binary search suffices.
Continue with the first remaining t as the new l. If none remains
the branch is finished. If l fails to advance, the certificate is
inconclusive and the search can try another cut or branch further.
