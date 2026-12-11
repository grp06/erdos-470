# A quarter of the divisor sum

Let H be odd, divisible by **315, 1155 or 1365**, and deficient.
Write S=σ(H) for the sum of all its positive divisors and d=2H−S>0.

**Every integer within distance H/d of S/4 is a sum of distinct
proper divisors of H.** The number, size and exponents of the other
primes are unrestricted.

## A stronger alternative

Take the initial divisor A and integer K₀ as follows, retaining all
powers of primes in A.

| Condition | A | K₀ |
|---|---:|---:|
| 315 divides H | 315 | 150 |
| 1155 divides H | 1155 | 550 |
| 1365 divides H and 13 occurs once | 1365 | 648 |
| 1365 divides H and 13 occurs e≥2 times | 105·13ᵉ | 10A/21 |

Increasing the powers of 3,5,7, or of 11 in the second row, already
makes the corresponding divisor abundant. Thus these choices have
gcd(A,H/A)=1. The sums on A include σ(A)/4±K₀, meaning all integers
between those endpoints. The [small check](check.py) verifies this
for the first three rows and e=2. To increase e, use the list for
105 and 13 times the preceding list. The first supplies all sums
within 21 of 48, so consecutive translates overlap and the radius at
least multiplies by 13.

For m obtained by adjoining whole prime powers of H to A, put
K=K₀m/A. Choose the greatest such m for which all sums σ(m)/4±K
occur. Write H=mV, h=(2m−σ(m))/2. Since 5 and 7 occur once,
24 divides σ(m). As 3 divides m, we have 3|h and h≥3. In the third row also 7|h
because 13 occurs once, giving h≥21. In all cases

    K/m ≥ 648/1365,        Kh/m ≥ 10/7.

The lower endpoint is positive by σ(m)≥(2688/1365)m, and the upper
endpoint is below m by deficiency.

For each divisor v of V, the distinct terms v times the divisors of
m allow independent choices with center vσ(m)/4 and step v. Hence
the [signed sums theorem](README.md) and maximality imply

    Σ_{p|V prime} K/p ≤ .928,      p>2K+1 for every such p.

Indeed a successful block U would give σ(mU)/4±KU, which makes mU
eligible. For a single prime at most 2K+1 its powers work directly.

If V>1, the Euler product gives

    h/m − d/(2H) = (1−h/m)(σ(V)/V−1)
                 ≤ 1−V/σ(V) ≤ Σ_{p|V prime} 1/p.

The first inequality uses σ(H)/(2H)<1. It follows that

    Kd/(2H) ≥ 10/7−.928 = 438/875 > 1/2.                         (1)

This is the stronger alternative. Either m=H or (1) holds and every
prime of V exceeds 2K+1. The interval σ(H)/4±K always occurs, using
the center on every scale except 1. If m=H, (1) also holds trivially
since d=2h. Thus K>H/d. The entire interval lies below
H, so only proper divisors occur.

## Deleting the largest prime

Suppose q is a prime at least as large as every prime of H. Let
n=Hq and suppose its excess E=σ(n)−2n is positive. Then m=H.
Indeed, writing qᵉ for the full power in H, with e=0 allowed,

    E = σ(H/qᵉ)−dq ≤ S−dq.

If V>1, then q>2K, so (1) gives dq>2H. That is impossible.

Consequently all proper sums in σ(H)/4±K occur with K≥(648/1365)H.
In particular they include

    [23H/910, 88H/91],

since 1/2−648/1365=23/910 and (672+648)/1365=88/91.
Deleting q therefore works if E/H belongs to this range of ratios
or the same range translated by one. For the latter include H
itself. The [gap proof](gap.md) handles the whole open interval
(S−H,H), where deleting q is impossible.

**Example.** From 315 take six new primes 631, 641, 643, 647, 653
and 659. Every one exceeds σ(315)=624. Let H be the product
including 315, and take q=2221. Then

    Hq = 50,659,436,018,070,613,722,555,
    E  =     17,023,008,579,226,432,650.

The [reconstruction](example.py) gives the exact excess as a sum
of 168 distinct proper divisors of H. It checks primality and
deficiency on all maximal proper divisors of Hq.

## A test with an arbitrary multiplier

Let M=HV with V odd and coprime to H. Set D=2M−σ(M)>0, and let q
be a fresh prime. Put u=2Dq−σ(M), so the excess of Mq is E=Dq−u.
Assume 3dD≤4H and |u|≤D. If D/2 is a sum on H then E is a sum on
the proper divisors of Mq. Indeed 4|S and D is even, hence 4|u.
Use coefficient D/2 at q, S/4 at each divisor of V above one,
and (S−3u)/4 at the unit. The theorem supplies the last two
coefficients since 3|u|/4≤H/d. Their total is

    qD/2 + σ(M)/4 − 3u/4 = E.

The lists are disjoint, and D/2≤2H/(3d)<H so even the q copy is
proper. Here D/2 is an odd multiple of three since 3 divides D
and 4 divides σ(M). Thus the D/2 test is automatic for D<1254,
by [checking the three seeds](check.py). This statement uses
the full proper list.
It does not assert that a prime removal works in every case.
