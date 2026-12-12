"""Test (M8) modulo primes, with scaled auxiliary components. See analytic.md §7."""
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


def check(shape, p, root, counts):
    n, b, q, g, h = shape
    A, L = b+q+2*g, b+q+n
    C, H = L+g, L+g+h
    assert p > H+2 and all(p % d for d in range(2, isqrt(p)+1))
    assert (p-1) % n == (p-1) % H == 0

    def inv(j):
        return pow(j, -1, p)

    def roots(k):
        w = pow(root, (p-1)//k, p)
        seq = [2*pow(w, j, p) % p for j in range(k)]
        assert len(set(seq)) == k
        return seq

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

    def block(edge, first, density):
        rows = [first[:L]]
        for i in range(1, H):
            tail = [(v-density[i-1]*inv(j)) % p for j, v in enumerate(rows[-1][:-1], 1)]
            rows.append([edge[i]] + tail)

        def diff(data, k):
            for _ in range(k):
                data = [[(x-y) % p for x, y in zip(r, s)] for r, s in zip(data, data[1:])]
            return data

        cols = list(zip(*diff(rows, h)))[b:]
        return list(zip(*diff(cols, q)))

    P, D = block(left, top, m), block(second, second, d)
    M = [[(P[i][j]+sum(c[k-i-1]*D[k][j] for k in range(i+1, L))) % p
          for j in range(n)] for i in range(A, C)] + D[L:]
    print('shape', *shape, 'prime', p)
    for left_count, second_count in counts:
        a = left_count + second_count
        size = H+q+a
        alpha = roots(n)[:a]
        xi = roots(H)[:left_count] + roots(H)[:second_count]
        beta = list(map(inv, alpha))
        def evaluate(i, j, t):
            if j < left_count:
                v = pow(t, A+i, p) if i < n-g else 0
            elif i < n-g:
                v = sum(c[k-A-i-1]*pow(t, k, p) for k in range(A+i+1, L))
            else:
                v = pow(t, L+i-(n-g), p)
            return v*pow(1-t, h, p) % p

        rows = [list(row)+[evaluate(i, j, t) for j, t in enumerate(xi)]
                for i, row in enumerate(M)]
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
        jets({0: left, 1: second, 3: [1]}, H-b, True)
        jets({0: [1]}, A)
        jets({0: [0]+c, 1: [-1]}, L)
        jets({0: [0]+top[1:], 1: [0]+second[1:],
              2: [0]+[inv(j) for j in range(1, L)], 3: [-1]}, L)
        for i, order in enumerate((h+q, h+q, q)):
            for j in range(order):
                local(i, [comb(k, j) % p for k in range(size)])
        for t in beta:
            for i in (0, 1, 2):
                local(i, [pow(t, k, p) for k in range(size)])
        for j, t in enumerate(xi):
            local(int(j >= left_count), [pow(t, k, p) for k in range(size)])
        value = determinant(tau, p)

        def F(t):
            return prod(1-r*t for r in alpha) % p

        leading = prod(-r for r in alpha) % p
        delta = prod(t-s for j, t in enumerate(beta) for s in beta[:j]) % p
        factor = (delta**2 * pow(F(1), 2*h+3*q, p) *
                  pow(leading, 2*H-4*(H+q)+q-a+1, p) *
                  prod(F(t)*pow(1-t, q, p) for t in xi)) % p
        assert factor and value**2 % p == (bordered*factor)**2 % p
        assert (value == 0) == (left_count > n-g)
        print('P, D, jets, bordered, factor', left_count, second_count, value, bordered, factor)


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError('Use Python with assertions enabled.')
    check((12, 2, 0, 2, 2), 1000081, 7, ((0, 0), (0, 1), (4, 2), (10, 2), (11, 1)))
    check((23, 5, 2, 2, 3), 1007861, 2, ((0, 0), (1, 1), (10, 1), (21, 2)))
    check((58, 9, 3, 5, 3), 1008853, 5,
          ((0, 0), (0, 3), (11, 0), (27, 2), (53, 5), (54, 4)))
