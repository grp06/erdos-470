# A bound for every weird multiple of 70

**If n is weird and 70 divides n, then**

    σ(n)/n < 19296/9191 < 2.1.

No restriction is imposed on the number, multiplicities or sizes of the prime factors. The proof uses a finite calculation on primes up to 2500. Run `python3 -IB seventy.py` in this directory to reproduce [the checks](seventy.log). All decisions use integer or rational arithmetic.

## Reduction to squarefree rows

A number is semiperfect if it is a sum of distinct proper divisors. Every multiple of such a number is semiperfect by scaling. The following identities rule out repeating a prime of 70 in a weird multiple.

    140 = 7 + 28 + 35 + 70
    350 = 1 + 5 + 14 + 35 + 50 + 70 + 175
    490 = 2 + 5 + 7 + 14 + 49 + 70 + 98 + 245

The sums on *all* divisors of 70 give [0,144] except 4 and 140, by direct enumeration. Its proper divisors make 69 = 35+14+10+7+2+1. Hence 70p is semiperfect for any prime p≤144 coprime to 70, by writing 70p = 69p + p and making the second p on the unscaled row.

It follows that n=70A with all primes of A at least 149. Define the mass of a set of distinct primes as the sum of 134/p over them. We prove that **mass ≥2.7 forces semiperfection**. The result then follows from

    σ(n)/n ≤ (72/35) ∏_{p|A} (1−1/p)⁻¹
           ≤ (72/35) / (1−Σ_{p|A} 1/p) < 19296/9191.

We can use any squarefree product U of primes of A. It suffices to make U as a sum of c times a coefficient from [5,139] for selected proper divisors c of U. Indeed each coefficient can be made on its own row of divisors of 70 scaled by c. These rows are disjoint by coprimality. Add 69U on the top row to make 70U.

## Two tests on a prefix

Sort the primes and group them by starting a new group at every consecutive ratio above 60. Take U through a whole group B, with largest prime P. Put L=60, or allow L=85 when B is the first group. An interval's width is its upper endpoint minus its lower one.

1. On scale 1 and the prime scales of B, use coefficients [5,139]. Seek an interval of width at least L times the sum of the primes of B, centered at 72 times the sum of the scales used.
2. For every composite d dividing U, **including U**, with d>P, require

       R(d) = Σ_{1<c<d, c|U} c/d ≥ 1/L.

If both tests pass we are done. Indeed any interval of width at least c can absorb the row c[5,139], gaining 134c in width and 5c at the lower endpoint. Include all earlier prime scales, which fit since they are below P. For each successive composite proper scale d, the width already covers d if d<P, and otherwise it covers d by test 2. Stop as soon as the width is at least U, which must happen by the test at d=U. The first test is used only with at least two primes in U.

The lower endpoint is below U. With g primes in U the initial loss, including all prime scales, is at most 72(1+Σ p), at most 72(1/149²+2/149)U for g=2. In that case there are no proper composite scales. For g≥3 the initial loss is at most 72(g+1)U/149^(g−1) ≤ 288U/149². All composite scales before the last one used have sum below U/134 by the stopping rule, and the last has size at most U/149. Their total further loss is at most 5(U/134+U/149). Thus the interval contains U.

## Building a prime interval

A centered interval with the required width on scale 1 and **any pair** of primes in B suffices for test 1. For a pair p<q, insert every unused prime below q first, including those between p and q. They all fit. Each later prime is at most 60 times the preceding prime, while the width is at least L times the sum of all inserted primes. The same applies to an interval on any nonempty initial segment of B.

For a quantitative test, denote the primes in B by p₁<…<pₘ, and put

    K=67,   f=1−60/134=74/134,   Vⱼ=Σ_{i≤j} pᵢ,
    y₁=68,  yᵢ=1+33i² for i≥2,   Dⱼ=Σ_{i≤j} (pᵢ−yᵢ)₊.

On scale 1 and the primes through j take coefficients 0,…,K. The sums miss at most KDⱼ integers in [0,K(1+Vⱼ)]. In fact, before appending pᵢ at least min(pᵢ,yᵢ) residues modulo pᵢ occur. For i=1 use scale 1. Otherwise the 2i residues ±1 and ±p₁,…,±pᵢ₋₁ are distinct modulo pᵢ by parity. Sums of i distinct entries occupy at least min(pᵢ,1+i²) classes by the [restricted sum lemma and its proof](sums.md). Translating by the sum of the earlier scales places these in coefficients 0,1,2. Adding 33 copies and applying Cauchy–Davenport gives the bound. Each occupied class supplies at least K new integers on appending pᵢ, using its old maximum plus one through K copies of pᵢ. This proves the hole estimate.

The doubled sumset contains the whole interval between 2KDⱼ and 2K(1+Vⱼ−Dⱼ) when nonempty. Each integer there has at least 2KDⱼ+1 decompositions in the ambient intervals and at most 2KDⱼ can involve holes. Adding 5 to each coefficient gives the required center. Thus failure of test 1 for L=60 implies at every j

    f Vⱼ ≤ 2Dⱼ.                                                (1)

Weight these inequalities by successive differences of 1/pⱼ², using zero after the last index. If the least prime is at least Y, failure costs mass at most

    (268/f) Σ_{i≥1} min(1/Y, 1/(132i²)) ≤ 536/(f √(132Y)).     (2)

