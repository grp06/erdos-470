# How abundant can a weird number be?

**If an odd weird number exists, its proper divisors add up to less than 105% of the number.** For every weird number, even or odd, the limit is 110%. There is no restriction on size, prime factors or their powers.

Write σ(n) for the sum including n itself. The proof gives

| Input | Upper bound for σ(n)/n |
|---|---:|
| Odd weird | < 40744960/19880971 < 2.05 |
| Weird, not divisible by 70 | < 7224411665/3441136583 < 2.1 |
| All weird | < 19296/9191 < 2.1 |

This is a written proof with exact finite calculations. It leaves [Erdős 470(i)](https://www.erdosproblems.com/470) open. Even an excess of two would be enough for an odd example, since no distinct odd divisors can make two.

## The idea

A sum on a divisor scales to a sum on every multiple. So a weird number can never have a divisor that equals the sum of some of its own smaller divisors.

1. [At most 78 distinct primes](finite.md). Adding a weight to a run of consecutive sums extends the run whenever the two copies touch. Try to grow it until it covers a divisor. If growth stops, [the smaller divisors](prefix.md) bound the contribution of the remaining primes. This turns all sizes and exponents into a finite search.
2. [More than 78](transfer.md). If many primes occur together, [a counting argument](cut.md) forces a long run of consecutive sums. Where the run first stops growing, we can discard the largest prime factors at a small cost. Repetition brings us back to step 1.
3. [Multiples of 70](seventy.md). The proper divisors of 70 sum to 74, yet 70 is weird. Its full divisor list makes every sum from 0 to 144 except 4 and 140. Use copies of this list to bound how many further prime factors can contribute. The proof includes [the sum estimate for residues](sums.md).

The related [Erdős problem 825](https://www.erdosproblems.com/825) asks for any absolute bound. [Larsen's proof](https://github.com/Larsen-Daniel/Erdos-825) and [Hisamoto's paper](https://arxiv.org/abs/2607.25278) provide background. This argument supplies explicit bounds independently. No claim of optimality or priority is needed.

## Reproduce the calculation

Run from this directory with Python 3.11 or newer. Only the standard library is used. Keep assertions enabled.

~~~sh
python3 -IB controls.py
python3 -IB check.py
python3 -IB seventy.py
python3 -IB finite.py
python3 -IB recheck.py
~~~

1. [Controls](controls.log) compare interval predictions with actual sums on 32,764 short lists and stopping points. Through 12,000, targeting n directly and targeting its excess agree. The 13 weird numbers include 70 and 836.
2. [Constants](check.log) include all 147,456 possible divisor patterns through 46 before pruning.
3. [Multiples of 70](seventy.log) use 76,188 pair tests across two cutoffs. The two searches visit 4,967 and 23,727 lists with no successful pair.
4. [The main search](finite.log) visits 11,897 odd and 45,687 even nodes for the prime ceiling, then 251,572 odd and 1,601,266 even nodes for the limit of 78 prime bases. One node can stand for infinitely many integers.
5. [A second calculation](recheck.log) checks every successful use of the grouped rows, 8,399 odd and 627,957 even. It rebuilds the intervals and tries each remaining count separately. It shares the main search tree. The mathematical justification that the tree covers every input is in step 1 of the proof.

The last two runs take longer. These programs check the finite parts. They do not verify the written deductions in a proof assistant.
