#!/bin/sh
set -eu
cd "$(dirname "$0")"
dir="$(mktemp -d)"
trap 'rm -f "$dir/stream" "$dir/exact" "$dir/counts"; rmdir "$dir"' EXIT
c++ -std=c++17 -O3 -Wall -Wextra -fsanitize=undefined -fno-sanitize-recover=all exact.cpp -o "$dir/exact"
"$dir/exact" >"$dir/stream" 2>"$dir/counts"
python3 -IB - "$dir" <<'PY'
from hashlib import sha256
from pathlib import Path
import sys
p=Path(sys.argv[1])
counts=(p/'counts').read_text()
print(counts,end='')
if counts.splitlines()!=['5 80333 1317905 0','6 46774846 2200108232 303273']:
    raise ArithmeticError('Traversal counts changed')
h=sha256((p/'stream').read_bytes()).hexdigest()
print(h)
if h!='915b3e27090a4f438a5e364797e58938ccd0a74fe821f0321aa84067b1fa66f1':
    raise ArithmeticError('Prefix stream changed')
PY
python3 -IB finish.py <"$dir/stream"
