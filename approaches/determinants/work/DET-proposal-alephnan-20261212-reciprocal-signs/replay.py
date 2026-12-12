"""Dyadic checks on the actual split pencil. Python 3.10+, no dependencies."""

from fractions import Fraction as Q
from math import comb, log, lcm
from operator import or_
from functools import reduce


def v(x):
    """Binary valuation of a nonzero integer."""
    assert x
    return (x & -x).bit_length() - 1


def residue(x, bits):
    """Reduce a rational with odd denominator modulo 2**bits."""
    modulus = 1 << bits
    assert x.denominator & 1
    return x.numerator * pow(x.denominator, -1, modulus) % modulus


def moment(i):
    if i < 0 or i % 2:
        return Q(0)
    return Q(2 << i, (i + 1) * comb(i, i // 2))


def endpoints(bits):
    """Compute 2*theta and omega from their defining sums."""
    top = 2 * bits + 4
    # nu m_{2k} = 2k+1-s_2(k), so all omitted terms vanish.
    theta2 = sum(residue(moment(2*k) / (4*k + 2), bits) for k in range(top))
    omega = sum(residue(moment(2*k) / (2*k + 2), bits) for k in range(top))
    return theta2 % (1 << bits), omega % (1 << bits)


def filter_table(table, N):
    """Apply the two factors (1-t)**h and (1-x)**q exactly."""
    h, b, n = 3*N, 9*N, 58*N
    for _ in range(h):
        table = [[a - b1 for a, b1 in zip(row, row[1:])] for row in table]
    for _ in range(h):
        table = [[a - b1 for a, b1 in zip(r, s)] for r, s in zip(table, table[1:])]
    return [row[b:b+n] for row in table]


def matrices(N):
    """Construct B, A and the harmonic parts of V by rational arithmetic."""
    H, L, C, lo = 78*N, 70*N, 75*N, 22*N
    n = 58*N
    ms = [moment(i) for i in range(H)]
    c = [Q(comb(i, i//2), 1 << i) if i % 2 == 0 else Q(0) for i in range(H)]
    mm = [[Q(0)] * L for _ in range(H)]
    mm[1][0] = ms[0]
    for i in range(2, H):
        mm[i][0] = ((i-1)*mm[i-2][0] + ms[i-2] + ms[i-1]) / i
    for j in range(2, L):
        mm[0][j] = ((j-2)*mm[0][j-2] + Q(2, j-1)) / (j-1)
    for i in range(1, H):
        for j in range(1, L):
            mm[i][j] = mm[i-1][j-1] - ms[i-1] / j
    # A shared integer scale speeds up differencing. All divisions are checked.
    scale = 2**(2*H) * lcm(*range(1, H+1))**3
    def scaled(x):
        t, remainder = divmod(scale, x.denominator)
        assert not remainder
        return t*x.numerator

    mp = filter_table([[scaled(x) for x in row] for row in mm], N)
    h1 = [Q(0)]
    h2 = [Q(0)]
    for i in range(1, H):
        h1.append(h1[-1] + Q(1, i))
        h2.append(h2[-1] + Q(1, i*i))
    zp = filter_table([[scaled(-Q(3, 2) * ((h1[i]-h1[j])/(i-j) if i != j else -h2[i]))
                        for j in range(L)] for i in range(H)], N)
    ap = filter_table([[scaled(4*c[i-j]) if i >= j else 0
                        for j in range(L)] for i in range(H)], N)
    B, A = [], []
    for i in range(lo, C):
        row = mp[i]
        for k in range(i+1, L, 2):
            p = c[k-i-1]
            assert all(z % p.denominator == 0 for z in zp[k])
            row = [a + p.numerator*(z // p.denominator) for a, z in zip(row, zp[k])]
        B.append(row)
        A.append(ap[i])
    B.extend(zp[L:C])
    A.extend([[0]*n for _ in range(C-L)])
    return B, A, zp, v(scale)


def saturated_basis(rows, ncols, N, shift):
    """Dyadic Smith cost and a basis of the saturated row lattice.

    At each step strip the common power of two from all active rows, then
    eliminate a unit pivot. The returned precision accounts for all strips.
    Identity pivot columns certify saturation. Nullspace vectors are read
    from the remaining columns.
    """
    scale, bits = 80*N, 166*N + 76
    r = len(rows)
    assert all(v(x) >= shift-scale for row in rows for x in row if x)
    a = [[(x >> (shift-scale)) % (1 << bits) for x in row] for row in rows]
    cost = -scale*r
    pivots = []
    for i in range(r):
        loss = v(reduce(or_, (reduce(or_, row) for row in a[i:])))
        bits -= loss
        assert bits > 64
        cost += (r-i)*loss
        if loss:
            for j in range(i, r):
                a[j] = [x >> loss for x in a[j]]
        mask = (1 << bits) - 1
        p, col = next((j, k) for j in range(i, r)
                      for k, x in enumerate(a[j]) if x & 1)
        pivots.append(col)
        a[i], a[p] = a[p], a[i]
        inv = pow(a[i][col], -1, 1 << bits)
        a[i] = [(x*inv) & mask for x in a[i]]
        for j in range(r):
            if i != j and (t := a[j][col] & mask):
                a[j] = [(x - t*y) & mask for x, y in zip(a[j], a[i])]
    assert all((row[k] & mask) == int(i == j)
               for i, row in enumerate(a) for j, k in enumerate(pivots))
    kernel = []
    for col in sorted(set(range(ncols)) - set(pivots)):
        x = [0]*ncols
        x[col] = 1
        for row, p in zip(a, pivots):
            x[p] = -row[col] & mask
        kernel.append(x)
    return cost, a, kernel, bits


def minimum(indexed, bits):
    """Exact minimum of weight + valuation, or fail if precision is short."""
    mask = (1 << bits) - 1
    m = min((w + v(t) for w, x in indexed if (t := x & mask)), default=bits)
    assert m < bits
    return m


def small(N):
    n, g = 58*N, 5*N
    B, A, zp, scale = matrices(N)
    rows = [b+a for b, a in zip(B, A)]
    cost, dual, kernel, bits = saturated_basis(rows, 2*n, N, scale)
    theta2, omega = endpoints(bits)
    assert theta2 & 1 and omega == 0
    # omega vanishes to the precision in use, checked above.
    s = minimum(((j, 2*w[n+j] - theta2*w[j])
                 for j in range(n) for w in kernel), bits) - 1
    a = -minimum(((-j, z[n+j]) for j in range(n) for z in dual), bits)
    assert -a < bits - n
    shift = 2*(78*N).bit_length() + 2
    assert min(v(x) for row in zp for x in row if x) >= scale-shift
    y = [[(x >> (scale-shift)) % (1 << bits) for x in zp[k]]
         for k in reversed(range(22*N+1, 70*N))]
    t = minimum(((j, sum(x*i for x, i in zip(row, w)))
                 for j, row in enumerate(y) for w in kernel), bits) - shift
    _, _, vert, bits2 = saturated_basis(A[:n-g], n, N, scale)
    slope = minimum(((j, w[j]) for j in range(n) for w in vert), bits2)
    # F(X)=X**2-2 has F(theta) != 0. Take I=g, ell=0 in (C1).
    extra = [[2*x for x in A[i]]+B[i] for i in range(n-2*g, n-g)]
    _, _, both, bits3 = saturated_basis(rows+extra, 2*n, N, scale)
    comp = minimum(((j % n, x) for w in both for j, x in enumerate(w)), bits3)
    print(f"N={N}  nu(d)={cost}  nu(X)>={s}  nu(Y)>={t}  "
          f"max(j-nu(a_j))={a}  slope>={slope}  companion>={comp}")
    assert cost < 0 and min(s, t, slope, comp) > 0



def jacobi(N):
    """Verify the Jacobi blocks as rational matrices for J_0=5N."""
    r = 5*N
    for parity in (0, 1):
        s = len(range(parity, r, 2))
        d = 35*N + parity
        # In the basis (x/4)^k the coefficient of x^k is multiplied by 4^k.
        basis = []
        for j in range(s):
            row = [Q(0)]*s
            binom = Q(1)
            for a in range(j+1):
                for b in range(j-a+1):
                    row[a+b] += ((-4)**(a+b) * comb(d+j, j-a) *
                                 binom * comb(j-a, b))
                binom *= Q(2*j-1-2*a, 2*a+2)
            assert all(x.denominator == 1 for x in row)
            basis.append(row)
        gram = [[moment(2*(d+a+b)) / 4**(d+a+b)
                 for a in range(s)] for b in range(s)]
        for j, row in enumerate(basis):
            z = [sum(x*y for x, y in zip(row, g)) for g in gram]
            assert not any(z[:j])
            norm = sum(x*y for x, y in zip(row, z))
            assert v(norm.numerator) - v(norm.denominator) == (
                1 - (d+j).bit_count() + j.bit_count())


def harmonic(N):
    """Check mixed scaling, the raw residues, and the two correction strips."""
    P = 1 << ((78*N).bit_length()-1)
    Q0 = P // 2
    assert 39*N < P <= 78*N
    # Use P*H_i and P^2*H_i^(2) mod 8 throughout.
    h1, h2 = [0], [0]
    for i in range(1, 78*N):
        x = residue(Q(P, i), 3)
        h1.append((h1[-1]+x) % 8)
        h2.append((h2[-1]+x*x) % 8)
    columns = {}
    types = [0]*3
    for i in range(51*N, 78*N):
        if i < P:
            j, t = (i if i < 70*N else i-Q0), 0
        elif i < 70*N or i-P >= 9*N:
            j, t = (i if i < 70*N else i-P), 1
        else:
            j, t = i-Q0, 2
        assert 9*N <= j < 70*N and not (45*N <= j < 48*N)
        assert j not in columns
        columns[j] = i
        types[t] += 1
    count = 0
    for i in range(48*N, 78*N):
        # e is the denominator of the row scale divided by P^2.
        e = 4 if i < P else 2 if i >= 70*N and i-P < 9*N else 1
        # If P/4 does not divide i-j, the scaled entry is automatically
        # even by integrality of P*H. Otherwise 3 bits suffice.
        start = 9*N + (i-9*N) % (P//4)
        for j in range(start, 70*N, P//4):
            if i == j:
                value = -Q(h2[i], e)
            else:
                value = Q(P*(h1[i]-h1[j]), e*(i-j))
            unit = residue(value, 1)
            if 45*N <= j < 48*N:
                assert not unit
            if j in columns and (i >= P or columns[j] < P):
                assert unit == int(columns[j] == i)
            count += 1
        if i >= 51*N:
            j = i if i < 70*N else i-(P if e == 1 else Q0)
            assert columns[j] == i and (i-j) % (P//4) == 0
    return P, types, count


def controls(N):
    P, types, count = harmonic(N)
    s, t = (149*N+3)//4, (107*N+3)//4
    lam = sum(max(s-(75*N-1-i), t-(i-22*N)) for i in range(22*N, 75*N))
    R1, R2 = (127*N+3)//4, (85*N+3)//4
    cost = lam + R1*(R1+1)//2 + R2*(R2+1)//2
    # Shift d=40N, individual real error exp(-N/16).
    print(f"N={N}  P={P}  types={types}  critical={count}  "
          f"rounded_cost/N^2={cost/N**2:.6f}  "
          f"shift_log_rate={1/8 + (40*N-R1)*log(2)/N:.6f}")


if __name__ == "__main__":
    for N in (1, 2, 3):
        small(N)
        jacobi(N)
    for N in range(1, 129):
        harmonic(N)
    print("Harmonic pivots, mixed scales and correction strips passed N=1..128.")
    for N in (29, 31, 37, 47):
        controls(N)
