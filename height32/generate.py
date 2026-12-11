"""Add a second partition inside the expensive primary part 2."""

from pathlib import Path


def generated(data):
    before = """bool assigned(I m, bool edge) {
  if (F.size() != 5)"""
    after = """int subpart;
long long subblocks = 0, subowned = 0;
unsigned long long subsignature = 0;

bool assigned(I m, bool edge) {
  if (F.size() == 8) {
    ++subblocks;
    unsigned long long k = static_cast<unsigned long long>(m ^ (m >> 57)) +
                           static_cast<unsigned>(edge);
    k ^= k >> 33;
    k *= 0xff51afd7ed558ccdULL;
    k ^= k >> 33;
    subsignature = 0x100000001b3ULL * subsignature + k;
    if (k % 4 != static_cast<unsigned>(subpart))
      return false;
    ++subowned;
    return true;
  }
  if (F.size() != 5)"""
    cli = """  if (argc == 5)
    stops = atoll(argv[4]);"""
    gate = """  if (argc != 5 || parts != 8 || part != 2)
    return 4;
  subpart = atoi(argv[4]);
  if (subpart < 0 || subpart >= 4)
    return 4;"""
    end = """  go(1, 1, 0, {});
  show();"""
    out = r"""  go(1, 1, 0, {});
  printf("SUB 4 %d %lld %lld %llu\n", subpart, subblocks, subowned, subsignature);
  show();"""
    data = data.replace(
        "// Height exponent, number of parts, zero-based part, optional node cap for\n// tests.",
        "// Height exponent, 8, 2, zero-based secondary part.",
    )
    for a, b in ((before, after), (cli, gate), (end, out)):
        if data.count(a) != 1:
            raise ValueError("unexpected base source")
        data = data.replace(a, b)
    return data


if __name__ == "__main__":
    import sys

    sys.stdout.write(generated(Path(__file__).with_name("repeat32.cpp").read_text()))
