# Are there infinitely many primitive weird numbers?

**I’m sharing a proposed proof that the answer is yes.** This is [Erdős problem 470(ii)](https://www.erdosproblems.com/470). The argument needs independent review. The other question, whether even one *odd* weird number exists, remains open.

[Two-page overview](overview.pdf) · [Proposed proof](primitive/primitive.pdf) · [Prime ratios](prime-ratios/ratios.pdf)

## Start with 70

Add up all the positive divisors of 70 smaller than 70 itself.

    1 + 2 + 5 + 7 + 10 + 14 + 35 = 74

To get exactly 70 you’d have to leave out 4. Only 1 and 2 are small enough, and they make just 3. A number with more than enough in total but no exact sum is called *weird*. None of 70’s smaller divisors is weird, so 70 is *primitive* too.

Can we keep making examples like 70 = 2 × 5 × 7? The draft argues that **every sufficiently large power of two** works with many pairs of odd primes. [Melfi](https://doi.org/10.1016/j.jnt.2014.07.024) proved infinitude under an assumption about gaps between primes. Here the trick is to let two short intervals move together. We need both intervals to contain primes at enough positions.

## Where review would help most

Start with [the local estimate on page 2](primitive/primitive.pdf#page=2). Can we guarantee enough primes near **each** prescribed center, even when the two intervals are short? Sections 6 to 8 give the key averaging argument. The [companion paper](prime-ratios/ratios.pdf) uses this result to study how often the larger prime is close to a whole multiple of the smaller one.

I directed the research using AI. Models developed the arguments, wrote the code and checked each other’s work. There has been no external peer review. [Lean checks](LEAN.md) the implication **if the required prime pairs exist**. Their existence is argued in the paper. Please [open an issue](https://github.com/grp06/erdos-470/issues) with the page, equation or input where you see a problem.

## Try it

With Python 3.11 or later, run these commands in a fresh checkout. The quick checks use only the standard library and work offline.

```sh
git clone https://github.com/grp06/erdos-470.git
cd erdos-470
python3 -IB demo.py 12 70 8925 3963968
python3 -IB verify.py
```

12 and 70 both overshoot by 4. You can leave out the divisor 4 for 12. You can’t for 70. The demo accepts any integer from 1 to 10,000,000.

The quick checks test [11,174 candidates by direct subset sums](primitive/check.log), reproduce [Iannucci’s counts](https://arxiv.org/pdf/1504.02761#page=3) for exponents 1 to 14, check [large examples and nearby counterchecks](prime-ratios/check.log), and audit the saved odd search. These are finite tests.

Run `python3 -IB verify.py --extended` to include the longer calculations for the divisor-sum bounds and the excess-630 construction. Allow several minutes on a Unix machine with Python 3.11+, a C++17 compiler supporting 128-bit integers and the undefined behavior sanitizer. Both modes audit the saved search. To **redo the search from source**, use the [separate instructions](height32/README.md#repeating-the-search) for a smaller run through 10²¹ or the full run through 10³².

## What we found about odd numbers

| Question | Result in this release |
|---|---|
| How far did the standalone search get? | [No odd example through 10³²](height32/README.md), with 11 completed parts. |
| How much could the divisors overshoot? | [Less than 5% for an odd weird number](index-bound/README.md) and less than 10% for any weird number. |
| Can we always remove a prime from one of two fixed positions in the ordered list? | [Four nine-prime examples rule out all 36 pairs of positions](removal/README.md). Whether some choice always works remains open. |
| When does removing the largest prime work? | [Sufficient conditions](signed/README.md) for three families, with a [separate finite calculation](earlytie/README.md). |
| Could one proposed construction give an odd example? | [It needs at least seven new distinct primes](excess630/README.md), even allowing repeated factors. |

## Rebuild the PDFs

Install [Tectonic](https://tectonic-typesetting.github.io/), DejaVu Sans, and the Python packages `reportlab` and `pypdf`. If needed, set `PDF_FONTS` to the directory containing `DejaVuSans.ttf` and `DejaVuSans-Bold.ttf`. The default is `/usr/share/fonts/truetype/dejavu`. Run `python3 -IB papers.py` to render the overview and both TeX papers. Tectonic may download packages on its first run.
