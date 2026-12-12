"""Test the deformed jet and bordered identities modulo primes. See controls.md."""
from math import comb, isqrt, prod


def determinant(matrix, p):
    n = len(matrix)
    a = [list(row) for row in matrix]
    assert all(len(row) == n for row in a)
    d = 1
    for j in range(n):
        k = next((k for k in range(j, n) if a[k][j]), None)
        if k is None:
            return 0
        if k != j:
            d = -d
            a[j], a[k] = a[k], a[j]
        d = d*a[j][j] % p
        inv = pow(a[j][j], -1, p)
        tail = a[j][j+1:]
        for k in range(j+1, n):
            if a[k][j]:
                r = a[k][j]*inv % p
                a[k][j+1:] = [(u-r*v) % p for u, v in zip(a[k][j+1:], tail)]
    return d


def check(shape, p, eps, counts):
    n, b, q, g, h, kappa = shape
    hp, hd = h+kappa, h-kappa
    A, L = b+q+2*g, b+q+n
    C, H = L+g, L+g+h
    assert p > H+2 and all(p % d for d in range(2, isqrt(p)+1))
    assert 2*g < n and 0 <= kappa <= min(h, g)

    def inv(j):
        return pow(j, -1, p)

    # Raw moments. G, E represent G and pi^2/4 in the expansions.
    G, E = 41, 19
    c = [comb(i, i//2)*pow(2, -i, p) % p if i % 2 == 0 else 0 for i in range(H+1)]
    m = [2*inv((i+1)*v) % p if v else 0 for i, v in enumerate(c)]
    d = [-3*inv(2*i+2) % p for i in range(H+1)]
    left, top, second = [4*G, m[0]], [4*G, E], [-E % p, d[0]]
    harmonic = 1
    for j in range(2, H+1):
        left.append(((j-1)*left[j-2]+m[j-2]+m[j-1])*inv(j) % p)
        top.append(((j-2)*top[j-2]+2*inv(j-1))*inv(j-1) % p)
        harmonic += inv(j)
        second.append(d[j-1]*harmonic % p)

    def block(edge, first, density, height):
        rows = [first[:L]]
        for i in range(1, H):
            tail = [(v-density[i-1]*inv(j)) % p for j, v in enumerate(rows[-1][:-1], 1)]
            rows.append([edge[i]] + tail)

        def diff(data, k):
            for _ in range(k):
                data = [[(x-y) % p for x, y in zip(r, s)] for r, s in zip(data, data[1:])]
            return data

        cols = list(zip(*diff(rows, height)))[b:]
        return list(zip(*diff(cols, q)))

    # Compute the continuation in the physical moments directly.
    shifted = [(u + 4*eps*w) % p for u, w in zip(left, c)]
    horizontal = [(4*(G+eps)) % p] + top[1:]
    P = block(shifted, horizontal, m, hp)
    D = block(second, second, d, hd)
    # Contact prescribes the coefficients in the D basis after
    # multiplying t^(i+1) by (1-t)^(2*kappa) / sqrt(1-t^2).
    v = [sum((-1)**r * comb(2*kappa, r) * c[t-r]
             for r in range(min(t, 2*kappa)+1)) % p for t in range(L)]
    M = [[(P[i][j]+sum(v[k-i-1]*D[k][j] for k in range(i+1, L))) % p
          for j in range(n)] for i in range(A, C-kappa)] + D[L:]
    assert len(M) == n
    print('shape', *shape, 'prime', p, 'eps', eps)
    for a in counts:
        size = H+q+a
        alpha, xi = list(range(2, 2+a)), list(range(7, 7+a))
        beta = list(map(inv, alpha))
        rows = [list(row)+[pow(t, A+i, p)*pow(1-t, hp, p) % p if i < n-g-kappa else 0
                           for t in xi] for i, row in enumerate(M)]
        rows += [[pow(t, j, p) for j in range(n)]+[0]*a for t in alpha]
        bordered = determinant(rows, p)

        tau = []

        def jets(form, length, reverse=False):
            for j in range(length):
                row = []
                for k in range(4):
                    series = form.get(k, [])
                    v = [series[j-i] if 0 <= j-i < len(series) else 0 for i in range(size)]
                    row.extend(v[::-1] if reverse else v)
                tau.append(row)

        def local(i, v):
            tau.append([0]*(size*i) + v + [0]*(size*(3-i)))

        jets({0: [0]+m, 1: [0]+d, 2: [1]}, H, True)
        shear = left[:]
        for k in range(0, len(shear), 2):
            shear[k] = (shear[k]+4*eps*comb(k, k//2)*pow(2, -k, p)) % p
        jets({0: shear, 1: second, 3: [1]}, H-b, True)
        jets({0: [1]}, A)
        jets({0: [0]+c, 1: [-1]}, L)
        jets({0: [0]+top[1:], 1: [0]+second[1:],
              2: [0]+[inv(j) for j in range(1, L)], 3: [-1]}, L)
        for i, order in enumerate((hp+q, hd+q, q)):
            for j in range(order):
                local(i, [comb(k, j) % p for k in range(size)])
        for t in beta:
            for i in (0, 1, 2):
                local(i, [pow(t, k, p) for k in range(size)])
        for t in xi:
            local(0, [pow(t, k, p) for k in range(size)])
        value = determinant(tau, p)

        def F(t):
            return prod(1-r*t for r in alpha) % p

        leading = prod(-r for r in alpha) % p
        delta = prod(t-s for j, t in enumerate(beta) for s in beta[:j]) % p
        factor = (delta**2 * pow(F(1), 2*h+3*q, p) *
                  pow(leading, 2*H-4*(H+q)+q-a+1, p) *
                  prod(F(t)*pow(1-t, q, p) for t in xi)) % p
        assert factor and value**2 % p == (bordered*factor)**2 % p
        assert value != 0
        print('a, jets, bordered, factor', a, value, bordered, factor)


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError('Use Python with assertions enabled.')
    for epsilon in (0, 3, -41):
        for target in ((12, 2, 0, 2, 2, 1), (23, 5, 2, 2, 3, 2),
                       (58, 9, 3, 5, 3, 1), (16, 1, 1, 3, 2, 0)):
            check(target, 1000003, epsilon, (0, 1, 2))
