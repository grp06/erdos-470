# Verification

The [result and proof](README.md) cover every odd deficient integer
for reciprocal cutoffs through \(2^{30}\). The unrestricted cutoff
question remains open. See the [independent review](review.md) for
a second proof check and a full replay.

With Python 3.9 or newer, run

    python3 -IB verify.py

This checks the manifest, Markdown links and the entire computation
against its recorded output. Use `--quick` to omit the computation.
The manifest covers every file other than itself.
