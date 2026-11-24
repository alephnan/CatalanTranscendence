"""Run the standard-library certificates; --full also regenerates original matrices."""
import argparse
import hashlib
import json
import os
from pathlib import Path
import subprocess
import sys

HERE=Path(__file__).resolve().parent


def small_residuals():
    sys.path.insert(0,str(HERE.parent/"DET-proposal-alephnan-20261122-prime-factors"))
    from base_matrices import determinant_mod
    cert=json.loads((HERE/"local.json").read_text(encoding="utf-8"))
    p=cert["prime"]
    assert p==163
    for k in ("constant","leading"):
        m=cert[k+"_residual"]
        assert len(m)==33 and all(len(row)==33 and all(0<=z<p for z in row) for row in m)
        sh=hashlib.sha256(b''.join(z.to_bytes(2,"little") for row in m for z in row)).hexdigest()
        s=cert[k]
        assert s["residual_sha256"]==sh
        assert determinant_mod(m,p)==s["residual_det_mod_prime"]!=0
        assert (s["residual_det_mod_prime"]*s["signed_unit_pivots_mod_prime"])%p==s["det_over_prime_to_corank_mod_prime"]
    assert cert["constant"]["det_over_prime_to_corank_mod_prime"]==76
    assert cert["leading_multiplier_mod_prime"]*cert["leading"]["det_over_prime_to_corank_mod_prime"]%p==6
    print("Matched signed products and both scalar 33 x 33 residual determinants.",flush=True)


def run(name,*args):
    env=os.environ.copy()
    # Limit the optional CPU-only BLAS workload without altering system settings.
    env.setdefault("OPENBLAS_NUM_THREADS","3")
    subprocess.run([sys.executable,"-B",str(HERE/name),*args],cwd=HERE,env=env,check=True)


if __name__=="__main__":
    if not __debug__:
        sys.exit("Certificate checks require Python without -O.")
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--full",action="store_true")
    args=parser.parse_args()
    run("family.py")
    run("coupled.py")
    small_residuals()
    if args.full:
        run("family.py","--full")
        run("pencil.py")
        run("local_layer.py")
    print("All requested second-overlap checks passed.")
