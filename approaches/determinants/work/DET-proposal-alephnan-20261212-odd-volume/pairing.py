"""Local graph lattices and exact odd gcd of the unrestricted pairing."""

from math import prod
from pathlib import Path
import json

from replay import pair, prime, log_unit
from fractions import Fraction as Q


def generators(matrix, p, power):
    """Input p-integral coefficients, solve A x = 0 mod p**power."""
    n = len(matrix[0])
    mod = p**power
    rows = [[x % mod for x in r] for r in matrix]
    rows.extend([[j*x % mod for j, x in enumerate(r)] for r in rows[:]])
    domain = [[int(i == j) for j in range(n)] for i in range(n)]
    fixed = []
    while power > 0 and domain:
        u = next(((i, j) for i, r in enumerate(rows)
                  for j, z in enumerate(r) if z % p), None)
        if u is None:
            power -= 1
            mod //= p
            rows = [[z//p for z in row] for row in rows]
            continue
        i, j = u
        top = rows.pop(i)
        inv = pow(top.pop(j), -1, mod)
        base = domain.pop(j)
        step = [z*inv % mod for z in top]
        fixed.append([mod*x for x in base])
        for k, r in enumerate(domain):
            domain[k] = [z-step[k]*x for z, x in zip(r, base)]
        for k, r in enumerate(rows):
            a = r.pop(j)
            if a:
                rows[k] = [(z-a*s) % mod for z, s in zip(r, step)]
    assert len(fixed) + len(domain) == n
    return fixed + domain


def minimum(n, X, den, p):
    power = 0
    while den % p == 0:
        den //= p
        power += 1
    if not power:
        return 0
    U = generators(X, p, power)
    V = generators(list(zip(*X)), p, power)
    best = 2*power
    for x in U:
        for y in V:
            z = sum(a*b for a, b in zip(x, y))
            if z == 0:
                continue
            v = 0
            while v < best and z % p == 0:
                z //= p
                v += 1
            best = min(v, best)
            if not best:
                return 0
    return best


def pairing(n):
    graph, den = pair(n, True)
    X = [r[:n] for r in graph]
    rows = []
    for p in range(3, 2*n+1, 2):
        if not prime(p):
            continue
        v = minimum(n, X, den, p)
        rows.append([p, v])
        if p*p <= 2*n:
            continue
        if 3*p > 2*n and p < n and (3*p+1)//2-n >= 2:
            assert v == 2
        if p >= n+2:
            assert v == 0
    z = prod(p**v for p, v in rows)
    k = z.bit_length()-1
    lo, hi = log_unit(Q(z, 1 << k))
    l2, h2 = log_unit(Q(2))
    a = round((lo+k*l2)*10**6/n)
    assert a == round((hi+k*h2)*10**6/n)
    print(n, f"{a//10**6}.{a%10**6:06d}")
    return {"n": n, "odd_gcd": z, "valuations": rows}


def main():
    assert __debug__, "Enable assertions"
    print("n log(odd gcd)/n")
    records = [pairing(n) for n in (16, 32, 48, 64)]
    assert records == json.loads(Path(__file__).with_name("pairing.json").read_text())
    print("Pairing gcds agree.")


if __name__ == "__main__":
    main()
