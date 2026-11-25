"""Exact checks for the modular transfer, the four Lucas seeds and 3-adic observability."""

import argparse
from fractions import Fraction as Q
from functools import cache, reduce
from itertools import combinations
from math import comb, factorial, gcd, isqrt, lcm, prod
from pathlib import Path


def add_poly(a, b, factor=1):
    out = list(a) + [0] * max(0, len(b) - len(a))
    for i, coefficient in enumerate(b):
        out[i] += factor * coefficient
    while out and out[-1] == 0:
        out.pop()
    return out


def mul_poly(a, b):
    out = [0] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            out[i+j] += x*y
    return out


def eval_poly(coeffs, x):
    total = 0
    for c in reversed(coeffs):
        total = total*x + c
    return total


def matmul(a, b):
    return [[sum(u*v for u, v in zip(row, col)) for col in zip(*b)] for row in a]


def det(a):
    return sum(a[0][i] * (a[1][(i+1) % 3]*a[2][(i+2) % 3]
                          - a[1][(i+2) % 3]*a[2][(i+1) % 3]) for i in range(3))


def inverse(a):
    denom = det(a)
    return [[Q(a[(j+1) % 3][(i+1) % 3]*a[(j+2) % 3][(i+2) % 3]
               - a[(j+1) % 3][(i+2) % 3]*a[(j+2) % 3][(i+1) % 3], denom)
             for j in range(3)] for i in range(3)]


@cache
def matrices(n):
    forward = mul_poly([2*n+2, -1], mul_poly([2*n+1, 2], [2*n+1, 2]))
    back = [0, 1, -4, 4]
    def red(f, divisor):
        while len(f) > 3:
            j = len(f)-4
            dist = add_poly(mul_poly(forward, [comb(j, i) for i in range(j+1)]),
                            [0]*j + back, -1)
            assert dist[-1] == -8
            f = add_poly(f, dist, Q(f[-1], 8))
        return [Q(c, divisor) for c in f + [0]*(3-len(f))]
    a = [red([0]*i + mul_poly([2*n+2, -1], [2*n+1, -1]), (2*n+1)*(2*n+2))
         for i in range(3)]
    b = [red([0]*i + mul_poly([2*n+1, 2], [2*n+1, 2]), 4*(n+1)**2)
         for i in range(3)]
    return a, b, matmul(b, inverse(a))


def interpolate(values):
    differences = list(values)
    basis, out = [Q(1)], []
    for k in range(len(values)):
        out = add_poly(out, basis, differences[0])
        differences = [b-a for a, b in zip(differences, differences[1:])]
        basis = [Q(c, k+1) for c in mul_poly(basis, [-k, 1])]
    return out


def denominator(n):
    return 2*(n+1)**2*(4*n+1)**2*(4*n+3)**2


def cleared_window_checks(limit, polys):
    integer_polys = [[[int(c) for c in coeffs] for coeffs in row] for row in polys]
    assert integer_polys == polys
    identity = [[int(i == j) for j in range(3)] for i in range(3)]
    limit_rows = [identity[0]]
    for _ in range(4):
        limit_rows.append(matmul([limit_rows[-1]], limit)[0])

    polynomial_count = root_tests = regular_roots = 0
    for width in (3, 4, 5):
        offsets = list(combinations(range(1, width), 2))
        degree = 18*width-3
        values = {pair: [] for pair in offsets}
        primes = (101, 131, 193)
        for n in range(max(primes)):
            product = identity
            suffix = prod(denominator(n+i) for i in range(width))
            rows = []
            for i in range(width):
                rows.append([suffix*x for x in product[0]])
                step = [[eval_poly(entry, n+i) for entry in row]
                        for row in integer_polys]
                product = matmul(step, product)
                suffix //= denominator(n+i)
            for j, k in offsets:
                values[j,k].append(det([rows[0], rows[j], rows[k]]))

        for j, k in offsets:
            y = values[j,k]
            leading = 512**(3*width)*det([limit_rows[0], limit_rows[j], limit_rows[k]])
            assert leading.denominator == 1 and leading
            diffs = y[:degree+3]
            for _ in range(degree):
                diffs = [right-left for left, right in zip(diffs, diffs[1:])]
            assert diffs == [factorial(degree)*leading]*3
            polynomial_count += 1
            for p in primes:
                if leading.numerator % p:
                    roots = [n for n in range(p) if y[n] % p == 0]
                    assert len(roots) <= degree
                    for n in roots:
                        if all((n+i+1)*(2*(n+i)+1)*(4*(n+i)+1)*(4*(n+i)+3) % p
                               for i in range(width)):
                            regular_roots += 1
                    root_tests += 1
    return polynomial_count, root_tests, regular_roots


