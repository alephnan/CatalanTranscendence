"""Exact signed determinants and the odd-prime savings of (11)."""

from fractions import Fraction as Q
from math import comb, gcd, isqrt, lcm, prod
from pathlib import Path
import json


def log_unit(u):
    """Bounds for log u on [1,2]."""
    z = (u - 1) / (u + 1)
    assert 0 <= z <= Q(1, 3)
    t = sum(2 * z**i / i for i in range(1, 42, 2))
    return t, t + 2 * z**43 / (43 * (1 - z**2))


L2 = log_unit(Q(2))


def log_bounds(x):
    x = Q(x)
    assert x > 0
    k = x.numerator.bit_length() - x.denominator.bit_length()
    k -= x < Q(2)**k
    scale = 2**64
    y = x * scale / Q(2)**k
    lo, hi = y.numerator // y.denominator, -(-y.numerator // y.denominator)
    return (log_unit(Q(lo, scale))[0] + k * L2[k < 0],
            log_unit(Q(hi, scale))[1] + k * L2[k >= 0])


def show(bounds, scale=1, digits=6):
    q = 10**digits
    m, n = (round(t * q / scale) for t in bounds)
    assert m == n
    return f"{'-' if m < 0 else ''}{abs(m) // q}.{abs(m) % q:0{digits}d}"


def constants():
    l, h = L2
    a, b = log_bounds(3)
    c, d = log_bounds(5)
    lower = Q(53, 24) - 15*h/8 + (9*a + 25*c)/32
    upper = Q(53, 24) - 15*l/8 + (9*b + 25*d)/32
    old_lo, old_hi = (Q(197, 96) + 5*v/8 for v in L2)
    D = [sum((Q(1, 16)*L2[j],
              Q(27, 32)*log_bounds(Q(9, 2))[j],
              Q(25, 32)*log_bounds(Q(6, 5))[j],
              -Q(3, 16)*log_bounds(Q(4, 3))[1-j])) for j in range(2)]
    margin = (D[0] + Q(125, 24)*l - 2*upper,
              D[1] + Q(125, 24)*h - 2*lower)
    q, t = Q('16.43'), Q('10.97')
    joint = (margin[0] - (11-t)**2*h/24 - 1/q,
             margin[1] - (11-t)**2*l/24 - 1/q)
    assert q * Q('4.321') < 71 and q*t*h < 125
    assert joint[0] > Q('0.000055') and 1 + upper < 21*l/4
    print("Lambda", show((lower, upper), digits=10), "saving",
          show((old_lo - upper, old_hi - lower), digits=10))
    print("margin at t=11", show(margin, digits=10),
          "joint margin", show(joint, digits=10))


def valuation(x, p):
    assert x
    count = 0
    while x % p == 0:
        count += 1
        x //= p
    return count


def val(x, p):
    return valuation(x.numerator, p) - valuation(x.denominator, p)


def lists(n):
    assert n % 4 == 0
    a = n // 4
    return list(range(-a, 3*a)), list(range(-2*a, -a)) + list(range(3*a))


def values(n, x):
    """Telescoping sums from section 3. Arrays indexed by both signs."""
    c = [Q(comb(2*j, j), 4**j) for j in range(n + 1)]
    v, d = {0: Q(0)}, {0: 4*Q(x)}
    y = Q(2 - 4*x)
    for j in range(1, n + 1):
        if j > 1:
            y += 1 / (j*c[j]*(2*j-1))
        v[-j] = j*c[j]*y
    for i in range(1, n + 1):
        v[i] = sum(c[j]/(2*j+1) for j in range(i)) / c[i]
        f = Q(4*x)
        z = Q(0)
        for j in reversed(range(i)):
            z += Q(1, j+1) - Q(2, 2*j+1)
            f += c[j]/(2*j+1) * (z - Q(2, 2*j+1))
        d[i] = f / c[i]
    return v, d


def matrix(n, x):
    a, b = lists(n)
    v, d = values(n, x)
    return [[d[i] if i == j else (v[i] - v[j])/(i-j) for j in b] for i in a]


def det(rows):
    """Fraction-free condensation."""
    sign = pivot = 1
    while len(rows) > 1:
        i = next((j for j, r in enumerate(rows) if r[0]), None)
        if i is None:
            return 0
        sign *= (-1)**i
        h = rows.pop(i)
        for r in rows:
            a = r.pop(0)
            for j in range(len(r)):
                r[j], rem = divmod(h[0]*r[j] - a*h[j+1], pivot)
                assert not rem
        pivot = h[0]
    return sign * rows[0][0]


