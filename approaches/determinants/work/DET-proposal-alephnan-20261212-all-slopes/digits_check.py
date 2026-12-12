"""Exact local tests for digits.md, independent of the global rate replay."""

from fractions import Fraction as F
from math import comb


def residue(x, modulus):
    # The inverse also tests integrality at the underlying prime.
    return x.numerator * pow(x.denominator, -1, modulus) % modulus


def arrays(H, width):
    """Generate the rational moments at x=0 by (1), (P1) and (P2)."""
    c = [F(comb(i, i//2), 1 << i) if i % 2 == 0 else F(0) for i in range(H)]
    m = [2 / ((i+1)*v) if v else F(0) for i, v in enumerate(c)]
    low, high = [F(0), F(2)], [F(0), F(0)]
    harmonic = [F(0)]
    for i in range(1, H):
        harmonic.append(harmonic[-1] + F(1, i))
        if i >= 2:
            low.append(((i-1)*low[i-2]+m[i-2]+m[i-1])/i)
            high.append(((i-2)*high[i-2]+F(2, i-1))/(i-1))
    M = [high]
    Z = [[F(0)] + [harmonic[i]/i for i in range(1, H)]]
    for i in range(1, H):
        M.append([low[i]] + [M[i-1][j-1]-m[i-1]/j for j in range(1, H)])
        Z.append([Z[0][i]] + [Z[i-1][j-1]-F(1, i*j) for j in range(1, H)])

    beta, gamma = [F(0)], [F(0)]
    W = [high]
    # Contact coefficients of y W^[d] at zero.
    Y = [[F(0)] + c[:-1]]
    for d in range(1, width+1):
        beta.append(((d-1)*beta[-1]+2)/(2*d-1))
        gamma.append(((d-1)*gamma[-1]+beta[-2])/(2*d-1))
        row, values = [gamma[d]], [F(0)]
        for j in range(1, H):
            row.append(W[-1][j]-row[-1]+(beta[d-1]-beta[d])/j)
            values.append(Y[-1][j]-values[-1])
        W.append(row)
        Y.append(values)
        # Compare to both finite sums in (P3).
        total, weighted, alt = F(0), F(0), F(0)
        for k in range(d):
            if k:
                alt = F(1, 2*k-1)-alt
            value = F(comb(d-1, k), 2*k+1)
            total += value
            weighted += value*alt
        assert 4*total == beta[d]*(1 << d)
        assert 8*weighted == gamma[d]*(1 << d)
    return M, Z, W, Y, beta, c, m


def at_two(data):
    """Compare B_2 and (P4) with total Taylor degrees below 128."""
    _, _, W, Y, beta, _, m = data
    width = len(beta)-1
    terms = 128
    columns = (0, 1, 5, 9, 14, 31)
    sums = {
        j: [sum(m[i+k]/(j+k+1) for k in range(terms-i)) for i in range(terms)]
        for j in columns
    }
    for d in range(1, width+1):
        a = [(-1)**i*comb(d+i-1, i) for i in range(terms+1)]
        b = sum(x*y for x, y in zip(a[1:], m))
        assert residue(b-beta[d], 1 << 100) == 0
        for j in columns:
            S = sum(x*y for x, y in zip(a, sums[j]))
            assert residue(S-sums[1][0]*Y[d][j]-W[d][j], 1 << 100) == 0
    return width, width*len(columns)


def odd(N, p, data):
    """Check raw formulas before applying differences to either group."""
    M, Z, W, Y, _, c, _ = data
    b, L, H, width = 9*N, 74*N, 83*N, 8*N
    assert p*p > 4*H and p <= H and width < len(W)
    s = (p-1)//2
    sign = (-1)**s
    E = [(-1)**(i//2)*comb(s, i//2) if i % 2 == 0 else 0 for i in range(p)]
    C = [residue(x, p) for x in c]

    def coeff(i):
        return C[i] if i >= 0 else 0

    central = range(max(b, H-p), min(p, L)) if 2*p > H else ()
    pairs = range(max(b, H-2*p), min(p, L-p))
    for i in range(H):
        U = [residue(p*p*x, p) for x in M[i][:L]]
        V = [residue(p*p*x, p) for x in Z[i][:L]]
        for j in range(L):
            J, a = divmod(j, p)
            d = (a-i-1) % p
            u = (i+1+d-a)//p
            first = M[u-1][J] if u > 0 else M[0][J+1]
            assert U[j] == E[d]*residue(first, p) % p
            assert V[j] == (residue(Z[i//p][J], p) if i % p == a else 0)
            # Compare both contact terms separately, for every multiplier.
            assert coeff(j-i-1) == E[d]*coeff(J-u) % p
            assert coeff(i-j) == sign*E[d]*coeff(u-J-1) % p
        for a in pairs:
            v = 2*E[2*p+a-i-1] if p+a <= i <= 2*p+a-1 else 0
            u = 2*E[a-i-1] if i < a else 0
            assert U[a] == v % p and U[p+a] == (u-v) % p
            assert V[a] == int(i == p+a)
            assert V[p+a] == (int(i == a)-int(i == p+a)) % p
        for j in central:
            rhs = sum(E[2*p+a-i-1]*pow(j-a, -1, p) for a in range(i-p+1))
            assert residue(p*M[i][j], p) == -2*rhs % p
            assert residue(p*Z[i][j], p) == (pow(i-p-j, -1, p) if i >= p else 0)

    for d in range(1, width+1):
        U = [residue(p*p*x, p) for x in W[d][:L]]
        if p <= 2*width:
            continue  # Only p^2-integrality is used in this range.
        q = [0] + [(-1)**i*comb(s, i) for i in range(s+1)]
        for _ in range(s-d):
            q = [x+y for x, y in zip(q+[0], [0]+q)]
        q.extend([0]*(p-len(q)))
        for j in range(L):
            J, a = divmod(j, p)
            assert U[j] == q[a]*residue(M[0][J+1], p) % p
            assert residue(Y[d][j], p) == q[a]*C[J] % p
        for a in pairs:
            assert U[a] == 0 and U[p+a] == 2*q[a] % p
        for j in central:
            assert residue(p*W[d][j], p) == 0
    both = H + (width if p > 2*width else 0)
    return H*L, width*L, both*len(pairs), both*len(central)


def run():
    if not __debug__:
        raise RuntimeError("Use Python with assertions enabled.")
    data = arrays(498, 48)
    print("Dyadic beta and discrepancy checks, 100 bits", *at_two(data))
    print("N, primes, monomial cells, polar cells, pairs, central")
    for N, primes in ((1, (19, 23, 31, 41, 43, 53, 67, 73, 79, 83)),
                      (2, (29, 31, 37, 71, 83, 89, 113, 163)),
                      (3, (37, 47, 53, 89, 127, 157, 211, 241)),
                      (6, (97,))):  # Boundary s_p=ell.
        rows = [odd(N, p, data) for p in primes]
        print(N, len(rows), *map(sum, zip(*rows)))


if __name__ == "__main__":
    run()
