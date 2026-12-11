# When deleting the largest prime cannot work

Let M be odd, deficient and divisible by **315, 1155 or 1365**.
Let q be a prime at least as large as every prime divisor of M.
Write

    D=2M−σ(M),      n=Mq,      E=σ(n)−2n.

**If M−D<E<M, then n is semiperfect.** The proper divisors of M
add up to M−D, so deleting q cannot work in this entire gap.
We will build a sum for E using proper divisors of n, including
some divisible by q. Its complement sums to n.

**More generally, if E≥23M/910 and n is weird, n must have at
least 2,861,414,590 distinct prime divisors.** This second result
also uses a [finite calculation](../earlytie/README.md). The first
uses only the elementary seed checks and the written estimates here.

For a small example, take M=35,595 and q=659. The excess is
35,550. All proper divisors of M together give only 35,541.
Leave out 1, 21, 63 and 565, then include 659 instead. This
gives exactly 35,550.

Write P(B) for all sums of distinct proper divisors of B, including
zero, and T(B)=σ(B)−B for their maximum. By a sum on B we allow
B itself as well. Intervals mean all integers in the stated range.

## 1. The remaining gaps

Put x=E/M, k=648/1365 and c=σ(M)/(4M). The [quarter theorem](quarter.md)
settles x in [c−k,c+k] and its translate by one. Since c−k≤23/910,
only the following ranges remain for either result.

    c+k < x < 1+c−k,       1+c+k < x < 2.

Here c+k<1−D/M since 3c−1−k≥3/1365. Also c−k>0. Thus the entire gap in the
first claim is among the remaining cases. We have x>1/2, so q is
fresh. Otherwise E≤σ(M)/(q+1)<M/2. Consequently

    E=σ(M)−qD,        D/M=(2−x)/(q+1)<1.5/q.

Set t=M/q. If some sum Y on M lies in [.051t,.94t], take qY
and use the quarter interval for the rest. Include M as well in
the second range. Indeed 1−2k<.051 and 2k>.94, and c+k≥88/91.
The lists are disjoint since q is fresh, and Y<M.

## 2. Factor all small divisors at once

Suppose that test fails. Call a divisor of M small if it is at most
.94t. We have t>3 since D≥6 and qD<2M, so 1 is small. The sum
U of all small divisors is below .051t. Otherwise
each small divisor is itself below .051t, so taking them one at a
time to first reach .051t would give a sum below .102t.

Factor the small list as all products of divisors of a factor H
with elements of a list F of divisors of M/H, keeping gcd(H,M/H)=1.
Start with H=1 and the whole small list F. At each step write
u=Σ_{v∈F} v, so U=σ(H)u. If a prime p of M/H satisfies p≤.94t/u,
then multiplying any v in F by p when allowed keeps it in F.
Indeed pv≤.94t and pv is coprime to H. Dividing out p when
possible also keeps it in F. So move the full power of p into H
and retain just the p-free elements of F. Continue until impossible.

This takes all seed primes because .94t/u>.94/.051>13. We obtain

    M=HV,    X=t/u>σ(H)/.051>38H,    L=.94X.

Every prime of V exceeds L. Also V>1 since M is not small.
For the largest prime p of M we have q>.94Hp. Otherwise M/(Hp)
would be small. Multiplying by H would leave M/p small, whereas
M/p≥t. Hence

    q>260X,      D/M<.006/X,      qu=M/X.                         (1)

## 3. An interval on every column except the last

Choose the greatest factor A of H as in the [quarter proof](quarter.md),
including whole powers. Put T=H/A. Let K be its radius there.
Thus .473A<K≤.477A, K≥150, and P(A) contains an interval
[a,T(A)−a] of width ≥2K with a≤.027A. This follows by reflecting
the quarter interval within P(A). The two intervals overlap since
their centers differ by (2A−σ(A))/2≤21A/1365.

Write M=AR. A column at v|R consists of all v times the divisors
of A. The sum of every column except the last, at R, is

    N=σ(A)(σ(R)−R)=R D_A−D,       D_A=2A−σ(A).

The [interval lemma](low.md) proves that those columns alone make

    [h,N−h],      h<M/(10X),       N≥4R.                            (2)

The essential point is the loss h at the bottom. A bound like
.01M would be too large when X is large.

## 4. The whole gap from M−D to M

Suppose E=M−D+r with 0<r<D. Then 3qu−r is in (2).
Indeed r<D<.006qu by (1), and 3qu=3AR/X<3R/38.
All the columns used are proper on M. Reflect this sum in
T(M)=M−D, then add q times the sum of 3v for v in F.
The latter are distinct divisors of M since 3 divides H, and
3u<M. The two lists are disjoint even if the underlying M terms
coincide, since q is fresh. Their sum is

    (M−D)−(3qu−r)+3qu=E.

This proves the first assertion.

## 5. A necessary obstruction in both ranges

Let g be the largest gap between consecutive elements of P(A).
The largest gap when A itself is allowed is max(g,D_A), by
joining two translates of P(A). We claim weirdness requires

    g > D_A+.945 AH/X.                                             (3)

To see this, augment (2) with selected multiples of q. For every
w|T take quw times any element of [a,T(A)−a]. Realize the factor
u by using all v in F for each selected A-divisor. These columns
are disjoint by coprimality of A,T,V and are proper because
uσ(H)=U<M. Each step quw is at most quT=RH/X<R/38. So all
their translates join (2). The resulting interval has width at least

    N−2h + 2K qu σ(T) > R(D_A+.945 AH/X),

using (1), 2K>.946A and .206/315<.001. If (3) fails, the
remaining R times all sums on A now join. The lower endpoint is
at most h+qU<M/2. The upper endpoint exceeds σ(M), since even
one q column at its upper endpoint adds at least qu>h.
This includes E, a contradiction.

For increasing weights the largest gap between subset sums is the
largest difference of a weight and the total of the earlier weights.
Indeed each translate introduces at most that separating gap, and
a positive separating gap below a weight persists. Thus (3) gives
a proper divisor b of A with

    b − Σ_{v|A, v<b} v > D_A+.945 AH/X.

Set z=A/b>1. Dividing by b and reflecting the divisor list gives

    0 < z (2 − Σ_{v|M, v≤z} 1/v) < 1 − .945 z H/X.                (4)

The lower bound is deficiency. The upper bound holds first on A,
and adjoining divisors can only lower the expression.

## 6. The count

The [independent reciprocal calculation](../earlytie/README.md)
gives the opposite bound, strictly above one, for every divisor
1<z≤2³⁰ of every odd deficient M. Hence (4) requires

    X/H > .945 z > .945 · 2³⁰.

All m distinct primes of Vq exceed .94X. Because HVq is abundant,

    3/H ≤ (2H−σ(H))/(2H) < 1−Vq/σ(Vq)
        ≤ Σ_{p|Vq prime} 1/p < m/(.94X).

Thus m>3·.94·.945·2³⁰=2,861,414,586.7776. H contributes at least
three more distinct primes. This gives the stated bound. The
calculation in this last section can be replayed by running
`python3 -IB ../earlytie/verify.py`. Neither (4) for unbounded z
nor the existence of an odd weird number has been decided.
