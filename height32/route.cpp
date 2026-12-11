// A mode switch at depth five must preserve the first owner.
#define main search_main
#include "repeat32.cpp"
#undef main
int main() {
  static_assert(sizeof(unsigned long long) == 8);
  for (int k = 0; k < 32; ++k)
    X *= 10;
  for (int p = 3; p < 1000; p += 2)
    if (none_of(P.begin(), P.end(), [&](int d) { return p % d == 0; }))
      P.push_back(p);
  F = {9, 7, 11, 19};
  A a = get(13167);
  assert(a.L == 7 && a.G == 3 && a.E == V({2, 5, 6}));
  F.push_back(148035889);
  I u = 1949188550463LL;
  parts = 8;
  part = 2;
  assert(assigned(u, false));
  assert(!assigned(u, true));
  part = 3;
  assert(assigned(u, true));
  part = 2;
  stops = 2;
  int i = lower_bound(P.begin(), P.end(), 29) - P.begin();
  go(u, 3862929233280LL, i, a);
  // The correct implementation stops at the second tick, before returning.
  return 7;
}
