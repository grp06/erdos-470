# Finding a cutoff from many distinct primes

Continue with A, X, k, t and U as in the [reduction](transfer.md).
Write B for the squarefree product of the k chosen primes, N=2ᵏ
for its number of divisors. We will show there is a real 1<r<U with

    Σ_{e|A, e>r} 1/e < 1.000001/r.

## Sizes

Use l=11 in the first range, and the l of the reduction otherwise.
Put b=kl, h=2b/5. We need

    X≤2^(2l),    √B ≤ 2ᵇ,    B ≥ X^(4t),
    N Xᵗ < 10⁻⁶ √B,          binomial(k,t) ≥ X,
    4k(k+1)(X+1)² h + h(16X)² < N/(4b),     1000 N √B < exp(2h).   (2)

The [integer checks](check.py) cover the first range using the
first 75 primes for a lower bound on B. In higher ranges l≥21,
k=8l, t=l, X=Y² and Y>2^(l−1). Thus B≥Yᵏ, √B/(NXᵗ) exceeds
2^(2l(l−5)) and binomial(8l,l)≥8ˡ. In the penultimate comparison
the left side times 4b is at most 2¹⁹ l⁶ 2^(4l). This is below
2^(8l) at 21 and the ratio decreases thereafter. In every range
√B≤X^(k/2)≤2ᵇ, and exp(2h)>2^(1.12b)>1000N√B by
exp(1)>8/3>2^(7/5) and 0.12b>k+10.

## The divisors of B form a cube

A uniform random divisor includes each prime independently with
probability 1/2. With m=log base X of B, its logarithm in this base
has mean m/2 and variance at most m/4. Indeed each prime contributes
a step of size at most one. By symmetry and Chebyshev's inequality
the proportion of divisors below Xᵗ is at most

    (m/8)/(m/2−t)² ≤ 1/(2t) ≤ 1/8.

Take the N/4 largest divisors below √B. Group them in half-open
bands (W/2,W] starting at √B and halving W. At most b bands suffice.
One contains at least N/(4b) selected divisors. For that W we have
W≥Xᵗ and D={d|B : d≤W} contains at least N/4 vertices. Write S
for the sum of D. Then NW/(8b)≤S≤N√B.

For real α in [−1/2,1/2], let H be the sum of squared distances of
αd from the nearest integer, over d in D. We claim

    H≤h    implies    |α|W < 1/(8X).                              (3)

Call a vertex of D good if the distance is less than 1/(X+1).
There are at most h(X+1)² bad vertices. On a connected component
of good vertices the nearest integers a_d all give the same ratio
a_d/d. Across an edge d,pd the integer p a_d−a_{pd} has absolute
value below one.

To see that one component is large, take two independent uniform
vertices of the full cube. Change the first into the second by copying
coordinates one by one in a fixed order. For each cyclic rotation
of this order every intermediate vertex is uniform before conditioning.
If both endpoints lie in D, some rotation stays in D. Start just after
a largest partial sum of the changes of log weight, including the
empty partial sum. Up to the wrap the change is nonpositive. After
the wrap it is at most the total change. No vertex is heavier than the
larger endpoint.

The probability that any rotation encounters a bad vertex is at most
k(k+1)h(X+1)²/N. Conditioning on both endpoints being in D costs
a factor (N/|D|)². The probability of sharing a good component is
the sum of squares of the component sizes relative to D, at most the
largest relative size. Thus one component omits at most

    k(k+1)h(X+1)² N/|D| ≤ 4k(k+1)h(X+1)²

vertices of D. By (2) it contains more than half of D. Deleting a
prime injects vertices divisible by it into those not divisible by it.
The component therefore has gcd one, so its common ratio is an
integer. It must be zero since |α|≤1/2 and good distances are
strictly below 1/2. More than h(16X)² vertices of the selected band
are in that component, by (2). Each contributes at least (|α|W/2)²
to H. This proves (3).

## A continuous run of integer sums

Select each d in D independently with probability 1/2. For any
integer z within XW of S/2, the probability of obtaining sum z is

    ∫ cos(2πα(S/2−z)) ∏_{d∈D} cos(παd) dα,

integrated from −1/2 to 1/2. This follows by expansion, as the
integral of exp(2πiαj) is zero for nonzero integer j and one for
j=0. On H≤h the integrand is nonnegative by (3). On |α|≤1/(100S)
it exceeds 1/2, since S≥NW/(8b)>XW, cos x≥1−x²/2 and Σ d²≤S².
This smaller interval lies in H≤h. On H>h the magnitude is below
exp(−2h)<1/(1000S) by (2). Indeed |cos(πx)|≤exp(−2 dist(x,ℤ)²)
follows from 1−cos(πx)=2 sin²(πx/2) and the chord bound for sine
on 0≤x≤1/2. The integral is positive. This gives an integer interval
of width greater than XW, even after rounding the endpoints. The
total width lost relative to S is at most S.

## A first failed weight

Insert the other proper divisors of A in increasing order while
they fit the interval width. A weight d must fail. Otherwise the
interval covers A because I(A)>2.048 and the endpoint
losses are at most S<10⁻⁶ A. Now d>XW. Set r=A/d>1.

Suppose r≥U. Take the least divisor v of A/B at least dU/B.
One exists since dU≤A. Then vB/d≥U. For v>1, removing a prime
gives v<XdU/B, whence d/v>B/(XU)>Xᵗ. For v=1 we also have
d/v>Xᵗ by d>XW.

Start at v and multiply in the k primes of B in a random order.
Take the predecessor of the first value at least d. Its degree
(number of primes multiplied in) is between t and k−t. The first
t factors cannot reach d/v, and omitting at most t factors from
vB leaves at least vB/U≥d. Each possible predecessor occurs with
probability at most 1/binomial(k,t)≤1/X, since reaching a fixed
vertex at its degree has that probability bound. Every predecessor
is at least d/X>W. These distinct weights are all outside D and
already inserted. Their total is at least d, contradicting failure.

Thus r<U. By (2), S/d ≤ N√B U/A < 10⁻⁶. All weights below d total
less than d+S, since at most S of width was lost. Divide by A,
pairing each weight with its complementary divisor. This is the
required cutoff inequality.
