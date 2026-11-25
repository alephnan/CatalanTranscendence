"""Check odd-square pole weights, higher-power bounds, and mixed-height exclusions."""

from fractions import Fraction
from math import comb, factorial, gcd, isqrt, lcm, prod


def valuation(n, p):
    exponent = 0
    while n % p == 0:
        n //= p
        exponent += 1
    return exponent


def check_first_poles():
    for p in (3, 5, 7, 11):
        ell = (p - 1) // 2
        # Allow every ordered composition of the coefficient index. The
        # cost counts the p-valuation of the unsquared odd denominators.
        best = [0]
        ways = [1]
        for total in range(1, 13*ell+1):
            options = [valuation(2*k+1, p) + best[total-k] for k in range(1,total+1)]
            maximum = max(options)
            best.append(maximum)
            ways.append(sum(ways[total-k] for k in range(1,total+1)
                            if options[k-1] == maximum))
        for a in range(1, 14):
            assert best[a*ell] == a and ways[a*ell] == 1

    # A 3-integral example reaching the second pole at k=4 but having
    # v_3(content)=2. Raw arc (9+z^3)F is 3-integral through k=6.
    length = 8
    f = [Fraction((-1)**k, (2*k+1)**2) for k in range(length)]
    bf = [9*f[k] + (f[k-3] if k >= 3 else 0) for k in range(length)]
    clear = lcm(*(term.denominator for term in bf[:7]))
    assert clear % 3 and bf[7]
    # Multiply [(9+z^3)X - trunc_{<7}((9+z^3)F)] by (X-1)^5.
    # Its actual contact is 7+5 and the degree-six fiber is 9(X-1)^6.
    fiber = [9*clear*comb(6,a)*(-1)**(6-a) for a in range(7)]
    assert valuation(gcd(*fiber),3) == 2
    print("first-pole uniqueness checked through higher poles and p <= m")
    print("an exact degree-six, order-twelve example has fiber valuation two at 3")


def check_gauss_weights():
    for p in (3, 5, 7):
        for j in (1, 2, 3):
            ell = (p**j-1)//2
            for t in range(12):
                later = (p**(j+t)-1)//2
                assert later >= p**t*ell
                assert 2*(j+t)-Fraction(later,4*ell) <= 2*j+2
            assert Fraction(3,4*ell)*ell == Fraction(3,4)
            for degree in (1, 7):
                order = 4*(j+1)*degree*ell
                assert Fraction(order,2*ell) >= degree*(2*j+2)
    print("the two Gauss radii and higher-pole bounds checked")


