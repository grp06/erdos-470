"""Small standalone checks on mathematical implications. No imports from either search."""
from collections import Counter
from math import gcd, isqrt, prod

X = 10**32


def prime(n):
    return n > 1 and all(n % i for i in range(2, isqrt(n) + 1))


def primes_above(p, k):
    ans = []
    while len(ans) < k:
        p += 1
        if prime(p):
            ans.append(p)
    return ans


def square_case():
    R = isqrt(isqrt(3 * X // 2))
    assert R == 110668191
    T = 110905365
    P = primes_above(3, 8)
    assert 25 * prod(P[:6]) < 49 * prod(p - 1 for p in P[:6])
    assert prod(P[:7]) * 5 > T and prod(p for p in P if p != 7) > T
    assert 3**16 <= T < 3**17
    assert [a for a in range(2, 17, 2) if gcd(2 * a + 1, 15) == 1] == [6, 8, 14]
    assert 2 * (T // 3**14)**2 < (3**29 - 1) // 2
    for a, p, r in [(6, 797161, 380310), (8, 34511, 6098)]:
        assert prime(p) and ((3**(2*a+1)-1)//2) % p == 0 and (2*r*r-3) % p == 0
        assert T // 3**a < p
        assert all(v > T // 3**a or v % 2 == 0 for v in (r, p-r))
    print("square bound", R, "checked hand exclusions through", T)


def divisors(n):
    pairs = [(d, n // d) for d in range(1, isqrt(n)+1) if n % d == 0]
    return sorted({v for pair in pairs for v in pair})


def subset(ds):
    b = 1
    for d in ds:
        b |= b << d
    return b


def lower_holes(ds):
    t = sum(ds)
    return ((1 << (t//2+1))-1) & ~subset(ds)


def initializer(m):
    # Use exact bitsets to find the first prefix that meets the center and slack tests.
    ds = divisors(m)[:-1]
    for i in range(1, len(ds)+1):
        h = lower_holes(ds[:i])
        L = max(1, h.bit_length())
        T = sum(ds[:i])
        if T < 2*L or (i < len(ds) and ds[i] < L):
            continue
        for d in ds[i:]:
            if d > T-2*L+1:
                break
            T += d
        else:
            E = [j for j in range(L) if (h >> j) & 1]
            gap = 1
            while h:
                gap += 1
                h &= h >> 1
            return i, L, gap, E
    raise AssertionError(m)


def transfer():
    for m,p,e in [(315,157,2), (1155,571,1), (1155,587,1), (1155,1129,1)]:
        assert prime(p) and lower_holes(divisors(m)[:-1]) == 4
        W = sum(divisors(m)[:-1]) - 5
        assert p <= W and 2*p <= m+W
        assert lower_holes(divisors(m*p**e)[:-1]) == 4
    # Taking p just above W can invalidate propagation, despite neighboring sums.
    p = 1153
    assert prime(p)
    h = lower_holes(divisors(1155*p)[:-1])
    assert h >> 2310 & 1
    print("transfer examples passed, including failure at 1155 x 1153")


def owner(m, edge):
    k = ((m ^ (m >> 57)) + int(edge)) % 2**64
    k = (k ^ (k >> 33)) * 0xff51afd7ed558ccd % 2**64
    return (k ^ (k >> 33)) % 8


def route():
    p, q = 23, 29
    m = 9 * 7 * 11 * 19
    u = m * p**6
    s = sum(divisors(m))
    v = s * sum(p**j for j in range(7))
    assert (m, s, u, v) == (13167, 24960, 1949188550463, 3862929233280)
    # Every tested earlier prefix is deficient. The explicit abundant continuation
    # by 29 proves each greedy upper bound must pass. Earlier simple loops reach
    # each selected prime without encountering the end of the prime table.
    assert v < 2*u and v*(q+1) > 2*u*q
    assert primes_above(19, 2) == [p, q]
    i, L, G, E = initializer(m)
    assert (L, G, E) == (7, 3, [2, 5, 6])
    assert lower_holes(divisors(m)[:-1]) == sum(1 << t for t in E)
    W = s - m - 2*L + 1
    assert isqrt(X // m // p) > W//G*p
    assert p*G <= W and W+p*(s-m) >= m and p > max(E)
    y = X // u
    W = v-u-2*L+1
    b = W//G
    assert v%2 == 0 and 2*W >= u and b >= 8*G+2*L and u >= 14*G+5*L
    assert isqrt(y) <= b and isqrt(y//q) <= b*q
    assert [t for t in E if t%gcd(2*u,v)==0 and t%4==2] == [6]
    assert (owner(u, False), owner(u, True)) == (2,3)
    print("first certificate after", i, "divisors. Depth-five handoff", u, "must stay in part 2")


def small_positive():
    H = 300001
    S = [0]*(H+1)
    for d in range(1,H+1,2):
        for n in range(d,H+1,2*d):
            S[n] += d
    c = Counter()
    for n in range(3,H+1,2):
        if S[n] <= 2*n:
            continue
        t = S[n]-2*n
        ds = divisors(n)[:-1]
        assert subset(ds) >> t & 1
        c['abundant'] += 1
        if any(S[d] >= 2*d for d in ds):
            continue
        c['strict'] += 1
        P = [d for d in ds if prime(d)]
        m = 1
        for j,p in enumerate(P):
            while (n//m)%p == 0:
                m *= p
            if m == n or t >= S[m]:
                continue
            s, z = S[m], n//m
            q = primes_above(p,1)[0]
            D, w = 2*m-s,S[z]-z
            g = gcd(2*m,s)
            assert s*w-D*z == t and t%g == 0 and (s%4 or t%4 == 2)
            assert (w - (t//g)*pow(s//g,-1,D//g))%(D//g) == 0
            k = len(P)-j-1
            h = 1+D*(q-1)//s
            K = 0
            while q**(K+1)<=z:
                K += 1
            assert h <= k <= K and (w*(q-1)+z-1)//z <= k
            r = max(0, 2*h-K) if s%2==0 else 0
            M = (s//g) << r
            assert S[z] % (2**r) == 0
            assert (z + (t//g)*pow(2*m//g,-1,M)) % M == 0
            c['raised modulus' if r else 'ordinary modulus'] += 1
            low = max(q,s//D+1)
            if not prime(z):
                assert P[j+1] >= low
            if k >= 2:
                assert D**k*z > (k*s)**k and w >= 2*low+2
            # Reduce by exact small factors to test the new low + floor(x/low) guard.
            x = z
            for f in P[j+1:]:
                if f**3 > x:
                    break
                while x%f == 0:
                    x //= f
            if x>1 and not prime(x):
                a = S[x]-x-1
                assert low*low <= x and a <= low + x//low
                assert a*a == x or (a*a >= 4*x and isqrt(a*a-4*x)**2 == a*a-4*x)
                c['square' if a*a==x else 'pair'] += 1
            if k==2 and z==prod(P[j+1:]):
                f,l = P[j+1:]
                assert l*(D*f-s)==s*(f+1)-t
    assert all(c[key] for key in ['strict','raised modulus','square','pair'])
    # With an odd s, blindly shifting the modulus by one bit can lose invertibility.
    assert S[225]==403 and S[1575]-2*1575==74 and gcd(450,403)==1 and gcd(450,806)==2
    print("exact small controls through",H,dict(c))


def sizes():
    cap = 2**127-1
    assert 3**67 <= X < 3**68
    assert 300000*X+1 < cap
    assert 2**106 <= X < 2**107
    assert 2*X * 5*10**9 == 10**42
    assert isqrt(10**42-1) < 10**21
    assert 10**21 == (10**7)**3
    assert prime(10000019)
    ymax = isqrt(100000*X-1)
    assert isqrt(ymax)+ymax//3 < 2**60
    assert isqrt(10**21)+10**21//10**6 < 2**60
    assert (2**63+1)**2 < cap
    print("arithmetic bounds passed")


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError("enable assertions")
    square_case()
    transfer()
    route()
    small_positive()
    sizes()
