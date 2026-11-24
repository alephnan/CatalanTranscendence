"""Exact checks of clearing denominators, endpoint rank and a finite witness."""
from fractions import Fraction as Q
from math import comb, factorial, gcd, isqrt, lcm, prod
from itertools import combinations
from pathlib import Path
import sys

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[3]))
from shared.catalan import enclosure


def assert_equal(x, y):
    if x != y:
        raise AssertionError((x, y))


def multiply(a, b):
    return [sum(a[j] * b[k-j] for j in range(k+1)) for k in range(len(a))]


def euler_coefficients(last):
    moments = [sum(Q((-1)**j*comb(k, j), (2*j+1)**2) for j in range(k+1))
               for k in range(last+1)]
    coefficients = [moments[0]] + [moments[k]-moments[k-1] for k in range(1, last+1)]
    direct = [Q(1)] + [sum(Q((-1)**j*comb(k-1, j-1), (2*j+1)**2)
                            for j in range(1, k+1)) for k in range(1, last+1)]
    assert_equal(coefficients, direct)
    return coefficients


def powers(coefficients, s):
    data = [[Q(1)]+[Q(0)]*(len(coefficients)-1)]
    for _ in range(s):
        data.append(multiply(data[-1], coefficients))
    return data


def denominator(s, k):
    return prod(lcm(*range(1, (2*k+s)//i+1, 2))**2 for i in range(1, s+1))


def reduce_mod(q, p):
    return q.numerator * pow(q.denominator, -1, p) % p


def rank_mod(rows, p):
    mat = [[reduce_mod(entry, p) for entry in row] for row in rows]
    pivot = 0
    for j in range(len(mat[0])):
        i = next((k for k in range(pivot, len(mat)) if mat[k][j]), None)
        if i is None:
            continue
        mat[pivot], mat[i] = mat[i], mat[pivot]
        row = mat[pivot]
        inverse = pow(row[j], -1, p)
        for k in range(pivot+1, len(mat)):
            multiplier = mat[k][j] * inverse % p
            if multiplier:
                mat[k] = [(x - multiplier*y) % p for x,y in zip(mat[k], row)]
        pivot += 1
        if pivot == len(mat):
            break
    return pivot


def det(matrix):
    rows = [row.copy() for row in matrix]
    value = Q(1)
    for j in range(len(rows)):
        p = next((i for i in range(j,len(rows)) if rows[i][j]),None)
        if p is None:
            return Q(0)
        if p != j:
            rows[p],rows[j] = rows[j],rows[p]
            value = -value
        pivot = rows[j][j]
        value *= pivot
        for i in range(j+1,len(rows)):
            r = rows[i][j]/pivot
            for k in range(j+1,len(rows)):
                rows[i][k] -= r*rows[j][k]
    return value


def check_minor_band(data):
    checked = 0
    for n,s,m in ((7,5,12),(10,7,17),(15,6,29)):
        for p in range(max(2*m//s+2,isqrt(2*m+1)+1),2*n+1):
            if any(p%j == 0 for j in range(2,isqrt(p)+1)):
                continue
            ell = (p-1)//2
            cols = [divmod(r,ell) for r in range(m)]
            rows = [[p**(2*(k//ell))*data[a][k-i] if k>=i else Q(0)
                     for a,i in cols] for k in range(m)]
            assert_equal(rank_mod(rows,p),m)
            for k in range(m):
                for i in range(min(k,n)+1):
                    for a in range(s+1):
                        if (p**(2*(k//ell))*data[a][k-i]).denominator %p == 0:
                            raise AssertionError((n,s,m,k,i,a,p))
            checked += 1
    print(f"Entire graded pencil integral and selected block minor a unit in {checked} index/prime cases.")

    n,s,m = 3,2,5
    cols = [(a,j) for a in range(s+1) for j in range(n+1)]
    mat = [[data[a][k-j] if k>=j else Q(0) for a,j in cols] for k in range(m)]
    minors = [det([[row[j] for j in sub] for row in mat]) for sub in combinations(range(len(cols)),m)]
    common = lcm(*(q.denominator for q in minors))
    content = gcd(*(int(q*common) for q in minors))
    small = minors[0]  # first n+1 monomial columns and one f column
    assert_equal(gcd(common,content),1)
    assert_equal(small.numerator%content,0)
    if not abs(small*common/content)>=Q(common,small.denominator):
        raise AssertionError("primitive minor")
    print(f"All {len(minors)} maximal minors at (n,s,M)=(3,2,5): lcm={common}, content={content}.")


def check_two_places():
    last=96
    e=euler_coefficients(last)
    f=[a/2**i for i,a in enumerate(e)]
    beta=[Q(4**r,(2*r+1)*comb(2*r,r)) for r in range(last+1)]
    def compose(values):
        return [sum(values[r]*comb(r,k-r)*(-1)**(k-r)*2**(2*r-k)
                    for r in range((k+1)//2,k+1)) for k in range(last+1)]
    terms=compose([b/(2*r+1) for r,b in enumerate(beta)])
    assert_equal(f,[terms[k]-(terms[k-1]/2 if k else 0) for k in range(last+1)])

    # Compare endpoint Taylor coefficients after translating the finite Euler
    # sum with the independent local radical/arcsine series at a finite eta.
    eta=sum(b/(2*j+1) for j,b in enumerate(beta))/2
    radical=[(-1)**r*Q(comb(2*(r//2),r//2),4**(r//2)) for r in range(17)]
    integ=[Q(0) for _ in radical]
    integ[0]=eta
    for m in range(2,17,2):
        integ[m]=sum(Q(comb(2*i,i),4**i*(2*i+1)) for i in range(m//2))/(2*m)
    local=multiply(radical,integ)
    for j,expected in enumerate(local):
        actual=sum(comb(r,j)*f[r] for r in range(j,last+1))
        delta=actual-expected
        if delta.denominator % 2 == 0 or delta.numerator % 2**60:
            raise AssertionError((j,delta))
    print("Real formal connection through order 96; dyadic translated jets 0..16 agree modulo 2^60.")


def main():
    kmax, smax = 32, 8
    e = euler_coefficients(kmax)
    data = powers([v/2**j for j,v in enumerate(e)], smax)
    for s in range(1, smax+1):
        for k in range(kmax+1):
            ds = denominator(s, k)
            if any((ds*data[a][j]).denominator.bit_count()!=1 for a in range(s+1) for j in range(k+1)):
                raise AssertionError((s, k))
    print(f"Clearing denominators checked on 1 <= s <= {smax}, 0 <= k <= {kmax}.")

    for n, s, m in [(3, 3, 8), (4, 5, 12), (6, 4, 15), (8, 6, 24)]:
        columns = [(a,j) for a in range(s+1) for j in range(n+1)]
        rows = [[sum((-1)**(j-i)*comb(j,i)*data[a][k-i] for i in range(min(j,k)+1))
                 for a,j in columns] for k in range(m)]
        ends = [[int(b==a and j==0) for a,j in columns] for b in range(s+1)]
        for p in (101, 1009):
            taylor_rank, full_rank = rank_mod(rows, p), rank_mod(rows+ends, p)
            assert_equal((taylor_rank, full_rank), (m, m+s+1))
            print(f"n={n} s={s} M={m} p={p}: ranks {taylor_rank}, {full_rank}")

    check_minor_band(data)
    check_two_places()

    # P(X) = product_{i=0}^7 (1-X^(2^i)), in ascending coefficient order.
    p = [(-1)**j.bit_count() for j in range(256)]
    for j in range(9):
        derivative_coeff = sum(c*comb(e,j) for e,c in enumerate(p) if e>=j)
        if j < 8:
            assert_equal(derivative_coeff, 0)
        else:
            assert_equal(derivative_coeff, 2**28)
    assert_equal(e[1], Q(-1,9))
    # Enclose the product with fixed-size integer outward rounding.
    lower, upper = enclosure(128)
    scale = 2**96
    a, b = int(lower*scale), -((-upper*scale)//1)
    left = right = scale
    for _ in range(8):
        left, right = left*(scale-b)//scale, -((-right*(scale-a))//scale)
        a, b = a*a//scale, -((-b*b)//scale)
    if not 0 < left <= right:
        raise AssertionError((left, right))
    print(f"Finite primitive witness degree=255 height=1 length=256 Taylor_order=8")
    print(f"{left}/2^96 <= P(G) <= {right}/2^96")

    # H_s <= 1+log(s)<18 follows at s=10^7 from 10^7<exp(17).
    if not sum(Q(17**j,factorial(j)) for j in range(75)) > 10**7:
        raise AssertionError("log(s) upper bound")
    if not sum(Q(5**j,factorial(j)) for j in range(20)) > 114:
        raise AssertionError("log(114) upper bound")
    if not Q(2*18*16+4,10**7-3)<Q(1,12000):
        raise AssertionError("coefficient height exponent")
    # exp(3/2)<16/3: remaining term ratios are at most 1/4 after order 5.
    partial=sum(Q(3,2)**j/factorial(j) for j in range(6))
    if not partial + Q(3,2)**6/factorial(6)*Q(4,3) < Q(16,3):
        raise AssertionError("real decay margin")
    if not Q(3,2) > 2*(1+6840)*Q(1,12000):
        raise AssertionError("explicit first-derivative margin")
    print("Quadratic double-root rate holds with s=10^7, lambda=4, h=1/12000.")
    for d in range(2,9):
        for s in range(1,105):
            r = s//d
            assert_equal(sum(min(d,s-d*a+1) for a in range(r+1)),s+1)
    print("Endpoint direction counts checked for 2 <= d <= 8, 1 <= s <= 104.")


if __name__ == "__main__":
    main()
