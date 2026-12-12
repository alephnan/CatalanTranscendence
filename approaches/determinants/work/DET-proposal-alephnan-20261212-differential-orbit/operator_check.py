"""Finite checks of the two inclusions in (O2), including the transpose boundary."""
from math import comb, isqrt
from replay import c, moment, ordinary, rational

P = 1000003


def residue(x):
    return x.numerator * pow(x.denominator, -1, P) % P


def trans(a):
    return list(zip(*a))


def multiply(a, b):
    cols = trans(b)
    return [[sum(x*y for x, y in zip(row, col)) % P for col in cols] for row in a]


def kernel(a):
    rows = [list(r) for r in a]
    n = len(rows[0])
    k = 0
    pivots = []
    for j in range(n):
        l = next((i for i in range(k, len(rows)) if rows[i][j]), None)
        if l is None:
            continue
        rows[k], rows[l] = rows[l], rows[k]
        inv = pow(rows[k][j], -1, P)
        y = rows[k] = [x*inv % P for x in rows[k]]
        for i, row in enumerate(rows):
            if i != k and row[j]:
                rows[i] = [(x-row[j]*z) % P for x, z in zip(row, y)]
        k += 1
        pivots.append(j)
    out = []
    for j in range(n):
        if j not in pivots:
            v = [int(i == j) for i in range(n)]
            for i, h in enumerate(pivots):
                v[h] = -rows[i][j] % P
            out.append(v)
    return out


def check(N, m):
    n, b, q, g, h = [N*k for k in (58, 9, 3, 5, 3)]
    A, L, C, H = [N*k for k in (22, 70, 75, 78)]
    assert 0 < m < g
    weights = [(-1)**k * comb(q, k) for k in range(q+1)]
    coeff = [residue(c(k)) for k in range(H+1)]

    def entries(i):
        raw = [[residue(rational(i, j)), residue(-3*ordinary(i, j)/2),
                residue(4*c(i-j))] for j in range(b, L+m)]
        return [[sum(x*y for x, y in zip(col[j:], weights)) % P for j in range(n+m)]
                for col in trans(raw)]

    data = [entries(i) for i in range(H)]

    def pair(i, pure, cutoff):
        a = [0]*H
        d = [0]*H
        for k in range(h+1):
            z = (-1)**k*comb(h, k)
            if pure:
                d[i+k] = z
            else:
                a[i+k] = z
                for j in range(i+1, cutoff):
                    d[j+k] += z*coeff[j-i-1]
        return [x % P for x in a], [x % P for x in d]

    def split(l):
        return ([pair(i, False, L+l) for i in range(A+l, C)]
                + [pair(i, True, L+l) for i in range(L+l, C)])

    def image(rows):
        out = []
        for a, d in rows:
            x, y = [], []
            for j in range(n+m):
                x.append(sum(z*f[j]+u*v[j] for z, u, (f, v, _) in zip(a, d, data)) % P)
                y.append(sum(z*r[j] for z, (_, _, r) in zip(a, data)) % P)
            out.append(x + y)
        return out

    def base(row):
        return row[:n]+row[n+m:2*n+m]

    full = list(map(base, image(split(0))))
    ker = kernel(full)
    assert len(ker) == n
    right = list(map(base, image(split(-m))))
    for j in range(m):
        for t in (n, 2*n):
            right.append([int(l == t-1-j) for l in range(2*n)])
        right.append([sum(x*pow(b+i+j+k+1, -1, P) for k, x in enumerate(weights)) % P
                      for i in range(n)] + [0]*n)
    clean = kernel(right)
    pairs = split(m)
    left = image(pairs)
    extra = [row[n:n+m]+row[2*n+m:] for row in left]
    for l, (a, d) in enumerate(pairs):
        for k in range(1, m+1):
            extra[l].append(sum(a[i]*residue(moment(i-k))
                                - d[i]*3*pow(2*(i-k+1), -1, P)
                                for i in range(k, H)) % P)
    dual = multiply(kernel(trans(extra)), list(map(base, left)))
    assert n-5*m <= min(len(clean), len(dual))
    assert not kernel(trans(dual))

    def act(rows, shift):
        out = []
        for r in rows:
            v = [0]*(2*n)
            for k, x in enumerate(r):
                j = k % n
                if shift:
                    if j+1 < n:
                        v[k+1] += x
                else:
                    v[k] += (j+b)*x
                    if j+1 < n:
                        v[k+1] -= q*x
                    if j+2 < n:
                        v[k+2] -= (j+b+q+1)*x
            out.append([x % P for x in v])
        return out

    count = 0
    x, y = clean, ker
    for j in range(m//2+1):
        u, v = x, y
        for i in range(m-2*j+1):
            assert all(not any(r) for r in multiply(full, trans(u)))
            assert all(not any(r) for r in multiply(dual, trans(v)))
            u, v = act(u, True), act(v, True)
            count += 1
        x, y = act(x, False), act(y, False)
    print('N m dim(K_m) dim(L_m) operators', N, m, len(clean), len(dual), count)


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError('Use Python with assertions enabled.')
    assert all(P % i for i in range(2, isqrt(P)+1))
    for cutoff in (1, 2, 4):
        check(1, cutoff)
