# Keep the bottom of the interval close to zero

Use the notation through Section 3 of the [gap proof](gap.md).
For an intermediate product B=AR dividing M, write

    Λ(B) = {bv : b|A, v|R, v<R},       N(B)=σ(A)(σ(R)−R).

We will reach B=M with all integers in [h,N(B)−h] available as
sums on Λ(B), where h/B<.1/X and N(B)≥4R. A symmetric interval
on a list of positive weights with total S is [h,S−h].
Call h the loss and S−2h the width.

## Start far above the primes of H

Recall H=AT, M=HV, L=.94X, X>38H, every prime of V exceeds L.
By maximality in H,

    μ=Σ_{p|T prime}K/p≤.928,       p>2K+1 for p|T.

The mass on T and V together exceeds 1.41. Indeed the Euler
inequality in the [quarter proof](quarter.md) gives

    μ+Σ_{p|V prime} K/p ≥ K D_A/(2A)−KD/(2M)
                       ≥ 3K/A−.75K/q > 1.41,

since q>260X. Take the shortest increasing prefix of primes of
V with mass exceeding 1.41−μ. This has mass below 1.43 since
each p/K>72T.

For a squarefree product C in this prefix, we first use the lists
vP(A) at the proper scales v|C, v<C. We claim that for some C
these give a symmetric interval of width W and loss h with

    W/(2C)≥1−μ,           h/(AC)<.035/X,        C>L¹⁵.              (1)

For the width use the [signed group construction](blocks.md) and
the [merging argument](README.md). In a group with a success,
the estimate on the mean of the first i primes forces i≥14 since
(i+1)(i+2)/3≤70 for i≤13. Thus there are no short exceptions.

Up to and including the old pairs, each selected scale can use
the two central digits adjacent to T(A)/2, each with signed
radius K, since T(A) is odd and [a,T(A)−a] has width at least 2K.
The signed construction gives a radius R₀ at least half the
largest of these scales. Change the centers one at a time from
the smaller to the larger choice. Since each change is at most
2R₀ the intervals join to give a symmetric interval of width
at least 2R₀. At this stage C consists of n=i+1≥15 primes and
only scales with at most two prime factors have been used. Hence

    h/(AC) ≤ (1+n+n²)/L^(n−2) < .005/X.

In all subsequent steps keep the width at least twice the
corresponding signed radius. To replicate at a prime r, the
interval and its r-scaled copy join exactly as in the signed
proof, multiplying both loss and width by r+1. For each single
scale v the width already satisfies W≥v−1. Let g be the largest
gap in P(A). Then g≤a≤.027A by the central interval and the
endpoints 0,T(A). When W≥gv, adjoin vP(A) at no loss. Otherwise
adjoin v[a,T(A)−a], increasing the loss by av. Both choices
increase the width by at least 2Kv.

Only the **last** such payment matters for the bound. Track the
total loss P from payments after the initial pairs, including
the effect of replications. Always P≤aW/(2K), since the same
replication multiplies both quantities. Just before the last
payment W<gv, hence just after it P≤a(1+g/(2K))v.
At that step v is a proper scale of the then-current product C,
so v/C≤1/L. Later replications increase relative loss by factors
1+1/r with product at most 1/(1−1.43/K)<1.01.
The initial loss obeys the same bound on inflation. Together,

    h/(AC) ≤ 1.01(.005/X+.027(1+1/35)/L) < .035/X.

For clarity, the grouping argument can now aim at 1−μ rather
than 1/2. The productive groups attain normalized signed radius
at least their mass. Prepend as in the signed proof. Charges at
blocked boundaries sum to less than 1/598, and the unconsumed
failed groups together have mass at most 3.15/√(72T) by
[the tail bound](mass.md). Since

    1.41−μ−1/598−3.15/√72 > 1−μ,

one product must achieve (1). It contains the original ≥15 primes.

## Include every power in T