def primes_through(bound):
    sieve = bytearray([1])*(bound+1)
    for i in range(2, isqrt(bound)+1):
        if sieve[i]:
            sieve[i*i::i] = bytes((bound-i*i)//i+1)
    return [q for q in range(3,bound+1,2) if sieve[q]]


def check_finite_exclusions():
    # For e >= split the increasing Gram bound applies. Below split
    # the prime divisor decreases and binomial(n+1,e+1) increases.
    data = [(1000,2,391,108), (5000,6,706,65), (100000,18,3878,100)]
    for n, m, split, exponent in data:
        order = 19*n//24
        H = 2**exponent
        assert 1 <= split < min(order,n//2)
        assert comb(n+split,split) > (n+1)*H**2*comb(n,split)
        # Largest excluded e is split-1, leaving r=order-split+1.
        largest = 1 + 2*((order-split)//m)
        divisor = prod(p*p for p in primes_through(largest))
        assert divisor > H*comb(n+1,split)
        print(f"n={n}, m={m}, M={order}: every mixed lift has H > 2^{exponent}")


def check_fixed_degree_rates():
    split = Fraction(29, 200)
    contact = Fraction(19, 24)
    log_bound = Fraction(97, 50)
    threshold = Fraction(1, 100)
    assert sum(log_bound**j / factorial(j) for j in range(8)) > 1 / split
    entropy_bound = split*log_bound + split - split**2/2
    assert split**2/2 > threshold
    for degree in (2, 6):
        assert 4*(contact-split)/degree - entropy_bound > threshold
    upper = Fraction(583, 100)
    assert (upper-3)**2 > 8
    assert upper**19 < Fraction(101, 25)**24
    print("the entire conformal gain is below the fixed-degree height floor at m=2,6")


def check_prescribed_lift():
    m, order = 6, 17
    L = (order + m - 1) // m

    def multiply(a, b):
        result = {}
        for (i, j), v in a.items():
            for (k, h), w in b.items():
                key = i+k, j+h
                result[key] = result.get(key, 0) + v*w
        return {key: value for key, value in result.items() if value}

    def plus_scaled(a, b, scale):
        result = a.copy()
        for key, value in b.items():
            result[key] = result.get(key,0) + scale*value
        return {key: value for key, value in result.items() if value}

    def y_power(k, sign):
        return {(i,0): comb(k,i)*sign**i for i in range(k+1)}

    def U(k):
        den = lcm(*range(1,2*k,2))**2
        form = multiply({(0,1):den},y_power(k-1,-1))
        for j in range(k):
            term = multiply(y_power(j,1),y_power(k-1-j,-1))
            form = plus_scaled(form,term,-(-1)**j*(den//(2*j+1)**2))
        return form, 2**(k-1)*den

    Fcoeff = [Fraction(1)]
    for k in range(1,order):
        direct = sum(Fraction((-1)**j*comb(k-1,j-1),2**k*(2*j+1)**2)
                     for j in range(1,k+1))
        closed = -Fraction(factorial(k-1),2*prod(range(3,2*k+2,2))) * sum(
            Fraction(1,2*a+1) for a in range(1,k+1)
        )
        assert closed == direct and (2*direct).denominator % 2
        if k > 1:
            assert direct.denominator % 2
        Fcoeff.append(direct)
    denom = lcm(*range(1,2*order,2))**2
    c1 = 2*denom
    first = {(0,1): c1}
    for k,value in enumerate(Fcoeff):
        assert (c1*value).denominator == 1
        first = plus_scaled(first,y_power(k,1),-int(c1*value))
    short, cL = U(L)
    first = multiply(first,{(0,a):comb(m-1,a)*(-1)**(m-1-a) for a in range(m)})
    second = {(0,0):1}
    for _ in range(m):
        second = multiply(second,short)
    cm = cL**m
    g = gcd(c1,cm)
    assert g == 2*gcd(denom, lcm(*range(1,2*L,2))**(2*m))
    a = pow(c1//g,-1,cm//g) if cm != g else 0
    b = (g-a*c1)//cm
    assert a*c1+b*cm == g
    form = plus_scaled(plus_scaled({},first,a),second,b)
    diff = {(0,0):1,(0,m//2):1,(0,m):1}
    endpoint = {key:v for key,v in form.items() if key[0] == 0}
    form = plus_scaled(form,multiply(y_power(order,1),plus_scaled(diff,endpoint,-1)),1)
    assert {key:v for key,v in form.items() if key[0] == 0} == diff
    fiber = [sum((-1)**i*v for (i,j),v in form.items() if j == a) for a in range(m+1)]
    assert fiber == [g*comb(m,a)*(-1)**(m-a) for a in range(m+1)]

    f = [Fraction(1)]
    for k in range(1,order):
        f.append(sum(Fraction((-1)**j*comb(k-1,j-1),2**k*(2*j+1)**2)
                     for j in range(1,k+1)))
    powers = [[Fraction(1)]+[Fraction(0)]*(order-1)]
    for _ in range(m):
        prev = powers[-1]
        powers.append([sum(prev[i]*f[k-i] for i in range(k+1)) for k in range(order)])
    jet = [Fraction(0)]*order
    for (i,a),v in form.items():
        for k in range(order):
            jet[k] += v*sum(comb(i,j)*(-1)**(i-j)*powers[a][k-j]
                            for j in range(min(i,k)+1))
    assert all(value == 0 for value in jet)
    print("exact endpoint, fiber gcd, and all 17 rational Taylor rows of a constructed lift checked")


if __name__ == "__main__":
    check_first_poles()
    check_gauss_weights()
    check_prescribed_lift()
    check_finite_exclusions()
    check_fixed_degree_rates()
