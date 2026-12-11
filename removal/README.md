# Which prime can we remove?

**No fixed pair of positions always works.** Even among products of nine different odd primes, four examples rule out all 36 pairs and 83 of the 84 triples. The smallest, second smallest and largest primes are the only triple that works on these four. Whether it always works is open.

## What counts as working?

Add up the positive divisors below n. If they sum to n + E with E positive, we can make n exactly by leaving out a set that sums to E. This is why we call E the excess.

Pick a prime p dividing n. Can we make E using only distinct divisors of n/p, including n/p itself? If so, we know n is semiperfect. If this works for some p on every odd abundant n whose proper divisors are deficient, it settles [Erdős 470(i)](https://www.erdosproblems.com/470). Any least odd weird number would meet those conditions because a proper divisor that can be made from its own smaller divisors gives a sum for the original number by scaling. Any smaller weird divisor would contradict minimality.

## Four examples force three choices

All four numbers have the same six smallest primes, in order, **3, 5, 7, 11, 547, 1291**. Multiply their product, 815,634,435, by the three larger primes in a row below. The final column gives **every** position that works, counting from 1.

| Seventh prime | Eighth prime | Ninth prime | Working positions |
|---:|---:|---:|:---|
| 275429029 | 21088583161 | 5741335494797205491 | **1** |
| 353431423 | 1178251577 | 638974561051285567 | **9** |
| 271991567 | 651971495359 | 106375469231561831867 | **2, 3, 4** |
| 271893301 | 4877077506121 | 10332241251296775761 | **2, 5** |

The first row forces us to try 3. The second forces us to try the largest prime. Neither works in the last two rows. With only one choice left, we have to choose 5 because it is the only one they share.

**None of these numbers is weird.** A rule that chooses primes using more information than position could still work. So could trying every prime.

## How can we prove a choice fails?

In the second row, removing any of the first six primes leaves too little. Even using *every* remaining divisor no larger than E falls short. The next two choices illustrate why having enough in total can still fail.

Write the last three primes as p, r, q, in increasing order. Any sum can be written A + qB by separating multiples of q.

1. **Remove r.** The divisors left for A total 576,541,677,530,382,336. Yet dividing E by q leaves a remainder of 578,467,445,731,753,291. That is the least A could be.
2. **Remove p.** The bounds on A leave three choices for B. Now split A as X + rY. Both X and Y use divisors of the common product m = 815,634,435. Dividing the three possible A values by r leaves the remainders m − 4, m − 1 and m + 2. Adding r to any of them exceeds the sum of all divisors of m, so these are the only possible X values.
3. **Check the gap.** The proper divisors of m total m − 6. The first two values lie above that and below m. The last needs m plus 2. Distinct odd divisors cannot add up to 2.
4. **Remove q.** A set of 230 divisors works. Taking its complement among all 511 proper divisors gives a sum of n itself.

## Check it

Run `python3 -IB ranks.py`. The [standalone checker](ranks.py) verifies the primes, strict deficiency of proper divisors, all seven successful sums, all 29 failures and every pair and triple. It uses only integer arithmetic and the Python standard library.

The [Lean proof](PrimeRanks.lean) uses zero-based indices. See the [replay instructions](../LEAN.md) to check the six declarations and print their axioms.
