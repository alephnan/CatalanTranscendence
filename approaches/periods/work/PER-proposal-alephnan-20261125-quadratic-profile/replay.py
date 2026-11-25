"""Exact checks for the cut integral, the two height budgets and finite lifts."""

from fractions import Fraction as Q
from functools import cache
from math import comb, factorial, gcd, isqrt
import json
from pathlib import Path
import runpy
import sys

HERE = Path(__file__).resolve().parent
PREVIOUS = HERE.parent / "PER-proposal-alephnan-20261124-endpoint-characters"
# The previous submission's centered-series and interval helpers are reused.
previous = runpy.run_path(str(PREVIOUS / "replay_witnesses_12.py"))


def jacobi(n, k):
    scale = comb(2*n + 2*k, k)
    return [Q((-1)**(k+j) * comb(k, j) * comb(2*n + k+j, j), scale)
            for j in range(k+1)]


def moment(n, power):
    return Q(factorial(power)*factorial(2*n), factorial(power + 2*n + 1))


def check_jacobi():
    polynomials = moments = 0
    for n in (1, 2, 5, 12, 25):
        for k in range(11):
            p = jacobi(n, k)
            assert p[-1] == 1
            for j in range(k):
                assert sum(a*moment(n, i+j) for i, a in enumerate(p)) == 0
                moments += 1
            norm = sum(a*b*moment(n, i+j)
                       for i, a in enumerate(p) for j, b in enumerate(p))
            assert norm == Q(1, (2*n+2*k+1)*comb(2*n+2*k, k)**2)
            polynomials += 1
    return polynomials, moments


def det_and_pivots(rows):
    matrix = [list(row) for row in rows]
    determinant = Q(1)
    indices = []
    for col in range(len(matrix[0])):
        row = len(indices)
        pivot = next((i for i in range(row, len(matrix)) if matrix[i][col]), None)
        if pivot is None:
            continue
        if pivot != row:
            matrix[row], matrix[pivot] = matrix[pivot], matrix[row]
            determinant = -determinant
        lead = matrix[row][col]
        determinant *= lead
        for i in range(row+1, len(matrix)):
            factor = matrix[i][col] / lead
            matrix[i] = [x-factor*y for x,y in zip(matrix[i], matrix[row])]
        indices.append(col)
        if len(indices) == len(matrix):
            break
    assert len(indices) == len(matrix)
    return determinant, indices


def check_row_transform():
    count = 0
    for n, degree, b in ((3, 4, 1), (4, 5, 2), (5, 5, 1), (6, 6, 2), (9, 4, 1)):
        order = 8*n//5
        powers = [[Q(1)] + [Q(0)]*(order-1)]
        f = previous["branch"](order)
        for _ in range(degree):
            powers.append(previous["multiply_series"](powers[-1], f))
        old = []
        for derivative in range(b):
            for t in range(order):
                row = []
                for i in range(n+1):
                    for a in range(degree+1):
                        if a < derivative:
                            row.append(Q(0))
                            continue
                        value = sum((-1)**(i-j)*comb(i, j)*powers[a-derivative][t-j]
                                    for j in range(min(i, t)+1))
                        row.append(comb(a, derivative)*value)
                old.append(row)
        det, cols = det_and_pivots(old)
        selected = [[row[j] for j in cols] for row in old]
        new = []
        for derivative in range(b):
            block = selected[derivative*order:(derivative+1)*order]
            for j in range(n+1):
                new.append([sum(comb(t, j)*block[t][col] for t in range(j, order))
                            for col in range(b*order)])
            for k in range(order-n-1):
                p = jacobi(n, k)
                new.append([sum(coeff*block[n+1+j][col] for j, coeff in enumerate(p))
                            for col in range(b*order)])
        assert det_and_pivots(new)[0] == det
        count += 1
    return count


def atanh_log(x):
    z = (x-1)/(x+1)
    assert abs(z) <= Q(1, 3)
    power = z
    total = Q(0)
    for k in range(30):
        total += 2*power/(2*k+1)
        power *= z*z
    error = 2*abs(power)/((61)*(1-z*z))
    return total-error, total+error


@cache
def log_bounds(x):
    x = Q(x)
    if x < 1:
        a,b = log_bounds(1/x)
        return -b,-a
    k = x.numerator.bit_length() - x.denominator.bit_length()
    a,b = atanh_log(x/(1 << k))
    c,d = atanh_log(Q(2))
    return a+k*c, b+k*d


def log_sum(terms):
    lo = hi = Q(0)
    for coefficient, x in terms:
        a,b = log_bounds(x)
        pair = (coefficient*a, coefficient*b)
        lo += min(pair)
        hi += max(pair)
    return lo, hi


