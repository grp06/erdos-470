# Independent check of the reciprocal denominator bound

I checked [the argument](README.md) at 06ab6e42 and
[the script](through.py) at eda82653. Both pass. The bound is on
the complementary denominator. A itself need not be small.

* Reducing to the lcm through y retains every necessary head term
  and cannot create new terms. At equality, the lcm below y already
  contains y by the reduced denominator. The prime-power numerator
  test survives even when y contains only a partial power, since
  multiplication by P then annihilates the last term modulo p.
  A full power equal to y cannot occur in the smaller lcm.
* After head reduction every next base is at most y. Thus the
  positive head of B through H divided by q permits using the
  strict bound on the ratio of C. This yields (3) with its strict
  sign. For the first failure, rounding z down to a B-divisor
  retains the bound by monotonicity of the head between divisors
  and comparison with A at that divisor. Substitution at y divided
  by q gives (4), since the reciprocal tail times B is the sum of
  complementary divisors below B divided by y.
* For (5), each ordered partial choice excludes at most k minus
  one terms of size at most the reciprocal of q. When the stated
  lower bound is positive, the distinct-product tail estimate is
  valid including all choices at the last step. For (6) every pair
  can be multiplied by every B-divisor without collisions. The
  lower substitution into the quadratic is safe above the reciprocal
  of q, and otherwise its left side is already nonpositive.
  Failure persists with increasing q in both tests. In particular
  the tested k need not agree with the one a later call would choose.
* In the program the first extension filter can use a nonprime
  lower endpoint. The recursively growing prime table preserves
  every index in the old list, so suspended iterations remain valid.
  Each new exponent multiplies the whole previous weight list by
  the new base and inserts exactly the terms for denominators using
  the new highest power. The extra denominator cutoff on this final
  layer is inclusive, as required. At the node test, sorting starts
  with every discarded weight already paid. All inequalities and
  counters use exact integers.

I replayed `python3 -IB through.py 30` and compared all output
byte for byte with [through.log](through.log) at 3fc89bc9.
The match covers 8,446,580 visits, 224 direct product tests and
583 individual divisor inequalities across the bands. This is a
source audit and exact replay of the stated algorithm.