def primitive(n):
    rows = []
    multiplier = 1
    for r, s in zip(matrix(n, 0), matrix(n, 1)):
        h = lcm(*(t.denominator for t in r + s))
        multiplier *= h
        rows.append([(int(h*a), int(h*(b-a))) for a, b in zip(r, s)])

    def at(x):
        return det([[c + d*x for c, d in row] for row in rows])

    p = [0] * (n+1)
    col = [at(i) for i in range(n+1)]
    basis = [1]
    fact = 1
    for i in range(n+1):
        z, rem = divmod(col[0], fact)
        assert not rem
        for j, v in enumerate(basis):
            p[j] += z*v
        basis = [x - i*y for x, y in zip([0]+basis, basis+[0])]
        fact *= i+1
        col = [y-x for x, y in zip(col, col[1:])]
    assert p[-1] and sum(t * (-1)**j for j, t in enumerate(p)) == at(-1)
    content = gcd(*p) * (1 if p[-1] > 0 else -1)
    return [v // content for v in p], Q(multiplier, content)


def intervals(n, p):
    """Scaled Euler expansion, then outward Horner evaluation at G."""
    bits = 4*n*n + 128
    unit = 1 << bits
    g, h = 0, 1
    a = b = c = d = unit
    for k in range(bits):
        g += b >> (k+1)
        h -= (-d) >> (k+1)
        t = 2*k+3
        a, b = (t-1)*a//t, (t-1)*(t*b+a)//(t*t)
        c, d = -(-(t-1)*c//t), -(-(t-1)*(t*d+c)//(t*t))
    assert 0 < g <= h < unit
    low = high = 0
    for z in reversed(p):
        low = (z << bits) + (low * (g if low >= 0 else h) >> bits)
        high = (z << bits) - (-high * (h if high >= 0 else g) >> bits)
    assert low <= high and low * high > 0
    return [g, h, bits], [low, high, bits]


def residue(z, p):
    return z.numerator * pow(z.denominator, -1, p) % p


def local(n, p):
    """Check (7), (8), (11), (13), (15), (16) by the actual lists."""
    a = n // 4
    m, rem = divmod(a, p)
    b = p // 2
    v0, d0 = values(n, 0)
    sides = lists(n)
    data = []
    tests = [values(n, x) for x in (0, 1)]
    for r in range(p):
        u, v = [[i//p for i in side if i % p == r] for side in sides]
        c = sorted(set(u) & set(v))
        neg = sorted(i for i in u + v if i < 0)
        assert len(neg) == (2*a+r)//p and len(c) == -((r-3*a)//p)
        assert c == list(range(len(c)))
        assert neg == list(range(-len(neg), 0))
        assert len(u)-len(v) == 2*((a+r)//p) - (2*a+r)//p
        data.append((r > b, len(u)-len(v), min(len(u), len(v)),
                     len(neg), len(c)))
        low = r <= b
        order = 1 if low else 2
        scalar = (prod(r-i for i in range(b+1) if r != i)
                  * pow(prod(range(1, b+1)), -1, p) * order) % p
        assert scalar
        for k in set(u+v):
            j = k*p + r
            assert (2*k+1) % p and (k == -1 or (k+1) % p)
            t = 2*k+1
            value = v0[k] if low else (v0[k] + Q(1, t))/t
            for T, D in tests:
                assert residue(p**order*T[j] - scalar*value, p) == 0
                if k >= 0:
                    deriv = d0[k] if low else d0[k]/t - 2*v0[k]/t**2 - Q(4, t**3)
                    assert residue(p**(order+1)*D[j] - scalar*deriv, p) == 0

    H = sum(z[2] for z in data if z[0])
    ne = lambda high, sign: sum(s == high and d == sign for s, d, *_ in data)
    hp, hm, lp, lm = (ne(s, d) for s in (True, False) for d in (1, -1))
    assert hp + lp == hm + lm == min(rem, p-rem)
    if 2*rem < p:
        assert lp == 0
        N = 3*m + (3*rem)//p
        err = sum((s and d != 0 and (j, k) != (2*m+1, N)) or
                  (not s and d == 0 and (j, k) != (2*m, N+1))
                  for s, d, _, j, k in data)
        E = max(0, hm-err)
    else:
        assert hm == 0
        m += 1
        N = 3*m - (3*(p-rem))//p
        err = sum((not s and d != 0 and (j, k) != (2*m-1, N)) or
                  (s and d == 0 and (j, k) != (2*m, N-1))
                  for s, d, _, j, k in data)
        E = max(0, lp-err)
    return 2*n+H-lp, E


def record(n):
    poly, f = primitive(n)
    assert gcd(*poly) == 1 and poly[-1] > 0
    G, Pg = intervals(n, poly)
    unit = 1 << Pg[2]
    v, w = sorted(abs(Q(z, unit)) for z in Pg[:2])
    small = []
    upper = []
    for p in range(isqrt(2*n+1)+1, 3*n//2+1):
        if any(p % d == 0 for d in range(2, isqrt(p)+1)):
            continue
        pole = val(f, p)
        if 3*p <= 2*n:
            base, e = local(n, p)
            assert pole <= base-e
            small.append([p, base, e, pole])
        else:
            a, b = n//4, p//2
            cost = (4*max(0, 3*a-b-1) + 2*max(0, 2*a-b)
                    + max(0, min(p, 3*a)-max(b+1, p-2*a)))
            assert pole <= cost
            upper.append([p, cost, pole])
    odd = abs(f) / Q(2)**val(f, 2)
    paid = prod(p**e for p, _, e, _ in small)
    excess = prod(p**(z-e-y) for p, z, e, y in small)
    length = sum(map(abs, poly))
    fmt = lambda x: show(log_bounds(x), n*n)
    print(n, fmt(odd), fmt(length),
          show((log_bounds(v)[0], log_bounds(w)[1]), n*n), fmt(paid), fmt(excess))
    return {"n": n, "degree": len(poly)-1, "primitive_ascending": poly,
            "height": max(map(abs, poly)), "l1": length,
            "P_over_Delta": [f.numerator, f.denominator], "G": G, "P_G": Pg,
            "small_band": small, "upper_band": upper}


def main():
    assert __debug__, "Enable Python assertions"
    constants()
    print("n odd length value saving excess")
    records = [record(n) for n in (16, 24, 28, 32, 40)]
    path = Path(__file__).with_name("records.json")
    assert records == json.loads(path.read_text(encoding="utf-8"))
    print("All primitive and local certificates agree.")


if __name__ == "__main__":
    main()
