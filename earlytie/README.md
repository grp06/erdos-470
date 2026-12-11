# Neither a gap nor a tie through a billion reciprocal denominators

Let A be any odd deficient positive integer. Put
\[
    S(A)=\sigma(A),\quad D(A)=2A-S(A),\quad I(A)=S(A)/A,
    \qquad T_A(x)=\sum_{d\mid A,\ d>x}1/d.
\]
At **every** divisor \(1<y\le2^{30}\) of A we have
\[
                   \frac2y+\sum_{d\mid A,\ d<y}\frac1d <2.
                                                               \tag{1}
\]
Equivalently for \(v=A/y\) the deficiency plus the sum of all
A-divisors strictly below v exceeds v. No limit on A, the number
of bases, or the exponents is needed. We have not proved (1)
for unbounded y.

This result uses an exact computation. With Python 3.9 or later run

    python3 -IB through.py 30

and compare with [the receipt](through.log). We explain the bounds
and [the implementation](through.py) below.

## Reducing to a finite prefix problem

A failure, including equality, means
\[
                 2-I(A)+T_A(y)\le 1/y.                     \tag{2}
\]
We may replace A by the lcm of its divisors through y. This preserves
the entire left side of (1), keeps deficiency by monotonicity of I,
and makes every full prime power at most y.

If equality holds, the lcm of just the divisors **below** y suffices.
Indeed their reciprocal sum has reduced denominator y by oddness.
Moreover every full prime power \(P=p^e\) in that lcm satisfies
\[
 p\ \bigm|\ \operatorname{num}\left(
   \sum_{d\mid A/P,\ d<y/P}\frac1d
          + \begin{cases}2P/y & P\mid y,\\0& P\nmid y.\end{cases}\right).
\]
Multiply equality by P and reduce modulo p. All terms without the
full power in the denominator vanish. Thus no P lies above \(y/3\),
as in that range the displayed number is one. Also
\(P\log p\ll y\), since the displayed number is bounded by
\(3+\log(y/P)\) and its denominator divides the lcm through \(y/P\),
of log size \(O(y/P)\) by Chebyshev. These extra filters are not
needed for the computation.

## A necessary inequality at every proper block

Take \(Y\le y\le H\). Split \(A=BC\) with B and C coprime,
\(C>1\), q its least prime. For any positive integer r we have
\[
 T_A(r)=T_B(r)+\sum_{1<c\mid C}T_B(r/c)/c.
\]
Hence (2) and \(I(A)<2\) give
\[
        T_B(H)+\frac{D(B)}{S(B)}T_B(H/q)<1/Y.               \tag{3}
\]
Indeed the left side in (2) is at least
\[
 T_B(H)+2-I(B)-(I(C)-1)(I(B)-T_B(H/q)).
\]
Use \(I(C)-1<D(B)/S(B)\) and \(I(B)>T_B(H/q)\) as \(q\le H\).
The same calculation is valid with \(Y=H=y\).
Also \(qD(B)>S(B)\) from deficiency of \(Bq\).

This gives a further restriction with no numerical cutoff. Suppose
y is the **first** failure in A, and A has been reduced to the
head lcm. For \(1\le z<y\),
\[
                 z(2-I(B)+T_B(z))\ge1.
\]
Indeed round z down to the preceding B-divisor, use containment of
the head in A, then use minimality of y or equality at one. At z
equal to y this argument is unnecessary. In (3) with both endpoints
y, use the last bound at \(z=y/q\). After multiplication this yields
\[
 B(qD(B)-S(B))+
 yS(B)\sum_{b\mid B,\ b<B/y} b < y D(B)^2.                 \tag{4}
\]
In particular every such proper unitary block \(B>y\) has
\(D(B)>\sqrt{S(B)}\), even if B contains nearly all of A.

## Bounding a large next prime

Abbreviate \(D=D(B), S=S(B)\). Write
\[
           L=B-YB T_B(H),\qquad
           r=\sum_{p\mid C,\ p\ {\rm prime}}1/p.
\]
Necessarily \(L>0\) by (2). Also
\[
          I(A)\ge2-L/(YB),\qquad
          r\ge 1-1/I(C)\ge (YD-L)/(2YB-L)
\]
using the limiting Euler factors. If \(YD-L>0\) we may use
the weaker lower bound \(r\ge (YD-L)/(2YB)\).

For any \(k\ge2\) with \(q^k>H\), all products of k distinct
prime factors of C contribute to \(T_A(y)<1/Y\). If
\(r>(k-1)/q\), summing over ordered distinct choices therefore gives
\[
                    Y(r-(k-1)/q)^k<k!.
\]
Each next choice loses at most \((k-1)/q\) from the full reciprocal
sum. Thus if \(a=q(YD-L)-2YB(k-1)>0\),
\[
                  Y a^k< k!(2YBq)^k.                      \tag{5}
\]

For \(q^2>H\) use instead the stronger estimates
\[
 r\ge (YD-L)/(YS),\qquad r^2-r/q< 2B/(YS).
\]
Indeed among C factors, only one and individual primes can contribute
to the retained reciprocal head, which (2) requires to be at least
\(2-1/Y\). Their total is at most
\(I(B)-T_B(H)+I(B)r\). And each pair of distinct C primes multiplied
by every B-divisor contributes to the discarded tail. Use
\(\sum 1/p^2\le r/q\). Hence if \(a=YD-L>0\) we must have
\[
                   a(qa-YS)<2BqYS.                        \tag{6}
\]
If the substituted lower bound were below \(1/q\), this would be
automatic anyway.

A rejection by (3), (5) or (6) excludes **every larger** next prime.
For (5) keep the same k, which remains valid even if another k
would be chosen at the larger prime. Each test may use a lower bound
on q in place of q itself, provided its displayed power threshold
holds.

## Traversal

Use dyadic integer bands \(H/2<y\le H\), starting at \(H=4\),
and \(Y=H/2+1\). Visit B made from already chosen full powers
in ascending prime order. The stored weights are exactly \(B/d\)
for divisors \(d\le H\) of B. Thus S less their sum is \(B T_B(H)\).
At each node first consider a complete product A equal to B.
If (2) holds we must have \(L\ge YD\). In that case test every
stored weight v with \(Yv\le B\), in increasing order. The
strictly smaller weights sum to the discarded total plus previously
processed weights. The assertion demands the strict reverse of
(2), and a hit would terminate with the full input.

For extensions stop if \(L\le0\), try the lower bound
\(\max(1+\text{last prime},1+\lfloor S/D\rfloor)\), then all actual
odd primes from there through H by an expanding Eratosthenes sieve.
Apply (3) using exactly the old weights v with \(Hv\ge qB\) for the
retained reciprocal part at \(H/q\). Apply (5) for the first k
crossing H if \(q^2\le H\), otherwise (6). At each surviving actual q
try successive full powers through H, stopping at first nondeficiency.
Increasing its exponent to e multiplies all currently stored weights
by q and adds the original B-weights v with \(Hv\ge q^e B\).
This implements precisely the same cutoff at the child, including
repeated primes. Every comparison uses unbounded integers.

The receipt counts visited products, products meeting the direct
test threshold, the individual divisor checks and the largest base
in any visited product. The bands include all possible y through
the limit, since two cannot divide an odd input.
