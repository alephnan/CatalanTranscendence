"""Compare deformed, bordered Taylor determinants and physical arrays mod p."""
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


def check(shape, p, eps, counts, slope):
    n, b, q, g, h, r, k, w = shape
    hp, hd = h+k, h-k
    A, L = b+q+2*g-r, b+q+n
    start = b+q+r
    H = L+g+h
    J = H+q+w
    rank = 5
    kappa = slope[0]*pow(slope[1], -1, p) % p
    assert p > J+10 and all(p % d for d in range(2, isqrt(p)+1))
    assert 2*g < n and -g <= k <= g and hp+w >= 0 and hd >= 0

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

    def block(edge, first, density):
        rows = [first[:L]]
        for i in range(1, H):
            tail = [(v-density[i-1]*inv(j)) % p for j, v in enumerate(rows[-1][:-1], 1)]
            rows.append([edge[i]] + tail)
        return rows

    def diff(data, order):
        for _ in range(order):
            data = [[(x-y) % p for x, y in zip(r, s)] for r, s in zip(data, data[1:])]
        return data

    def filtered(rows):
        return list(zip(*diff(list(zip(*rows))[b:], q)))

    # Continue the G term directly. Polar terms do not carry this slope.
    shifted = [(u + 4*eps*v) % p for u, v in zip(left, c)]
    horizontal = [(4*(G+eps)) % p] + top[1:]
    poly = block(shifted, horizontal, m)
    D = filtered(diff(block(second, second, d), hd))
    B, K, pm = [0], [4*G], []
    polar = [horizontal[:L]]
    for j in range(1, w+1):
        B.append(((j-1)*B[-1]+2)*inv(2*j-1) % p)
        K.append(((j-1)*K[-1]+B[-2])*inv(2*j-1) % p)
        pm.append((B[-2]-B[-1]) % p)
        row = [K[-1]]
        for l in range(1, L):
            row.append((polar[-1][l]-row[-1]+pm[-1]*inv(l)) % p)
        polar.append(row)

    # Divide each numerator at infinity and expand the remainder at -1.
    P, contacts = [], []
    for i in range(A, H-hp):
        num = [0]*i + [(-1)**j*comb(hp+w, j) for j in range(hp+w+1)]
        arr = [0]*L
        high_p = [0]*L
        for j in range(len(num)-1, w-1, -1):
            v = num[j] % p
            arr = [(x+v*y) % p for x, y in zip(arr, poly[j-w])]
            for l in range(min(j-w+1, L)):
                high_p[l] += v*c[j-w-l]
            for l in range(w+1):
                num[j-l] -= v*comb(w, l)
        for j in range(w):
            v = sum((-1)**(l-j)*comb(l, j)*num[l] for l in range(j, w))
            arr = [(x+v*y) % p for x, y in zip(arr, polar[w-j])]
        P.append(arr)
        low_p = [0]*(i+1)+c
        low_p = low_p[:L]
        for _ in range(hp+w):
            for j in range(L-1, 0, -1):
                low_p[j] = (low_p[j]-low_p[j-1]) % p
        for _ in range(w):
            for j in range(1, L):
                low_p[j] = (low_p[j]-low_p[j-1]) % p
        contacts.append([(x+kappa*y) % p for x, y in zip(low_p, high_p)])
    P = filtered(P)
    contacts += [[(-(-1)**(j-i)*comb(hd, j-i)) % p if j >= i else 0
                  for j in range(L)] for i in range(start, H-hd)]
    M = [list(x)+list(y) for x, y in zip(P+D[start:], filtered(contacts))]
    assert len(M) == 2*n
    print('shape', *shape, 'prime', p, 'eps', eps, 'slope', *slope)
    for e in counts:
        size = J+e
        alpha, xi = list(range(2, 2+e)), list(range(11, 11+e))
        beta = list(map(inv, alpha))
        rows = [list(row)+[pow(t, A+i, p) if i < len(P) else 0
                           for t in xi] for i, row in enumerate(M)]
        rows += [[pow(t, j, p) for j in range(n)]+[0]*(n+e) for t in alpha]
        bordered = determinant(rows, p)
        tau = []

        def jets(form, length, reverse=False):
            for j in range(length):
                row = []
                for k0 in range(rank):
                    series = form.get(k0, [])
                    v = [series[j-i] if 0 <= j-i < len(series) else 0 for i in range(size)]
                    row.extend(v[::-1] if reverse else v)
                tau.append(row)

        def local(i, v):
            tau.append([0]*(size*i) + v + [0]*(size*(rank-1-i)))

        jets({0: [0]+m, 1: [0]+d, 2: [1]}, H, True)
        jets({0: left, 1: second, 3: [1]}, H-b, True)
        jets({0: [-x for x in c], 4: [1]}, H-b, True)
        jets({0: [1]}, A)
        jets({1: [1]}, start)
        jets({0: [0]+c, 1: [-1], 4: [kappa]}, L)
        jets({0: [0]+top[1:], 1: [0]+second[1:],
              2: [0]+[inv(j) for j in range(1, L)], 3: [-1], 4: [4*eps]}, L)
        for i, order in enumerate((hp+w+q, hd+q, q)):
            for j in range(order):
                local(i, [comb(k0, j) % p for k0 in range(size)])

        # At -1 eliminate D from both equations and u+ip from v.
        powers = [[comb(k0, j)*(-1)**(k0-j) % p if k0 >= j else 0
                   for k0 in range(size)] for j in range(w)]
        for j, row in enumerate(powers):
            local(1, row)
            local(4, row)
            for i, series in [(2, [-x for x in pm]),
                              (3, [K[l+1]-(K[l] if l else 0) for l in range(w)])]:
                r0 = [sum(series[j-l]*powers[l][k0] for l in range(j+1)) % p
                      for k0 in range(size)]
                tau.append(r0+[0]*(size*(i-1))+row+[0]*(size*(rank-1-i)))
        for t in beta:
            for i in range(rank):
                if i != 3:
                    local(i, [pow(t, j, p) for j in range(size)])
        for t in xi:
            local(0, [pow(t, j, p) for j in range(size)])
        value = determinant(tau, p)

        def F(t):
            return prod(1-r*t for r in alpha) % p

        leading = prod(-r for r in alpha) % p
        delta = prod(t-s for j, t in enumerate(beta) for s in beta[:j]) % p
        high = 3*H-2*b
        factor = (pow(kappa, b+q, p) * pow(2, w*(hd+2*q), p) * pow(delta, rank-2, p) *
                  pow(F(1), 2*h+w+3*q, p) * pow(F(-1), (rank-2)*w, p) *
                  pow(leading, high-rank*J+b+q+w-e+1, p) *
                  prod(F(t)*pow(1-t, hp+w+q, p) for t in xi)) % p
        assert factor and value**2 % p == (bordered*factor)**2 % p, (e, value, bordered, factor)
        assert value != 0
        print('e, jets, bordered, factor', e, value, bordered, factor)


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError('Use Python with assertions enabled.')
    for epsilon, slope in [(0, (1, 1)), (3, (11, 13)), (-41, (-4, 3))]:
        for target in ((12, 2, 0, 2, 2, 1, 1, 2), (23, 5, 2, 2, 3, 2, 2, 3),
                       (16, 1, 1, 3, 1, 3, -2, 4)):
            check(target, 1000003, epsilon, (0, 1, 3, 6), slope)
    check((63, 9, 2, 7, 2, 7, -4, 8), 1000003, 3, (0, 6), (11, 13))