def companion_check():
    limit = [[Q(193, 16), Q(105, 4), Q(141, 8)],
             [Q(141, 8), Q(77, 2), Q(105, 4)],
             [Q(105, 4), 57, Q(77, 2)]]
    polys = [[interpolate([denominator(n)*matrices(n)[2][i][j] for n in range(9)])
              for j in range(3)] for i in range(3)]
    for n in range(55):
        a, b, t = matrices(n)
        assert det(a) == Q((4*n+1)**2*(4*n+3)**2, 256*(n+1)**2*(2*n+1)**2)
        assert det(b) == Q((2*n+1)**2, 16*(n+1)**2)
        for i in range(3):
            for j in range(3):
                poly = polys[i][j]
                assert eval_poly(poly, n) == denominator(n)*t[i][j]
                assert len(poly)-1 == 6+i-j and poly[-1]/512 == limit[i][j]
    eye = [[int(i == j) for j in range(3)] for i in range(3)]
    obs = [eye[0], limit[0], matmul([limit[0]], limit)[0]]
    companion = [[0, 1, 0], [0, 0, 1], [1, Q(21, 2), Q(1425, 16)]]
    assert det(obs) == Q(3051, 8) and matmul(obs, limit) == matmul(companion, obs)
    cube = matmul(matmul(companion, companion), companion)
    bmod = [[residue((cube[i][j]-eye[i][j])/Q(3), 3) for j in range(3)] for i in range(3)]
    assert bmod == [[0, 2, 1], [1, 0, 2], [2, 1, 0]]
    assert all(x % 3 == 0 for row in matmul(matmul(bmod, bmod), bmod) for x in row)
    assert det([eye[0], bmod[0], matmul([bmod[0]], bmod)[0]]) % 3 == 1
    integer = [[int(16*x) for x in row] for row in companion]
    obs = [eye[0]]
    for _ in range(40):
        obs.append(matmul([obs[-1]], integer)[0])
    total = 0
    for rows in combinations(obs, 3):
        assert det(rows) != 0
        total += 1
    return total, cleared_window_checks(limit, polys)


def residue(value, p):
    value = Q(value)
    return value.numerator * pow(value.denominator, -1, p) % p


