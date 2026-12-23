"""Finite checks for Catalan power windows, 23 Dec 2026. Python 3.10+, no packages.
Run python -B replay.py.  The optional positional argument is
a JSONL file produced by #177 replay.py --details, for a provenance check.
All decisions are exact.  The certificate checks do not prove a limiting claim.
"""
from fractions import Fraction as Q
from math import factorial, isqrt, prod
import json
import sys

# (zero-based row in the archived basis, abs(first coordinate), auxiliary prime)
ROWS = {
    8: (1, 375622014048959508402242541083398579500895474880057356005094760844650908846237376913825443361258923004421829482301555350363453950459863350952851212072043, 157),
    9: (7, 496589670271034835672943558798376088172570895494301763028428958144587843652176732324636945713939717807030765148811222745769610943250508581429373810074161817837191930923278485909930625700145278, 197),
    10: (7, 3903930093994557045021345448186203015530820274415408775769820390098301261470677264080342952635003342336691942614932348624175649791133400336639645084470853561832510674080233074894566547706561566358994716671097989105059789589480020019371254, 251)
}


def D(j):
    return 580*j*j + 976*j + 411


def wz(top):
    R, c = [Q(0)], [Q(1,450)]
    for j in range(top):
        R.append(R[-1] + D(j)*c[-1])
        c.append(c[-1] * Q(32*(j+1)**3*(2*j+1), 9*(6*j+7)**2*(6*j+11)**2))
    return R, c


def F(j):
    return Q(16**j * factorial(j)**2 * factorial(2*j),
             prod(range(2*j+1,6*j+2,2))**2)


def modq(t, q):
    return t.numerator * pow(t.denominator, -1, q) % q


def prime(p):
    return p >= 2 and all(p % j for j in range(2,isqrt(p)+1))


def det_mod(A,p):
    A = [[a%p for a in row] for row in A]
    out = 1
    for j in range(len(A)):
        i = next((i for i in range(j,len(A)) if A[i][j]),None)
        if i is None:
            return 0
        if i != j:
            out = -out
            A[i],A[j] = A[j],A[i]
        out = out*A[j][j] % p
        for k in range(j+1,len(A)):
            t = A[k][j]*pow(A[j][j],-1,p) % p
            A[k] = [(a-t*b)%p for a,b in zip(A[k],A[j])]
    return out


def floor_log_ratio(a, b):
    # Both arguments positive. A floor works even for a/b below one.
    t = a.bit_length()-b.bit_length()
    return t-int((a << max(-t, 0)) < (b << max(t, 0)))


def controls(R,c,provenance):
    all_certificates = 0
    for n,(idx,b,p) in ROWS.items():
        N,q = 2*n*n,n+1
        Y = R[N]
        A,D0 = Y.numerator,Y.denominator
        assert D0 % 4 == 2 and A % 2 == 1
        assert prime(p) and 6*N < 5*p and p < 2*N
        assert modq(18*p*p*Y,p) == (-1)**((p-1)//2)*17 % p
        f,g = F(n),F(N)
        assert f == 18*(6*n+5)**2*c[n] and g == 18*(6*N+5)**2*c[N]
        cap = f*q**4/(g*(N+1)**4)
        T = 1 << ((cap.numerator//cap.denominator).bit_length()-1)
        assert T <= cap < 2*T
        B, M = T//q**2, -(-2*q*q//(q**3*f))
        assert B//M**n <= b <= B
        z = [(b*Y**i+Q(1,2))//1 for i in range(n+1)]
        if provenance:
            row = provenance[n]["basis"][idx]
            assert z == (row if row[0]>0 else [-x for x in row])
        assert all(abs(z[i]-b*Y**i)*M < 1 for i in range(n+1))
        # Also check both WZ bounds for the actual real powers.
        assert all(abs(z[i]-b*x**i)*M < 1 for i in range(n+1)
                   for x in (Y+8*g/9,Y+g))
        print("n =", n, "floors of log2(T), log2(B/M^n), log2(B/M^(2n)):",
              T.bit_length()-1, floor_log_ratio(B, M**n), floor_log_ratio(B, M**(2*n)))
        # Each contiguous r-by-r determinant, beginning at any valid shift.
        count = 0
        for r in range(2,n//2+2):
            for s in range(n-2*r+3):
                mat = [[z[s+i+j] for j in range(r)] for i in range(r)]
                assert det_mod(mat,p) != 0
                count += 1
        all_certificates += count
        assert any(det_mod([[z[s+i+j] for j in range(3)] for i in range(3)],2)
                   for s in range(n-3))
        print("n =",n,"L =",n,"b bits =",b.bit_length(),"prime =",p,
              "nonzero contiguous determinants =",count,"max order =",n//2+1)
    assert all_certificates == 61


def margins():
    # Use log(2)/lambda < 2/15, verified without floating point.
    assert 2**15 < Q(729,4)**2
    for rho,d,r,target in [(Q(1),Q(1,3),Q(29,20),Q(667,675)),
                           (Q(29,20),Q(12,25),Q(101,100),Q(15645708,15771875))]:
        assert 3*d <= rho
        a = (rho-d)/(rho-2*d)
        beta = a+4*d/15
        gamma = max(beta*d/(2-rho+d),d*(a+2*d/15))
        assert r*gamma == target < 1
        print("rho, d/n, r, r Gamma:",rho,d,r,target)
    assert (3200-270+1) > 10*270
    assert Q(11,16)<1
    # Lower bound in the last paragraph of the rate check.
    for n in [1000,5000,10000]:
        bound=Q(4*n,25*729)**n*Q((n+1)**2,16*(2*n*n+1)**4)
        print("n =",n,"lower bound for log2(B/M^(2n)):",
              floor_log_ratio(bound.numerator,bound.denominator))


if __name__ == '__main__':
    if not __debug__:
        raise SystemExit("Run without -O.")
    source = None
    if len(sys.argv)>1:
        with open(sys.argv[1],encoding="utf8") as inp:
            source = {o["d"]:o for o in map(json.loads,inp) if o["h"]==o["d"]}
    R,c = wz(200)
    controls(R,c,source)
    margins()
    print("Finite checks passed. No asymptotic claim is inferred from them.")