Indeed (p−y)₊/p² ≤ min(1/Y,1/(4y)) for p≥Y, and the series is bounded by integrating its decreasing summand from zero.

## Finite first-group bounds

For the first group we need two stronger bounds.

* If P≤1500 and test 1 fails for L=85, its mass is below 1.572.
* For any P, if test 1 fails for L=60, its mass is below 2.21.

Here are details to audit [the exact computation](seventy.py). For each prime pair p<q between 149 and the cutoff, check for a centered interval of width L(p+q) in

    [0,134] + p[0,134] + q[0,134].

This is the desired pair test after adding 5 on each scale. The bitset starts with bits 0 through 134. For each of p and q successively union it with its translates by 1,2,4,8,16,32,64,7 times that prime, giving every coefficient through 134. Symmetry allows testing just the left half of the interval.

Enumerate every increasing sequence having no passing pair by extending only with larger primes that fail against each member. For L=85 through 1500 the maximum mass among the 4967 sequences is attained at (269,271,541,809,811) and is below 1.572.

For L=60 take cutoff C=2500. Each of 23727 sequences may be followed by any primes above C. For a sequence of length k, charge its actual mass plus

    134 (2Dₖ−fVₖ)₊/(f C²)
    + (268/f) Σ_{i>k} (zᵢ−yᵢ)/zᵢ²,    zᵢ=max(C,2yᵢ).       (3)

Use V₀=D₀=0. This bounds the remaining mass by partial summation of (1) over j>k. The initial excess multiplies at most 1/C² and the maximum of (p−yᵢ)₊/p² for p≥C is at zᵢ. Beyond i=400 the series before its factor is bounded by 1/(132·400) by integration. The maximum including the initial mass occurs at (149) and is below 2.21.

## A failed composite test

Suppose test 2 fails at d. A prime of U is called missing if it does not divide d. The primes of B dividing d form an initial segment of B, since consecutive x<y with x missing and y present would give the earlier scale dx/y contributing x/y≥1/60.

For each present prime y use d/y. For each missing y in B, all factors of d are below y. Multiply them until the product e first exceeds y, possible since d>P. Then e≤y², so dy/e contributes at least 1/y. These scales are distinct by their missing primes. Consequently

    mass(B) + mass(present primes before B) ≤ 134R(d) < 134/L.  (4)

In particular the first group alone passes test 2 at mass ≥134/L. For L=60 put s=134/60. A failed test on a prefix of mass at least s requires some missing prime x before B. Put Y=min B. We get two sharper inequalities for **any** such x.

    mass(B) < s max(1/x,x/Y),                                 (5)
    mass(present primes above x) < s/x.                        (6)

For (5) use dx/y for each present y in B. For a missing y in B use dxy/e if e>xy, contributing at least x/y. Otherwise use dy/e, contributing at least 1/x ≥ (Y/x)/y. Each scale is below d and above 1. The replacements for missing y identify that y by its presence. All present y give distinct quotients without any missing prime of B. This proves (5), and using dx/y for every present y above x gives (6).

## Arbitrary gaps

Suppose no prefix succeeds and total mass is at least 2.7. The first group has mass below s, by (4) and the finite bounds. If its largest prime is at most 1500 its mass is below 134/85 by the same argument. Let B₀ be the first group bringing cumulative mass to at least s. It is at least the second group. The following bounds apply to the mass C₀ before B₀ and the least prime Y₀ of B₀.

    case                                       C₀ below     Y₀ at least
    largest earlier prime ≤1500              134/85       60·149
    largest earlier prime >1500              s            60·1500

In the first case exactly one group preceded B₀ since 60·149>1500.

Starting with B₀, take consecutive blocks of whole groups, numbered i=0,1,… . End each at the first group bringing its block mass to at least δᵢ=0.016/60ⁱ. There may be one incomplete block. Total mass apart from the last group of each completed block is bounded by Σδᵢ=0.016·60/59. Among these last groups, the ones failing test 1 have total mass at most

    536/(f √(132Y₀)) · 77/67,

by (2) and √60>7.7. For all others test 2 must fail.

For a failed composite test at the end of block 0, (5) costs at most s/60 since x≥149 and Y/x>60. For a failed composite test at the end of block j≥1, fix its failed d. Each completed block i<j contains a missing prime. Indeed, for block 0 either some x before B₀ is missing, so (6) bounds its present mass by s/149<δ₀, or all primes through block 0 cannot be present by (4) and the crossing of s. Inductively a missing x in block i−1 is at least 149·60ⁱ, so (6) gives present mass below δᵢ in block i.

Choose such an x in block i=floor((j−1)/2). Now x≥149·60^(i+1), and Y/x>60^(j−i) by the group gaps. Thus (5) costs at most s/60^(j−i), since j−i≤i+2. Including block zero, each exponent 1,2,… occurs twice, at total cost at most 2s/59.

The resulting total upper bound is

    C₀ + 0.016·60/59 + 536/(f √(132Y₀)) · 77/67 + 2s/59.

Replacing √(132Y₀) by the floor at the corresponding table minimum gives upper bounds below 2.696 and 2.650 respectively. Both contradict mass at least 2.7. This proves the claim.
