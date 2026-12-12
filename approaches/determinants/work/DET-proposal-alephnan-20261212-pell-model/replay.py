"""Degree-53 certificate and finite controls for the quadratic pencil."""

from fractions import Fraction
from math import comb, isqrt, log, prod


def require(ok):
    if not ok:
        raise AssertionError("certificate failed")


def coarse(p):
    """Residue of P H S. The factor -3/2 cancels from S."""
    harmonic = [0]
    for k in range(1, 78):
        harmonic.append((harmonic[-1] + pow(k, -1, p)) % p)

    def z(i, j):
        return (harmonic[i] - harmonic[j]) * pow(i - j, -1, p) % p

    def pure(i, j):
        return sum((-1)**(a + b) * comb(3, a) * comb(3, b)
                   * z(70 + i + a, 9 + j + b)
                   for a in range(4) for b in range(4)) % p

    c = [[pure(i, j) for j in range(58)] for i in range(5)]
    for k in range(5):
        inv = pow(c[k][53 + k], -1, p)
        c[k] = [(x * inv) % p for x in c[k]]
        for i in range(5):
            if i != k:
                c[i] = [(x - c[i][53 + k] * y) % p
                        for x, y in zip(c[i], c[k])]
    require(all(c[i][53 + j] == int(i == j)
                for i in range(5) for j in range(5)))
    h = [[pow(i - j, -1, p) if (i - j) % 2 else 0
          for j in range(58)] for i in range(53)]
    return [[(h[i][j] - sum(h[i][53 + k] * c[k][j]
                           for k in range(5))) % p
             for j in range(53)] for i in range(53)]


def charpoly(A, p):
    """Reduce e_0, A e_0, ... in order, tracking polynomial relations."""
    n = len(A)
    v = [1] + [0] * (n - 1)
    rows = []
    for i in range(n + 1):
        t = v + [0] * (n + 1)
        t[n + i] = 1
        for j, pivot in enumerate(rows):
            t = [(a - t[j] * b) % p for a, b in zip(t, pivot)]
        if i == n:
            require(not any(t[:n]) and t[-1] == 1)
            return t[n:]
        require(t[i] != 0)
        inv = pow(t[i], -1, p)
        rows.append([a * inv % p for a in t])
        v = [sum(a * b for a, b in zip(row, v)) % p for row in A]
    raise AssertionError("unreachable")


def irreducible(h, p):
    """For degree 53, no field root and X^(p^53) = X suffice."""
    n = 53
    require(len(h) == n + 1 and h[-1] == 1)
    for x in range(p):
        value = 0
        for c in reversed(h):
            value = (x * value + c) % p
        require(value != 0)

    def mul(a, b):
        c = [0] * (2 * n - 1)
        for i, u in enumerate(a):
            if u:
                for j, v in enumerate(b):
                    c[i + j] += u * v
        for k in range(2 * n - 2, n - 1, -1):
            t = c[k] % p
            if t:
                for j, v in enumerate(h):
                    c[k - n + j] -= t * v
        return [v % p for v in c[:n]]

    x = [0, 1] + [0] * (n - 2)
    one = [1] + [0] * (n - 1)
    xp, z, k = one, x, p
    while k:
        if k % 2:
            xp = mul(xp, z)
        z = mul(z, z)
        k //= 2
    powers = [one]
    for _ in range(1, n):
        powers.append(mul(powers[-1], xp))
    v = x
    for _ in range(n):
        v = [sum(a * b for a, b in zip(v, col)) % p
             for col in zip(*powers)]
    require(v == x)


