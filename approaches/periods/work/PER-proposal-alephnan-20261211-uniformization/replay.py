"""Exact checks for the reflected Legendre coordinate obstruction, Python 3.10+."""

import argparse
import itertools
import math
from fractions import Fraction as Q
from pathlib import Path

SCALE = 10**18


def interval(low, high, scale=SCALE):
    """Outward rounding for nonnegative rational endpoints."""
    return Q(math.floor(low * scale), scale), Q(math.ceil(high * scale), scale)


def atan_inverse(q):
    partial = sum(Q((-1)**i, (2*i + 1) * q**(2*i + 1)) for i in range(36))
    return partial, partial + Q(1, 73*q**73)


def gauss(lo, hi):
    total_lo = total_hi = Q(0)
    for i in range(100):
        coeff = Q(math.comb(2*i, i)**2, 16**i)
        total_lo += coeff * lo**i
        total_hi += coeff * hi**i
    return interval(total_lo, total_hi + hi**100/(1-hi))


def log_bounds(x):
    assert 1 <= x <= 8
    u = (x-1)/(x+1)
    partial = 2*sum(u**(2*i+1)/(2*i+1) for i in range(100))
    return interval(partial, partial + 2*u**201/(201*(1-u*u)))


def decimal(x, places=12):
    factor = 10**places
    value = x*factor
    assert value.denominator == 1
    i, j = divmod(value.numerator, factor)
    return f"{i}.{j:0{places}d}"


def show_bounds(bounds, places=12):
    left, right = interval(*bounds, scale=10**places)
    return f"({decimal(left, places)}, {decimal(right, places)})"


def rates():
    a, b = atan_inverse(5)
    c, d = atan_inverse(239)
    pi0, pi1 = interval(16*a-4*d, 16*b-4*c)
    sq = math.isqrt(2 * SCALE**2)
    s0, s1 = Q(sq, SCALE), Q(sq+1, SCALE)
    assert s0**2 < 2 < s1**2
    f0, f1 = gauss(Q(1, 2), Q(1, 2))
    g0, g1 = gauss(2-s1, 2-s0)
    h0, h1 = gauss(s0-1, s1-1)
    caps = (interval(pi0*f0*f0/2, pi1*f1*f1/2),
            interval(s0*pi0*g0*h0, s1*pi1*g1*h1))
    logs = []
    out = ["Rational intervals using Machin, Gauss sums and the atanh series"]
    for i, (low, high) in enumerate(caps):
        bounds = (log_bounds(low)[0], log_bounds(high)[1])
        assert bounds[1] < 2
        logs.append(bounds[1])
        out.append(f"D{i} {show_bounds((low, high))}, log D{i} {show_bounds(bounds)}")
    assert logs[0] < logs[1]
    out.append("order | cost floor | log cap 0, log cap 1 above | worst gap below")
    for r in (1, 2, 4):
        l0, l1 = [interval(x/r, x/r, 10**6)[1] for x in logs]
        gap = interval((2-logs[1])/r, (2-logs[1])/r, 10**6)[0]
        assert gap > 0
        out.append(f"{r} | {Q(2,r)} | {decimal(l0,6)}, {decimal(l1,6)} | {decimal(gap,6)}")
    return out


def mul(a, b):
    return tuple(tuple(sum(x*y for x,y in zip(row, col)) for col in zip(*b))
                 for row in a)


def inverse(a):
    ((b, c), (d, e)) = a
    assert b*e-c*d == 1
    return ((e,-c),(-d,b))


def cusp(row, index=1):
    x,y = row
    return ((1-4*index*x*y, -4*index*y*y), (4*index*x*x, 1+4*index*x*y))


def power(m, exponent):
    value = tuple(tuple(int(i == j) for i in range(len(m))) for j in range(len(m)))
    for _ in range(exponent):
        value = mul(value, m)
    return value


def second_difference(m):
    n = tuple(tuple(a-int(i == j) for j, a in enumerate(row)) for i, row in enumerate(m))
    return mul(n,n)[2][:2]


