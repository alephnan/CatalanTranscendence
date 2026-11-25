"""Exact endpoint Gram, scalar interpolation, and local integral-lattice replays."""

import argparse
from fractions import Fraction as Q
from itertools import product
from math import ceil, comb, factorial, floor, gcd, lcm
from pathlib import Path
import sys

PACKAGE = Path(__file__).resolve().parent
sys.path.insert(0, str(PACKAGE.parents[3]))
from shared.catalan import enclosure, polynomial_interval


def convolve(left, right, count, modulus=None):
    values = [0] * count
    for i, x in enumerate(left[:count]):
        if x:
            for j, y in enumerate(right[:count-i]):
                values[i+j] += x * y
    if modulus is not None:
        return [v % modulus for v in values]
    return values


def power(series, exponent, count, modulus=None):
    out = [1] + [0] * (count - 1)
    while exponent:
        if exponent % 2:
            out = convolve(out, series, count, modulus)
        exponent //= 2
        if exponent:
            series = convolve(series, series, count, modulus)
    return out


def f_u(count):
    """Direct z=u/(2-u) substitution via binomial coefficients."""
    f = [Q(1)]
    for t in range(1, count):
        f.append(sum(Q((-1)**k * comb(t-1, k-1), 2**t * (2*k+1)**2)
                     for k in range(1, t+1)))
    return f


def y_power_at_u(i, count):
    return [(-1)**(i-k) * comb(i, k) if k <= i else 0 for k in range(count)]


def dot(left, right):
    return sum(x*y for x, y in zip(left, right))


def solve(matrix, vector):
    rows = [list(map(Q, row)) + [Q(entry)] for row, entry in zip(matrix, vector)]
    size = len(rows)
    for j in range(size):
        pivot = next(i for i in range(j, size) if rows[i][j])
        rows[j], rows[pivot] = rows[pivot], rows[j]
        unit = rows[j][j]
        rows[j] = [v / unit for v in rows[j]]
        for i, row in enumerate(rows):
            if i != j and row[j]:
                scalar = row[j]
                rows[i] = [x - scalar*y for x, y in zip(row, rows[j])]
    return [row[-1] for row in rows]


def endpoint_lift(n, m, contact, endpoint):
    f = f_u(contact)
    powers = [power(f, a, contact) for a in range(m+1)]
    tail = [convolve(y_power_at_u(i, contact), powers[a], contact)
            for i in range(1, n+1) for a in range(m+1)]
    rows = list(zip(*tail))
    gram = [[dot(rx, ry) for ry in rows] for rx in rows]
    target = [-dot(row, endpoint) for row in zip(*powers)]
    dual = solve(gram, target)
    coeffs = [dot(col, dual) for col in tail]
    assert [dot(row, coeffs) for row in rows] == target
    return list(endpoint) + coeffs


def binomial_coefficients(taylors):
    return [sum(comb(t, i)*taylors[t] for t in range(i, len(taylors)))
            for i in range(len(taylors))]


def projection_examples():
    checks = 0
    for n in range(1, 9):
        for contact in range(1, n+1):
            scalar = endpoint_lift(n, 0, contact, [1])
            assert dot(scalar, scalar) == Q(factorial(n-contact)*factorial(n+contact), factorial(n)**2)
            checks += 1
    for n, contact, m in [(4, 2, 2), (6, 5, 3), (9, 6, 2), (12, 8, 1)]:
        w = [1, -3, 2, 1][:m+1]
        tx = list(zip(*[power(f_u(contact), a, contact) for a in range(m+1)]))
        series = [dot(row, w) for row in tx]
        s = binomial_coefficients(series)
        scalar = endpoint_lift(n, 0, contact, [1])
        constructed = [0]*((n+1)*(m+1))
        constructed[:m+1] = w
        for i in range(n+1):
            constructed[i*(m+1)] += s[0]*scalar[i] - (s[i] if i < len(s) else 0)
        least = endpoint_lift(n, m, contact, w)
        diff = [b-a for a, b in zip(least, constructed)]
        assert diff[:m+1] == [0]*(m+1) and dot(least, diff) == 0
        assert dot(constructed, constructed) == dot(least, least) + dot(diff, diff)
        assert dot(s, s) <= 2*sum((2**i*u)**2 for i, u in enumerate(series))
        checks += 1
    return checks


def discriminant_examples():
    checked = 0
    for n, m in ((1, 1), (2, 0), (1, 2)):
        count = n*(m+1)
        for target in product(range(-2, 3), repeat=m+1):
            scalar = sum(target)
            residue = scalar % count
            least = endpoint_lift(n, m, 1, target)
            real_sq = dot(least, least)
            assert real_sq == dot(target, target) + Q(scalar**2, count)
            low = scalar//count
            best = min(dot(z, z) for z in product(range(low-1, low+3), repeat=count)
                       if sum(z) == scalar)
            add = Q(residue*(count-residue), count)
            assert real_sq + add == dot(target, target) + best
            assert (real_sq + add).denominator == 1
            checked += 1
    return checked


