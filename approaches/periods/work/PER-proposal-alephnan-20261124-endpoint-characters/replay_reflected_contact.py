"""Exact reflected-contact checks using integer polynomials and rational Taylor series."""

from fractions import Fraction
from math import comb, gcd, lcm, prod


def plus(first, second, scale=1):
    result = first.copy()
    for key, value in second.items():
        result[key] = result.get(key,0) + scale*value
    return {key:value for key,value in result.items() if value}


def multiply(first, second):
    result = {}
    for (i,a),v in first.items():
        for (j,b),w in second.items():
            key = i+j, a+b
            result[key] = result.get(key,0) + v*w
    return {key:value for key,value in result.items() if value}


def factor(k, sign):
    return {(i,0):comb(k,i)*sign**i for i in range(k+1)}


def jets(P, order, reflected):
    series = [Fraction(0 if reflected else 1)]
    for j in range(1,order+1):
        # reflected zF(z) uses denominator (2r-1)^2 instead of (2r+1)^2.
        series.append(sum(Fraction((-1)**(r-reflected)*comb(j-1,r-1),
                                   2**j*(2*r+1-2*reflected)**2)
                          for r in range(1,j+1)))
    degree = max(a for _,a in P)
    powers = [[1]+[0]*order]
    for _ in range(degree):
        prev = powers[-1]
        powers.append([sum(prev[h]*series[k-h] for h in range(k+1))
                       for k in range(order+1)])
    values = [Fraction(0)]*(order+1)
    for (i,a),coeff in P.items():
        for j in range(order+1):
            values[j] += coeff*sum(comb(i,h)*(-1)**(h if reflected else i-h)
                                   * powers[a][j-h] for h in range(min(i,j)+1))
    return values


def prime_unit_form(p, k, m, M):
    ell = (p+1)//2
    a = min(m,k//ell)
    b = k-a*ell
    den = lcm(*range(1,2*ell-1,2))**2
    assert gcd(den,p)==1
    raw = multiply({(0,1):den},factor(ell-1,1))
    for h in range(1,ell):
        term = multiply(factor(h,-1),factor(ell-1-h,1))
        raw = plus(raw,term,-(-1)**(h-1)*(den//(2*h-1)**2))
    result = multiply(factor(b,-1),factor(M+k-b-a*(ell-1),1))
    for _ in range(a):
        result = multiply(result,raw)
    lead = Fraction((-1)**(a*(ell-1))*2**M*den**a,p**(2*a))
    return result, lead


def check_both_orders():
    M, k, m = 7, 14, 6
    primes = [3,5,7,11,13,17,19,23]
    form, leading = {}, Fraction(0)
    denominator = 1
    for p in primes:
        term, lead = prime_unit_form(p,k,m,M)
        actual = jets(term,k,True)
        assert actual == [0]*k+[lead]
        form = plus(form,term)
        leading += lead
        denominator *= p**(2*min(m,k//((p+1)//2)))
    target = {(0,0):1,(0,m//2):1,(0,m):1}
    endpoint = {key:v for key,v in form.items() if key[0]==0}
    correction = multiply(multiply(factor(M,1),factor(k+1,-1)),
                          plus(target,endpoint,-1))
    form = plus(form,correction)
    assert {key:v for key,v in form.items() if key[0]==0} == target
    assert jets(form,M-1,False) == [0]*M
    assert jets(form,k,True) == [0]*k+[leading]
    assert leading.denominator == denominator
    assert max(i for i,_ in form) <= M+k+1
    assert max(a for _,a in form) <= m
    print(f"one form has exact prescribed endpoint and all 8 local denominator minima at k={k}")


def check_joint_row_clearers():
    n, m, order = 8, 6, 15
    for i in range(n+1):
        for a in range(m+1):
            original = jets({(i,a):1},order,False)
            reflected = jets({(i,a):1},order,True)
            for t,(c,d) in enumerate(zip(original,reflected)):
                A = 2**t*prod(lcm(*range(1,2*(t//j)+2,2))**2
                              for j in range(1,min(t,m)+1))
                assert (A*c).denominator == (A*d).denominator == 1
    print("joint integer row clearers verified at 2016 centered monomial entries")


def check_forced_order():
    for n,m,bits,T in [(1000,18,16,34),(10000,54,80,256)]:
        M = 19*n//24
        D = prod(lcm(*range(1,2*T//i+1,2))**2 for i in range(1,min(m,T)+1))
        assert (2**(M-m) * n**(n-T)*T**T
                > D * 2**bits * (n+1)*(m+1)*(n+T)**n)
        print(f"n={n}, m={m}, H<=2^{bits}: exact reflected contact >= {T+1}")


if __name__ == "__main__":
    check_both_orders()
    check_joint_row_clearers()
    check_forced_order()
