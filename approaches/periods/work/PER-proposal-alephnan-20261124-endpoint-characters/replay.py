"""Exact controls for the endpoint lift and the original centered height."""

import argparse
import math
from fractions import Fraction as F
from functools import lru_cache
from pathlib import Path


@lru_cache(None)
def catalan_coeff(r):
    if r == 0:
        return F(1)
    return sum(F((-1)**j * math.comb(r-1, j-1), (2*j+1)**2)
               for j in range(1, r+1)) / 2**r


def residue(x, prime):
    return x.numerator * pow(x.denominator, -1, prime) % prime


def powers(scale, order, degree, prime=None):
    g = [scale * catalan_coeff(r) for r in range(order)]
    if prime:
        g = [residue(x, prime) for x in g]
    rows = [[1] + [0]*(order-1)]
    for _ in range(degree):
        new = [sum(g[j]*rows[-1][r-j] for j in range(r+1)) for r in range(order)]
        rows.append([x % prime for x in new] if prime else new)
    return rows


def jet(rows, r, j, i, a):
    if i > r or a < j:
        return 0
    return math.comb(a, j) * rows[a-j][r-i]


def blocks(ell, order):
    for weight in range(order + ell):
        rows = [(weight-j*ell, j) for j in range(2) if 0 <= weight-j*ell < order]
        q = weight // ell
        exponents = [3] if q == 4 and len(rows) == 1 else range(q-len(rows)+1, q+1)
        cols = [(weight-a*ell, a) for a in exponents]
        yield weight, rows, cols


def minor_check(p, k, n):
    ell, order = (p**k-1)//2, 19*n//12
    groups = list(blocks(ell, order))
    columns = [(w, i, a) for w, _, cols in groups for i, a in cols]
    assert len(columns) == len(set(columns)) == 2*order
    assert all(0 <= i < n and 0 <= a <= 65 for _, i, a in columns)
    jets = powers(p**(2*k), order, max(a for _, _, a in columns), p)
    assert jets[1][:ell] == [0]*ell and jets[1][ell] != 0
    det = 1
    for weight, rows, cols in groups:
        for r, j in rows:
            assert all(jet(jets, r, j, i, a) % p == 0
                       for w, i, a in columns if w > weight)
        diagonal = [[jet(jets, r, j, i, a) for i, a in cols] for r, j in rows]
        block_det = diagonal[0][0]
        if len(cols) == 2:
            block_det = diagonal[0][0]*diagonal[1][1] - diagonal[1][0]*diagonal[0][1]
        det = det * block_det % p
    assert det
    return f"p={p} k={k} n={n} M={order} pivot-size={2*order} det-mod-p={det}"


def solve_fractional(matrix, rhs):
    rows = [[F(x) for x in row + [value]] for row, value in zip(matrix, rhs)]
    for i in range(len(rows)):
        pivot = next(r for r in range(i, len(rows)) if rows[r][i])
        rows[i], rows[pivot] = rows[pivot], rows[i]
        unit = rows[i][i]
        rows[i] = [x/unit for x in rows[i]]
        for r, row in enumerate(rows):
            if r != i and row[i]:
                k = row[i]
                rows[r] = [a-k*b for a, b in zip(row, rows[i])]
    return [row[-1] for row in rows]


def global_lift():
    p, scale, n, order = 5, 25, 4, 6
    jets = powers(scale, order, 65)
    cols = [col for _, _, sub in blocks(2, order) for col in sub]
    rows = [(r, j) for r in range(order) for j in range(2)]
    # Q = Z^65-Z + y*sum c_{ia} u^i Z^a.  Here y=u-1.
    matrix = [[jet(jets, r, j, i+1, a)-jet(jets, r, j, i, a)
               for i, a in cols] for r, j in rows]
    rhs = [jet(jets, r, j, 0, 1)-jet(jets, r, j, 0, 65) for r, j in rows]
    solution = solve_fractional(matrix, rhs)
    denom = math.lcm(*(x.denominator for x in solution))
    denom *= pow(denom, -1, p)
    assert denom % p == 1
    # Write out the integral centered coefficients of P=Q(y,scale*X).
    coeff = {(0, 65): denom*scale**65, (0, 1): -denom*scale}
    for (i, a), x in zip(cols, solution):
        for j in range(i+1):
            key = (j+1, a)
            coeff[key] = coeff.get(key, 0) + denom*x*math.comb(i, j)*scale**a
    assert all(F(x).denominator == 1 for x in coeff.values())
    assert max(i for i, a in coeff) <= n
    raw_jets = powers(1, order, 65)
    for r, j in rows:
        total = sum(x*sum((-1)**(i-v)*math.comb(i, v)*jet(raw_jets, r, j, v, a)
                          for v in range(min(r, i)+1)) for (i, a), x in coeff.items())
        assert total == 0
    height = max(abs(int(x)) for x in coeff.values())
    return f"global lift p=5 n=4: all 12 rational jets zero; D%5=1; centered H(P) bits={height.bit_length()}"


