"""Finite quotient checks for the odd coordinate divisor."""

from math import isqrt

P = 1000003
LIMIT = 256


def inverse(x):
    return pow(x, -1, P)


def data(n):
    t, dt = 0, 0
    for i in range(n):
        inv = inverse(2*i+1)
        w = (t*inv + inv**2) % P
        dw = (dt*inv-2*t*inv**2-4*inv**3) % P
        yield (t, dt), (w, dw)
        t, dt = (2*(i+1)*w) % P, (2*w+2*(i+1)*dw) % P


def certificate(name, entries):
    n = len(entries)
    a = [[du if i == j else (v-u)*inverse(j-i) % P
          for j, (v, dv) in enumerate(entries)] for i, (u, du) in enumerate(entries)]
    sign = 1
    if name == "F":
        assert a[0][0] == 0
        a[0], a[1] = a[1], a[0]
        sign = -1
    prod = sign
    det = []
    for i in range(n):
        diag = a[i][i]
        assert diag
        prod = prod*diag % P
        if name != "F" or i >= 1:
            det.append(prod)
        inv = inverse(diag)
        for j in range(i+1, n):
            q = (a[j][i]*inv) % P
            a[j] = [(x-q*y) % P for x, y in zip(a[j], a[i])]
    assert det[0] == P-4
    assert min(det) > 0
    print(name, len(det), min(det), max(det), det[-1])


if __name__ == "__main__":
    assert all(P % q for q in range(2, isqrt(P)+1))
    print("family count minimum maximum last, residues mod", P)
    first, second = zip(*data(LIMIT))
    certificate("F", first)
    certificate("K", second)
