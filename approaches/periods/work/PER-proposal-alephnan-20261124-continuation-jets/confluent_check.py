"""Exact finite checks for the confluent Taylor lattice and scalar extremal formula."""

from collections import Counter
from fractions import Fraction as Q
from math import comb, factorial, isqrt
from pathlib import Path
import sys

from matched_check import positive_log_bounds

sys.path.insert(0, str(Path(__file__).resolve().parents[4]))
from shared.catalan import enclosure, polynomial_interval


def germ(order):
    """F(u/(2-u)) through u^(order-1), expanded directly from F."""
    values = [Q(1)]
    for r in range(1, order):
        values.append(sum(Q((-1)**j * comb(r-1, j-1), 2**r * (2*j+1)**2)
                          for j in range(1, r+1)))
    return values


def truncated_powers(f, s):
    powers = [[Q(1)] + [Q(0)]*(len(f)-1)]
    for _ in range(s):
        last = powers[-1]
        powers.append([sum(last[i]*f[r-i] for i in range(r+1))
                       for r in range(len(f))])
    return powers


def valuation(f, p):
    if not f:
        raise ValueError("valuation requires a nonzero rational")
    x, y = abs(f.numerator), f.denominator
    result = 0
    while not x % p:
        result += 1
        x //= p
    while not y % p:
        result -= 1
        y //= p
    return result


def full_minor_grade(matrix, p):
    """Lowest p-valuation of a full-row minor, via integral local pivot operations."""
    rows, cols = len(matrix), len(matrix[0])
    total = 0
    for i in range(rows):
        grade, row, col = min(
            (valuation(matrix[r][c], p), r, c)
            for r in range(i, rows) for c in range(i, cols) if matrix[r][c]
        )
        total += grade
        matrix[i], matrix[row] = matrix[row], matrix[i]
        if col != i:
            for line in matrix:
                line[i], line[col] = line[col], line[i]
        pivot = matrix[i][i]
        for r in range(i+1, rows):
            if matrix[r][i]:
                factor = matrix[r][i]/pivot
                assert valuation(factor, p) >= 0
                for c in range(i, cols):
                    matrix[r][c] -= factor*matrix[i][c]
        # Clearing the rest of this pivot row by column operations leaves the
        # remaining rectangle unchanged, since all entries below the pivot are zero.
    return -total


def verify_grades():
    cases = [
        (5, 3, 0, 5), (5, 3, 1, 5), (5, 3, 2, 5), (6, 4, 2, 5),
        (7, 3, 1, 5), (8, 4, 2, 5), (7, 4, 3, 7), (9, 3, 1, 7),
    ]
    for order, s, k, p in cases:
        ell = (p-1)//2
        assert p > s and p*p > 2*order+1
        powers = truncated_powers(germ(order), s)
        matrix = [
            [comb(a, b)*powers[a-b][r-i] if a >= b and r >= i else Q(0)
             for a in range(s+1) for i in range(order)]
            for b in range(k+1) for r in range(order)
        ]
        expected = 2*sum(max(0, order-(i+j-1)*ell)
                         for i in range(1, k+2) for j in range(1, s-k+1))
        assert full_minor_grade(matrix, p) == expected
    print(f"{len(cases)} enlarged rational Catalan matrices: minimum maximal-minor valuations agree")


def modular_determinant(matrix, p):
    sign, det = 1, 1
    for i in range(len(matrix)):
        row = next(r for r in range(i, len(matrix)) if matrix[r][i] % p)
        if row != i:
            matrix[i], matrix[row] = matrix[row], matrix[i]
            sign *= -1
        pivot = matrix[i][i] % p
        det = det*pivot % p
        inverse = pow(pivot, -1, p)
        for r in range(i+1, len(matrix)):
            factor = matrix[r][i]*inverse % p
            if factor:
                for c in range(i, len(matrix)):
                    matrix[r][c] = (matrix[r][c] - factor*matrix[i][c]) % p
    return sign*det % p


def verify_rank():
    # Choose p above both s and sqrt(2M+1), as required by the proof.
    cases = [(15, 22, 5, 1, 11), (25, 32, 8, 2, 13), (90, 142, 65, 1, 67)]
    for n, order, s, k, p in cases:
        ell = (p-1)//2
        assert p > s and p*p > 2*order+1
        assert order < (s-k+1)*ell and (k+1)*ell < n+1
        f = [x * p*p for x in germ(order)]
        g = [x.numerator * pow(x.denominator, -1, p) % p for x in f]
        assert g[:ell] == [0]*ell and g[ell]
        powers = [[1]+[0]*(order-1)]
        for _ in range(s):
            last = powers[-1]
            powers.append([sum(last[i]*g[r-i] for i in range(r+1)) % p
                           for r in range(order)])
        rows = sorted(((r, b) for b in range(k+1) for r in range(order)),
                      key=lambda rb: rb[0]+rb[1]*ell)
        cols = []
        for w in sorted({r+b*ell for r,b in rows}):
            block = [(r,b) for r,b in rows if r+b*ell == w]
            q = w//ell
            for a in range(q-len(block)+1, q+1):
                i = w-a*ell
                assert 0 <= i <= n and 0 <= a <= s
                cols.append((i,a))
        matrix = [[(comb(a,b)*powers[a-b][r-i]) % p if a >= b and r >= i else 0
                   for i,a in cols] for r,b in rows]
        assert modular_determinant(matrix, p)
        print(f"rank: n={n}, M={order}, s={s}, k={k}, p={p}, selected {(k+1)*order}-minor is a unit")