def check_margins():
    l = Q(8, 5)
    combined = [(l-1,2),(-l,l),(l-1,l-1),(-l*l,2*l),
                ((l-1)**2/2,l-1),((l+1)**2/2,l+1)]
    lo,hi = log_sum(combined)
    assert Q(-48260,100000) < lo <= hi < Q(-48259,100000)
    for b,s,h_lo,h_hi in ((1,28,7162,7163),(2,61,7129,7130)):
        harmonic = sum(Q(1,i+j-1) for i in range(1,b+1)
                       for j in range(1,s+2-b))
        arithmetic = 2*l*l*harmonic
        rank = s+1-b*l
        assert Q(h_lo,10000) < (arithmetic+b*lo)/rank
        assert (arithmetic+b*hi)/rank < Q(h_hi,10000) < Q(43,60)
    den = 1 << 100
    root = isqrt(8*den**2)
    real_lo = l*log_bounds(3+Q(root,den))[0]/2 - log_bounds(2)[1]
    real_hi = l*log_bounds(3+Q(root+1,den))[1]/2 - log_bounds(2)[0]
    assert Q(43,60) < Q(7170,10000) < real_lo <= real_hi < Q(7171,10000)


def cubic_power(power):
    row = [1]
    for _ in range(power):
        new = [0]*(len(row)+3)
        for i,x in enumerate(row):
            for k in (0,1,3):
                new[i+k] += x
        row = new
    return row


def reduce_polynomial(row, p):
    result = [x%p for x in row]
    while result and not result[-1]:
        result.pop()
    return result


def squarefree_mod_prime(poly, p):
    left = reduce_polynomial(poly, p)
    if len(left) != len(poly):
        return False
    right = reduce_polynomial([i*x for i,x in enumerate(poly)][1:], p)
    while right:
        while len(left) >= len(right):
            c = left[-1]*pow(right[-1], -1, p)
            shift = len(left)-len(right)
            for j,x in enumerate(right):
                left[j+shift] -= c*x
            left = reduce_polynomial(left, p)
        left,right = right,left
    return len(left) == 1


def check_witnesses():
    data = json.loads((HERE/"witnesses.json").read_text(encoding="utf-8"))
    first = data["n2"]
    w,b = first["W"], first["B"]
    n2 = [w, [x+y for x,y in zip(w,b)], b]
    archived = json.loads((PREVIOUS/"witnesses-12.json").read_text(encoding="utf-8"))
    a12,b12 = archived["cubic"]["A"],data["n12_second"]
    n12 = previous["multiply_forms"](a12,b12)
    assert reduce_polynomial(a12[0],5) == reduce_polynomial(cubic_power(5),5)
    assert reduce_polynomial(b12[0],5) == reduce_polynomial(cubic_power(4),5)
    assert [int((t**3+t+1)%5) for t in range(5)] == [1,3,1,1,4]
    germ = previous["branch"](22)
    def order(form):
        return next(i for i,x in enumerate(previous["evaluate"](form,germ)) if x)
    assert order(a12) == order(b12) == 10
    bounds = previous["enclosure"](64)
    lines = []
    for n, form, contact, height, wh, length, low, high in (
        (2,n2,3,2,2,35,Q(-479,100),Q(-478,100)),
        (12,n12,20,1733,830,7299,Q(-115,10**9),Q(-114,10**9)),
    ):
        w = form[0].copy()
        while not w[-1]:
            w.pop()
        assert len(form) == n+1 and all(len(row) <= 29 for row in form)
        assert order(form) == contact and contact >= n*8//5
        assert max(abs(x) for row in form for x in row) == height
        assert log_bounds(height)[1] < n*Q(43,60)
        assert len(w) == 28 and w[-1] > 0 and gcd(*w) == 1
        assert max(map(abs,w)) == wh and sum(map(abs,w)) == length
        assert reduce_polynomial(w,5) == reduce_polynomial(cubic_power(9),5)
        left,right = previous["polynomial_interval"](w,bounds)
        assert low < left <= right < high
        lines.append(f"n={n} M={8*n//5} order={contact} H(P)={height}; W degree=27 height={wh} length={length}")
        lines.append(f"W ascending: {w}")
        lines.append(f"{low} < W(G) < {high}")
    poly = [[1]]
    for j in (1,2,3):
        q = [0]*(19+j)
        q[0],q[j],q[j+18] = 1,-1,1
        poly = previous["multiply_forms"](poly,[q,[1]+[0]*(len(q)-1)])
    deriv = [[i*x for i,x in enumerate(row)][1:] for row in poly]
    assert order(poly) == 6 and order(deriv) == 4
    assert len(poly[0]) == 61 and squarefree_mod_prime(poly[0],101)
    assert max(abs(x) for row in poly for x in row) == 3
    lines.append("Archived squarefree degree-60 endpoint: orders (6,4), H(P)=3 and squarefree modulo 101.")
    return lines


def replay():
    polynomials,moments = check_jacobi()
    minors = check_row_transform()
    check_margins()
    lines = [f"Jacobi norms: {polynomials}; vanishing lower moments: {moments}.",
             f"Actual Taylor minors before and after centering and Jacobi row operations: {minors}.",
             "c(1,28) in (0.7162,0.7163); c(2,61) in (0.7129,0.7130); L/2 in (0.7170,0.7171)."]
    return "\n".join(lines + check_witnesses()) + "\n"


if __name__ == "__main__":
    result = replay()
    if sys.argv[1:] == ["--check"]:
        assert result == (HERE/"output.txt").read_text(encoding="utf-8")
    elif sys.argv[1:]:
        raise SystemExit("usage: python -B replay.py [--check]")
    print(result, end="")
