# Infinitely many primitive weird numbers

**[Read the ten-page argument](primitive.pdf).** This is a proposed unconditional proof of [Erdős 470(ii)](https://www.erdosproblems.com/470). AI agents checked the argument internally. It has had no external peer review or full formal verification. The [source](primitive.tex) includes the references.

Part (i) asks whether even one odd weird number exists. The examples proved to exist here are even. An odd starting number with the right divisor sum would also work if it were sufficiently large. No such odd starting number above 1 is known, and the proof supplies no effective size threshold.

## Why the argument works

1. A weird number has too much in its proper divisors but no way to leave out exactly the excess. The simplest example is 70. Its proper divisors total 74 and only 1 and 2 fit under 4.
2. Take a power of two and multiply by two primes. The possible sums come in groups according to how many units of the two primes they use. We aim the excess between two groups. This uses a [known gap criterion](https://arxiv.org/pdf/1803.00324#page=2).
3. The hard part is finding both primes. Slide two narrow intervals together, staying inside the gap. If the first interval misses a prime at a few positions and the second misses at a few others, plenty of positions still work for both.
4. Pages 3 to 10 prove the estimate that makes “a few” precise. This uses [Matomäki, Shao, Tao and Teräväinen, Theorem 1.1(ii)](https://doi.org/10.1017/fmp.2023.28). The key calculation is on pages 6 to 8. It shows why testing against quadratic phases is enough.

For every sufficiently large exponent k, this gives at least a positive constant times 2ᵏ/k prime pairs. None of the resulting numbers has an abundant proper divisor.

## What was checked

1. **Written argument.** The count and the existence of prime pairs are analytic deductions. Neither is an assumption in the paper.
2. **Lean.** [Three declarations](Geometry.lean) prove the implication from an explicit prime-pair hypothesis to the [exact infinitude statement](https://github.com/google-deepmind/formal-conjectures/blob/9097e2f90e66d2f6244209cb1c07f7120d17ec53/FormalConjectures/ErdosProblems/470.lean). The [Lean replay](../LEAN.md) prints the axioms used. The remaining prime estimate is a written argument.
3. **Arithmetic.** The [exact checker](check.py) tests 11,174 abundant candidates with exponents 1 through 7 and both primes above the sum of divisors of the power of two. It reproduces [Iannucci's counts](https://arxiv.org/pdf/1504.02761#page=3), 72 weird numbers in total. The sufficient gap test finds 22 of them. For k = 46, 54 and 61 it certifies primes and exact gaps, then constructs a nearby choice with a subset that sums to the number. See [the recorded results](check.log). These examples test the arithmetic, not the limiting argument.

Run `python3 -IB primitive/check.py` from the repository root. [Rebuild both papers](../README.md#rebuild-the-pdfs) with Tectonic, ReportLab and pypdf.