def pell(N):
    """Use the last Pell denominator at most Q for sqrt(2)."""
    Q = 1 << (103 * N)

    def mul(x, y):
        r, q = x
        a, b = y
        return r * a + 2 * q * b, r * b + q * a

    powers = [(1, 1)]
    while powers[-1][1] <= Q:
        powers.append(mul(powers[-1], powers[-1]))
    r, q = 1, 0
    for x in reversed(powers):
        rr, qq = mul((r, q), x)
        if qq <= Q:
            r, q = rr, qq
    require(r + q > Q)
    require(abs(r * r - 2 * q * q) == 1 and Q < 3 * q <= 3 * Q)
    t = -(r * r - 2 * q * q) * r % q
    s = (1 + r * t) // q
    require(q * s - r * t == 1)
    # [[q,t],[r,s]]^{-1} diag(N^2,1) modulo N^3
    l, m, u, v = [x % N**3 for x in (s * N**2, -t, -r * N**2, q)]
    m += N**6
    a, b = q * l + t * u, q * m + t * v
    c, d = r * l + s * u, r * m + s * v
    require([x % N**3 for x in (a, b, c, d)] == [N**2, 0, 0, 1])
    require(a * d - b * c != 0)
    require(3 * a * N * 2 * (1 + (58 * N).bit_length()) < b)
    for x, y, exp in ((a, c, 3), (b, d, 6)):
        require(0 < x <= 3 * Q * N**exp and y >= 0)
        # The rationalized denominator y + sqrt(2) x exceeds y + x.
        require(abs(y * y - 2 * x * x) * Q < 16 * N**exp * (x + y))
    return a, b, c, d


def multiplier(cap):
    """lcm(1,...,cap) by prime powers."""
    sieve = bytearray([1]) * (cap + 1)
    powers = []
    for i in range(2, cap + 1):
        if sieve[i]:
            for j in range(i * i, cap + 1, i):
                sieve[j] = 0
            a = i
            while a <= cap // i:
                a *= i
            powers.append(a)
    return prod(powers)


def pure_cost(N):
    """Sum logs of the two row-specific lcms and the common 2."""
    bound = 78 * N
    increments = [0.0] * (bound + 1)
    for i in range(2, bound + 1):
        if increments[i] == 0:
            a = i
            while a <= bound:
                increments[a] = log(i)
                a *= i
            for j in range(i * i, bound + 1, i):
                if increments[j] == 0:
                    increments[j] = -1
    values = [0.0]
    for v in increments[1:]:
        values.append(values[-1] + max(v, 0))
    return sum(log(2) + values[73 * N + i] + values[64 * N + i]
               for i in range(5 * N))


def pure_decay():
    """Integer comparison for the five bands of transformed pure rows."""
    def beta(a, b):
        return Fraction((a + b)**(a + b), a**a * b**b)
    y = beta(9, 3)**5 * prod(beta(70, 3 + i) for i in range(5))
    require(y > 2**179)
    return 179 * log(2)


def controls(N):
    require(N > 78 and all(N % j for j in range(2, isqrt(N) + 1)))
    h = charpoly(coarse(N), N)
    irreducible(h, N)
    if N == 1181:
        print("characteristic polynomial modulo 1181 in ascending order")
        print(h)
    pell(N)
    n, m, g = 58 * N, 53 * N, 5 * N
    L = multiplier(n)
    require(L % N == 0 and L % (N * N) != 0)
    logQ, logW = 103 * N * log(2), 181 * N * log(2)
    cost = (m * (logW + 2 * log(N)) + pure_cost(N)) / N**2
    decay = (m * (logQ + logW - log(L // N) - log(64 * N**4))
             + pure_decay() * N**2 - n * log(n) - g * log(3)) / N**2
    print("N", N, "degree 53, Pell and multiplier checks passed")
    print("decay cost margin", *(f"{v:.6f}" for v in
                                   (decay, cost, decay - cost)))


def main():
    for N in (1181, 1187, 1531):
        controls(N)
    decay = 53 * (284 * log(2) - 58) + pure_decay()
    cost = 53 * 181 * log(2) + 710
    print("leading decay cost margin", *(f"{v:.6f}" for v in
                                          (decay, cost, decay - cost)))
    print("mixed column coefficient", f"{206 * log(2):.6f}")


if __name__ == "__main__":
    main()
