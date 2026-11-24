"""Reconstruct the three irreducibility witnesses and test the full digit identity."""
import argparse
import json
import sys
from fractions import Fraction
from math import comb, isqrt
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "DET-proposal-alephnan-20261122-prime-factors"))
from base_matrices import (base_matrix, chebyshev_rows, determinant_mod,
                           rational_moments, row_form)


def require(condition, message):
    if not condition:
        raise ArithmeticError(message)


def residue(value, p):
    return value.numerator * pow(value.denominator, -1, p) % p


def arcsine(k):
    return Fraction(comb(k, k // 2), 2**k) if k >= 0 and k % 2 == 0 else 0


def finite_differences(q, p):
    return [(i, w % p) for i in range(q + 1)
            if (w := (-1)**i * comb(q, i)) % p]


def power_rows(design, N, p, auxiliary=False):
    """Original power moments over Q, scaled only before exact reduction mod p."""
    n, b, q, g, h = (x*N for x in design)
    L = n+b+q
    C = L+g
    H = C+h
    M, Z = rational_moments(H)
    scale = p*p if N == p else 1
    qdiff = finite_differences(q, p)
    hdiff = finite_differences(h, p)
    table = []
    for i in range(H):
        # Every unused diagonal moment is well defined in the source arrays.
        first = [residue(scale * M[i][j], p) for j in range(b, L)]
        second = [residue(-3 * scale * Z[i][j] / 2, p) for j in range(b, L)]
        slopes = [residue(4*arcsine(i-j), p) for j in range(b, L)]
        table.append([[sum(w*raw[k+v] for v,w in qdiff) % p for k in range(n)]
                      for raw in (first, second, slopes)])
    d = n-g if auxiliary else n-g-1
    polys = [chebyshev_rows(d, 1), chebyshev_rows(max(1,d-1), 2)]
    A, S = [], []
    for r in range(n+int(auxiliary)):
        signed = r-g
        deg = abs(signed)
        rows = [[0]*n for _ in range(3)]
        for t in range(3):
            if t == 1 and not deg:
                continue
            poly = polys[1][deg-1] if t == 1 else polys[0][deg]
            sign = -1 if t == 1 and signed < 0 else 1
            for power, coefficient in enumerate(poly):
                for v,w in hdiff:
                    c = sign*coefficient*w % p
                    if c:
                        raw = table[C-1-power+v][t]
                        for k in range(n):
                            rows[t][k] += c*raw[k]
        A.append([(x+y) % p for x,y in zip(rows[0], rows[1])])
        S.append([x % p for x in rows[2]])
    return A, S


def actual_base():
    A = base_matrix()
    T = chebyshev_rows(53, 1)
    filters = [[sum((-1)**v*comb(3,v)*4*arcsine(i-9-k-v) for v in range(4))
                for k in range(58)] for i in range(78)]
    S = []
    for r in range(59):
        weights = row_form(T[abs(r-5)], 74, 3)
        S.append([sum(w*filters[i][k] for i,w in weights) for k in range(58)])
    return A,S


def special(matrix, sign, p):
    return [[(a+sign*b) % p for a,b in zip(row, following)]
            for row,following in zip(matrix, matrix[1:])]


def at(A, S, y, p):
    return determinant_mod([[a+y*b for a,b in zip(r,s)] for r,s in zip(A,S)], p)


def evaluate(f, y, p):
    value = 0
    for c in reversed(f):
        value = (value*y+c) % p
    return value


def interpolate(values, p):
    """Forward differences at consecutive nodes, expressed in the Newton basis."""
    standard = [0]*len(values)
    basis = [1]
    diffs = values[:]
    factorial = 1
    for j in range(len(values)):
        coefficient = diffs[0] * pow(factorial, -1, p) % p
        for i,b in enumerate(basis):
            standard[i] = (standard[i]+coefficient*b) % p
        basis = [((basis[i-1] if i else 0)-j*(basis[i] if i<len(basis) else 0)) % p
                 for i in range(len(basis)+1)]
        diffs = [(b-a) % p for a,b in zip(diffs,diffs[1:])]
        factorial = factorial*(j+1) % p
    return standard


def multiply_mod(a, b, f, p):
    d = len(f)-1
    c = [0]*(2*d-1)
    for i,v in enumerate(a):
        for j,w in enumerate(b):
            c[i+j] += v*w
    for i in range(len(c)-1, d-1, -1):
        lead = c[i] % p
        for j in range(d):
            c[i-d+j] -= lead*f[j]
    return [v % p for v in c[:d]]


def frobenius(a, f, p):
    result = [1]
    e = p
    while e:
        if e & 1:
            result = multiply_mod(result, a, f, p)
        e //= 2
        if e:
            a = multiply_mod(a, a, f, p)
    return result


def irreducibility(A, S, sign, p):
    require(all(p % t for t in range(2,isqrt(p)+1)), "witness modulus is prime")
    A = special([[residue(x,p) for x in r] for r in A], sign, p)
    S = special([[residue(x,p) for x in r] for r in S], sign, p)
    # The proof gives degree at most 53. Extra nodes check the interpolation.
    values = [at(A, S, y, p) for y in range(58)]
    f = interpolate(values[:54], p)
    require(all(evaluate(f,y,p)==v for y,v in enumerate(values)), "determinant nodes")
    require(f[0] and f[-1], "constant and top coefficients survive reduction")
    monic = [v*pow(f[-1],-1,p)%p for v in f]
    roots = [y for y in range(p) if not evaluate(monic, y, p)]
    require(not roots, "field root found")
    x = [0,1]+[0]*51
    v = x
    for _ in range(53):
        v = frobenius(v, monic, p)
    require(v == x, "polynomial failed the degree-53 Frobenius test")
    return {"sign":sign,"prime":p,"degree":53,"nodes_checked":len(values),
            "constant_one_coefficients_ascending_mod_prime":
                [v*pow(f[0],-1,p)%p for v in f],
            "base_field_roots":roots,"T_to_p_to_53_mod_monic":"T"}


def separation(A, S):
    p = 1009
    residues = []
    for sign in (0, 1, -1):
        a, s = [special([[residue(x,p) for x in row] for row in mat],sign,p)
                for mat in (A,S)]
        zero, one = at(a,s,0,p), at(a,s,1,p)
        residues.append(one*pow(zero,-1,p)%p)
    require(len(set(residues)) == 3, "distinct constant-one polynomials")
    return {"prime":p,"sign_order":[0,1,-1],"ratios_at_one_and_zero":residues}


def fine_basis(p):
    # Columns of the expansion of Q_i in U_l, using low palindromic coefficients.
    columns = []
    for i in range(p):
        target = [int(j>=i and (j-i)%2==0 and (j-i)//2<=p-i-1)
                  for j in range(p)]
        coordinates = []
        for l in range(p):
            c = target[l]*pow(2,-l,p)%p
            coordinates.append(c)
            for k in range((p-l-1)//2+1):
                target[l+2*k] = (target[l+2*k]-c*2**l*comb(p-1-l,k))%p
        require(not any(target), "low coefficients did not reconstruct")
        columns.append(coordinates)
    return columns


def tiny(p):
    design = (3,1,1,1,1)
    n = design[0]
    A, S = power_rows(design,p,p)
    a, s = power_rows(design,1,p,auxiliary=True)
    basis = fine_basis(p)
    twist = (-1)**((p-1)//2)
    for r in range(n*p):
        j,i = divmod(r,p)
        for col in range(n*p):
            k,l = divmod(col,p)
            u = basis[i][l]
            v = basis[p-i][l] if i else 0
            require((u*a[j][k]+v*a[j+1][k]-A[r][col])%p==0, "constant bridge")
            require((twist*(u*s[j][k]+v*s[j+1][k])-S[r][col])%p==0, "slope bridge")
    factor = pow(2,-n*p*(p-1)//2,p)
    values = []
    for y in (0,1,-1,2):
        B = [[c+twist*y*d for c,d in zip(r,t)] for r,t in zip(a,s)]
        base = [determinant_mod(special(B,sgn,p),p) for sgn in (0,1,-1)]
        predicted = factor*base[0]*pow(base[1]*base[2],(p-1)//2,p)%p
        observed = at(A,S,y,p)
        require(predicted==observed, "independent full determinant")
        values.append([y,observed])
    return {"design":design,"prime":p,"twist":twist,"matrix_order":n*p,
            "individual_pencil_coefficients_checked":2*(n*p)**2,
            "full_determinants_at_selected_arguments":values}


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--print",action="store_true",help="print the reconstructed certificate")
    args = parser.parse_args()
    A,S = actual_base()
    output = {"actual_base_witnesses":[irreducibility(A,S,s,p) for s,p in
                                       ((0,673),(1,421),(-1,577))],
              "pairwise_separation":separation(A,S),
              "direct_small_pencils":[tiny(31),tiny(37)]}
    if args.print:
        print(json.dumps(output,indent=2))
    else:
        expected = json.loads((HERE/"certificate.json").read_text())
        require(json.loads(json.dumps(output)) == expected,"saved certificate mismatch")
        print("Three degree-53 witnesses and both direct full-pencil controls matched.")


if __name__ == "__main__":
    main()
