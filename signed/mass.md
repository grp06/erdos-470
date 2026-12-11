# How much can unsuccessful lists weigh?

Take an increasing finite list of real numbers a>2. Start a new
group whenever the next number is more than 2K times the previous
one, with K≥150. Restart the indices in each group and put

    sᵢ=i(i+1)/2,       fᵢ=2 min(aᵢ,sᵢ)−aᵢ,
    Fⱼ=Σᵢ₌₁ʲ fᵢ,       Aⱼ=Σᵢ₌₁ʲ aᵢ.

Call a group unsuccessful if at every position j except its last,

    Fⱼ < aⱼ₊₁/(2K).                                               (1)

Suppose all groups are unsuccessful. Their total mass Σ 1/aᵢ is

1. at most 3.15/√Y if every term is at least Y≥2,
2. below .925 if every pair has mass below 1/2.

## Two prefix estimates

Fix 0<e<1. In the first group let n be the first position with
Fₙ>eAₙ, or the group length if there is no such crossing. The list
after n still satisfies (1). Indeed at an internal cut Fₙ>0, and
restarting only reduces the subsequent f values. The first term
after n, if any, is at least

    2K min(Fₙ,aₙ)   after a crossing,      2Kaₙ   otherwise.       (2)

On any prefix of length m before a crossing (including the whole
group if none), the following identity and summation by parts give

    Hᵢ(x)=2(x−sᵢ)₊/x²,    1/aᵢ=Hᵢ(aᵢ)+fᵢ/aᵢ²,
    (1−e) Σᵢ₌₁ᵐ 1/aᵢ ≤ Σᵢ₌₁ᵐ Hᵢ(aᵢ) ≤ 1−1/(m+1).                (3)

Indeed the partial sums of fᵢ−eaᵢ are nonpositive, the weights
1/aᵢ² decrease, and Hᵢ is largest at 2sᵢ, with value 1/(i(i+1)).

We also have

    2 Σᵢ₌₁ᵐ min(1,sᵢ/aₘ) ≤ (1+e)m,
    (1−e)m ≤ 2 Σᵢ₌₁ᵐ (1−sᵢ/aₘ)₊ ≤ (4/3)√(2aₘ).                   (4)

For the first line the two lists min(1,sᵢ/aₘ) and aᵢ are increasing.
The mean of their products is at least the product of their means,
by summing pairwise differences. The products are at most min(aᵢ,sᵢ),
whose doubled sum is Fₘ+Aₘ. For the second line integrate the
decreasing function 2(1−x²/(2aₘ))₊ from zero.

## The tail bound

Use induction on the list length, starting with the empty list.
Set e=1/16. By (3) the first n terms weigh at most

    min(n/Y, (1−1/n)/(1−e)+1/Y).

After multiplication by √Y this is at most √(n/(1−e)).
For Y≥n(1−e) use n/Y. For Y below that threshold, the second
expression times √Y is increasing for Y≥2 and n≥2.
For n=1 use the first bound throughout.

If n≥6 we have the alternative bound 8/(3(1−e)√Y).
Indeed Hᵢ(aᵢ) is bounded by g(i), where

    g(u)=2/Y−u²/Y²   for 0≤u≤√Y,      g(u)=1/u²   for u≥√Y.

This maximizes (2x−u²)₊/x² over x≥Y. Use (3) through n−1
and integrate g from 0 to n−1. By (4),
aₙ≥aₙ₋₁≥9(1−e)²(n−1)²/32≥n−1. The remaining integral
is at least 1/max(√Y,n−1)≥1/aₙ, by integrating just the
1/u² part. The integral over the whole half-line is 8/(3√Y).

By (2), the remaining terms start at least at 300 min(en,1)Y.
Apply induction. After multiplication by √Y the two bounds
for the total, according as n≤5 or n≥6, are

    √(5/(1−e)) + 3.15/√(300e) < 3.15,
    8/(3(1−e)) + 3.15/√(1800e) < 3.15.

