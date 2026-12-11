# Odd weird numbers through \(10^{32}\)

**Computer-assisted theorem.** Every odd abundant integer through \(10^{32}\) inclusive is a sum of distinct proper divisors. The [saved run audit](32-summary.json) checks eleven completed processes, each with exit zero and no unresolved case. Their assignments cover all 23,863,209 primary calls and 618,236,287 secondary calls. The logs record 304,140,758 general visits and 31,532,154,165 edge visits including shared work.

The [run record](32/run.json) pins the outputs, sources and binary digests. Both search binaries matched fresh builds byte for byte using Apple Clang 21 on arm64 with assertions enabled and fatal undefined behavior checks. The production logs include both output streams. An earlier attempt hit the explicit 130-million sieve limit. No results from that attempt enter the audit. The completed runs all used the billion-entry limit and reached a maximum prime of 151,178,233 in the tracked general loop.

One launch started all eight ordinary parts. To balance the largest branch, the unsplit copy of owner 2 was stopped and replaced from scratch by its four subdivisions. The outer launcher therefore reported the stopped process. Each of the other seven processes still ran to completion and earned its own success receipt. The [audit](audit.py) checks those seven and the four replacement receipts. It uses no interrupted prefix or failed result.

This directory contains a standalone search for odd weird numbers through \(10^{32}\). It reads no prefix list, receipt or numerical exclusion from the main search. The conclusion depends on correct execution. Nothing in this method settles the unrestricted question.

Read the [common proof](result.md), [later lemmas](extension30.md) and [review at this height](review.md). The review covers an earlier table size and the primary partition. The additions below describe the actual larger table and optional subdivision. The reviewed base source can be recovered by changing the single constant `N` from one billion to 130 million. Its SHA-256 then agrees with the first digest quoted in the review.

## Repeating the search

Use Python 3.11 or later on a Unix machine with 64-bit unsigned long long, C++17, signed 128-bit integers and the undefined behavior sanitizer. Keep assertions on. Set `CXX` if needed. From this directory a saved audit checks the recorded sources, exits, logs, counters and ownership totals. To repeat arithmetic choose new paths under a temporary directory. The full run can take many CPU hours. Choose the worker count to fit the machine. Allow roughly 600 MB per simultaneous search during sieve construction.

~~~sh
python3 -IB audit.py --small
python3 -IB audit.py
d=$(mktemp -d)
python3 -IB audit.py --small --workers 2 --run "$d/control"
python3 -IB audit.py --workers 4 --run "$d/full"
~~~

The control height is \(10^{21}\). Timing and intermediate diagnostic samples can vary between runs. Compare the final counts per part and the two partitions. The standalone `drive.py` supports the simpler alternative of eight primary parts with no subdivision. Build `repeat32.cpp` with the same flags shown in `audit.py`. In that variant run all eight primary parts and check every exit, log and boundary. Never count interrupted work.

## Arithmetic and table size

The [source](repeat32.cpp) uses the same proof as the reviewed revision. Two comments inside the modular branch need their precise qualifications. The congruence is strengthened by a power of two only when the current divisor sum is even. For odd sums the strengthening exponent is zero. In preliminary factor checks the exception for a simple prime is handled by the test for a sum one larger than its argument, which appears **after** the stripping loop.

The larger sieve changes the explicit list of odd primes, with guards still fatal if a required range exceeds it. In the sieve the marking index is below one billion when advanced by at most 31,622, so signed 32-bit addition is safe. Prime indices also fit. Large products use wider types. In the preliminary modular test the proof gives \(y<10^{21}\). Multiplying the excess in its divisor sum bound by a prime below \(10^9\) remains below \(3\cdot10^{30}\). The other estimates in the review still apply. In particular the exact fallback uses trial divisors beyond the table if needed. None of the counted parts rests on a conjectural primality test.

## Why both partitions cover the search

The factor vector contains exact powers of distinct primes in increasing base order. Every recursive descent appending a power increases its length by one. A switch from general to edge mode leaves the length unchanged. The primary cut at depth five assigns the first entry there to one of eight owners numbered 0 through 7. A hash of the prefix and entry mode selects an owner by remainder. A mode switch at this depth bypasses reassignment because `go` passes `routed=true`. Descents in edge mode restore ordinary routing.

The [source generator](generate.py) adds a second cut at depth eight inside primary owner 2. It uses the same rule modulo four. It also changes argument validation to require precisely this primary part and a valid secondary index, and prints an extra terminal row. Its arithmetic and all decisions above the secondary cut agree with the primary program. The same argument about mode switches applies at depth eight. This second cut spreads the largest branch across processes.

Thus calls stopping before either applicable cut are repeated, including terminal checks that briefly append a factor. Every call reaching a cut has an owner. Recursion restores the factor vector before returning. Counters, timing and limits can report or abort, but no previous child changes the arithmetic decision at the next sibling. It follows that each run reaches exactly the prescribed portion. Colliding hash values simply send multiple calls to the same owner. This proof of coverage is needed even when the boundary signatures agree.

The audit requires seven ordinary primary parts and all four secondary parts for owner 2. Each must finish with the correct height and owner, exit zero, and report no unresolved case or unexpected diagnostic. All primary counts and rolling signatures must agree. The four secondary logs must also agree on secondary counts and signatures and on how much primary work belongs to owner 2. Sum the eight primary ownership counts, counting the latter once. Check the analogous sum at depth eight. The totals of general and edge visits across logs include shared work. They do not count distinct integers.

## Controls

[Small exact cases](small.cpp) compare the initializer and subset decisions with direct enumeration. They exercise 671 interval certificates and 63,300 target decisions. [A mode switch](route.cpp) starts at the specific prefix from the review where general owner 2 would change to edge owner 3 upon rehashing. The node cap is deliberately set to two. Only reaching the edge visit gives the expected cut, exit 1 and exact counters. This deliberate exit belongs to a separate test executable. Every substantive run must exit zero. The [audit](audit.py) recomputes all source and log hashes and requires these control results as well.

The saved audit checks consistency of the recorded files. It can reconstruct the source of the second executable with the generator. For a separate copy use `python3 -IB generate.py > /path/to/new/split.cpp`. These checks rely on ordinary execution, including the recorded association of source, binary and process status. They provide no Lean verification.

The [control audit](21-summary.json) covers 469,960 primary calls and 111,379 secondary calls. A further [accounting test](accounting.py) repeats the unpartitioned calculation at that height and computes the work shared before each cut by suppressing every descent at the cut. Subtract three copies of the shared work from the sum over four secondary parts. Then subtract seven copies of the shared primary work from the sum over eight primary parts. Take maxima for the largest prime indicator. This [reproduces every counter](accounting.log), including 813,818 general visits and 2,512,689 edge visits. These identities test the actual partitioning at the smaller height.

The [negative controls](challenge.py) corrupt counts, signatures, diagnostics and exits, updating the public file digests. The audit [rejects all six cases](challenge.log). A deliberate source change that reassigns the mode switch loses the required edge visit. Repeat with the commands below.

~~~sh
python3 -IB accounting.py
python3 -IB challenge.py --compile
~~~