@cache
def entry(n):
    jac = comb(2*n, n)
    weights = []
    for k in range(2*n+1):
        weights.append(comb(2*n, k)*jac**2)
        if k < 2*n:
            jac, remainder = divmod(jac*(2*n+2*k+1), 2*k+1)
            assert not remainder
    if n == 0:
        return weights, 1
    common = reduce(gcd, weights)
    common //= common & -common
    total = sum(weights)
    ell = lcm(*range(1, 4*n, 2))
    raw = tail = 0
    for j in reversed(range(2*n)):
        tail += weights[j+1]
        raw += (-1)**j * tail * (ell//(2*j+1))**2
    u = total//(total & -total)//common
    num = raw//(raw & -raw)//common
    return weights, gcd(ell**2, num//gcd(u, num))


@cache
def hsum(q):
    return sum((Q((-1)**t, (2*t+1)**2) for t in range(q)), Q(0))


@cache
def state(n, p):
    a, b = divmod(n, p)
    weights, moment = entry(n)
    power = int(2*b > p and 4*b < 3*p)
    assert all(w % (p**power) == 0 for w in weights)
    norm = pow(16, -n, p)
    vec = [0, 0, 0]
    for k, w in enumerate(weights):
        q, r = divmod(k, p)
        coeff = norm*(w//p**power) * residue(hsum(q + int(2*r > p)), p)
        for j in range(3):
            vec[j] = (vec[j] + pow(k, j, p)*coeff) % p
    assert moment % p or not vec[0]
    return vec


def halfbin(a, q, sign):
    value = Q(1)
    for i in range(1, a+1):
        value *= Q(2*q+sign+2*i, 2*i)
    return value


@cache
def seed_multipliers(a):
    ar = sum(comb(2*a,q)*halfbin(a,q,-1)**2*hsum(q) for q in range(2*a+1))
    br = sum(comb(2*a,q)*halfbin(a,q,1)**2*hsum(q+1) for q in range(2*a+1))
    cr = sum(comb(2*a+1,q)*halfbin(a,q,1)**2*hsum(q+1) for q in range(2*a+2))
    return ar, br, cr


def seed_checks(a, p):
    h = (p-1)//2
    ar, br, cr = seed_multipliers(a)
    assert state(a*p, p)[0] == residue(ar, p)
    high = state(a*p+h, p)
    if h % 2:
        assert high[0] == residue(ar+br, p)
    else:
        alt = (-1)**(h//2)*comb(h,h//2)
        assert high[1] == residue(br*(-1)**(h+1)*(1+Q(3*h,2))*alt, p)
    upper = state(a*p+h+1, p)
    coef = (-1)**(h//2)*comb(h-1,h//2)
    factor = (-1)**h*Q(coef, h)
    assert (upper[1]-upper[0]) % p == residue(factor*(2*a+1)*br, p)
    assert state((a+1)*p-1, p)[0] == residue((-1)**(h+1)*(h+2)*cr, p)
    return 4


def local_checks():
    seeds = transitions = obstructions = blocks = failures = 0
    large_pole_hits = []
    for p in range(11, 110):
        if any(p % v == 0 for v in range(2, isqrt(p)+1)):
            continue
        for a in range(3):
            if p*p <= 6*((a+1)*p-1)+12:
                continue
            seeds += seed_checks(a, p)
            for left, right in ((0, p//4), (p//4+1, (p-1)//2),
                                ((p+1)//2, 3*p//4), (3*p//4+1, p-1)):
                first = state(a*p+left, p)
                if left or a:
                    blocks += 1
                    failures += int(not any(first))
                    if not any(first):
                        ar, br, cr = seed_multipliers(a)
                        seed_product = prod(x.numerator for x in
                                            (ar, ar+br, br, (2*a+1)*br, cr) if x)
                        assert seed_product % p == 0
                for b in range(left, right+1):
                    n = a*p+b
                    val = state(n, p)
                    assert bool(any(val)) == bool(any(first))
                    if n and p < 4*n and entry(n)[1] % p == 0:
                        obstructions += 1
                        if p > 2*n:
                            large_pole_hits.append((n,p))
                    if b < right:
                        t = matrices(n)[2]
                        next_state = [sum(residue(c,p)*x for c,x in zip(row,val)) % p for row in t]
                        assert next_state == state(n+1,p)
                        transitions += 1
    assert (18,53) in large_pole_hits and (19,73) in large_pole_hits
    return seeds, transitions, blocks, failures, obstructions, large_pole_hits


def report():
    triples, (polys, reductions, roots) = companion_check()
    seeds, steps, blocks, exceptional, hits, large = local_checks()
    return (f"Exact rational transfer and determinant identities at 55 parameters.\n"
            f"Limiting companion, its 3-adic difference matrix, and {triples} arbitrary triples of offsets verified.\n"
            f"Exact degrees and leading coefficients of {polys} cleared window polynomials; "
            f"{reductions} full modular root counts with {roots} nonsingular roots.\n"
            f"Lucas seed functionals checked: {seeds}; invertible modular transitions: {steps}.\n"
            f"Relevant prime blocks: {blocks}; identically zero blocks at the tested small primes: {exceptional}; "
            f"each accounted for by a seed numerator.\n"
            f"Actual residual-divisor implications checked at {hits} prime/index hits.\n"
            f"Hits with 2n < p < 4n among the tested blocks: {sorted(large)}.\n")


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--check", action="store_true")
    args = parser.parse_args()
    output = report()
    if args.check and output != Path(__file__).with_name("output.txt").read_text(encoding="utf-8"):
        raise SystemExit("the exact replay differs from output.txt")
    print(output, end="")
