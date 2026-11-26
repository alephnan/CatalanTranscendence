"""Produce all-profile odd multipliers by reducing an exact rank-three quadratic form."""

import argparse
import itertools
import json
from math import gcd
from pathlib import Path

from replay import ceil_div, odd_lcm, profile


def bezout(a, b):
    x, u, y, v = 1, 0, 0, 1
    while b:
        q, r = divmod(a, b)
        a, b = b, r
        x, u = u, x-q*u
        y, v = v, y-q*v
    return (x, y, a) if a > 0 else (-x, -y, -a)


def echelon(columns, steps=None):
    """Return a triangular basis for the Z-span of the given row vectors."""
    work = [list(row) for row in columns]
    rank = len(work[0])
    for k in range(rank):
        pivot = next(i for i in range(k, len(work)) if work[i][k])
        work[k], work[pivot] = work[pivot], work[k]
        if steps is not None and k != pivot:
            steps.append((k,pivot,0,1,1,0))
        if work[k][k] < 0:
            work[k] = [-x for x in work[k]]
            if steps is not None:
                steps.append((k,k,-1,0,0,1))
        for i in range(k+1, len(work)):
            a, b = work[k][k], work[i][k]
            if b == 0:
                continue
            first, second = work[k], work[i]
            if b % a == 0:
                work[i] = [y-(b//a)*x for x, y in zip(first, second)]
                if steps is not None:
                    steps.append((k,i,1,0,-(b//a),1))
            else:
                s, t, d = bezout(a, b)
                work[k] = [s*x+t*y for x, y in zip(first, second)]
                work[i] = [(a//d)*y-(b//d)*x for x, y in zip(first, second)]
                if steps is not None:
                    steps.append((k,i,s,t,-(b//d),a//d))
        for i in range(k):
            q = work[i][k]//work[k][k]
            work[i] = [x-q*y for x, y in zip(work[i], work[k])]
            if steps is not None and q:
                steps.append((k,i,1,0,-q,1))
    return work[:rank]


def reduced_basis(gram):
    """Exact LLL with delta=3/4 in rank at most three, using integer Gram minors."""
    g = [row[:] for row in gram]
    n = len(g)
    basis = [[int(i == j) for j in range(n)] for i in range(n)]
    k = 1
    while k < n:
        for j in range(k-1, -1, -1):
            if j == 0:
                num, den = g[k][0], g[0][0]
            else:
                num = g[k][1]*g[0][0]-g[k][0]*g[1][0]
                den = g[1][1]*g[0][0]-g[1][0]**2
            step = (2*num+den)//(2*den)
            if not step:
                continue
            diagonal = g[k][k]-2*step*g[k][j]+step**2*g[j][j]
            for i in range(n):
                if i != k:
                    g[k][i] = g[i][k] = g[k][i]-step*g[j][i]
            g[k][k] = diagonal
            basis[k] = [x-step*y for x, y in zip(basis[k], basis[j])]
        if k == 1:
            passes = 4*g[1][1] >= 3*g[0][0]
        else:
            passes = 4*(g[2][2]*g[0][0]-g[2][0]**2) >= 3*(g[1][1]*g[0][0]-g[1][0]**2)
        if passes:
            k += 1
            continue
        basis[k-1], basis[k] = basis[k], basis[k-1]
        g[k-1], g[k] = g[k], g[k-1]
        for row in g:
            row[k-1], row[k] = row[k], row[k-1]
        k = max(1, k-1)
    return basis


def affine_data(m, steps=None):
    L = odd_lcm(m)
    H = L*L
    partial = [0]
    for k in range(m):
        partial.append(partial[-1] + (-1)**k*(L//(2*k+1)))
    columns = []
    for b in range(ceil_div(m,3), m//2+1):
        weights, content, _, U, P = profile(m-b, b)
        W = sum(weights)
        first, remainder = divmod(sum(x*y for x,y in zip(weights, partial)), (W & -W)*content)
        assert remainder == 0
        columns.append([P.numerator, U, first])
    rank = min(3, len(columns))
    columns = [c[:rank] for c in columns]
    basis = echelon(columns, steps)
    scale = H // gcd(H, basis[0][0])
    basis[0] = [scale*x for x in basis[0]]
    assert basis[0][0]//H % 2 == 1
    rows = []
    for column in columns:
        row = []
        for j in range(rank):
            residual = H*column[j]-sum(row[i]*basis[i][j] for i in range(j))
            q, rem = divmod(residual, basis[j][j])
            assert rem == 0
            row.append(q)
        rows.append(row)
    gram = [[sum(r[i]*r[j] for r in rows) for j in range(rank)] for i in range(rank)]
    return H, columns, basis, rows, gram, scale


def certificate(m):
    H, columns, _, rows, gram, _ = affine_data(m)
    rank = len(gram)
    reduced = reduced_basis(gram)
    images = [[sum(a*b for a,b in zip(row, v)) for row in rows] for v in reduced]
    parity = [1] + [0]*(rank-1)
    best_mass = None
    best_values = None
    for coeffs in itertools.product(range(-3,4), repeat=rank):
        if any(sum(c*v[i] for c,v in zip(coeffs, reduced)) % 2 != parity[i]
               for i in range(rank)):
            continue
        residues = [sum(c*y[i] for c,y in zip(coeffs, images)) for i in range(len(rows))]
        mass = sum(abs((x+H)%(2*H)-H) for x in residues)
        if best_mass is None or mass < best_mass:
            best_mass, best_values = mass, residues
    d, value = 2*H, 0
    for column, residue in zip(columns, best_values):
        x, y, d = bezout(d, column[0])
        value = x*value+y*residue
    h, remainder = divmod(value, d)
    assert remainder == 0
    h %= 2*H//d
    assert h % 2 and all((h*c[0]-x)%(2*H) == 0 for c,x in zip(columns, best_values))
    power = ((H-1)//best_mass).bit_length()-1
    return [m, h, power]


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    parser.add_argument("--witnesses-only", action="store_true", help="use the separate integer column checker")
    parser.add_argument("--total", type=int, help="inspect a single even total")
    args = parser.parse_args()
    if args.total:
        m, h, power = certificate(args.total)
        print(f"m={m} certified through 2^{power}; h={h}")
    elif args.witnesses_only:
        from check_duals import mass
        rows = json.loads(Path(__file__).with_name("lattice-duals.json").read_text())
        assert [r[0] for r in rows] == [*range(2,257,2),384,512,1024]
        for m, h, power in rows:
            residue_mass, half_modulus = mass(m, h)
            assert power >= m and (residue_mass << power) < half_modulus <= (residue_mass << (power+1))
        print(f"Directly verified all {len(rows)} stronger integer witnesses.")
    else:
        rows = [certificate(m) for m in (*range(2,257,2),384,512,1024)]
        encoded = json.dumps(rows, indent=2)+"\n"
        target = Path(__file__).with_name("lattice-duals.json")
        if args.write:
            target.write_text(encoded, encoding="utf-8")
        elif target.read_text(encoding="utf-8") != encoded:
            raise SystemExit("rank-three dual certificate mismatch")
        print(f"Verified {len(rows)} rank-three multipliers, final box through 2^{rows[-1][-1]}.")
