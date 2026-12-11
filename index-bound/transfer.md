# Removing the limit on the number of prime factors

Let I(A)=σ(A)/A. We use two inputs from the [finite argument](finite.md).
The first applies to at most 78 distinct primes. The second allows
arbitrary exponents but only primes at most P. Both apply to divisors
of the numbers under study, since their restrictions survive division.

| Weird inputs | First bound D | Second bound c | P | m | Conclusion |
|---|---:|---:|---:|---:|---:|
| Odd | 2.048 | 2.01 | 173 | 1 | I < 2.05 |
| Not divisible by 70 | 2.099 | 2.01 | 173 | 2 | I < 2.1 |

The proof has two parts. Many prime factors give a long interval of
subset sums. If the interval stops growing, the divisors beyond a
cutoff contribute very little to I. We use that fact to discard the
largest prime factors at a small total cost.

## A cutoff cannot be small

Write u=1.000001, a=D(378/379)³ and Z=46 Pᵐ. Suppose B divides one
of our inputs, I(B)>a, and s≥1 satisfies

    Σ_{e|B, e>s} 1/e < u/s.                                      (1)

Then s>Z. Suppose otherwise. Start with H=B and y=s. While y>46
and some prime p of H lies in [P,y], divide both H and y by p.
The inequality persists by restricting the sum to multiples of p.
Each division retains at least a fraction (P−1)/P of the index,
even if p repeats. There can be at most m divisions.

If y>46 when we stop, all divisors through y use only primes below
P. The second bound gives

    a((P−1)/P)^(m−1) < I(H) < c + u/46,

contrary to the constants. Otherwise take the largest divisor v≤y
of H. The exact check gives, in both rows,

    Σ_{e|H, e≤v} 1/e + 1/v ≤ 2.011.

Indeed b=gcd(H,lcm(1,…,46)) has exactly the same divisors through
46. Test all 147,456 divisors b of this lcm. Keep only I(b)≤2.01
and the necessary condition that every odd prime factor exceed
2ʲ⁺¹−1 for 2ʲ exactly dividing b. This condition follows from the
binary argument in [the search](finite.md). The maximum is
1681/836, at b=836, v=44. So

    a((P−1)/P)^m < I(H) < 2.011 + u−1,

again impossible. This proves the claim.

## Discarding primes

Begin at the given weird number A. Stop when I(A)≤D. Otherwise A
has at least 79 distinct primes. Put

    Y₀=379,     Y₁=576·2¹¹,     Yᵢ₊₁=Yᵢ²  for i≥1.

Locate the largest prime of A in [Yᵢ,Yᵢ₊₁)=[Y,X). There are 74
primes below 379, so this range exists.

* In the first range set k=75, t=4 and choose any k distinct primes
  of A.
* In later ranges put l=ceil(log₂ Y), k=8l and t=l. If there are fewer
  than k prime bases in the range, discard all their full powers and
  start again. This costs at most 8l/(Y−1) in log index, using
  log(p/(p−1))≤1/(p−1). Otherwise choose k bases from that range.

When k primes were chosen, let U be the product of the t largest
distinct primes of A. The [interval proof](cut.md) gives 1<r<U with

    Σ_{e|A, e>r} 1/e < u/r.

Go down the list of distinct primes of A from largest to smallest.
Remove one copy of each while it is at most the current cutoff,
dividing that cutoff by it. At most t−1 copies are removed since
r<U. The reduced B and cutoff s satisfy (1) and the next prime q
is above s and at least Y. In the first range each of the t largest
primes is at least 379. In later ranges the retained fraction is
at least 1−l/Y≥1−21/Y₁>(378/379)³. Hence I(B)>a and s>Z.

The multiples of q alone contribute I(B/q)/q to (1). As
I(B/q)>a(378/379)>2u, we have q>2s. Retain the full powers of A
on bases at most s, calling the result A'. These powers are unchanged
in B, and all divisors of B through s remain. Thus

    I(B) − I(A') < u/s,       I(A') > a−u/Z > 2.

Start again with A'. Its largest prime is less than half the previous
one. This procedure terminates because every step removes a prime base.

## Total cost

In a step using the interval proof the loss from B to A' in log
index is below u/(2s). Charge up to the first three prime removals
at most 3/(2s−1). Together these cost less than 2.01/s. Successive
cutoffs s decrease by at least a factor two, even with intervening
steps. Thus the total of those charges is at most 4.02/Z.

Extra removals occur only above the first range. At a fixed range
the successive q also decrease by at least a factor of two. The
charges there, each at most l/(q−1), total at most 2l/(Y−1). A step
discarding the entire range can occur only once there. Since l at
most doubles on squaring Y, the remaining total cost is below

    (11·21)/(Y₁−1) · (1−2/(Y₁+1))⁻¹ < 0.0002.

Finally exp(x)≤1/(1−x) for 0≤x<1. The original index is below
D/(1−4.02/Z−0.0002), giving the two stated conclusions.