def rank_mod(matrix, p):
    rows = [[x % p for x in row] for row in matrix]
    used = 0
    for j in range(len(rows[0])):
        pivot = next((k for k in range(used, len(rows)) if rows[k][j]), None)
        if pivot is None:
            continue
        rows[pivot], rows[used] = rows[used], rows[pivot]
        unit = pow(rows[used][j], -1, p)
        rows[used] = [x*unit % p for x in rows[used]]
        for k in range(used+1, len(rows)):
            scalar = rows[k][j]
            if scalar:
                rows[k] = [(x - scalar*y) % p for x, y in zip(rows[k], rows[used])]
        used += 1
        if used == len(rows):
            break
    return used


def basis_in_z(indices, m, count, p, scaled):
    """Build columns Y^i F^a or Y^i(p²F)^a in one finite ring."""
    modulus = p**(2*m+1) if scaled else p
    f = []
    for k in range(count):
        denom = 2*k+1
        valuation = 0
        while denom % p == 0:
            denom //= p
            valuation += 1
        shift = (2 if scaled else 0) - 2*valuation
        assert shift >= 0
        f.append((-1)**k * p**shift * pow(denom, -2, modulus) % modulus)
    y = [-1] + [2*(-1)**(k-1) for k in range(1, count)]
    yp = [power(y, i, count, modulus) for i in indices]
    fp = [power(f, a, count, modulus) for a in range(m+1)]
    return [convolve(left, right, count, modulus) for left in yp for right in fp]


def local_diagonal(indices, m, p):
    ell = (p-1)//2
    jet_count = ell
    cols = basis_in_z(indices, m, jet_count, p, scaled=False)
    s = len(indices)*(m+1)
    rows = list(zip(*cols))
    first_full = next(k for k in range(1, jet_count+1) if rank_mod(rows[:k], p) == s)
    assertions = []
    for j in range(1, m+1):
        count = j*ell+first_full
        assert count <= (j+1)*ell and count <= (p*p-1)//2
        cols = basis_in_z(indices, m, count, p, scaled=True)
        reduced_cols = []
        for idx, col in enumerate(cols):
            a = idx % (m+1)
            if a:
                scale = p**(2*(a-min(a, j)))
                assert all(x % scale == 0 for x in col)
                reduced_cols.append([(x//scale) % p for x in col])
        assert rank_mod(list(zip(*reduced_cols)), p) == len(indices)*m
        assertions.append((j, count, 2*len(indices)*sum(min(a,j) for a in range(1,m+1))))
    return first_full-1, assertions


def brute_local_linear():
    p, count = 5, 4
    f = f_u(count)
    hits = []
    for exponent in (1, 5, 25):
        other = convolve(y_power_at_u(exponent, count), f, count)
        pairs = []
        for a, b in product(range(p*p), repeat=2):
            if all((a*x+b*y).denominator % p for x, y in zip(f, other)):
                pairs.append((a, b))
        assert all(a == b for a, b in pairs)
        hits.append((exponent, len(pairs)))
    assert hits == [(1, 1), (5, 5), (25, 25)]
    return hits


def format_interval(values, scale):
    low, high = values
    return f"({Q(floor(low*scale),scale)}, {Q(ceil(high*scale),scale)})"


def separated_witness():
    m, count = 3, 8
    prefix = power(f_u(count), m, count)
    centered = binomial_coefficients(prefix)
    den = lcm(*(x.denominator for x in prefix))
    coeffs = [den, *[-int(den*x) for x in centered]]
    assert gcd(*coeffs) == 1
    actual = convolve([den], prefix, count)
    for i, w in enumerate(centered):
        temp = y_power_at_u(i, count)
        actual = [x - den*w*y for x, y in zip(actual, temp)]
    assert actual == [0]*count
    raw = [-int(den*centered[0])] + [0]*(m-1) + [den]
    content = gcd(*raw)
    primitive = [x//content for x in raw]
    bounds = polynomial_interval(primitive, enclosure(96))
    assert bounds[0] > 0 or bounds[1] < 0
    return den, max(map(abs, coeffs)), primitive, format_interval(bounds, 1000)


def report():
    lines = [f"Exact scalar Gram and mixed projection checks: {projection_examples()}."]
    lines.append(f"Exact integral closest-coset minima at contact one: {discriminant_examples()}.")
    for indices, m, p in [((0, 1), 3, 37), ((0, 17), 3, 41), ((0, 2, 9), 2, 43)]:
        tested, profiles = local_diagonal(indices, m, p)
        lines.append(f"p={p}, I={indices}, m={m}: full unit jet minor through {tested}.")
        for j, count, index in profiles:
            lines.append(f"  window {j}, M={count}: scaled nonlinear columns have full rank; local index p^{index}.")
    pairs = brute_local_linear()
    lines.append("All 1,875 raw residue pairs tested at p=5, M=4, m=1.")
    lines.append(f"Active positive exponent and admissible pairs modulo 25: {pairs}.")
    denom, height, coeffs, interval = separated_witness()
    lines.append(f"One-layer example m=3, M=8: least clearing {denom}, true centered height {height}.")
    lines.append(f"Primitive positive-leading endpoint (ascending): {coeffs}.")
    lines.append(f"Degree 3, height {max(map(abs, coeffs))}, length {sum(map(abs, coeffs))}, signed interval {interval}.")
    return "\n".join(lines)+"\n"


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--check", action="store_true")
    args = parser.parse_args()
    output = report()
    if args.check and output != (PACKAGE/"output.txt").read_text(encoding="utf-8"):
        raise SystemExit("replay differs from output.txt")
    print(output, end="")
