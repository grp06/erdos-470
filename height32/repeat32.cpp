#include <algorithm>
#include <cassert>
#include <cmath>
#include <cstdio>
#include <cstdlib>
#include <ctime>
#include <string>
#include <utility>
#include <vector>
using namespace std;
using I = __int128;
using V = vector<I>;
using R = vector<pair<I, I>>;
string st(I x) {
  if (x < 0)
    return "-" + st(-x);
  if (x < 10)
    return string(1, '0' + x);
  return st(x / 10) + char('0' + x % 10);
}

I gcd1(I a, I b) {
  if (a < (I(1) << 63) && b < (I(1) << 63)) {
    long long x = a, y = b;
    while (y) {
      long long z = x % y;
      x = y;
      y = z;
    }
    return x;
  }
  while (b) {
    I c = a % b;
    a = b;
    b = c;
  }
  return a;
}

I ceil1(I a, I b) { return 1 + (a - 1) / b; }

I sqrt1(I x) {
  I a = sqrtl((long double)x);
  while (a * a > x)
    --a;
  while ((a + 1) * (a + 1) <= x)
    ++a;
  return a;
}

const int N = 1000000000;
vector<int> P;
I X = 1;
long long stops = 9000000000000000000LL, block = 0, owned = 0;
unsigned long long signature = 0;
int parts = 1, part = 0;

V F;
bool assigned(I m, bool edge) {
  if (F.size() != 5)
    return true;
  block++;
  // Every visit before this boundary runs in each part, in the same order.
  // Unsigned wrap here affects the distribution and digest only.
  unsigned long long k = static_cast<unsigned long long>(m ^ (m >> 57)) +
                         static_cast<unsigned>(edge);
  k ^= k >> 33;
  k *= 0xff51afd7ed558ccdULL;
  k ^= k >> 33;
  signature = 0x100000001b3ULL * signature + k;
  if (k % parts != static_cast<unsigned>(part))
    return false;
  owned++;
  return true;
}

long long visits[2], dense, fast, prune, ends, small, modular, checked,
    unresolved, raw, maxidx;
void show() {
  printf(
      "general %lld edge %lld dense %lld fast %lld prune %lld ends %lld small "
      "%lld modular %lld checked %lld unknown %lld raw %lld maxidx %lld\n",
      visits[0], visits[1], dense, fast, prune, ends, small, modular, checked,
      unresolved, raw, maxidx);
  for (I x : F)
    printf(" %s", st(x).c_str());
  printf(" block %lld\n", block);
  fflush(stdout);
}

void bad(string msg, I m, I t) {
  if (++unresolved) {
    printf("%s m %s t %s\n", msg.c_str(), st(m).c_str(), st(t).c_str());
    show();
  }
}

void fail(string msg, I m, I t) {
  bad(msg, m, t);
  exit(2);
}

void heartbeat(const char *where, size_t size = 0) {
  static clock_t prev = 0;
  clock_t now = clock();
  if (now - prev > 15 * CLOCKS_PER_SEC) {
    prev = now;
    printf("cpu %.1f %s %zu\n", double(now) / CLOCKS_PER_SEC, where, size);
    show();
  }
}

void tick(bool e) {
  visits[e]++;
  if ((visits[e] & 4095) == 0)
    heartbeat("node");
  if ((visits[0] + visits[1]) % 10000000 == 0)
    show();
  if (--stops <= 0) {
    puts("CUT");
    show();
    exit(1);
  }
}

struct A {
  I L = 0, G = 0;
  V E;
  bool neighbor = false;
};
// Merge an interval union with its translate by one divisor.
R add(R a, I d) {
  R b;
  int j = 0, k = 0, n = a.size();
  while (j < n || k < n) {
    pair<I, I> x;
    if (k == n || (j < n && a[j].first <= a[k].first + d))
      x = a[j++];
    else {
      x = a[k++];
      x.first += d;
      x.second += d;
    }
    if (b.empty() || b.back().second + 1 < x.first)
      b.push_back(x);
    else
      b.back().second = max(b.back().second, x.second);
  }
  return b;
}

