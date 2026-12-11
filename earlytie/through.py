"""Exclude a proper reciprocal gap or tie in every band through 2**bits."""
import argparse
from bisect import bisect_right
from math import factorial, isqrt

if not __debug__:
    raise RuntimeError('Assertions required')


class Primes:
    def __init__(self):
        self.bound = 2
        self.values = []

    def ensure(self, x):
        if self.bound >= x:
            return
        self.bound = max(128, 2*self.bound, x)
        flags = bytearray([1]) * (self.bound+1)
        for p in range(2, isqrt(self.bound)+1):
            if flags[p]:
                flags[p*p::p] = bytes((self.bound-p*p)//p+1)
        self.values = [p for p in range(3, self.bound+1, 2) if flags[p]]

    def after(self, last, H):
        self.ensure(last+1)
        i = bisect_right(self.values, last)
        while True:
            if i == len(self.values):
                if self.bound >= H:
                    return
                self.ensure(self.bound+1)
            elif self.values[i] > H:
                return
            else:
                yield self.values[i]
                i += 1


primes = Primes()


def band(H):
    Y = H//2+1
    nodes = tested = possible = 0
    largest = 1

    def visit(B, S, last, weights):
        nonlocal nodes, tested, possible, largest
        nodes += 1
        largest = max(largest,last)
        D = 2*B-S
        assert D > 0
        tail = S-sum(weights)
        room = B-Y*tail
        if room <= 0:
            return

        # Current product itself. Each weight v corresponds to y=B/v.
        if room >= Y*D:
            tested += 1
            below = tail
            for v in sorted(weights):
                if Y*v > B:
                    break
                possible += 1
                assert v < D+below, (H,B,B//v,D,v-below)
                below += v

        start = max(last+1, S//D+1)
        if start > H:
            return
        # First apply the monotone necessary tests at start, whether or
        # not it is prime. This avoids sieving to large impossible starts.
        def bounds():
            yield start, False
            for p in primes.after(start-1,H):
                yield p, True
        for q, actual in bounds():
            # C is the putative remaining factor, with least prime q.
            # Beyond the square root its retained reciprocal entries,
            # apart from one, are just single primes.
            if q*q > H:
                a = Y*D-room
                if a > 0 and a*(q*a-Y*S) >= 2*B*q*Y*S:
                    return
            else:
                k = 3
                power = q**3
                while power <= H:
                    k += 1
                    power *= q
                a = q*(Y*D-room) - 2*Y*B*(k-1)
                if a > 0 and Y*a**k >= factorial(k)*(2*Y*B*q)**k:
                    return

            level = [v for v in weights if H*v >= B*q]
            if room*S <= Y*D*(S-sum(level)):
                return

            if not actual:
                continue
            # Append q to its full chosen exponent, trying every choice.
            power, sigma, rows = 1, S, weights
            while power*q <= H:
                power *= q
                sigma = q*sigma+S
                if sigma >= 2*B*power:
                    break
                rows = [v*q for v in rows]+level
                visit(B*power, sigma, q, rows)
                level = [v for v in level if H*v >= B*power*q]

    visit(1, 1, 1, [1])
    print(Y,H,nodes,tested,possible,largest,flush=True)


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('bits',type=int)
    parser.add_argument('--first',type=int,default=2)
    args = parser.parse_args()
    assert 2 <= args.first <= args.bits
    print('low high nodes tested_products tested_divisors largest_base',flush=True)
    for i in range(args.first,args.bits+1):
        band(2**i)
