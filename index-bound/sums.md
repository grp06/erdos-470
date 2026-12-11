# Restricted sums of residues

For 2l distinct residues modulo a prime p, sums of l distinct
entries occupy at least 1+d residues, d=min(l²,p−1). Otherwise
enclose all sums in d residues C. The polynomial

    ∏_{j<k}(Xₖ−Xⱼ) ∏_{u in C}(X₁+…+X_l−u)

vanishes on the l-fold grid of the given residues. Choose strictly
increasing exponents 0≤e₁<…<e_l≤2l−1 with sum l(l−1)/2+d. To
obtain them, start at 0,…,l−1, add floor(d/l) to each and add
one more to the last d mod l entries. The coefficient at this
monomial is

    d! det[1/(eⱼ−k+1)!] = d! ∏_{j<k}(eₖ−eⱼ) / ∏ eⱼ!,

with negative factorial reciprocals interpreted as zero. The
determinant follows by multiplying row j by eⱼ! to obtain monic
falling factorials. The result is nonzero modulo p. This contradicts
interpolation on any eⱼ+1 grid entries in coordinate j, since the
monomial is of full total degree. Explicitly sum evaluations divided
by the products of the coordinate Lagrange denominators. Every other
monomial has at least one exponent below the corresponding eⱼ and
vanishes in this sum. The same interpolation argument for two sets
of sizes u,v with u+v−1≤p proves the Cauchy–Davenport bound u+v−1,
by using just the second polynomial factor for u+v−2 proposed sum
values and the nonzero coefficient at exponents u−1,v−1.
For u+v−1>p restrict the sets first.