// F holds exact powers of distinct odd primes.
V divs() {
  V v = {1};
  for (I a : F) {
    I p = 3;
    while (p * p <= a && a % p)
      p += 2;
    if (a % p)
      p = a;
    size_t h = v.size();
    for (I d = p; d <= a; d *= p) {
      for (size_t j = 0; j < h; j++)
        v.push_back(v[j] * d);
      if (d == a)
        break;
    }
  }
  sort(v.begin(), v.end());
  return v;
}

// Exact subset decision, with complement symmetry at each prefix.
bool reach(const V &v, const V &s, size_t k, I t) {
  if (t < 0 || t > s[k])
    return false;
  t = min(t, s[k] - t);
  if (!t)
    return true;
  return reach(v, s, k - 1, t - v[k - 1]) || reach(v, s, k - 1, t);
}

// A positive target asks for an exact terminal check. Otherwise try to
// initialize a certificate. Failure to initialize only costs time.
A get(I m, I t = -1) {
  if (F.empty() || (t < 0 && F.size() < 4))
    return {};
  V v = divs();
  assert(v.back() == m);
  v.pop_back();
  if (t >= 0) {
    V s = {0};
    for (I d : v)
      s.push_back(s.back() + d);
    if (!reach(v, s, v.size(), t))
      bad("candidate", m, t);
    return {};
  }
  if (t < 0 && v.size() < 15)
    return {};
  R a = {{0, 0}};
  I tot = 0;
  V w;
  for (I x : v) {
    w.push_back(tot - x + 1);
    tot += x;
  }
  w.push_back(tot);
  for (size_t j = v.size(); j-- > 0;)
    w[j] = min(w[j], w[j + 1]);
  tot = 0;
  for (size_t j = 0; j < v.size(); j++) {
    a = add(std::move(a), v[j]);
    tot += v[j];
    if (a.size() > 4096)
      return {};
    if (a.size() % 2 == 0)
      continue;
    I L = max((I)1, a[a.size() / 2].first);
    if (2 * L > w[j + 1])
      continue;
    // Finish processing every divisor that can still fill a low hole.
    if (j + 1 < v.size() && v[j + 1] < L)
      continue;
    A r{L, 1, {}};
    for (int k = 1; k < a.size(); k++) {
      r.G = max(r.G, a[k].first - a[k - 1].second);
      for (I z = a[k - 1].second + 1; z < a[k].first && z < L; z++) {
        if (r.E.size() >= 100000)
          return {};
        r.E.push_back(z);
      }
    }
    r.neighbor =
        all_of(a.begin(), a.end(), [](auto x) { return x.first < x.second; });
    return r;
  }
  return {};
}

// Upper bound from the smallest admissible primes, rounding upward.
bool plausible(I m, I s, int i) {
  I y = X / m, h = s * 100000;
  for (; i < P.size() && y >= P[i]; i++) {
    y /= P[i];
    h += ceil1(h, P[i] - 1);
    if (h > 2 * m * 100000)
      return true;
  }
  if (i == P.size() && y >= P.back())
    fail("sieve", m, 0);
  return false;
}

I mulmod(I a, I b, I n) {
  I product;
  if (!__builtin_mul_overflow(a, b, &product))
    return product % n;
  I u = 0;
  while (b) {
    if (b % 2)
      u = (u + a) % n;
    a = (a + a) % n;
    b /= 2;
  }
  return u;
}

I inv(I a, I n) {
  if (n < (I(1) << 62)) {
    long long u = a, v = n, x = 1, y = 0;
    while (v) {
      long long q = u / v;
      u -= q * v;
      swap(u, v);
      x -= q * y;
      swap(x, y);
    }
    assert(u == 1);
    return x < 0 ? x + n : x;
  }
  I b = n, x = 1, y = 0;
  while (b) {
    I q = a / b;
    a -= q * b;
    swap(a, b);
    x -= q * y;
    swap(x, y);
  }
  assert(a == 1);
  return (x % n + n) % n;
}