This proves the first assertion.

## Using the pair condition

Now take e=.05. For a prefix of length m≥2 before a crossing,

    aₘ≥b=max(4,.225(m+2)²).                                         (5)

Indeed a₂>4 by the pair condition. Split the first sum of (4)
at the largest j≤m with sⱼ≤aₘ, and put t=j+1, c=.95m+2. Then j≥2,
2t>c, and

    aₘ ≥ (t³−t)/(3(2t−c)) ≥ c²/4 ≥ .225(m+2)².

Use t³−t≥(8/9)t³ and t³−(27/32)c²(2t−c)=(t−3c/4)²(t+3c/2).

We strengthen (3) by bounding the first pair together. Put
x=1/a₁, y=1/a₂. Thus y≤x≤.5−y and F₂=8−A₂<0.
We claim

    x+y + ((1+e)A₂−8)y²/(1−e) ≤ .565.                             (6)

The left side is convex in x. At x=y it is (4y−8y²)/.95≤.5/.95.
At x=.5−y the numerator of the correction is
g(y)=.525y/(.5−y)−8y². For 0≤y≤1/4 use

    (.5−y)(.06−g(y)) = 8(.25−y)(y−.12)²+.08y²+.0102y+.0012 ≥ 0.

Thus .5+.06/.95<.565 proves (6).

Let wᵢ=1/aᵢ² and Gᵢ=Fᵢ−eAᵢ. For any 0≤w≤wₘ,
summation by parts gives

    Σᵢ₌₃ᵐ(fᵢ−eaᵢ)wᵢ ≤ −G₂w₂ + Gₘ w,

because Gᵢ≤0 through m. This includes m=2. Hence by (6) and
the bounds on Hᵢ the mass through m is at most

    vₘ+Gₘ w,       vₘ=.565+(1/3−1/(m+1))/.95,                      (7)

where we weakened Gₘ w/.95 to Gₘ w.

## The last term

A first group of length one contributes at most .5 and leaves
at most 3.15/√600 in the tail. Otherwise there is no crossing
before the third term. Take m terms before the first crossing,
or the entire first group if none. Write n=m+1, b as in (5),
and C(t)=3.15/√(300t). With no crossing the total is at most
vₘ+C(b) by (2) and (7).

At a crossing let t=min(Fₙ,aₙ). If t≥b use vₘ+1/b+C(b).
Otherwise t=Fₙ, and

    t ≥ t₀=.05n²,

because (3) and Cauchy's inequality give Aₘ≥.95m(m+1),
and .95(n−1)n+.225(n+1)²≥n² for n≥3. In (7) take w=wₙ
and add 1/aₙ=Hₙ(aₙ)+fₙwₙ. Since Gₘ+fₙ≤Fₙ, this gives
the upper bound including the tail

    vₘ + max(t/b², 1/(n(n+1)−t)) + C(t).                           (8)

For aₙ≤sₙ use t/aₙ²≤t/b². For aₙ>sₙ complete the square
in Hₙ(aₙ)+t/aₙ² to obtain the other bound. Expression (8)
is convex for t₀≤t≤b≤sₙ, so only its endpoints matter.

* At b this is vₘ+1/b+C(b). For n=3 use b=4. For n≥4 put
  z=1/(n+1)≤1/5. Then n(1/b+C(b))≤z(1−z)/.225+.384(1−z),
  increasing up to 1/5 and below 1/.95 there.
* At t₀ the second entry of the maximum suffices, since
  .05n²(.95n²+n)≤.225²(n+1)⁴. Thus the bound is at most

      .565+1/(3·.95) + (1/(.95·3+1)+3.15/√15−1/.95)/3 < .925.

Here the bracket at 3 is positive and decreases with n, so dividing
by n never raises the expression above its value at 3.
Both endpoints are below .925, which proves the second assertion.
