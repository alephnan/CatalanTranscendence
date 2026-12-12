"""Author controls for the filtered cubic assertions. Python 3.10+."""

import argparse
import json
from fractions import Fraction as Q
from itertools import product
from math import comb, gcd, isqrt, lcm, log
from pathlib import Path

HERE = Path(__file__).resolve().parent
PRIMES = (5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43)


def mul(a, b):
    return a[0]*b[0]+3*a[1]*b[1], a[0]*b[1]+a[1]*b[0]


def add(a, b):
    return a[0]+b[0], a[1]+b[1]


def scale(a, t):
    return a[0]*t, a[1]*t


def cn(n):
    return 10*n*(n-1)+3, 1-2*n


def sequences(size):
    a = [(Q(1), Q(0)), (Q(3), Q(-1))]
    b = [(Q(0), Q(0)), (Q(1, 2), Q(1, 2))]
    for n in range(2, size+1):
        for c in (a, b):
            z = add(mul(cn(n), c[-1]), scale(c[-2], 2*(n-1)**2))
            c.append(scale(z, Q(1, n*n)))
    return a, b


def egcd(a, b):
    p, q, r, s = 1, 0, 0, 1
    while b:
        k, a, b = a//b, b, a % b
        p, q, r, s = r, s, p-k*r, q-k*s
    return (a, p, q) if a >= 0 else (-a, -p, -q)


def lin(a, b, r=1, s=1):
    return [r*x+s*y for x, y in zip(a, b)]


def dot(u, v):
    return sum(x*y for x, y in zip(u, v))