// Fully factor and verify a surviving modular or linear candidate.
void resolve(I m, I s, int i, I z, I t) {
  size_t saved = F.size();
  I n = m * z, S = s;
  for (int j = 0; j < P.size() && (I)P[j] * P[j] <= z; j++) {
    I p = P[j];
    if (z % p)
      continue;
    if (j < i) {
      F.resize(saved);
      return;
    }
    I a = 1, b = 1;
    while (z % p == 0) {
      a *= p;
      b = b * p + 1;
      z /= p;
    }
    F.push_back(a);
    S *= b;
  }
  for (I p = I(P.back()) + 2; p * p <= z; p += 2) {
    if (z % p)
      continue;
    I a = 1, b = 1;
    while (z % p == 0) {
      a *= p;
      b = b * p + 1;
      z /= p;
    }
    F.push_back(a);
    S *= b;
  }
  if (z > 1) {
    if (z < P[i]) {
      F.resize(saved);
      return;
    }
    F.push_back(z);
    S *= z + 1;
  }
  if (S == 2 * n + t)
    get(n, t);
  F.resize(saved);
}

// Reject impossible values of the required divisor sum before factoring.
void verify(I m, I s, int i, I z, I t) {
  checked++;
  if (checked % 10000000 == 0)
    show();
  if (z <= 1 || z % 2 == 0 || gcd1(m, z) > 1)
    return;
  I b = (2 * m * z + t) / s;
  assert(b * s == 2 * m * z + t);
  if (b <= z)
    return;
  I q = P[i], h = ceil1((b - z) * (q - 1), z), K = 0;
  for (I r = z; r >= q; r /= q)
    ++K;
  if (h > K)
    return;
  if (2 * h > K && b % ((I)1 << (2 * h - K)))
    return;
  // A composite suffix in a minimal example has every prime > s/D.
  // Ignoring smaller factors cannot remove a genuine candidate. The only
  // permitted exception is a simple prime, already tested by b == x+1.
  I x = z;
  int start = upper_bound(P.begin() + i, P.end(), s / (2 * m - s)) - P.begin();
  for (int j = start; j < P.size(); j++) {
    I p = P[j];
    if (p * p * p > x)
      break;
    if (x % p)
      continue;
    if (j < i)
      return;
    I v = 1;
    while (x % p == 0) {
      v = p * v + 1;
      x /= p;
    }
    if (b % v)
      return;
    b /= v;
  }
  bool ok = x == 1 ? b == 1 : b == x + 1;
  if (x > 1 && b > x + 1) {
    I k = b - x - 1;
    // If x is a square of a prime, k is that prime. For two distinct
    // primes k is their sum, so k <= low + x / low when both are >= low.
    I low = max(I(P[i]), s / (2 * m - s) + 1);
    if (low > x / low || k > low + x / low)
      return;
    if (k >= (I(1) << 63)) {
      resolve(m, s, i, z, t);
      return;
    }
    if (k * k == x)
      ok = true;
    if (k * k >= 4 * x) {
      I d = sqrt1(k * k - 4 * x);
      if (d * d == k * k - 4 * x)
        ok = true;
    }
  }
  if (ok)
    resolve(m, s, i, z, t);
}

// A new prime p makes p*d a fresh divisor for every d dividing m.
// If t-p*d is already attained, exclude t from the candidate list.
V remaining(const V &e, const V &base, I m, I p) {
  V out;
  if (e.empty())
    return out;
  int ds[16], count = 0;
  for (int d = 1; d <= 31 && d < m && d * p <= e.back(); d += 2)
    if (m % d == 0)
      ds[count++] = d;
  size_t pos[16] = {};
  bool scan = e.size() * 8 >= base.size();
  for (I t : e) {
    bool keep = true;
    for (int j = 0; j < count; ++j) {
      I z = t - ds[j] * p;
      if (z < 0)
        break;
      bool hole;
      if (scan) {
        while (pos[j] < base.size() && base[pos[j]] < z)
          ++pos[j];
        hole = pos[j] < base.size() && base[pos[j]] == z;
      } else
        hole = binary_search(base.begin(), base.end(), z);
      if (!hole) {
        keep = false;
        break;
      }
    }
    if (keep)
      out.push_back(t);
  }
  return out;
}

