"""Check replay.py --details independently of its path and basis reduction."""
from fractions import Fraction
import json
from math import factorial, isqrt, prod
import sys


def term(j, k):
    return Fraction((-16)**j*(-1)**k*factorial(j)**2*factorial(2*j),
                    prod(range(2*k+1, 2*k+4*j+2, 2))**2)


def endpoint(n):
    # Vertical first, then horizontal, instead of diagonal increments.
    return sum(term(j, 0)*Fraction(40*j*j+56*j+19, 2*(4*j+3)**2)
               for j in range(n)) + sum(term(n, k) for k in range(n))


def determinant(matrix):
    a = [row[:] for row in matrix]
    prev = sign = 1
    for j in range(len(a)-1):
        if not a[j][j]:
            p = next(i for i in range(j+1, len(a)) if a[i][j])
            a[p], a[j] = a[j], a[p]
            sign *= -1
        pivot = a[j][j]
        for i in range(j+1, len(a)):
            for k in range(j+1, len(a)):
                a[i][k], rem = divmod(pivot*a[i][k]-a[i][j]*a[j][k], prev)
                assert not rem
        prev = pivot
    return sign*a[-1][-1]


def check(obj, case):
    d, h, n = case
    q = h+1
    assert (obj['d'], obj['h'], obj['N'], obj['q']) == (d, h, n, q)
    basis, vec = obj['basis'], obj['a']
    assert len(basis) == d+1
    assert all(len(v) == d+1 and all(type(x) is int for x in v)
               for v in basis+[vec])
    assert abs(determinant(basis)) == 1
    x = endpoint(n)
    cap = term(h, h)*(h+1)**4/(term(n, n)*(n+1)**4)
    eps = term(h, h)*(h+1)**3
    T = 1
    while 2*T <= cap:
        T *= 2
    assert sum(abs(v[0]) for v in basis)*(q//2) <= T and abs(vec[0]) <= T
    for i in range(1, d+1):
        assert 2*sum(abs(v[0]*x**i-v[i]) for v in basis)*(q//2) <= eps
        assert 2*abs(vec[0]*x**i-vec[i]) <= eps
    assert all((ai-int(i == d)) % q == 0 for i, ai in enumerate(vec))


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError('run with assertions enabled')
    cases = [(n, n, 2*n*n) for n in range(2, 11)]
    cases += [(2, h, (5*h+isqrt(5*h*h))//2+1) for h in (8, 16, 32, 64)]
    for line, case in zip(sys.stdin, cases, strict=True):
        check(json.loads(line), case)
    print("Alternative path and determinant checks passed for all 13 cases.")