def reduced_rows(matrix, prime):
    cols = len(matrix[0])
    pivots = []
    for c in range(cols):
        k = len(pivots)
        pivot = next((i for i in range(k, len(matrix)) if matrix[i][c]), None)
        if pivot is None:
            continue
        matrix[k], matrix[pivot] = matrix[pivot], matrix[k]
        inverse = pow(matrix[k][c], -1, prime)
        row = matrix[k] = [x*inverse % prime for x in matrix[k]]
        for i, old in enumerate(matrix):
            if i != k and old[c]:
                factor = old[c]
                matrix[i] = [(x-factor*y) % prime for x, y in zip(old, row)]
        pivots.append(c)
    return pivots


def height_check(pk):
    # exp(7/10) < 1007/500, by a geometric bound on the Taylor tail.
    t = F(7, 10)
    assert sum(t**i/math.factorial(i) for i in range(9)) + t**9/math.factorial(9)/(1-t/10) < F(1007,500)
    n, scale = pk-1, pk**2
    max_height = F(1007,500)**n
    max_degree = 0
    while scale**(max_degree+1) <= max_height:
        max_degree += 1
    order, prime = 19*n//12, 1009
    jets = powers(scale, order, max_degree, prime)
    indices = [(i, a) for a in range(max_degree+1) for i in range(n+1)]
    matrix = [[sum((-1)**(i-v)*math.comb(i, v)*jet(jets, r, j, v, a)
                   for v in range(min(i, r)+1)) % prime for i, a in indices]
              for j in range(2) for r in range(order)]
    pivots = reduced_rows(matrix, prime)
    nullity = len(indices)-len(pivots)
    if nullity:
        assert nullity == 1 and max_degree == 2 and len(indices)-1 not in pivots
        generator = [0]*len(indices)
        generator[-1] = 1
        for j, c in enumerate(pivots):
            generator[c] = -matrix[j][-1] % prime
        bound = int(max_height / scale**max_degree)
        assert 2*bound < prime
        # A reducing scalar is its final top-degree coefficient; enumerate
        # all signed lifts permitted by the actual height bound.
        for a in range(1, bound+1):
            residues = [(a*x) % prime for x in generator[-n-1:]]
            assert any(min(x, prime-x) > bound for x in residues)
        # A zero residue for the whole top row makes that integer row zero.
        # A degree-one solution vanishes because both jets vanish past n.
    return f"p^k={pk} n={n} effective X-degree<={max_degree} rank-mod-1009={len(pivots)}/{len(indices)} no nonzero short scaled form"


def sparse_seed():
    factors = [((0,3,7),(12,16)), ((0,2,3),(11,12)),
               ((0,6,11),(14,21)), ((0,1,6),(11,14))]
    coeff = {(0, 0): 1}
    for plus, minus in factors:
        assert len(plus)-len(minus) == 1 and sum(plus)-sum(minus) == -18
        grown = coeff.copy()
        for (i, a), weight in coeff.items():
            for exponents, sign in ((plus, 1), (minus, -1)):
                for e in exponents:
                    key = i+1, a+e
                    grown[key] = grown.get(key, 0) + sign*weight
        coeff = {key: x for key, x in grown.items() if x}
    assert max(i for i, a in coeff) == 4
    assert max(a for i, a in coeff) == 63
    assert max(map(abs, coeff.values())) == 15
    assert sum(F(14,5)**i/math.factorial(i) for i in range(7)) > 15
    assert {a:x for (i,a),x in coeff.items() if i == 0} == {0:1}
    raw_jets = powers(1, 9, 64)
    for shift in (0, 1):
        exact_orders = []
        for degree_derivative in (0, 1):
            terms = [sum(x*sum((-1)**(i-v)*math.comb(i,v)*
                         jet(raw_jets, r, degree_derivative, v, a+shift)
                         for v in range(min(r,i)+1)) for (i,a),x in coeff.items())
                     for r in range(9)]
            exact_orders.append(next(i for i,x in enumerate(terms) if x))
        assert exact_orders == [8,6]
    return "raw n=4 H=15 M=6: endpoints 1 and X, Taylor orders (8,6); both pass exact height"