// An entire subtree already has interval coverage. Only small holes remain.
// E lists still possible targets. Base retains all original low holes for
// the test that adds a newly encountered prime to an already attained sum.
void edges(I m, I s, int i, const V &E, const V &base, bool routed = false) {
  if (!routed && !assigned(m, true))
    return;
  if (E.empty())
    return;
  if (E.size() > 1000)
    heartbeat("edges", E.size());
  tick(true);
  I y = X / m, D = 2 * m - s, g = gcd1(s, 2 * m), M = s / g;
  V e;
  for (I t : E)
    if (t % g == 0 && (s % 4 != 0 || t % 4 == 2))
      e.push_back(t);
  if (e.empty())
    return;
  if (!plausible(m, s, i))
    return;
  I lim = sqrt1(y);
  I low = max(I(P[i]), s / D + 1);
  I cutoff = e.size() > 10 ? 1 : 48;
  // When every viable composite suffix has only two factors, each
  // modular test is just a discriminant check. Prefer it over a long
  // loop through possible leading primes.
  if (low <= lim && y / low / low < low) {
    if (low >= 1000000)
      cutoff = 5000000000LL;
    I span = min(lim, 1 + 2 * s / D) - low;
    cutoff = max(cutoff, min(I(50000), span / (16 * I(e.size()))));
  }
  if (P[i] <= lim && s / D < lim && y / M < cutoff) {
    modular++;
    // y^2 < 10^10 X, hence y < 10^21. Trial division through
    // the cube root in verify cannot run out of primes.
    assert(y < I(1000000000000000000LL) * 1000 &&
           I(P.back()) * P.back() * P.back() > y);
    // Every viable suffix z has at least h distinct prime factors and
    // total multiplicity at most K. At least 2h-K exponents are odd.
    I q = P[i], h = 1 + D * (q - 1) / s, K = 0;
    for (I r = y; r >= q; r /= q)
      ++K;
    if (h > K)
      return;
    int r = s % 2 ? 0 : int(max(I(0), 2 * h - K));
    // s is even throughout this subtree and m is odd. Multiplying s by
    // 2^r does not change gcd(s, 2m), and (s/g)*2^r stays <= 2X.
    M <<= r;
    I a = inv((2 * m / g) % M, M);
    for (I t : e) {
      I z = (M - mulmod(a, t / g, M)) % M;
      if (!(z % 2)) {
        if (!(M % 2))
          continue;
        z += M;
      }
      I step = M % 2 ? 2 * M : M;
      for (; z <= y; z += step)
        verify(m, s, i, z, t);
    }
    return;
  }
  for (I t : e)
    if ((s - t) % D == 0) {
      I p = (s - t) / D;
      if (p >= P[i] && p <= y && p % 2 && gcd1(m, p) == 1)
        resolve(m, s, i, p, t);
    }
  if (s / D >= lim)
    return;
  i = upper_bound(P.begin() + i, P.end(), s / D) - P.begin();
  for (; i < P.size() && P[i] <= lim; i++) {
    I p = P[i];
    if (!plausible(m, s, i))
      return;
    for (I a = p, b = p + 1; a <= y; a *= p, b = b * p + 1) {
      I u = m * a, v = s * b;
      if (v >= 2 * u) {
        if (a > p && find(e.begin(), e.end(), v - 2 * u) != e.end()) {
          F.push_back(a);
          get(u, v - 2 * u);
          F.pop_back();
        }
        break;
      }
      if (i + 1 == P.size())
        fail("sieve", m, 0);
      if (a <= y / P[i + 1]) {
        F.push_back(a);
        if (p > e.back())
          edges(u, v, i + 1, e, base);
        else {
          V f = remaining(e, base, m, p);
          edges(u, v, i + 1, f, base);
        }
        F.pop_back();
      }
      if (a > y / p)
        break;
    }
  }
  if (i == P.size() && lim >= P.back())
    fail("sieve", m, 0);
}