def impose(B, w, integer=True):
    """Restrict to a linear form being integral or identically zero."""
    den = lcm(*(x.denominator for x in w))
    w = [int(x*den) for x in w]
    for j in range(1, len(B)):
        a, b = dot(B[0], w), dot(B[j], w)
        if not b:
            continue
        d, p, q = egcd(a, b)
        B[0], B[j] = lin(B[0], B[j], p, q), lin(B[0], B[j], -b//d, a//d)
    if integer:
        d = den//gcd(den, dot(B[0], w))
        B[0] = [x*d for x in B[0]]
        return B
    assert dot(B[0], w)
    return B[1:]


def gram_schmidt(A):
    V, M, D = [], [], []
    for v in A:
        C = []
        for u, d in zip(V, D):
            h = Q(dot(u, v), d)
            C.append(h)
            v = lin(v, u, 1, -h)
        V.append(v)
        M.append(C)
        D.append(dot(v, v))
    return M, D


def lll(A):
    """Exact basis reduction, used only to exhibit three short vectors."""
    M, D = gram_schmidt(A)
    k = 1
    while k < len(A):
        for j in range(k-1, -1, -1):
            if abs(M[k][j]) > Q(1, 2):
                z = round(M[k][j])
                A[k] = lin(A[k], A[j], 1, -z)
                for i in range(j):
                    M[k][i] -= z*M[j][i]
                M[k][j] -= z
        if D[k] >= (Q(3, 4)-M[k][k-1]**2)*D[k-1]:
            k += 1
        else:
            u = M[k][k-1]
            t = D[k]+u*u*D[k-1]
            new = u*D[k-1]/t
            D[k], D[k-1] = D[k]*D[k-1]/t, t
            M[k][k-1] = new
            for i in range(k-1):
                M[k][i], M[k-1][i] = M[k-1][i], M[k][i]
            for j in range(k+1, len(A)):
                h = M[j][k-1]-u*M[j][k]
                M[j][k-1] = M[j][k]+new*h
                M[j][k] = h
            A[k], A[k-1] = A[k-1], A[k]
            k = max(1, k-1)
    return A


def cov2(B):
    a, b, c = B
    x, y, z = dot(a, a), dot(b, b), dot(c, c)
    u, v, w = dot(b, c), dot(a, c), dot(a, b)
    return x*y*z+2*u*v*w-x*u*u-y*v*v-z*w*w


def forms(n, a, b):
    def xy(x, y):
        return (x, 3*y), (y, x)

    def join(c):
        s, t = xy(*c[n])
        p, q = xy(*c[n-1])
        return s+p, t+q

    return (*join(a), *join(b))


def lattice(n, r, a, b):
    x, y, z, _ = forms(n, a, b)
    h = lin(y, x, 3, -r)
    B = [[int(i == j) for i in range(4)] for j in range(4)]
    B = impose(impose(impose(B, h, False), x), z)
    volume2 = cov2(B)
    assert volume2 > 0
    B = lll(B)
    assert cov2(B) == volume2
    for v in B:
        assert dot(h, v) == 0
        assert dot(x, v).denominator == dot(z, v).denominator == 1
    return B


def constants():
    mass, harmonic, total = Q(1), Q(0), Q(0)
    for j in range(1800):
        if j:
            mass *= Q(2*j, 2*j+1)
        harmonic += Q(1, 2*j+1)
        total += mass*harmonic/2**(j+1)
    d = 2**1800
    k = int(total*d)
    g = (Q(k, 2*d), Q(k+2, 2*d))

    def atan_bound(q):
        lo = sum(Q((-1)**j, (2*j+1)*q**(2*j+1)) for j in range(440))
        return lo, lo+Q(1, 881*q**881)

    u, v = atan_bound(5)
    c, e = atan_bound(239)
    gamma = ((16*u-4*e)**2/32, (16*v-4*c)**2/32)
    m = isqrt(3*d*d)
    return g, gamma, (Q(m, d), Q(m+1, d))


def outward(vals):
    d = 2**300
    a = (min(vals)*d)//1
    b = -((-max(vals)*d)//1)
    assert a*b > 0
    return Q(a, d), Q(b, d)



def filtered(c, m):
    """Weights at 70m,...,80m, then the translate by one."""
    p = [comb(8*m, j)*5**j for j in range(8*m+1)]
    for _ in range(2*m):
        p = [u+6*v for u, v in zip(p+[0], [0]+p)]
    assert sum(p) == 6**(8*m)*7**(2*m)
    out = []
    for offset in range(2):
        out.append(tuple(sum(t*c[70*m+j+offset][k]
                             for j, t in enumerate(p)) for k in range(2)))
    return out


def v2(t):
    assert t
    return (t & -t).bit_length()-1


def check_prime_blocks(a, b):
    for p in PRIMES:
        chi = (-1)**((p-1)//2)

        def residue(z):
            return tuple(t.numerator*pow(t.denominator, -1, p) % p for t in z)

        for m in range(p):
            for j in range(p):
                assert residue(a[m*p+j]) == residue(mul(a[j], (a[m][0], chi*a[m][1])))
            x, y = residue(a[m*p])
            if (x*x-3*y*y) % p == 0:
                continue
            for j in range(p):
                i = m*p+j
                d = add(mul(a[m*p], b[i]), scale(mul(a[i], b[m*p]), -1))
                assert all(t.denominator % p for t in d)


def logslope(t):
    return log(abs(t.numerator))-log(t.denominator)


def nonnegative(z):
    """Exact comparison at the positive square root."""
    a, b = z
    if a >= 0 and b >= 0:
        return True
    if a <= 0 and b <= 0:
        return False
    return a*a >= 3*b*b if a > 0 else a*a <= 3*b*b


def sign_test(v):
    a, b, c, d = v
    for z in ((5, -3), (0, 0)):
        f = add(mul((a, b), z), (c, d))
        g = add(mul((a, -b), z), (c, -d))
        h = add(mul((2, 1), f), scale(g, -1))
        if not nonnegative(f) or not nonnegative(h):
            return False
    return True


def choose(B):
    good = []
    for co in product(range(-2, 3), repeat=3):
        if not any(co):
            continue
        v = [dot(co, w) for w in zip(*B)]
        if sign_test(v):
            good.append(v)
    assert good
    return min(good, key=lambda v: dot(v, v))


def control(n, r, a, b, bounds):
    x, _, z, w = forms(1, a, b)
    B = lattice(1, r, a, b)
    g, gamma, roots = bounds
    v = choose(B)
    assert sign_test(v) and any(v)
    orientation = 1
    if dot(x, v) < 0:
        orientation = -1
        v = [-y for y in v]
    t, k, q1 = int(dot(x, v)), int(dot(z, v)), dot(w, v)
    common = gcd(t, k)
    q, num = t//common, k//common
    assert q > 0 and gcd(q, num) == 1
    val = outward([q*(u+r*h)-num for u in g for h in gamma])
    assert orientation*val[0] > 0
    signed = []
    for sign in (1, -1):
        E = [t*(u+r*h+s*sign*(h+r*u/3))-k-s*sign*q1
             for u in g for h in gamma for s in roots]
        signed.append(outward(E))
    logreal = max(logslope(x) for pair in signed for x in pair)
    rates = (log(cov2(B))/2, max(log(dot(u, u))/2 for u in B),
             log(dot(v, v))/2, log(q), max(map(logslope, val)), logreal,
             log(cov2(B))/2-logslope(min(gram_schmidt(B)[1])))
    print(f"{n:3} {str(r):>4}", *(f"{x/n:.6f}" for x in rates), v2(t))
    record = dict(n=n, r=str(r), vector=v, t=t, k=k, degree=1, ascending=[-num, q],
                  height=max(q, abs(num)), l1=q+abs(num), at_theta=list(map(str, val)),
                  signed_raw=[list(map(str, pair)) for pair in signed],
                  basis=B, sign_orientation=orientation, min_gram_schmidt_sq=str(min(gram_schmidt(B)[1])))
    if r == 0:
        d = gcd(2*num, q)
        qg, kg = q//d, 2*num//d
        raw = outward([2*qg*u-kg for u in g])
        record['at_G'] = dict(ascending=[-kg, qg], degree=1,
                              height=max(qg, abs(kg)), l1=qg+abs(kg),
                              interval=list(map(str, raw)))
    return record


def rate_bounds():
    """Rational log enclosures for the exponents in (5), (6), (13)."""
    def small_log(x):
        assert 1 <= x <= 2
        b = (x-1)/(x+1)
        s = 2*sum(b**(2*j+1)/(2*j+1) for j in range(16))
        return s, s+2*b**33/(33*(1-b*b))

    l2, u2 = small_log(Q(2))

    def positive_log(x):
        x, k = Q(x), 0
        assert x > 0
        while x < 1:
            x *= 2
            k -= 1
        while x > 2:
            x /= 2
            k += 1
        a, b = small_log(x)
        return a+min(k*l2, k*u2), b+max(k*l2, k*u2)

    def log_filter(left, right):
        lo = hi = Q(0)
        for c, d, mult in ((0, 1, 70), (1, 5, 8), (1, 6, 2)):
            a, b = c+d*left, c+d*right
            assert a*b > 0
            lo += mult*positive_log(min(abs(a), abs(b)))[0]
            hi += mult*positive_log(max(abs(a), abs(b)))[1]
        return lo/80, hi/80

    def root(d):
        m = 10**18
        n = isqrt(d*m*m)
        return Q(n, m), Q(n+1, m)

    l3, u3 = root(3)
    ld, ud = root(822**2-4*2400*70)
    al, au = log_filter(5+3*l3, 5+3*u3)
    small = log_filter((ld-822)/4800, (ud-822)/4800)
    large = log_filter((-ud-822)/4800, (-ld-822)/4800)
    endpoint = log_filter(5-3*u3, 5-3*l3)
    assert max(small[1], endpoint[1]) < large[0]
    tau = -large[1]
    upper = au+Q(39, 40)*u2+2
    gap = Q(21, 16)*l2-(1+sum(Q(1, j) for j in range(1, 8)))/4
    assert Q("2.53009609") < al <= au < Q("2.53009610")
    assert Q("1.79037131") < tau <= -large[0] < Q("1.79037132")
    assert upper < Q("5.20591460") and au+upper/3 < Q("4.266")
    assert tau-upper/3 > Q("0.05506644") and gap > Q("0.01154138")
    assert upper-2*Q("1.708") < tau
    print("Rational bounds verified for (5), (6) and the threshold in (13)")


def run(check):
    rate_bounds()
    a, b = sequences(max(PRIMES)**2-1)
    check_prime_blocks(a, b)
    print("Lucas and unit-block checks at", len(PRIMES), "primes")
    for n in range(1, 32, 2):
        x, y = mul(cn(n), cn(n+1))
        assert ((x+2*n**4) % 32, y % 32) == (16, 0)
    print("Two-step dyadic coefficients checked at odd residues modulo 32")
    bounds = constants()
    g, gamma, roots = bounds
    results = []
    for m in (1, 2, 3):
        n = 80*m
        a0, b0 = filtered(a, m), filtered(b, m)
        det = add(mul(a0[0], b0[1]), scale(mul(a0[1], b0[0]), -1))
        assert det != (0, 0)
        # Check real sizes and the opposite signs of adjacent filtered errors
        # at the negative square root independently of the lattice calculation.
        maxa, maxt = Q(0), Q(0)
        rows = []
        for i in range(2):
            rows.append([])
            x, y = a0[i]
            z, w = b0[i]
            for sign in (1, -1):
                aa = [x+sign*s*y for s in roots]
                assert min(aa) > 0
                E = [x*u+3*y*h-z+sign*s*(x*h+y*u-w)
                     for u in g for h in gamma for s in roots]
                assert min(E)*max(E) > 0
                assert sign*(1-2*i)*E[0] > 0
                rows[-1].append((min(E), max(E)))
                maxa = max(maxa, *aa)
                maxt = max(maxt, *map(abs, E))
        assert max(x*y-z*w for x in rows[0][0] for y in rows[1][1]
                   for z in rows[1][0] for w in rows[0][1]) < 0
        print("filtered", n, "growth", f"{logslope(maxa)/n:.6f}",
              "decay", f"{-logslope(maxt)/n:.6f}")
        print("  n    r log_vol basis_max sign_wit primitive_q log_abs_form log_raw_max min_test v2(t)")
        for r in (Q(0), Q(2), Q(3, 2)):
            results.append(control(n, r, a0, b0, bounds))
    target = HERE / "witnesses.json"
    data = json.dumps(results, indent=2)+"\n"
    if check:
        assert target.read_text(encoding="utf-8") == data
    else:
        target.write_text(data, encoding="utf-8")
    print("Verified", len(results), "primitive slope controls")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true")
    run(parser.parse_args().check)