def monodromy():
    m0, m1 = ((1,0),(2,1)), ((1,-2),(0,1))
    assert power(m0, 2) == cusp((1,0)) and power(m1, 2) == cusp((0,1))
    m = power(inverse(mul(m0, m1)), 2)
    assert m == cusp((1,-1))
    example = (m[0]+(0,), m[1]+(0,), (1,0,1))
    d = second_difference(example)
    assert d == (4,-4)
    for e in range(1,10):
        assert power(m,e) == cusp((1,-1),e)
        assert second_difference(power(example,e)) == tuple(e*e*x for x in d)
    rows = set()
    for x, y in itertools.product(range(-33,34,2), repeat=2):
        if math.gcd(x,y) != 1:
            continue
        a, b = x, y
        transform = ((1,0),(0,1))
        while max(abs(a),abs(b)) > 1:
            if abs(a) > abs(b):
                k = round(Q(a,2*b))
                step = ((1,0),(-2*k,1))
            else:
                k = round(Q(b,2*a))
                step = ((1,-2*k),(0,1))
            transform = mul(transform, step)
            ((a,b),) = mul(((x,y),), transform)
        assert (abs(a),abs(b)) == (1,1)
        assert mul(mul(inverse(transform),cusp((x,y))),transform) == cusp((a,b))
        rows.add((x,y))
    # An odd-degree isogeny preserves the odd/odd line modulo 2, but
    # the primitive scaling in (8) takes two different values.
    assert {math.gcd(3*x,y) for x,y in rows} == {1,3}
    # Exhaust the continuation matrices modulo 4, including the two
    # signed solutions. Positive generators also generate their inverses
    # in this finite group.
    g0 = ((1,0,0,0),(2,1,0,0),(1,0,-1,0),(0,0,0,1))
    g1 = ((1,-2,0,0),(0,1,0,0),(0,0,1,0),(0,-1,0,-1))
    states = {power(g0,0)}
    pending = list(states)
    negatives = 0
    while pending:
        a = pending.pop()
        (p,q,s,_), (u,t,_,b) = a[2:]
        assert q%2 == u%2 == 0
        assert ((q-u)//2 - p*t) % 2 == 0
        assert (s == 3) == bool(p % 2)
        assert (b == 3) == bool(t % 2)
        if s == b == 3:
            negatives += 1
            mu1, mu2 = a[0][:2]
            assert (mu2*((p-1)//2+(t+1)//2)-mu1*((q-u)//2))%2 == 1
        for g in (g0, g1):
            nxt = tuple(tuple(v%4 for v in row) for row in mul(a,g))
            if nxt not in states:
                states.add(nxt)
                pending.append(nxt)
    assert negatives
    return [f"Primitive odd rows through 33 {len(rows)}, cusp powers 1..9 passed",
            "diag(3,1) scalings 1 and 3",
            f"Continuation matrices modulo 4 {len(states)}, negative-diagonal states {negatives}"]


def product(a, b, n):
    return [sum(a[i]*b[j-i] for i in range(j+1)) for j in range(n+1)]


def implicit_root(a):
    assert a[0] == 1
    root = [Q(1)]
    for j in range(1,len(a)):
        root.append((a[j]-sum(root[i]*root[j-i] for i in range(1,j)))/2)
    assert product(root,root,len(a)-1) == a
    return root


def quotient(a, b, n):
    values = []
    for j in range(n+1):
        values.append((a[j]-sum(values[i]*b[j-i] for i in range(j)))/b[0])
    return values


def transfer(n, j):
    """[y^n] (w(P^{-1}(y))/4)^j by Lagrange inversion."""
    if n == j:
        return 1
    if j == 0 or j > n or (n-j) % 2:
        return 0
    k = (n-j)//2
    value = sum(math.comb(2*n-j-1,i)*math.comb(n-2+k-i,k-i) for i in range(k+1))
    q, remainder = divmod(j*4**k*value,n)
    assert not remainder
    return q


def valuation(n, p):
    assert n
    e = 0
    while n % p == 0:
        n //= p
        e += 1
    return e


def primes(n):
    return [p for p in range(3,n+1,2) if all(p%d for d in range(3,math.isqrt(p)+1,2))]


def residue(a, p):
    assert a.denominator % p
    return (a.numerator*pow(a.denominator,-1,p)) % p


def prefix_log(q):
    """Enclose log(q) by rescaling to the interval [1,2]."""
    b = q.bit_length()-1
    lo, hi = log_bounds(Q(2))
    x, y = interval(Q(q,2**b),Q(q,2**b))
    return b*lo+log_bounds(x)[0], b*hi+log_bounds(y)[1]


def coefficient_checks():
    # Formal q=1,a=1,b=-1 only tests rational Taylor identities.
    # No arithmetic relation between real periods is assumed in the checks.
    n = 132
    E, V, U = ([Q(0)]*(n+1) for _ in range(3))
    for i in range(n//2+1):
        b = math.comb(2*i,i)
        E[2*i] = Q(b*b)
        if 2*i+2 <= n:
            V[2*i+2] = (4*(2*i+1)**2*V[2*i]-4**i*b)/(i+1)**2
        if 2*i+1 <= n:
            U[2*i+1] = -16**i*Q(4**i, (2*i+1)*b)**2
    block = [[transfer(i,j) for j in range(i+1)] for i in range(n+1)]

    def compose(a):
        return [sum(x*y for x,y in zip(row,a)) for row in block]

    h = [row[1] if i else Q(0) for i,row in enumerate(block)]
    h2 = product(h,h,n)
    h4 = product(h2,h2,n)
    # y=h sqrt(1-16h^2) exactly in the quotient coordinate.
    assert [v-16*w for v,w in zip(h2,h4)] == [0,0,1]+[0]*(n-2)
    E, V, U = (compose(a) for a in (E,V,U))
    Y = [e-v+u for e,v,u in zip(E,V,U)]
    assert Y[0] == 1 and Y[1] == -1
    # Singular implicit branch T^2=x*(1-Y), zero constant and unit slope.
    H = implicit_root([-x for x in Y[1:]])
    T = [Q(0)] + H
    Delta = [-x/2 for x in quotient(E,H,n-1)]
    YY = product(Y,Y,n)
    DY = [2*x for x in product(Y,E,n)]
    power_checks = 0
    for p in primes(127):
        q = p
        while q <= n:
            assert valuation(U[q].denominator,p) == 2*valuation(q,p)
            if 2*q <= n:
                assert valuation(V[2*q].denominator,p) == 2*valuation(q,p)
            power_checks += 1
            q *= p
    # Here the singular branch has a genuine quadratic correction.
    assert valuation(T[5].denominator,3) == 4
    assert residue(3**4*T[5]+Q(1,8),3) == 0
    checks = 0
    for r, c in ((1,1),(2,2),(4,-4)):
        # Substitute y=c*x^r in the P^{-1} calculation. For T divide by
        # c so that T^2=x^r*(1-Y)/c is still normalized to leading unit.
        for p in primes(127):
            if p < 5:
                continue
            for j in (1,2):
                i = p+j
                for values, direction, shift in ((Y,E,0), (YY,DY,0), (T,Delta,1)):
                    actual = p*p*c**(i-shift)*values[i]
                    reference = c**(j+1-shift)*direction[j]
                    assert residue(actual+reference,p) == 0
                    checks += 1
                assert residue(p*p*r*i*c**i*Y[i]+r*j*c**(j+1)*E[j],p) == 0
                checks += 1
            assert residue(p*p*Y[p+2],p) != 0
            assert residue(p*p*YY[p+1],p) != 0
    for d in (1,2,3,4,5,6,7,8,12,16):
        values = [Q(1)] + [Q(0)]*n
        for _ in range(d):
            values = product(values,E,n)
        for k in range(7):
            i = 2**(k+1)
            assert valuation(values[i].numerator,2) == 2+valuation(d,2)
    lines = [f"Prime power controls {power_checks}, fixed offset residues {checks}",
             "Singular implicit branch at p=3, j=2 has denominator valuation 4",
             "Dyadic power valuations for d=1..8,12,16 and k=0..6 passed",
             "Reduced Y prefix log denominator / degree in P^{-1}(x^r), q=a=1,b=-1"]
    for r in (1,2,4):
        for m in (32,64,128):
            denominator = math.lcm(*(v.denominator for v in Y[:m+1]))
            odd = math.lcm(*range(1,m+1,2))
            assert denominator == odd**2
            lo, hi = prefix_log(denominator)
            lines.append(f"r={r}, N={r*m}, {show_bounds((lo/(r*m),hi/(r*m)),6)}")
    return lines


def deletion():
    def cost(seq):
        return Q(sum((2*i+1)*v for i,v in enumerate(seq)),len(seq))
    checks = 0
    for m in range(2,7):
        for row in itertools.combinations_with_replacement((0,1,2,3,4),m):
            before = cost(row)
            for mask in range(1,2**m-1):
                retained = [v for i,v in enumerate(row) if mask >> i & 1]
                assert before-cost(retained) >= sum(row)-sum(retained)
                checks += 1
    return [f"Weighted row deletions through six rows {checks}"]


def main():
    if not __debug__:
        raise RuntimeError("Run without -O for the exact checks.")
    parser = argparse.ArgumentParser()
    parser.add_argument("--check", action="store_true", help="compare with output.txt")
    args = parser.parse_args()
    lines = rates() + monodromy() + coefficient_checks() + deletion()
    actual = "\n".join(lines) + "\n"
    if args.check and actual != Path(__file__).with_name("output.txt").read_text(encoding="utf8"):
        raise SystemExit("Mismatch against output.txt")
    print(actual, end="")


if __name__ == "__main__":
    main()
