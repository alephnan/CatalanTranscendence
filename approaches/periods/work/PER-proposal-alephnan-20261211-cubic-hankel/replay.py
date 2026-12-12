"""Author controls for the prime-square and adjacent-row assertions. Python 3.10+."""

import argparse
import json
from fractions import Fraction as Q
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


def derivatives(a):
    out = [(Q(0), Q(0))]
    for j in range(1, len(a)):
        t = add(mul(cn(j), out[j-1]), scale(out[j-2], 2*(j-1)**2))
        t = add(t, mul((20*j-10, -2), a[j-1]))
        t = add(t, scale(a[j-2], 4*(j-1)))
        out.append(scale(add(t, scale(a[j], -2*j)), Q(1, j*j)))
    return out


def trace_coeffs(p):
    """Trace of P H(-4u^4)/(1-ku), directly by power sums of the cubic roots."""
    h = (p-1)//2
    f = [0]*(4*h+3)
    for j in range(h+1):
        t = comb(h+j, j)*comb(h, j)*4**j
        for k, c in enumerate((1, 2, 2)):
            f[4*j+k] += c*t
    # The rational remainder has constant trace. Divide from the top.
    poly = [(Q(0), Q(0))]*(len(f)-1)
    v = (0, 0)
    for j in range(len(poly)-1, -1, -1):
        v = mul((Q(-1, 2), Q(-1, 2)), add(v, (-f[j+1], 0)))
        poly[j] = v
    # u^3=(1+x)u^2+(x-1/2)u+x/2
    powers = [[Q(3)], [Q(1), Q(1)], [Q(0), Q(4), Q(1)]]
    for j in range(3, len(poly)):
        w = [Q(0)]*(j+1)
        for row, c, d in zip(powers[-3:], (0, Q(-1, 2), 1), (Q(1, 2), 1, 1)):
            for k, x in enumerate(row):
                w[k] += c*x
                w[k+1] += d*x
        powers.append(w)
    for k in (p-1, p):
        z = (0, 0)
        for j in range(k, len(poly)):
            z = add(z, scale(poly[j], powers[j][k]))
        yield z


def block_test(p, a, b, g):
    d = p*p
    chi = (-1)**((p-1)//2)
    w = (1-(2**(p-1)-1)*pow(2, -1, d)) % d

    def md(x):
        return tuple(t.numerator*pow(t.denominator, -1, d) % d for t in x)

    # Direct trace (10), the signed constants (7), then full rows (2).
    U = pow(2, p-1, d)
    D = (1, 2*chi)
    c = (1, 0) if chi == 1 else (2, 1)
    f, h = trace_coeffs(p)
    assert md(f) == md(mul(D, a[p-1]))
    assert md(h) == md(add(mul(D, a[p]), (4*w, -4*chi*w)))
    assert md(a[p-1]) == md(scale(c, w*U*U))
    assert md(scale(g[p-1], p)) == md(scale(c, 2*(U-1)))
    assert md(a[p]) == md(scale((3, -chi), w))
    assert md(scale(g[p], p)) == md((4*w, 0))
    for m in range(p):
        for j in range(p):
            z = scale(add(a[j], scale(g[j], m*p)), pow(w, m, d))
            assert md(a[m*p+j]) == md(mul(z, (a[m][0], chi*a[m][1])))
            assert md(scale(b[m*p+j], d)) == md(mul(z, (chi*b[m][0], b[m][1])))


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
    for j in range(800):
        if j:
            mass *= Q(2*j, 2*j+1)
        harmonic += Q(1, 2*j+1)
        total += mass*harmonic/2**(j+1)
    d = 2**800
    k = int(total*d)
    g = (Q(k, 2*d), Q(k+2, 2*d))

    def atan_bound(q):
        lo = sum(Q((-1)**j, (2*j+1)*q**(2*j+1)) for j in range(200))
        return lo, lo+Q(1, 401*q**401)

    u, v = atan_bound(5)
    c, e = atan_bound(239)
    gamma = ((16*u-4*e)**2/32, (16*v-4*c)**2/32)
    m = isqrt(3*d*d)
    return g, gamma, (Q(m, d), Q(m+1, d))


def outward(vals):
    d = 2**212
    a = (min(vals)*d)//1
    b = -((-max(vals)*d)//1)
    assert a*b > 0
    return Q(a, d), Q(b, d)


def control(n, r, a, b, bounds):
    x, _, z, w = forms(n, a, b)
    B = lattice(n, r, a, b)
    g, gamma, roots = bounds
    # Choose the first exhibited vector. Normalize its projected slope pair.
    h = B[0]
    if dot(x, h) < 0:
        h = [-y for y in h]
    t, k, q1 = int(dot(x, h)), int(dot(z, h)), dot(w, h)
    c = gcd(t, k)
    q, num = t//c, k//c
    assert q > 0 and gcd(q, num) == 1
    error = outward([q*(u+r*v)-num for u in g for v in gamma])
    for sign in (1, -1):
        vals = [t*(u+r*v+s*sign*(v+r*u/3))-k-s*sign*q1
                for u in g for v in gamma for s in roots]
        assert min(vals)*max(vals) > 0
    rates = (log(cov2(B))/2, max(log(dot(v, v))/2 for v in B),
             log(q), log(abs(error[0].numerator))-log(error[0].denominator))
    print(f"{n:3} {str(r):>6}", *(f"{v/n:.6f}" for v in rates),
          (t & -t).bit_length()-1)
    return dict(n=n, r=str(r), vector=h, t=t, k=k, degree=1, ascending=[-num, q],
                height=max(q, abs(num)), l1=q+abs(num), at_theta=list(map(str, error)))


def run(check):
    a, b = sequences(max(PRIMES)**2-1)
    g = derivatives(a[:max(PRIMES)+1])
    for p in PRIMES:
        block_test(p, a, b, g)
    print("Central trace and signed seeds checked at", len(PRIMES), "primes")
    print("Prime-square sequence checks", 2*sum(p*p for p in PRIMES))
    for n in range(1, 32, 2):
        x, y = mul(cn(n), cn(n+1))
        assert ((x+2*n**4) % 32, y % 32) == (16, 0)
    print("Dyadic two-step coefficients for all odd classes mod 32 checked")
    bounds = constants()
    print("  n      r covolume basis_max primitive_q log_abs_form v2(t)")
    results = [control(n, r, a, b, bounds) for n in (40, 80, 120)
               for r in (Q(3, 2), Q(-3, 2), Q(95, 64), Q(-95, 64))]
    target = HERE / "witnesses.json"
    data = json.dumps(results, indent=2)+"\n"
    if check:
        assert target.read_text(encoding="utf-8") == data
    else:
        target.write_text(data, encoding="utf-8")
    print("Verified", len(results), "primitive mixed-slope witnesses")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true")
    run(parser.parse_args().check)
