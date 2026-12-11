# What Lean verifies

[Geometry.lean](primitive/Geometry.lean) proves that a suitable pair of primes gives a primitive weird number. Its last theorem has an explicit input.

```lean
theorem erdos_470_ii (h : PrimePairHypothesis) :
    Set.Infinite Erdos470.PrimitiveWeird
```

The hypothesis says that for every sufficiently large exponent, a prime pair satisfies the gap inequalities. Establishing that hypothesis is the main task of the [written proof](primitive/primitive.pdf). It remains outside this formalization.

[PrimeRanks.lean](removal/PrimeRanks.lean) independently checks four nine-prime examples and proves that no two fixed prime positions work on all four. This does not decide whether some removal always succeeds.

## Replay

Install [elan](https://github.com/leanprover/elan) and Git. Start at the root of this repository. These commands use a separate checkout of [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures/tree/9097e2f90e66d2f6244209cb1c07f7120d17ec53) to supply the problem definitions, Lean 4.33.1 and the pinned mathlib revision `0df444a360eaa60ab8c11dca51a86af692955474`. The first build needs network access and several GB of disk space.

```sh
repo="$PWD"
tmp=$(mktemp -d)
git clone --filter=blob:none https://github.com/google-deepmind/formal-conjectures.git "$tmp/fc"
cd "$tmp/fc"
git checkout --detach 9097e2f90e66d2f6244209cb1c07f7120d17ec53
lake exe cache get
lake build FormalConjectures/ErdosProblems/470.lean
lake env lean "$repo/primitive/Geometry.lean"
lake env lean "$repo/removal/PrimeRanks.lean"
```

The imported problem file includes unfinished conjectures. The `#print axioms` lines in our files let you check that the nine named results do not rely on those placeholders. The [recorded output](lean.log) lists only `propext`, `Classical.choice` and `Quot.sound` for each result. The prime-pair hypothesis is a theorem argument, so it does not appear in that list.
