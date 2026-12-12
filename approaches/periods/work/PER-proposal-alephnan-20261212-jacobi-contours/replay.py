"""Exact controls for the two Gaussian paths. Python 3.10+, standard library."""
from fractions import Fraction as Q
from math import comb, gcd, isqrt, lcm, log
import argparse
import json


def product(z, w):
    a, b = z
    x, y = w
    return a*x-b*y, b*x+a*y


def scale(c, z):
    return c*z[0], c*z[1]


def add(z, w):
    return z[0]+w[0], z[1]+w[1]


def power(z, n):
    ans = (1, 0)
    while n:
        if n % 2:
            ans = product(ans, z)
        n //= 2
        z = product(z, z)
    return ans


def polynomial(n):
    # V(y)^n = (y^2+1)^n (y-1)^n
    v = [0]*(2*n+1)
    row = [(-1)**(n-j)*comb(n, j) for j in range(n+1)]
    for k in range(n+1):
        c = comb(n, k)
        for j in range(max(0, n-2*k), n+1):
            v[2*k+j-n] += row[j]*c
    return [comb(n+j, n)*c for j, c in enumerate(v)]


IPOW = ((1, 0), (0, 1), (-1, 0), (0, -1))


def slots(poly):
    r = h = a = (0, 0)
    D = lcm(*range(1, len(poly)))**2
    for j, c in enumerate(poly):
        if j and j % 4:
            k = 2 if j % 2 else 4
            h = add(h, scale(k*(D//j**2), IPOW[-j % 4]))
        term = scale(c, IPOW[j % 4])
        a = add(a, term)
        r = add(r, product(term, h))
    return a, (Q(r[0], D), Q(r[1], D))


def predicted(n, p):
    # W(i) using the binomial sum for I_{-i}, independently of polynomial().
    d = p-n
    r = (0, 0)
    for k in range(d-1, -1, -1):
        r = add((comb(d+k-1, k), 0), product(r, (1, 1)))
    r = product(r, IPOW[-d % 4])
    w = IPOW[p % 4]
    H = scale(pow(8, -d, p), power((-2, 2), d))
    return product(H, add(add(w, (-1, 0)), product(r, add(w, (1, 0)))))


def residues(bound):
    count, pair_zeros = 0, []
    primes = [p for p in range(3, 2*bound, 2)
              if all(p % j for j in range(2, isqrt(p)+1))]
    for n in range(2, bound+1):
        v = polynomial(n)
        a, r = slots(v)
        assert a == power((-2, -2), n)
        for p in primes:
            if not n < p < 2*n:
                continue
            w = (0, 0)
            for j in range(p, 2*n+1):
                w = add(w, scale(v[j], IPOW[(j-p) % 4]))
            for x, y, z in zip(w, predicted(n, p), r):
                assert (x-y) % p == 0
                f = p*p*z
                assert f.denominator % p and (f.numerator-2*y*f.denominator) % p == 0
            if all(x % p == 0 for x in w):
                pair_zeros.append([n, p])
            count += 1
    # A nontrivial double cancellation (computed in the Gaussian ring).
    assert all(x % 617 == 0 for x in predicted(404, 617))
    assert all(x.denominator % 617 == 0 and x.denominator % 617**2
               for x in slots(polynomial(404))[1])
    print("full residue comparisons", count, "through n =", bound)
    print("simultaneous cancellations", pair_zeros)
    print("both poles simple at n = 404, p = 617, gap = 213")


def ceildiv(x, y):
    return -((-x)//y)


def constants(bits):
    # As in PR #128 finite.py, with outward rounding in units 2^(-bits).
    S = 1 << bits

    def atan(q):
        a = b = k = 0
        power_q = q
        while (den := (2*k+1)*power_q) <= S:
            e = -S if k % 2 else S
            a += e//den
            b += ceildiv(e, den)
            power_q *= q*q
            k += 1
        return a-1, b+1

    a, b = atan(5)
    c, d = atan(239)
    p = 16*a-4*d, 16*b-4*c
    assert p[0] > 0
    pi2 = Q(p[0]**2, S*S), Q(p[1]**2, S*S)
    c = C = t = T = S
    g, G = 0, 1
    for k in range(bits):
        if k:
            q = 2*k+1
            c = 2*k*c//q
            C = ceildiv(2*k*C, q)
            t = (2*k*t+c)//q
            T = ceildiv(2*k*T+C, q)
        g += t >> (k+1)
        G += ceildiv(T, 1 << (k+1))
    return pi2, (Q(g, S), Q(G, S))


def logq(x):
    return log(abs(x.numerator))-log(x.denominator)


def controls():
    p, g = constants(1600)
    cases = []
    print("n  kappa  log(clear)/n  -log(raw)/n  log(height)/n  log(value)/n")
    for n in (48, 96, 192):
        a, r = slots(polynomial(n))
        assert a == (2**(3*n//2), 0)
        for c in ((0, 1), (2, 3)):
            slope = Q(c[0], 16*c[1])
            f = product(c, r)[0]
            t = -2*product(c, a)[1]
            h = gcd(f.numerator, t*f.denominator)
            line = [-f.numerator//h, -t*f.denominator//h]
            assert line[1] > 0 and gcd(*line) == 1
            factor = Q(f.denominator, h)
            lo, hi = (line[0]+line[1]*(g[j]-slope*p[1-j]) for j in (0, 1))
            assert lo*hi > 0 and (hi-lo)*10**30 < abs(lo)
            height = max(map(abs, line))
            logs = (logq(factor), logq(factor)-logq(lo), log(height), logq(lo))
            print(n, slope, *(f"{x/n:.6f}" for x in logs))
            S = 1 << 100
            ends = [int(lo*S//1), int(-(-hi*S//1))]
            assert ends[0]*ends[1] > 0
            cases.append(dict(n=n, slope=str(slope), A=c, degree=1, ascending=line,
                              height=height, norm1=sum(map(abs, line)),
                              interval_numerators=ends, interval_denominator=S))
    return cases


def geometry():
    # Enclose the upper root by rational coordinates. Error in modulus < 2e-10.
    S = 10**10
    x, y = Q(5786490531, S), Q(6525757633, S)
    F = lambda u: 2*u**3-u**2+1
    l, r = Q(-657298106139, S*100), Q(-657298106138, S*100)
    assert F(l) < 0 < F(r)
    a, b = (Q(1, 2)-r)/2, (Q(1, 2)-l)/2
    eps = Q(1, S)
    assert x-eps < a < b < x+eps
    assert (y-eps)**2 < -1/(2*l)-b*b < -1/(2*r)-a*a < (y+eps)**2
    z = x, y
    lam = add((1, 0), add(scale(3, product(z, z)), scale(-2, z)))
    m = lam[0]**2 + lam[1]**2
    assert Q(1052, 1000)**2 + Q(1, 10**6) < m < Q(1053, 1000)**2-Q(1, 10**6)
    for end in ((1, 0), (0, 1)):
        direction = add(end, scale(-1, z))
        terms = [(1, 0)]
        for root in ((1, 0), (0, 1), (0, -1)):
            initial = add(z, scale(-1, root))
            terms = [add(product(u, initial), product(v, direction))
                     for u, v in zip(terms+[(0, 0)], [(0, 0)]+terms)]
        # |lambda|^2 |y(t)|^2 - |V(y(t))|^2
        coeff = [Q(0)]*7
        for c, row in ((m, (z, direction)), (-1, terms)):
            for i, u in enumerate(row):
                for j, v in enumerate(row):
                    coeff[i+j] += c*(u[0]*v[0]+u[1]*v[1])
        slack = coeff[2]+sum(min(0, v) for v in coeff[3:])
        assert slack > Q(401, 1000)
        print("endpoint", end, "lower slack", int(1000*slack)/1000)
    print("saddle modulus in (1.052, 1.053)")


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true", help="regenerate witnesses.json")
    args = parser.parse_args()
    geometry()
    residues(96)
    records = controls()
    data = json.dumps(records, indent=2) + "\n"
    if args.write:
        with open("witnesses.json", "w", encoding="utf-8") as stream:
            stream.write(data)
    else:
        with open("witnesses.json", encoding="utf-8") as stream:
            assert data == stream.read()
    print(len(records), "primitive linear records checked")
