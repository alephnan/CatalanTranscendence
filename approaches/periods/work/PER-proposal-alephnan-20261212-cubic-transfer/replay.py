"""Recompute the finite controls and compare their exact witnesses."""

from fractions import Fraction as Q
from itertools import product
from math import ceil, gcd, isqrt, log, prod
from pathlib import Path
import json
import sys

from arithmetic import (check_blocks, check_sequences, filtered, mul, plus,
                        sequences, sign, times, v2)
from rates import LOG2, cubic_comparison, fricke_bounds, ratio
from short import dot, lattice, orthogonal, sign_witness


def logs(x):
    assert x != 0
    return log(abs(x.numerator))-log(x.denominator)


def constants(bits=2400):
    # Euler transformation of G, with tail at most 2^(-bits).
    scale = 1 << bits
    beta, harmonic, total = Q(1), Q(0), Q(0)
    for k in range(bits):
        harmonic += Q(1, 2*k+1)
        total += beta*harmonic/(1 << (k+1))
        beta *= Q(2*k+2, 2*k+3)
    j = int(total*scale)
    g = Q(j, 2*scale), Q(j+2, 2*scale)

    def atan(q):
        n = 600
        x = sum(Q((-1)**k, (2*k+1)*q**(2*k+1)) for k in range(n))
        return x, x+Q(1, (2*n+1)*q**(2*n+1))

    a, b = atan(5)
    c, d = atan(239)
    gamma = (16*a-4*d)**2/32, (16*b-4*c)**2/32
    m = isqrt(2*scale*scale)
    return g, gamma, (Q(m, scale), Q(m+1, scale))


def signed(A, B, bounds):
    (a, b), (c, d) = A, B
    g, gamma, sqrt2 = bounds
    errors = []
    for e in (-1, 1):
        corners = [a*x+2*b*y-c+e*s*(a*y+b*x-d)
                   for x, y, s in product(g, gamma, sqrt2)]
        assert min(corners)*max(corners) > 0
        errors.extend(corners)
    return max(abs(x) for x in errors)


def outward(values):
    D = 1 << 360
    a = (min(values)*D)//1
    b = -((-max(values)*D)//1)
    assert a*b > 0
    return [str(Q(a, D)), str(Q(b, D))]


def witness(v, forms, bounds, r):
    g, gamma, _ = bounds
    t, k, d, y, h = (dot(v[:4], f) for f in forms)
    assert t and t.denominator == k.denominator == 1
    error = signed((t, y), (k, h), bounds)
    # Primitive polynomial in X evaluated at X=G+r*pi^2/16.
    content = gcd(int(t), int(2*k))
    lead, const = int(t)//content, -int(2*k)//content
    if lead < 0:
        lead, const = -lead, -const
    assert lead > 0 and gcd(lead, const) == 1
    values = [lead*2*(x+r*z)+const for x, z in product(g, gamma)]
    eval_g = [lead*2*x+const for x in g]
    item = {
        "input": list(v[:4]), "direction_defect": str(d),
        "raw_t": int(t), "raw_k": int(k),
        "coefficients_ascending": [const, lead], "degree": 1,
        "height": max(lead, abs(const)), "length": lead+abs(const),
        "interval_at_G_plus_r_pi2_over_16": outward(values),
        "interval_at_G": outward(eval_g),
    }
    return item, (log(item["height"]), log(item["length"]),
                  max(logs(x) for x in values), logs(error))


def multiplier(n, tau, r):
    lo, hi = ratio(tau, LOG2)
    power = ceil(n*hi)
    assert power-1 < n*lo <= n*hi <= power
    return (1 << power)*r.denominator


def describe(n, name, r, cols, tau, bounds, exact=False):
    A, B = cols
    T = None if exact else multiplier(n, tau, r)
    forms, basis, vol = lattice(A, B, r, T)
    row = basis[0] if exact else sign_witness(basis)
    item, values = witness(row, forms, bounds, r)
    item.update({"n": n, "pair": name, "slope_r": str(r), "match": "exact" if exact else "soft"})
    gs = orthogonal(basis)[1]
    assert prod(gs) == vol
    numbers = (logs(vol)/2, logs(min(gs))/2,
               max(logs(dot(v, v)) for v in basis)/2, logs(dot(row, row))/2, *values)
    output = " ".join(f"{x/n:.6f}" for x in numbers)
    print(name, "exact" if exact else "soft", n, r, output, v2(item["raw_t"]), flush=True)
    return item


def rows(n, a, b, bounds):
    A, B = filtered(a, n//132), filtered(b, n//132)
    det = plus(mul(A[0], B[1]), times(-1, mul(A[1], B[0])))
    assert sign(det) > 0 and sign((det[0], -det[1])) > 0
    root = bounds[2][1]
    growth = max(abs(x)+root*abs(y) for x, y in A)
    decay = max(signed(x, y, bounds) for x, y in zip(A, B))
    maximum = abs(det[0])+root*abs(det[1])
    print("rates", n, *(f"{logs(x)/n:.6f}" for x in (growth, decay, maximum)))
    return A, B


def run():
    tau, tau0 = fricke_bounds()
    cubic_comparison()
    a, b, derivative = sequences(31**2-1)
    check_sequences(a, b)
    check_blocks(a, b, derivative)
    bounds = constants()
    items = []
    print("family match n r volume gs basis input height length value signed v2(t)")
    for n in (40, 80, 120):
        cols = ((a[n-1], a[n]), (b[n-1], b[n]))
        for r in (Q(0), Q(3, 2), Q(523, 352)):
            items.append(describe(n, "adjacent", r, cols, tau0, bounds, exact=True))
        items.append(describe(n, "adjacent", Q(2), cols, tau0, bounds))
    print("rates n growth signed-error determinant")
    for n in (132, 264, 396):
        cols = rows(n, a, b, bounds)
        slopes = (Q(2), Q(0), Q(3, 2)) if n == 132 else (Q(2),)
        for r in slopes:
            items.append(describe(n, "filtered", r, cols, tau, bounds))
    output = json.dumps(items, indent=2, sort_keys=True)+"\n"
    path = Path(__file__).with_name("witnesses.json")
    if sys.argv[1:] == ["--write"]:
        path.write_text(output, encoding="utf8")
    else:
        assert sys.argv[1:] == []
        assert path.read_text(encoding="utf8") == output
    print("exact witness records", len(items))


if __name__ == "__main__":
    run()