def toeplitz_determinant(size, mult):
    if not size:
        return 1
    matrix = [[comb(2*mult, mult+i-j) if 0 <= mult+i-j <= 2*mult else 0
               for j in range(size)] for i in range(size)]
    previous = 1
    for i in range(size-1):
        pivot = matrix[i][i]
        assert pivot > 0
        for r in range(i+1, size):
            for c in range(i+1, size):
                value, remainder = divmod(pivot*matrix[r][c]-matrix[r][i]*matrix[i][c],
                                          previous)
                assert remainder == 0
                matrix[r][c] = value
        previous = pivot
    return matrix[-1][-1]


def verify_scalar():
    cases = 0
    for n in range(17):
        for mult in range(n+1):
            size = n-mult+1
            # Gram of the coefficient vectors y^j (1+y)^M. Fixing the first
            # coefficient to one gives minimum squared norm by its Schur complement.
            minimum = Q(toeplitz_determinant(size, mult), toeplitz_determinant(size-1, mult))
            expected = Q(factorial(n-mult)*factorial(n+mult), factorial(n)**2)
            assert minimum == expected
            cases += 1
    print(f"{cases} scalar minimizers checked by an independent Toeplitz Gram determinant, n<=16")


def modular_gcd_degree(left, right, prime):
    """Euclidean algorithm in F_p[X] with ascending coefficient lists."""
    def reduced(polynomial):
        polynomial = [x % prime for x in polynomial]
        while polynomial and not polynomial[-1]:
            polynomial.pop()
        return polynomial

    left, right = reduced(left), reduced(right)
    while right:
        while len(left) >= len(right):
            shift = len(left)-len(right)
            factor = left[-1]*pow(right[-1], -1, prime) % prime
            for i, value in enumerate(right):
                left[shift+i] -= factor*value
            left = reduced(left)
        left, right = right, left
    return len(left)-1


def verify_witness():
    product = {(0,0): 1}
    for j in range(1,4):
        factor = {(1,0): 1, (0,0): 1, (0,j): -1, (0,j+18): 1}
        result = Counter()
        for (i,a), u in product.items():
            for (l,b), v in factor.items():
                result[i+l, a+b] += u*v
        product = {key: value for key,value in result.items() if value}
    w = [product.get((0,a),0) for a in range(61)]
    assert max(abs(v) for v in product.values()) == 3
    assert w[0] == w[-1] == 1 and sum(map(abs,w)) == 23
    assert modular_gcd_degree(w, [a*w[a] for a in range(1,len(w))], 7) == 0
    order = 8
    powers = truncated_powers(germ(order), 60)
    for b, wanted in [(0,6),(1,4)]:
        coefficients = [
            sum(value*comb(a,b)*comb(i,l)*(-1)**(i-l)*powers[a-b][r-l]
                for (i,a), value in product.items() if a >= b
                for l in range(min(i,r)+1))
            for r in range(order)
        ]
        assert next(r for r,v in enumerate(coefficients) if v) == wanted
    lo, hi = polynomial_interval(w, enclosure(32))
    scale = 10**8
    low = (scale*lo).__floor__()
    high = (scale*hi).__ceil__()
    assert 0 < low < high
    print("squarefree witness: n=3, s=65, degrees=(3,60), height(P)=height(W)=3, L1(W)=23")
    print("Taylor orders of P and its X derivative are exactly 6 and 4; gcd(W,W\') has degree 0 mod 7")
    print(f"nonzero W coefficients by ascending (power,value): {[(a,v) for a,v in enumerate(w) if v]}")
    print(f"{low}/10^8 < W(G) < {high}/10^8 (ENC-0001, 32 terms)")


def verify_65():
    s, lam, h = 65, Q(19,12), Q(7,10)
    total = sum(Q(1,i+j-1) for i in (1,2) for j in range(1,s))
    lo2, hi2 = positive_log_bounds(Q(2))
    lo3, hi3 = positive_log_bounds(Q(3))
    # C(lambda)=1/3+(lambda-1/2)log(3)-(lambda^2/2)log(2) for lambda>=2/3.
    arch_lo = Q(1,3) + (lam-Q(1,2))*lo3 - lam*lam*hi2/2
    arch_hi = Q(1,3) + (lam-Q(1,2))*hi3 - lam*lam*lo2/2
    cost_lo = (2*lam*lam*total + 2*arch_lo)/(s+1-2*lam)
    cost_hi = (2*lam*lam*total + 2*arch_hi)/(s+1-2*lam)
    scale = 10**14
    sq = isqrt(8*scale**2)
    assert sq**2 < 8*scale**2 < (sq+1)**2
    lower, _ = positive_log_bounds(3+Q(sq,scale))
    _, upper = positive_log_bounds(3+Q(sq+1,scale))
    Lhalf_lo, Lhalf_hi = (lam*lower-2*hi2)/2, (lam*upper-2*lo2)/2
    assert Q(699361,10**6) < cost_lo <= cost_hi < Q(699362,10**6) < h
    assert h < Q(702360,10**6) < Lhalf_lo <= Lhalf_hi < Q(702361,10**6)
    print("s=65, k=1, lambda=19/12, h=7/10: 0.699361<cost<0.699362<h<0.702360<L/2<0.702361")


if __name__ == "__main__":
    verify_grades()
    verify_rank()
    verify_scalar()
    verify_65()
    verify_witness()