def field_mul(x, y, prime, nonsquare):
    return ((x[0]*y[0]+nonsquare*x[1]*y[1]) % prime,
            (x[0]*y[1]+x[1]*y[0]) % prime)


def field_pow(x, degree, prime, nonsquare):
    result = (1, 0)
    while degree:
        if degree % 2:
            result = field_mul(result, x, prime, nonsquare)
        x = field_mul(x, x, prime, nonsquare)
        degree //= 2
    return result


def trace_check(prime):
    nonsquare = next(x for x in range(2, prime) if pow(x,(prime-1)//2,prime) == prime-1)
    roots, orbits = [], set()
    for a in range(prime):
        for b in range(prime):
            t = a, b
            conjugate = field_pow(t, prime, prime, nonsquare)
            assert conjugate == (a, -b % prime)
            orbits.add(min(t,conjugate))
            if field_pow(t, 2, prime, nonsquare) == (2,0):
                roots.append(t)
                for j in range(66):
                    u = 2**(j//2) if j % 2 == 0 else 0
                    v = 0 if j % 2 == 0 else 2**(j//2)
                    assert field_pow(t,j,prime,nonsquare)[0] == (u+v*a) % prime
            if prime == 5:
                cube = field_pow(t,3,prime,nonsquare)
                assert ((cube[0]+a+1) % prime, (cube[1]+b) % prime) != (0,0)
                assert field_pow(t,64,prime,nonsquare) != (2,0)
    assert len(orbits) == (prime**2+prime)//2 and len(roots) == 2
    # Consecutive convergents (q,b) of sqrt(2), determinant -1.
    q0,b0,q1,b1 = 70,99,169,239
    det = q0*b1-q1*b0
    assert abs(det) == 1
    for a,_ in roots:
        s = (b1-q1*a)*det % prime
        t = (q0*a-b0)*det % prime
        assert (s*q0+t*q1) % prime == 1 and (s*b0+t*b1) % prime == a
    return f"raw trace p={prime}: {len(orbits)} orbits; synthetic quadratic root-congruences pass"


def log_interval(x):
    z = (x-1)/(x+1)
    count = 64
    low = 2*sum(z**(2*j+1)/(2*j+1) for j in range(count))
    high = low+2*z**(2*count+1)/((2*count+1)*(1-z*z))
    return low, high


def cost_check():
    l = F(19,12)
    a_lo = F(2828427124746190,10**15)
    a_hi = a_lo + F(1,10**15)
    assert a_lo*a_lo < 8 < a_hi*a_hi
    a0 = log_interval(3+a_lo)[0]
    a1 = log_interval(3+a_hi)[1]
    l20,l21 = log_interval(F(2))
    l30,l31 = log_interval(F(3))
    c0 = F(1,3)+(l-F(1,2))*l30-l*l*l21/2
    c1 = F(1,3)+(l-F(1,2))*l31-l*l*l20/2
    hs = sum(F(1,i) for i in range(1,32))
    assert F(6853747,10**7) < (2*l*l*hs+c0)/(32-l)
    assert (2*l*l*hs+c1)/(32-l) < F(6853748,10**7)
    assert (l*a0-2*l21)/2 > F(7023609,10**7)
    assert 2*a1/3 < 2*l20
    upper_discs = []
    for degree in range(1,31):
        hs = sum(F(1,i) for i in range(1,degree+1))
        A0, A1 = 2*hs+(a0-l21)/2, 2*hs+(a1-l20)/2
        B0, B1 = (degree+1)*a0/2+l20-l31, (degree+1)*a1/2+l21-l30
        D0, D1 = -(degree+1)*l21-F(1,3)+l30/2, -(degree+1)*l20-F(1,3)+l31/2
        assert A0 > 0 and B0 > 0 and D1 < 0
        upper_discs.append(B1*B1+4*A0*D1)
    assert max(upper_discs) == upper_discs[-1] < F(-810,1000)
    assert F(-812,1000) < B0*B0+4*A1*D0
    for j in range(1,10):
        order = 2*3**(j-1)
        modulus = 3**j
        assert pow(5,order,modulus) == 1 and pow(5,order//2,modulus) != 1
        assert j == 1 or pow(5,order//3,modulus) != 1
    return "s=31: 0.6853747<c<0.6853748<0.7<0.7023609<L/2; all 30 lower discriminants negative"


def single_contact_check(k):
    n = (5**k-1)//2
    order = 19*n//12
    rows = powers(5**(2*k), order, 1, 5)
    for r in range(order):
        a,i = divmod(r,n)
        assert a < 2 and jet(rows,r,0,i,a) % 5
        assert all(jet(rows,v,0,i,a) % 5 == 0 for v in range(r))
    return f"one-contact p=5 k={k} n={n} M={order}: degree-one pivot minor a unit"


def n_two_seeds():
    w31 = {0:1,5:-3,10:1,15:-3,20:2,30:1}
    r31 = {1:-3,5:2,15:3,23:-1,29:-1}
    w65 = {0:-2,64:1}
    r65 = {1:-1,19:2,37:-1}
    bounds = [sum(F((-1)**j,(2*j+1)**2) for j in range(k)) for k in (64,65)]
    for w, rr, degree, bound in ((w31,r31,31,(F(-91,100),F(-90,100))),
                                 (w65,r65,65,(F(-2),F(-199,100)))):
        coeff = {(i,a): fac*x for i,fac in enumerate((1,2,1)) for a,x in w.items()}
        for a,x in rr.items():
            coeff[1,a] = coeff.get((1,a),0)+x
        assert max(a for i,a in coeff) <= degree
        assert max(map(abs,coeff.values())) == 4 < sum(F(7,5)**j/math.factorial(j) for j in range(8))
        jets = powers(1,3,degree)
        for r in range(3):
            assert sum(x*sum((-1)**(i-v)*math.comb(i,v)*jet(jets,r,0,v,a)
                             for v in range(min(i,r)+1)) for (i,a),x in coeff.items()) == 0
        lo = sum(x*bounds[x<0]**a for a,x in w.items())
        hi = sum(x*bounds[x>0]**a for a,x in w.items())
        assert bound[0] < lo <= hi < bound[1]
    row_data = [
        ([5,15,20],[0,10,30],[],[]),
        ([0,1,2,5,6,7,8,9,10],[12],[11],[]),
        ([2,3,4,5],[7,10,11,12],[29],[31]),
    ]
    optimal = {(i,a): c for i, datasets in enumerate(row_data)
               for c,indices in zip((2,1,-1,-2),datasets) for a in indices}
    for a in range(32):
        assert (optimal.get((0,a),0)-w31.get(a,0)) % 5 == 0
    assert optimal[0,5] == max(map(abs,optimal.values())) == 2
    assert 3 < sum(x*bounds[0]**a for (i,a),x in optimal.items() if not i)
    assert sum(x*bounds[1]**a for (i,a),x in optimal.items() if not i) < 4
    jets = powers(1,3,31)
    for r in range(3):
        assert sum(x*sum((-1)**(i-v)*math.comb(i,v)*jet(jets,r,0,v,a)
                         for v in range(min(i,r)+1)) for (i,a),x in optimal.items()) == 0
    return "raw n=2 M=3: degree-31 prescribed cubic power optimal H=2; X^64-2 H=4; signed intervals pass"



def trinomial_seed(j):
    t = 3**(j-1)
    w = {0, t, 2*t}
    b = {t-17, t-18, t-19}
    assert t >= 27 and w.isdisjoint(b)
    rows = (w, w | b, b)
    assert max(max(row) for row in rows) == 2*t
    assert len(w) == len(b) == 3 and sum(w)-sum(b) == 54
    jets = powers(1,3,2*t)
    for r in range(3):
        total = sum((-1)**(i-v)*math.comb(i,v)*jet(jets,r,0,v,a)
                    for i,row in enumerate(rows) for a in row
                    for v in range(min(i,r)+1))
        assert total == 0
    return f"raw trinomial j={j} degree={2*t} n=2 M=3: exact endpoint, optimal H=1"


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--check", action="store_true")
    args = parser.parse_args()
    lines = [minor_check(p,k,n) for p,k,n in
             [(5,1,4),(5,2,24),(5,2,30),(5,3,124),(7,1,11),(13,1,44),(67,1,66)]]
    lines.extend(single_contact_check(k) for k in range(1,4))
    lines.extend([global_lift(), n_two_seeds(), sparse_seed(), cost_check()])
    lines.extend(trinomial_seed(j) for j in (4,5,6))
    lines.extend(trace_check(p) for p in (5,7,11))
    lines.extend(height_check(pk) for pk in (5,7,11,13,17,19,23,25,29))
    output = "\n".join(lines) + "\n"
    if args.check and Path(__file__).with_name("output.txt").read_text() != output:
        raise SystemExit("recorded certificate differs")
    print(output, end="")


if __name__ == "__main__":
    main()