// General recursion. A zero L means no interval certificate is available.
void go(I m, I s, int i, A a) {
  if (!assigned(m, false))
    return;
  tick(false);
  if (!plausible(m, s, i))
    return;
  if (!a.L)
    a = get(m);
  else if (a.E.size() > 1000) {
    A fresh = get(m);
    if (fresh.L && fresh.E.size() < a.E.size())
      a = std::move(fresh);
  }
  I y = X / m, U = s - m, D = m - U, W = U - 2 * a.L + 1, G = a.G, L = a.L;
  if (L)
    dense++;
  bool last = L && (s % 2 == 0 || y <= W) && W * 2 >= m &&
              W / G >= 8 * G + 2 * L && m >= 14 * G + 5 * L;
  I lim = sqrt1(y);
  if (last) {
    I b = W / G, q = P[i];
    I B = b;
    if (D + 2 * L <= b + 1)
      B = min(W, (s - 2 * L + 1) / G);
    I h = 0;
    for (I z = y; z > B; z /= B + 1)
      h++;
    if ((lim <= B || 1 + h * s / D <= B) && sqrt1(y / q) <= b * q) {
      fast++;
      edges(m, s, i, a.E, a.E, true);
      return;
    }
    for (I t : a.E)
      if ((s - t) % D == 0) {
        I p = (s - t) / D;
        if (p > lim && p >= P[i] && p <= y && p % 2 && gcd1(m, p) == 1)
          resolve(m, s, i, p, t);
      }
  } else
    lim = max(lim, min(y, (s - 1) / D));
  for (; i < P.size() && P[i] <= lim; i++) {
    I p = P[i];
    if (!plausible(m, s, i))
      return;
    maxidx = max(maxidx, (long long)p);
    bool prop = L && p * G <= W && (p + 1) * U - 2 * L + 1 >= m;
    for (I d = p, b = p + 1; d <= y; d *= p, b = b * p + 1) {
      I u = m * d, v = s * b;
      if (v >= 2 * u) {
        if (v > 2 * u &&
            v - 2 * u <= v / max(d, *max_element(F.begin(), F.end()))) {
          ends++;
          if (ends % 10000000 == 0)
            show();
          I t = v - 2 * u;
          F.push_back(d);
          if ((prop || last) ? find(a.E.begin(), a.E.end(), t) != a.E.end()
                             : true) {
            raw++;
            get(u, t);
          }
          F.pop_back();
        }
        break;
      }
      if (i + 1 == P.size())
        fail("sieve", m, 0);
      if (d <= y / P[i + 1] && plausible(u, v, i + 1)) {
        F.push_back(d);
        A c = prop ? a : A{};
        if (c.E.size() > 1000)
          heartbeat("copy", c.E.size());
        if (!c.E.empty() && p <= c.E.back()) {
          c.E = remaining(a.E, a.E, m, p);
        }
        go(u, v, i + 1, std::move(c));
        F.pop_back();
      }
      if (d > y / p)
        break;
    }
  }
  if (i == P.size() && lim >= P.back())
    fail("sieve", m, 0);
}

// Height exponent, number of parts, zero-based part, optional node cap for
// tests.
int main(int argc, char **argv) {
  if (argc < 4 || argc > 5 || atoi(argv[1]) < 1 || atoi(argv[1]) > 32)
    return 4;
  for (int i = atoi(argv[1]); i; i--)
    X *= 10;
  parts = atoi(argv[2]);
  part = atoi(argv[3]);
  if (parts < 1 || part < 0 || part >= parts)
    return 4;
  if (argc == 5)
    stops = atoll(argv[4]);
  vector<bool> c(N);
  for (int i = 2; i < N; i++)
    if (!c[i]) {
      if (i > 2)
        P.push_back(i);
      if (i <= (N - 1) / i)
        for (int j = i * i; j < N; j += i)
          c[j] = true;
    }
  go(1, 1, 0, {});
  show();
  if (unresolved)
    return 3;
  printf("COMPLETE %s %d %d %lld %lld %llu\n", st(X).c_str(), parts, part,
         block, owned, signature);
  return 0;
}
