# A prefix represents the entire reciprocal sum

For odd N let d divide N, with every prime of d smaller than
every prime of B=N/d, and suppose d exceeds every prime of B. Then

    (1/d) Σ_{c|N, c≤d} c ≥ σ(N)/N.                              (1)

The inequality is strict if B>1. This holds for arbitrary powers.

The c dividing d contribute exactly I(d)=σ(d)/d. Fix y|B prime.
Group the divisors of B greater than one by largest prime. The
reciprocals in the group for y have sum at most

    (1/y) ∏_{q|B, q≤y} q/(q−1) = A_y/y,

with q prime. We pay for this entire group using divisors whose
part supported on B is exactly y.

Take the prime factors of d with multiplicity, largest first.
Let f be their shortest initial product exceeding y. This exists,
has at least two factors, and satisfies σ(f) A_y < y².

* With two factors and largest p, one has σ(f) ≤ p²+p+1,
  since the other prime is at most p−2 if different. This is
  less than py. Bounding the product in A_y by the product
  of t/(t−1) over all integers p<t≤y gives A_y≤y/p.
* With at least three factors the last factor r satisfies r²<y
  because the preceding product is below y and contains at least
  two factors at least r. Hence f<y√y. Also
  I(f) A_y ≤ ∏_{3≤t≤y, t odd} t/(t−1) ≤ √y,
  by (t/(t−1))² ≤ t/(t−2). The prime supports are disjoint.

Now the numbers c=yv with v|d/f are distinct N-divisors below d
and contribute

    y σ(d/f)/d ≥ y I(d)/σ(f) > I(d) A_y/y.

Here σ(f)σ(d/f)≥σ(d) even for shared prime factors. The lists
for different y are disjoint. Summing proves (1).
