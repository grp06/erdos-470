# Refinements to the prefix search

Read [the main argument](result.md) first. The [review](review.md) supplies the size bounds for the final search.

## Changes to the proof

* The stronger propagation test now applies at every exponent by the
  induction in result.md. No cubic height restriction is needed.
* A fresh interval initializer continues until the next unused divisor
  is at least L, so all smaller holes have been tested exactly. A failed
  initialization falls back to enumeration. A newly recomputed certificate
  may replace an inherited one. Either certificate suffices independently.
* When appending a new prime p, a target t can be removed if t−pd is
  already represented and d is a proper divisor of the preceding prefix.
  The new term pd cannot be one of the old divisors. The implementation
  tries odd d through 31. The moving cursors in remaining() are equivalent
  to binary search since targets increase and d is fixed for each cursor.
* Let q be the smallest available next prime. Any suffix z with at most
  h−1 distinct primes, h = 1+floor(D(q−1)/s), has abundancy at most
  1+(h−1)/(q−1) ≤ 2m/s by telescoping. Such z cannot work. The total
  multiplicity of z is at most K = floor(log base q of y). Thus at least
  r = max(0,2h−K) exponents are odd, and 2^r divides σ(z). Use the
  stronger congruence 2mz ≡ −t modulo 2^r s. The gcd with 2m remains
  g when s is even and m odd. For odd s the program sets r to zero.
  Enumerate just the odd
  solutions in the interval 1 < z ≤ y. The modular inverse is taken
  against 2m/g directly. The older equivalent D/g need not be congruent
  to 2m/g modulo the enlarged modulus.
* A composite suffix in a minimal counterexample has each prime p > s/D,
  since mp must be deficient. The preliminary factor check may therefore
  start above this threshold. A simple prime remains a legal suffix and
  is caught by the test b=x+1. If every possible composite suffix has only
  two prime factors, the preliminary check is just a discriminant or
  square test. The dynamic cutoff selects between two exhaustive methods.
  Any survivor is fully factored and tested exactly.

The alternate large-prefix test y ≤ W is justified at the end of the main argument. When s is odd only the ordinary congruence is used.
