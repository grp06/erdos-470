// Independent validation of the certificate initializer and exact terminal
// check. Compile as one translation unit, using the same repeat32.cpp that was
// run.
#define main search_main
#include "repeat32.cpp"
#undef main
int main() {
  int count = 0, neighbors = 0, tested = 0;
  for (int m = 1; m <= 50000; m += 2) {
    F.clear();
    int x = m;
    for (int p = 3; p * p <= x; p += 2) {
      if (x % p)
        continue;
      int a = 1;
      while (x % p == 0) {
        x /= p;
        a *= p;
      }
      F.push_back(a);
    }
    if (x > 1)
      F.push_back(x);
    if (F.size() < 4)
      continue;
    V v, s{0};
    for (int d = 1; d < m; ++d) {
      if (m % d == 0) {
        v.push_back(d);
        s.push_back(s.back() + d);
      }
    }
    int U = s.back();
    if (U >= m)
      continue;
    V supplied = divs();
    assert(supplied.back() == m);
    supplied.pop_back();
    assert(v == supplied);
    vector<unsigned char> b(U + 1);
    b[0] = 1;
    for (int d : v)
      for (int j = U; j >= d; --j)
        b[j] |= b[j - d];
    for (int t = 1; t <= min(U, 60); ++t) {
      assert(reach(v, s, v.size(), t) == bool(b[t]));
      ++tested;
    }
    A a = get(m);
    if (!a.L)
      continue;
    ++count;
    neighbors += a.neighbor;
    int prev = 0;
    for (int t = 0; t <= U; ++t) {
      if (a.L <= t && t <= U - a.L)
        assert(b[t]);
      if (t < a.L && !b[t])
        assert(binary_search(a.E.begin(), a.E.end(), t));
      if (!b[t])
        continue;
      assert(t - prev <= a.G);
      prev = t;
      if (a.neighbor)
        assert((t > 0 && b[t - 1]) || (t < U && b[t + 1]));
    }
  }
  printf("validated certificates %d neighbor flags %d exact target checks %d\n",
         count, neighbors, tested);
}
