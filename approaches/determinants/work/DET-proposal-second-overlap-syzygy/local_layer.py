"""Second Smith layers: grade excess versus the ordinary coefficient content."""
import argparse
import json
from pathlib import Path
import sys

import numpy as np

HERE = Path(__file__).resolve().parent
OLD = HERE.parent / "DET-proposal-alephnan-20261124-six-cell-graded-content"
sys.path.insert(0, str(OLD))
from local import controls, layer
from moments import compare_digits, constant_matrix, leading_matrix
from blocks import row_multiplier

N, P = 109, 163


def run():
    checks = controls()  # separate rational 58-square generators and 4 scalar determinant tests
    constant = constant_matrix(N, P)
    digit_hash = compare_digits(constant, N, P, 0)
    c, rc = layer(constant, P)
    del constant
    print("Checked constant layer:", c["rank_mod_prime"], c["residual_rank"], file=sys.stderr, flush=True)
    t, rt = layer(leading_matrix(N, P), P)
    unit = row_multiplier((58, 9, 3, 5, 3), N) % P
    print("Checked top layer:", t["rank_mod_prime"], t["residual_rank"], file=sys.stderr, flush=True)
    def nz(a):
        return (a["rank_mod_prime"] == 6289 and a["residual_rank"] == 33 and
                a["det_over_prime_to_corank_mod_prime"] != 0)
    assert nz(c) and nz(t)
    return dict(index=N, prime=P, modulus=P**2, controls=checks, digit_sha256=digit_hash,
                constant=c, leading=t, leading_multiplier_mod_prime=unit,
                normalized_leading_residue=(unit*t["det_over_prime_to_corank_mod_prime"])%P,
                constant_residual=rc.tolist(), leading_residual=rt.tolist())


if __name__ == "__main__":
    if not __debug__:
        sys.exit("Certificate checks require Python without -O.")
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--emit", action="store_true")
    args = ap.parse_args()
    data = run()
    if args.emit:
        print(json.dumps(data, separators=(",", ":")))
    else:
        assert data == json.loads((HERE / "local.json").read_text(encoding="utf-8"))
        print("Matched both Smith layers and exact graded endpoints at (109,163).")
