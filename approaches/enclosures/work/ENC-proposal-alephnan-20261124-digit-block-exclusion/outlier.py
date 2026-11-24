"""Certified homogeneous and one-outlier tests from reduced digit-dual rows.

The claim is for integer polynomials with nonzero constant, length <=15,
and all nonconstant exponents <= d except for at most one unit of length.
The bound tested is |P(G)| >= 2^(-b*m).
"""
import argparse
import math
import subprocess
import sys
import tempfile
from pathlib import Path

import numpy as np

from codec import basis_rows
from generate_blocks import catalan_interval

PRIME = 65521
GUARD = 128
HERE = Path(__file__).resolve().parent


def center(x, q):
    return (x + q // 2) % q - q // 2


def select_basis(rows, width):
    """Select indices by exact pivoting modulo PRIME, preserving preference."""
    if not rows:
        return []
    matrix = np.asarray([[v % PRIME for v in row] for row in rows], dtype=np.int64).T.copy()
    indices = []
    rank = 0
    for col in range(len(rows)):
        options = np.flatnonzero(matrix[rank:, col])
        if not options.size:
            continue
        idx = rank + int(options[0])
        matrix[[rank, idx]] = matrix[[idx, rank]]
        pivot = matrix[rank, col:] * pow(int(matrix[rank, col]), -1, PRIME) % PRIME
        matrix[rank+1:, col:] = (matrix[rank+1:, col:] - matrix[rank+1:, col, None] * pivot) % PRIME
        indices.append(col)
        rank += 1
        if rank == width:
            break
    return indices


def modular_inverse(rows):
    side = len(rows)
    a = np.array([[x % PRIME for x in r] for r in rows], dtype=np.int64)
    mat = np.concatenate([a, np.eye(side, dtype=np.int64)], axis=1)
    for i in range(side):
        piv = i + int(np.flatnonzero(mat[i:, i])[0])
        mat[[i, piv]] = mat[[piv, i]]
        pivot = mat[i, i:] * pow(int(mat[i, i]), -1, PRIME) % PRIME
        mat[:, i:] = (mat[:, i:] - mat[:, i, None] * pivot) % PRIME
        mat[i, i:] = pivot
    assert np.array_equal(mat[:, :side], np.eye(side, dtype=np.int64))
    return mat[:, side:]


def exact_power(degree, lo, hi, bits):
    """Interval for 2^bits G^degree, using directed binary powering."""
    x = y = 1 << bits
    while degree:
        if degree & 1:
            x = (x*lo) >> bits
            y = -((-y*hi) >> bits)
        degree >>= 1
        if degree:
            lo = (lo*lo) >> bits
            hi = -((-hi*hi) >> bits)
    return x,y


def low_digits(lo, hi, d, b, m):
    bits = b*m+GUARD
    low = high = 1 << bits
    q = 1 << b
    columns = []
    for _ in range(d):
        low = (low*lo) >> bits
        high = -((-high*hi) >> bits)
        digits = []
        for j in range(1, m+1):
            shift = bits-b*j
            half = 1 << (shift-1)
            k = (low+half) >> shift
            assert k == (high+half) >> shift
            digits.append(k % q)
        columns.append(digits)
    return columns


def read_rows(path, ambient, d, m, q, scale):
    rows = []
    for raw in basis_rows(path, ambient+m):
        w = raw[:d]
        assert all(x % scale == 0 for x in raw[ambient:])
        v = [x//scale for x in raw[ambient:]]
        max_w = max(map(abs, w))
        sum_v = sum(map(abs, v))
        bound = 13*max_w + 7*sum_v
        if bound < q:
            assert sum_v > 0
            rows.append((w+v, bound, (q-1-bound)//sum_v, 14*max_w + 7*sum_v))
    return rows


def full_basis(rows, d, m, label):
    chosen = select_basis([row[0] for row in rows], d+m)
    print(label, len(chosen), "of", d+m, flush=True)
    return [rows[k] for k in chosen] if len(chosen) == d+m else []


def run(arguments):
    d, b, m = arguments.degree, arguments.block_bits, arguments.blocks
    q = 1 << b
    assert b*m > 4 and max(d, b, m) < 100_000
    assert not any(PRIME % p == 0 for p in range(2, math.isqrt(PRIME)+1))
    rows = read_rows(arguments.basis, arguments.ambient or d, d, m, q, arguments.scale)
    tail_basis = full_basis(sorted(rows, key=lambda r: -r[2]), d, m, "tail rank")
    if not tail_basis:
        return False
    half_basis = full_basis([r for r in rows if 2*r[1] < q], d, m, "affine rank")
    homogeneous_rows = [r for r in rows if r[3] < q]
    homogeneous = len(homogeneous_rows) == len(rows) or bool(full_basis(homogeneous_rows, d, m, "homogeneous rank"))
    if not homogeneous:
        print("homogeneous bound not certified", flush=True)
    lo, hi = catalan_interval(b*m+GUARD, binary_split=True)
    columns = low_digits(lo, hi, d, b, m)
    for coeffs, *_ in rows:
        w, v = coeffs[:d], coeffs[d:]
        assert all((w[e]+sum(x*y for x,y in zip(v,col))) % q == 0
                   for e,col in enumerate(columns))
    print("exact endpoint congruences:", len(rows)*d, flush=True)
    tail_bound = min(r[2] for r in tail_basis)
    filters = sorted(rows, key=lambda r: r[1])[:arguments.filters]
    inverse = None
    statistics = {"all_rows_reject": 0, "unwrapped": 0, "affine_mod": 0, "affine_value": 0, "unresolved": 0}
    survivors = 0
    with tempfile.TemporaryDirectory() as tmp:
        config = Path(tmp)/"config"
        with config.open("w") as out:
            print(d, b, m, GUARD, len(filters), file=out)
            print(*(format(x,"x") for x in [lo, hi, tail_bound]), file=out)
            for row, bound, _, _ in filters:
                print(*(format(x,"x") for x in [bound, *row[d:]]), file=out)
        with subprocess.Popen([str(arguments.scanner), str(config)], stdout=subprocess.PIPE, text=True) as process:
            for s in process.stdout:
                tokens = s.split()
                if tokens[0] == "TAIL":
                    tail = int(tokens[1])
                    assert int(tokens[3]) == survivors
                    assert survivors + sum(map(int,tokens[5:])) == tail-d-1
                    print(s.strip(), flush=True)
                    continue
                assert tokens[0] == "CANDIDATE"
                survivors += 1
                degree = int(tokens[1])
                digits = [center(int(x,16),q) for x in tokens[2:]]
                assert len(digits) == m
                raw = {id(r): sum(x*y for x,y in zip(r[0][d:], digits)) for r in rows}
                if any(abs(center(raw[id(r)],q)) > r[1] for r in rows):
                    statistics["all_rows_reject"] += 1
                elif all(abs(raw[id(r)]) + r[1] < q for r in tail_basis):
                    statistics["unwrapped"] += 1
                elif half_basis:
                    if inverse is None:
                        inverse = modular_inverse([r[0] for r in half_basis])
                    rhs = np.array([center(raw[id(r)],q) % PRIME for r in half_basis], dtype=np.int64)
                    x = (inverse @ rhs + PRIME//2) % PRIME - PRIME//2
                    if (int(np.sum(np.abs(x[:d]))) > 13 or int(np.max(np.abs(x[d:]))) > 7
                            or np.all(x[:d] == 0)):
                        statistics["affine_mod"] += 1
                    else:
                        bits = b*m+GUARD
                        lower, upper = exact_power(degree,lo,hi,bits)
                        for i, coeff in enumerate(x[:d],1):
                            coeff = int(coeff)
                            if not coeff:
                                continue
                            a,c = exact_power(i,lo,hi,bits)
                            if coeff < 0:
                                a,c = c,a
                            lower += coeff*a
                            upper += coeff*c
                        allowance = 14-int(np.abs(x[:d]).sum())
                        possible = any(lower+(a0<<bits) < 1<<GUARD and
                                       upper+(a0<<bits) > -(1<<GUARD)
                                       for a0 in range(-allowance,allowance+1) if a0)
                        if possible:
                            statistics["unresolved"] += 1
                            print("unresolved",degree,x[x!=0].tolist(),flush=True)
                        else:
                            statistics["affine_value"] += 1
                else:
                    statistics["unresolved"] += 1
                    print("unresolved",degree,flush=True)
            if process.wait() != 0:
                raise RuntimeError("power interval scan failed")
    print(statistics, flush=True)
    assert tail >= d+1 and sum(statistics.values()) == survivors
    return homogeneous and statistics["unresolved"] == 0


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("basis", type=Path)
    p.add_argument("degree", type=int)
    p.add_argument("block_bits", type=int)
    p.add_argument("blocks", type=int)
    p.add_argument("--scale", type=int, default=32)
    p.add_argument("--ambient", type=int)
    p.add_argument("--filters", type=int, default=8)
    p.add_argument("--scanner", type=Path, default=HERE/"outlier_scan")
    opts = p.parse_args()
    if not run(opts):
        sys.exit(1)
    print("Certified |P(G)| >= 2^(-%d) for the stated homogeneous and single-outlier families."
          % (opts.block_bits*opts.blocks), flush=True)
