# Prime ratios in weird numbers

Take a power of two and multiply it by two odd primes q < r. Among the weird numbers you get, **the larger prime is almost always close to a whole multiple of the smaller one**. Every positive whole number occurs, including 470. At exponent 80, the [two examples on page 2](ratios.pdf#page=2) give ratios 469.99999650 and 470.00000350.

[Read the five-page proof](ratios.pdf) · [Source](ratios.tex) · [Companion proof](../primitive/primitive.pdf)

## What the draft proves

Count each weird 2ᵏqr ≤ X once. As X grows, the count stays between two positive constant multiples of X^(1/3) / log X. Fix any tolerance. The fraction of ratios further than that tolerance from every integer tends to zero.

Fix any integer b ≥ 1. Even within the shrinking interval from b to b + X^(−1/9), the fraction of the whole count stays above some positive constant. For b ≥ 2 this holds from below as well. The constant can depend on b. The statement still works when the two primes must leave specified remainders relatively prime to any fixed modulus.

This is a working draft. Two checks on remainders give the upper bound after counting the possible prime pairs. The lower bound uses the short-interval estimate in the [companion paper](../primitive/README.md) with the changes on page 4. The result concerns even numbers. It leaves the odd case open.

## Check it

From the parent folder, run `python3 -IB prime-ratios/check.py` with Python 3.11 or newer. Compare with [the saved output](check.log). The checker imports the companion's [integer routines](../primitive/check.py). It uses no third-party libraries.

1. It compares the two remainders with direct subset sums for all 11,174 eligible abundant pairs through k = 7. It compares them with a loop over allowed coefficients for 438,677 pairs through k = 10, including those 11,174.
2. It enumerates candidates by a different index and recovers [Iannucci’s totals](https://arxiv.org/pdf/1504.02761#page=3) for each k from 1 through 14. At 14 the excess is below r in 2,142 of 3,118 cases. The proof shows that this share in the count up to X tends to zero.
3. It certifies primality and weirdness for [19 larger examples](examples.txt). For each one it changes just the larger prime and exhibits a sum of proper divisors equal to the resulting number.

These computations check examples and arithmetic. The estimates for arbitrarily large X are written proofs, with internal AI review only. To rebuild the PDF, run `python3 -IB papers.py` with Tectonic, ReportLab and pypdf installed.
