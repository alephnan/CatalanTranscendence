"""Primitive determinant controls for the two groups of columns in rank.md.

Use Python 3.10+ with assertions. The rational arrays, Bareiss replay and
real enclosures adapt the polynomial controls identified in finite.md.
"""

import argparse
import json
from fractions import Fraction as Q
from functools import lru_cache
from hashlib import sha256
from math import comb, gcd, lcm, log, prod


KAPPA = Q(11, 13)
SHAPES = ((16, 2, 1, 2, 1, 2, -1, 2),
          (32, 5, 1, 4, 1, 4, -2, 4),
          (63, 9, 2, 7, 2, 7, -4, 8))


def arrays(H):
    # The two rational arrays from (R1) at x=0. The x term vanishes mod p^2
    # after scaling the moments by p^2.
    m = [Q(2 << i, (i + 1) * comb(i, i // 2)) if i % 2 == 0 else Q(0) for i in range(H)]
    a, b = [Q(0), Q(2)], [Q(0), Q(0)]
    for j in range(2, H):
        a.append(((j - 1) * a[j - 2] + m[j - 2] + m[j - 1]) / j)
        b.append(((j - 2) * b[j - 2] + Q(2, j - 1)) / (j - 1))
    M = [b]
    Z = [[Q(0)] + [sum(Q(1, k) for k in range(1, j + 1)) / j for j in range(1, H)]]
    for i in range(1, H):
        M.append([a[i]] + [M[i - 1][j - 1] - m[i - 1] / j for j in range(1, H)])
        Z.append([Z[0][i]] + [Z[i - 1][j - 1] - Q(1, i * j) for j in range(1, H)])
    return M, Z


def determinant(a):
    """Bareiss elimination on a fresh integer matrix."""
    sign, prev = 1, 1
    for j in range(len(a)-1):
        if not a[j][j]:
            k = next((k for k in range(j+1, len(a)) if a[k][j]), None)
            if k is None:
                return 0
            a[j], a[k] = a[k], a[j]
            sign *= -1
        pivot = a[j][j]
        for row in a[j+1:]:
            for k in range(j+1, len(a)):
                row[k], rem = divmod(row[k]*pivot-a[j][k]*row[j], prev)
                assert not rem
        prev = pivot
    return sign*a[-1][-1]


def up(n, d):
    return -((-n)//d)


@lru_cache(None)
def constants(bits):
    """Enclose pi^2 and G, returning integer endpoints in units of 2^(-bits)."""
    scale = 1 << bits

    def atan(q):
        a, b, k, power = 0, 0, 0, q
        while True:
            den = (2*k+1)*power
            if den > scale:
                return a-1, b+1  # alternating remainder
            num = scale if k % 2 == 0 else -scale
            a += num//den
            b += up(num, den)
            k += 1
            power *= q*q

    a, b = atan(5)
    c, d = atan(239)
    lo, hi = 16*a-4*d, 16*b-4*c
    assert 0 < lo < hi
    square = (lo*lo//scale, up(hi*hi, scale))

    # Integrate the geometric expansion in (1-x^2)/2 against -log x.
    c0 = c1 = d0 = d1 = scale
    g0, g1 = 0, 1  # tail <= 2^(-bits)
    for k in range(bits):
        if k:
            q = 2*k+1
            c0, c1 = 2*k*c0//q, up(2*k*c1, q)
            d0, d1 = (2*k*d0+c0)//q, up(2*k*d1+c1, q)
        g0 += d0 >> (k+1)
        g1 += up(d1, 1 << (k+1))
    return square, (g0, g1)


def horner(coef, lo, hi, scale):
    left = right = 0
    for v in reversed(coef):
        terms = [x*y for x in (lo, hi) for y in (left, right)]
        left = v*scale + min(terms)//scale
        right = v*scale + up(max(terms), scale)
    assert left*right > 0 and (right-left)*10**12 < abs(left)
    return [left, right]


def central(j):
    return Q(comb(j, j//2), 1 << j) if j >= 0 and j % 2 == 0 else Q(0)


def difference(rows, order):
    for _ in range(order):
        rows = [[x-y for x, y in zip(a, b)] for a, b in zip(rows, rows[1:])]
    return rows


def matrix(n, b, q, g, h, r, k, ell, kappa=KAPPA):
    """Return full and reduced rational matrices, each as [intercept | slope]."""
    assert 0 <= r <= g < n and 0 <= g+k < n-ell
    assert min(b, q, h, ell, h-k, h+k+ell, 2*g-r+h+k+q) >= 0
    L = n+b+q
    H = L+g+h
    A, B = b+q+2*g-r, b+q+r
    M, Z = arrays(H)

    # First components z^i, with a separate column for the slope of each moment.
    width = L-b
    P = []
    for i in range(H):
        w = [central(i-j) for j in range(b, L)]
        contact = [central(j-i-1) + kappa*x for j, x in zip(range(b, L), w)]
        P.append(M[i][b:L] + contact + [4*x for x in w] + [0]*width)
    beta = gamma = Q(0)
    pol = M[0][:L]
    contact = [central(j-1) for j in range(L)]
    for v in range(1, ell+1):
        # M((1+z)^(-v), j) from the polar recurrence at x=0.
        mass = beta
        beta, gamma = (((v-1)*beta+2)/(2*v-1),
                       ((v-1)*gamma+mass)/(2*v-1))
        mass -= beta
        next_pol = [gamma]
        for j in range(1, L):
            next_pol.append(pol[j] + mass/j - next_pol[-1])
            contact[j] -= contact[j-1]
        pol = next_pol
        # Multiplication by z/(1+z) uses z = (1+z) - 1.
        rows = [pol[b:] + contact[b:] + [0]*(2*width)]
        for row in P:
            rows.append([x-y for x, y in zip(row, rows[-1])])
        P = rows
    P = difference(P[A:], h+k+ell)
    D = []
    for i in range(B, H):
        D.append([Q(-3, 2)*y for y in Z[i][b:L]]
                 + [-int(i == j) for j in range(b, L)] + [0]*(2*width))
    D = difference(D, h-k)
    assert len(P) == n-g+r-k and len(D) == n+g-r+k
    full = []
    for row in P+D:
        filtered = []
        for j in range(0, 4*width, width):
            raw = row[j:j+width]
            for _ in range(q):
                raw = [x-y for x, y in zip(raw, raw[1:])]
            filtered.extend(raw)
        full.append(filtered)
    current = [row[:] for row in full]
    for j in range(n+r, 2*n):
        base = current.pop(len(P))
        assert base[j] == (-1)**(q+1)
        for i, row in enumerate(current):
            if row[j]:
                t = row[j]*base[j]
                current[i] = [a-t*b for a, b in zip(row, base)]
                assert current[i][j] == 0
    reduced = [row[:n+r] + row[2*n:3*n+r] for row in current]
    return full, reduced


def check_columns(shape, raw):
    """Independently use the two series for every first-component row."""
    n, b, q, g, h, r, k, ell = shape
    A = b+q+2*g-r
    order = h+k+ell
    assert ell > 0

    @lru_cache(None)
    def a(u):
        # (1-z)^order (1+z)^(-ell)
        return (-1)**u * sum(comb(order, j)*comb(ell+u-j-1, u-j)
                             for j in range(min(order, u)+1))

    @lru_cache(None)
    def transfer(d):
        return sum(a(i)*central(d-i) for i in range(d+1))

    for i, row in enumerate(raw[:n-g+r-k]):
        for j in range(n):
            w = y = 0
            for v in range(q+1):
                m = b+j+v
                weight = (-1)**v * comb(q, v)
                y += weight * transfer(m-A-i-1)
                w += weight * (-1)**order * transfer(A+i+h+k-m)
            assert row[n+j] == y+KAPPA*w and row[2*n+j] == 4*w
            if j < r:
                assert y == 0


def scale(rows):
    n = len(rows)
    assert all(len(row) == 2*n for row in rows)
    den = [lcm(*(v.denominator for v in row)) for row in rows]
    return prod(den), [[int(x*d) for x in row] for d, row in zip(den, rows)]


def value(rows, t):
    n = len(rows)
    return determinant([[x+t*y for x, y in zip(row[:n], row[n:])] for row in rows])


def moduli():
    # A self-certifying version of the prime search, using p-1 = odd*2^s.
    shift = 252
    odd = 1
    while True:
        p = (odd << shift) + 1
        assert odd < (1 << shift)
        if pow(3, (p-1)//2, p) == p-1:
            yield p
        odd += 2


def hessenberg(h, p):
    """Return det(I + t*h) mod p while modifying h in place."""
    n = len(h)
    for i in range(n-2):
        j = i+1
        r = next((r for r in range(j, n) if h[r][i]), None)
        if r is None:
            continue
        if r != j:
            h[j], h[r] = h[r], h[j]
            for row in h:
                row[j], row[r] = row[r], row[j]
        inv = pow(h[j][i], -1, p)
        factors = []
        for k in range(j+1, n):
            row = h[k]
            t = row[i]*inv % p
            factors.append(t)
            row[i:] = [(x-t*y) % p for x, y in zip(row[i:], h[j][i:])]
        for row in h:
            row[j] = (row[j]+sum(x*y for x, y in zip(row[j+1:], factors))) % p
    polynomials = [[1]]
    for j in range(n):
        out = polynomials[-1] + [0]
        factor = 1
        for i in range(j, -1, -1):
            a = h[i][j]*factor % p
            for k, v in enumerate(polynomials[i], j-i+1):
                out[k] += a*v
            if i:
                factor = -factor*h[i][i-1] % p
        polynomials.append([x % p for x in out])
    return polynomials[-1]


def modular(rows, p):
    """Write det(A + t*B) as det(A) times det(I + t*A^(-1)*B)."""
    n = len(rows)
    mat = [[x % p for x in row] for row in rows]
    det = 1
    for j in range(n):
        r = next((r for r in range(j, n) if mat[r][j]), None)
        if r is None:
            return None
        if r != j:
            mat[j], mat[r] = mat[r], mat[j]
            det = -det
        pivot = mat[j][j]
        det = det*pivot % p
        inv = pow(pivot, -1, p)
        row = [x*inv % p for x in mat[j][j:]]
        mat[j][j:] = row
        for k in range(n):
            if k != j and mat[k][j]:
                t = mat[k][j]
                mat[k][j:] = [(x-t*y) % p for x, y in zip(mat[k][j:], row)]
    h = [row[n:] for row in mat]
    return [det*x % p for x in hessenberg(h, p)]


def reconstruct(rows):
    bound = prod(sum(map(abs, row)) for row in rows)
    coef = [0]*(len(rows)+1)
    modulus = 1
    for p in moduli():
        y = modular(rows, p)
        if y is None:
            continue
        inv = pow(modulus, -1, p)
        coef = [a+modulus*((b-a)*inv % p) for a, b in zip(coef, y)]
        modulus *= p
        if modulus > 2*bound:
            coef = [a if a <= bound else a-modulus for a in coef]
            assert all(abs(a) <= bound for a in coef)
            return coef
    raise AssertionError


def defects(raw, p):
    """Numbers of Smith factors divisible by p and p^2 at x=0."""
    mat = []
    for row in raw:
        r = []
        for j, v in enumerate(row[:len(raw)]):
            if 2*j < len(raw):
                v *= p*p
            r.append(v.numerator * pow(v.denominator, -1, p*p) % (p*p))
        mat.append(r)
    answer = []
    for mod in (p*p, p):
        for j in range(len(raw)):
            i = next((i for i, row in enumerate(mat) if row[j] % p), None)
            if i is None:
                continue
            pivot = mat.pop(i)
            inv = pow(pivot[j], -1, mod)
            pivot = [v*inv % mod for v in pivot]
            for r, row in enumerate(mat):
                if row[j]:
                    a = row[j]
                    mat[r] = [(x-a*y) % mod for x, y in zip(row, pivot)]
        assert all(v % p == 0 for row in mat for v in row)
        answer.append(len(mat))
        mat = [[v//p for v in row] for row in mat]
    return answer


def check_defects(raw):
    """Spot check the gain of (A5) over (A4) and the pair count at N=1."""
    evidence = []
    for p in (19, 23, 29, 31):
        s = (p-1)//2
        orders = [p-2, p-2, s+6, 6, s-8]
        sig = [tuple((x-a+p-1)//p for x in (18, 83, 9, 74)) for a in range(p)]
        dims = [2*(j-i)+3-2*(l-b) for i, j, b, l in sig]

        def contains(a, y):
            return a[0] <= y[0] and a[1] >= y[1] and a[2] >= y[2] and a[3] <= y[3]

        before = max(0, min(p, 74-p, 18)-max(9, 83-2*p)-2)
        for f in range(6):
            before = max(before, sum(max(0, v-f) for v in dims)
                         - sum(sorted(orders, reverse=True)[f:])-1)
        after = before
        for f in (2, 3, 4):
            for y, d in zip(sig, dims):
                if d > 0:
                    lower = sum(max(0, v-f+1, int(contains(a, y)))
                                for v, a in zip(dims, sig))
                    after = max(after, lower-orders[0]-sum(orders[f:])-1)
        first, second = defects(raw, p)
        assert first >= after > before
        evidence.append([p, before, after, first, second])
    return evidence


def record(shape):
    n, b, q, g, h, r, k, ell = shape
    raw, compact = matrix(*shape)
    check_columns(shape, raw)
    denominator, rows = scale(compact)
    coef = reconstruct(rows)
    d = min(n-r, n-g-k)
    assert coef[d] and not any(coef[d+1:])
    coef = coef[:d+1]
    direct = value(rows, 3)
    assert direct == sum(x*3**j for j, x in enumerate(coef))
    if n <= 32:
        den, full = scale(raw)
        assert abs(Q(value(full, 3), den)) == abs(Q(direct, denominator))
    divisor = gcd(*coef) * (1 if coef[-1] > 0 else -1)
    p = [x//divisor for x in coef]
    assert gcd(*p) == 1 and p[-1] > 0
    factor = Q(denominator, divisor)
    bits = 6*n*n + 200
    square, catalan = constants(bits)
    a, c = KAPPA.numerator, KAPPA.denominator*16
    var = [c*x-a*y for x in catalan for y in square]
    x = horner(p, min(var)//c, up(max(var), c), 1 << bits)
    at_g = horner(p, *catalan, 1 << bits)
    data = dict(n=n, b=b, q=q, g=g, h=h, r=r, k=k, ell=ell, kappa=str(KAPPA),
                degree=d, coefficients=p, height=max(map(abs, p)),
                length=sum(map(abs, p)), multiplier=[factor.numerator, factor.denominator],
                denominator_power_of_two=bits, value_numerators=x, at_G_numerators=at_g)
    if shape == SHAPES[-1]:
        data['smith_checks'] = check_defects(raw)
    return data


def diagnostic(rec):
    a, b = rec['multiplier']
    n = rec['n']
    cost = (log(abs(a))-log(b))/(n*n)
    margin = (rec['denominator_power_of_two']*log(2)
              - log(max(map(abs, rec['value_numerators']))))/(n*n)
    # Hexadecimal avoids interpreter-specific caps on decimal conversion.
    wire = rec.copy()
    for name in ('coefficients', 'multiplier', 'value_numerators', 'at_G_numerators'):
        wire[name] = [hex(v) for v in rec[name]]
    for name in ('height', 'length'):
        wire[name] = hex(rec[name])
    data = json.dumps(wire, sort_keys=True, separators=(',', ':'))
    return data, (n, rec['q'], rec['kappa'], rec['degree'], '%.7f' % (margin+cost),
                  '%.7f' % cost, '%.7f' % margin, sha256(data.encode()).hexdigest())


def run():
    if not __debug__:
        raise RuntimeError('Use Python with assertions enabled.')
    ap = argparse.ArgumentParser()
    ap.add_argument('--details', action='store_true')
    args = ap.parse_args()
    for shape in SHAPES:
        rec = record(shape)
        data, summary = diagnostic(rec)
        if args.details:
            print(data, flush=True)
        else:
            print(*summary, flush=True)
            for entry in rec.get('smith_checks', []):
                print('prime', *entry)


if __name__ == '__main__':
    run()