Replicate that interval at each divisor of T. The copies join since
each step is at most T and W≥.144C>T. Their width becomes Wσ(T).
For each proper divisor t of T insert CtP(A) at zero loss. Indeed
its maximum gap is at most .027ACt<.03CT since t≤T/(2K+1), and
the width already exceeds .14CT. The resulting width is at least

    Wσ(T)+2KC(σ(T)−T) ≥ 2CT,

since K(σ(T)−T)/T≥μ. The loss divided by ACT is below .036/X
by σ(T)/T≤1/(1−.928/K)<1.007. This used precisely one proper
A list at each proper scale of R=CT. The unused weights Av at
those scales are each below 2R since every prime of R exceeds
2K. They all fit. They add A(σ(R)−R)>2R, since even
T(A)(σ(R)−R) was at least 2R. Thus on Λ(AR) we have width
above 4R. In particular N(B)≥4R, which persists since N(B)/R
increases as R grows under divisibility.

## Restore powers of selected primes

If pᵉ divides R exactly, with p in C, the list Λ(Bp) consists
of p times Λ(B) together with the divisors of B/pᵉ. The old
interval has width above p since N(B)≥4R, p≤R and we maintain
h/B<.1/X with X>38A. Therefore the second list represents every
residue modulo p, by erasing p-multiples from old representations.
All its sums lie in [0,S] with S=σ(B/pᵉ). Thus the new interval

    [ph+S, p(N(B)−h)]

is available, by using a representative of the desired residue
and filling the rest on the p-scaled list. It is symmetric on
the new list. The relative loss h/B increases by at most
2/p^(e+1). All required restorations together add at most

    2 Σ_{p|C prime} 1/(p(p−1)) ≤ 2(1.43/K)/(L−1) < .021/X.

At this point B consists of whole prime powers of M, exceeds L¹⁵
and has h/B<.057/X.

## Continue to M

At any later step N(B)−2h>3R. Adjoining the last column on
R[a,T(A)−a] gives an interval in P(B) of width at least
2KR>.946B, since step R fits. Thus we can always take a
centered interval of radius J=floor(.45B) on the divisors of B.

If a remaining prime p≤R exists, take its full power U=pᵉ.
Replicate the interval on Λ(B) at every power of p through U.
These copies join and give width above 3RU. All unused lower
copies of the last column fit individually since each weight
is at most ARU/p<RU, as p>L>A. This gives Λ(BU) with loss
hσ(U), preserving h/σ(B).

Otherwise all remaining primes exceed R. If one is at most 2J+1,
take its full power U. If none is that small but their J/p sum
exceeds .928, apply the [signed theorem](README.md) to a shortest
prefix passing .928, obtaining U of mass below 1.43. In both
cases the signed radius on U is at least JU. Erasing the digit
of U supplies every residue modulo U using proper scales alone.
Shift the signed digits by the center chosen on B, preserving
complete residue coverage. The resulting representatives lie in
[0,S], where S=σ(B)(σ(U)−U). The list Λ(BU) is precisely these
lower scales with all B divisors available, plus U times Λ(B).
Hence the interval

    [Uh+S, U(N(B)−h)]

is available. This is symmetric, and the loss divided by σ(BU)
increases over h/σ(B) by at most

    1−U/σ(U) ≤ Σ_{p|U prime} 1/p < A/B

in the single-prime case, and by at most 1.43/J<4/B otherwise.

Since B at least doubles at each step, these increases sum to
less than 2A/L¹⁵. Converting back to h/B multiplies the initial
bound by at most 2/(2688/1365)<1.016 and the increases by less
than 2. Thus h/B<.1/X throughout, justifying the widths used.

Finally, if B<M but no step is possible, the [Euler inequality](quarter.md)
gives JD/(2M)≥3J/B−.928>.40. Yet q>2J and D/M<1.5/q
give JD/(2M)<.375. This contradiction proves (2) of the gap proof.
