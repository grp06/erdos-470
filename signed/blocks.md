# How one interval grows

Give each positive divisor of a squarefree product its own integer
coefficient in [−K,K], where K≥150 is an integer. A list has radius R
if all integers through absolute value R are available. We use integer
radii and give lower bounds for them. A new weight d fits if
d≤2R+1, increasing the radius by Kd. A second copy of the list
on weights multiplied by q likewise changes the radius to (q+1)R
if q fits and the two lists are disjoint.

Consider increasing primes above 2K+1 with first pair weighing less
than 1/2 (if present) and successive ratios at most
2K. Put aᵢ=pᵢ/K, sᵢ=i(i+1)/2 and Fⱼ=Σᵢ₌₁ʲ(2 min(aᵢ,sᵢ)−aᵢ).
Suppose the first index i with another prime q=pᵢ₊₁ and
Fᵢ≥q/(2K²) exists. Call this a success. Necessarily i≥2.

## Starting the interval

On 1,p₁,…,pᵢ the radius is at least K²Fᵢ. First allow digits
from 0 through K. On inserting pⱼ, the j preceding weights are
distinct and nonzero modulo pⱼ. No two are negatives since they are
odd, smaller than pⱼ, and cannot sum to pⱼ. By
[Balandraud's addition theorem](https://arxiv.org/pdf/1702.06419#page=2)
their subset sums occupy at least min(pⱼ,1+sⱼ) classes. Add K copies
by [Cauchy–Davenport](https://arxiv.org/pdf/1702.06419#page=1) to get
at least min(pⱼ,1+Ksⱼ) classes with the permitted digits. Each
occupied class gives K new sums by increasing its previous maximum
in steps of pⱼ. Thus the number h of holes in the unsigned span
[0,W] is at most KΣⱼ(pⱼ−Ksⱼ)₊. Taking differences fills the
interval of radius W−2h, since at each displacement there are more
pairs than the holes can destroy. This proves the bound.

Write A=p₁⋯pᵢ and B=Aq. At the first success the last summand in
Fᵢ is positive since Fᵢ₋₁<pᵢ/(2K²). Also Fᵢ>0. Consequently

    pᵢ < K i(i+1),       Σⱼ₌₁ⁱ pⱼ < K i(i+1)(i+2)/3.              (1)

Replicate the initial interval at q to get radius at least q²/2.
All pairs of the old primes now fit. Each adds its full K times
weight. We have so far used only proper divisor weights of B.

Our aim for a block C of primes is a radius on the proper weights of
at least

    K C Σ_{p|C} 1/p,                                              (2)

with radius at least half the largest prime squared. Write
ρ=Σⱼ₌₁ⁱ K/pⱼ. We show how to meet (2), except in one short case.

## At least four old primes

Add the old products of each degree j=3,…,i−1 in increasing order.
The degree is the number of primes in a product. For the smallest
product d of degree j, every product u of degree j−1 is at least d/p
for each missing p. Average over the missing primes, then sum over u.
The sum of the degree j−1 products is at least

    d binom(i,j−1) (Σ 1/p)/i ≥ d binom(i,2)/(Σp/i).

Here the last inequality uses Cauchy's inequality. By (1) the mean
is at most Ki(i−1), so the preceding degree contributes at least d/2
in radius. Each nonminimum product can replace a factor by its
immediately preceding absent prime. This reduces the product by
a ratio at most 2K, so its earlier replacement makes it fit.

Degree i−1 alone contributes at least KA/p₁≥Kpᵢp₁p₂≥q p₁p₂/2.
Thus the q-scaled pairs fit, starting with the smallest and then
using the same replacements. Repeat the argument through q-scaled
degree i−1, which contributes ρB. The old top A fits since
ρ≥K/p₁>1/(2q). Its contribution gives (2) for B.

## Three old primes

The case i=2 never arises when the first pair weighs less than
1/2, since (1) would imply p₁+p₂<8K, hence K/p₁+K/p₂>1/2.

For i=3 write x=p₁, y=p₂ and z=p₃. The old pairs give ρA.
If ρ≥1/2, attach A and then qxy since q≤2Kz. The other q-scaled
pairs fit by replacements, proving (2). If ρ<1/2 and a fifth prime
r≤2Kz is available, start again at the old pairs. Attach r, rx, ry,
rz, rq. Indeed ρA≥Kxz. The new pairs add at least ρA more, since
r(x+y+z)≥xy+xz+yz. By (1) we have ρ≥9K/(Σp)>9/20. Therefore
A fits, followed by all remaining triples by adjacent replacements.
The triples containing one of q,r and two of x,y,z add ρ(q+r)A,
so Aq fits and all the degree-four products follow. This gives (2).
If ρ<1/2 and r is absent or greater than 2Kz, we set aside the
first four primes. This is the short case.

In this construction using r, the contribution Krq is at least
r²/2. No weight is used twice.

## Extending a block

Append any later primes of the same group. If C is the current
squarefree block, l its largest prime and r the next, then
2R≥l²≥2Kl≥r. Replicate at r. Since R/C≥K/l, this fits the old top C,
adding KC. The normalized radius R/C increases by at least K/r.
The squared bound persists because 2(r+1)R≥r l²≥r².

We may also prepend a smaller prime p, even from a different group,
if R/C≥1/(2p). Replicate at p, then attach C. The normalized radius
again increases by at least K/p. The largest prime has not changed.

## Starting with just two primes

Let x<y be primes above 2K+1 with mass ρ=K/x+K/y≥1/2. Then
x<4K and y≤2Kx/(x−2K)≤2Kx/3. We will fill a long interval
using the proper divisors 1,x,y of xy.

Set L=x−2K if y≥2x−1, or L=(x−2K+1)/2 otherwise. For every
integer t with

    |t| ≤ K(x+y)−Ly,

the interval of real b in [−K,K] satisfying |t−by|≤Kx has
length at least L, since L≤min(2K,2Kx/y). It contains L
consecutive integers. One such b has by in t+[−K,K] modulo x.
For the larger value of L this follows by counting, as the
complement has just x−2K−1 residues. For the smaller value, if
all L products landed in this complementary arc, write them in
order of b on the arc, lifted to consecutive residue positions.
Its diameter x−2K−2 is below x/2, so successive displacements
would all be the same integer congruent to y modulo x. Its
absolute value is at least two since x<y<2x−1 and both are odd.
The total span would be at least 2(L−1)=x−2K−1, impossible.
Taking the nearest integer to (t−by)/x supplies the coefficient
of x, with the unit taking the remainder.

Thus the normalized proper radius R/(xy) is at least

    ρ − 1 + 2K/x                  if y≥2x−1,
    ρ − 1/2 + (K−1/2)/x          if y<2x−1.                       (3)

In the first line ρ≤1.502K/x and in the second ρ≤2K/x.
So this radius is always at least .15, and at least 1/2
when ρ≥.70.

If three primes x<y<q have mass μ≥.78 then ρ≥2μ/3≥.52.
Unless the pair suffices already, q<12.5K. Replicate the pair
at q, which fits since 2R≥.30xy, and attach xy. This gives
the same bounds (3) with μ replacing ρ. In the first case
μ≤2.002K/x, and in the second μ≤3K/x. Both bounds exceed 1/2.

Finally, when ρ≥1/2, q≤.30xy and a fourth prime r≤2Ky is
available, the whole group is productive. Replicate at q,
giving radius at least q²/2, and append xy as above. Then
r,rx,ry,rq fit in order since 2Kxy≥rx and successive ratios
are at most 2K. In particular q/y≤.30x<2K. Now Kr(x+y)≥rxy/2
so xyq fits, followed by xyr,xqr,yqr by the same ratio test.
All four triples give (2), and Krq≥r²/2. Continue the group
using the extension above.
