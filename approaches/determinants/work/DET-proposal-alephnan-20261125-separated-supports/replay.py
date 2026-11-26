"""Exact replay for the disjoint-support Catalan determinants (stdlib only)."""

import argparse
import itertools
import json
import math
import sys
from fractions import Fraction as F
from pathlib import Path

ROOT = Path(__file__).resolve().parents[4]
sys.path.insert(0, str(ROOT))
from shared.catalan import enclosure, polynomial_interval  # noqa: E402

CASES = (
    (4, (2,)),
    (4, (4,)),
    (4, (8,)),
    (4, (12,)),
    (4, (2, 2)),
    (4, (2, 4)),
    (4, (2, 8)),
    (4, (4, 8)),
    (8, (4, 12)),
    (4, (2, 2, 2)),
    (4, (2, 4, 6)),
    (8, (2, 4, 8)),
    (4, (2, 2, 2, 2)),
)


def determinant(rows):
    """Clear row denominators, then use fraction-free elimination with pivoting."""
    denominators = [math.lcm(*(F(x).denominator for x in row)) for row in rows]
    a = [[int(x * d) for x in row] for row, d in zip(rows, denominators)]
    sign, previous = 1, 1
    for k in range(len(a) - 1):
        pivot = next((j for j in range(k, len(a)) if a[j][k]), None)
        if pivot is None:
            return F(0)
        if pivot != k:
            a[k], a[pivot] = a[pivot], a[k]
            sign = -sign
        lead = a[k][k]
        for j in range(k + 1, len(a)):
            entry = a[j][k]
            for l in range(k + 1, len(a)):
                numerator = lead * a[j][l] - entry * a[k][l]
                value, remainder = divmod(numerator, previous)
                assert not remainder
                a[j][l] = value
        previous = lead
    return F(sign * a[-1][-1], math.prod(denominators))


def moments(c, maximum, value):
    """Compute by the shifted-tail recurrence and check via polynomial division."""
    s = 2 * c
    tails = [value]
    for k in range(maximum):
        tails.append(F(1, (2 * k + 1) ** 2) - tails[-1])
    result = []
    for k in range(maximum + 1):
        coefficients = [math.comb(k, j) * c ** (k-j) * s**j for j in range(k+1)]
        moment = sum(a * tail for a, tail in zip(coefficients, tails))
        coefficients[0] -= (-c) ** k
        quotient = [0] * k
        for j in reversed(range(k)):
            quotient[j] = coefficients[j+1]
            coefficients[j] -= quotient[j]
        assert coefficients[0] == 0
        direct = (-c) ** k * value + sum(F(a, (2*j+1)**2) for j, a in enumerate(quotient))
        assert direct == moment
        result.append(moment)
    return result


def numerical_determinant(C, ns, value):
    size = sum(ns)
    rows = []
    for i, n in enumerate(ns):
        data = moments(C**i, size + n - 2, value)
        rows.extend(data[k:k+size] for k in range(n))
    return determinant(rows)


def evaluate(coefficients, x):
    value = 0
    for a in reversed(coefficients):
        value = value * x + a
    return value


def integral_coefficients(polynomial, positive_leading=False):
    d = math.lcm(*(F(x).denominator for x in polynomial))
    result = [int(x*d) for x in polynomial]
    g = math.gcd(*result)
    if positive_leading and result[-1] < 0:
        g = -g
    return [x // g for x in result]


def primitive_polynomial(C, ns):
    r = len(ns)
    values = [numerical_determinant(C, ns, F(j)) for j in range(r+1)]
    result, basis = [F(0)] * (r+1), [F(1)]
    for j in range(r+1):
        for k, b in enumerate(basis):
            result[k] += values[0] * b
        basis = [(a-j*b)/(j+1) for a, b in zip([F(0)]+basis, basis+[F(0)])]
        values = [b-a for a, b in zip(values, values[1:])]
    assert result[-1] > 0
    for z in (F(-2), F(3, 5)):
        assert evaluate(result, z) == numerical_determinant(C, ns, z)
    return integral_coefficients(result, positive_leading=True)


def sturm_chain(polynomial):
    sequence = [polynomial, [i*a for i, a in enumerate(polynomial)][1:]]
    while len(sequence[-1]) > 1:
        a, b = [F(x) for x in sequence[-2]], sequence[-1]
        while len(a) >= len(b):
            scale, offset = a[-1] / b[-1], len(a)-len(b)
            for j, x in enumerate(b):
                a[offset+j] -= scale*x
            while a and a[-1] == 0:
                a.pop()
        assert a, "Repeated root"
        sequence.append(integral_coefficients([-x for x in a]))
    return sequence


def variations(sequence, x):
    signs = []
    for p in sequence:
        v = evaluate(p, x)
        if v:
            signs.append(1 if v > 0 else -1)
    return sum(a != b for a, b in zip(signs, signs[1:]))


def isolate(sequence, lo, hi, bits):
    """Return disjoint root intervals with nonroot rational endpoints."""
    out = []
    todo = [(lo, hi, variations(sequence, lo), variations(sequence, hi))]
    while todo:
        a, b, va, vb = todo.pop()
        if va == vb:
            continue
        if va == vb+1 and b-a < F(1, 2**bits):
            out.append((a, b))
            continue
        mid = (a+b)/2
        while evaluate(sequence[0], mid) == 0:
            mid = (a+mid)/2
        vm = variations(sequence, mid)
        todo.extend([(a, mid, va, vm), (mid, b, vm, vb)])
    return sorted(out)


def dyadic_outward(lo, hi, exponent):
    unit = F(2)**exponent
    return {"power_of_two": exponent, "numerators": [math.floor(lo/unit), math.ceil(hi/unit)]}


def log2floor(v):
    assert v > 0
    e = v.numerator.bit_length() - v.denominator.bit_length()
    return e if v >= F(2)**e else e-1


def certificate_fields(p, g, bits):
    seq = sturm_chain(p)
    radius = F(2 + max(abs(a) for a in p) // p[-1])
    roots = isolate(seq, -radius, radius, bits+4)
    assert len(roots) == len(p)-1 and roots[-1][1] < g[0]
    boxes = [dyadic_outward(a, b, -bits) for a, b in roots]
    for box in boxes:
        a, b = (F(x, 2**bits) for x in box["numerators"])
        assert variations(seq, a)-variations(seq, b) == 1 and b < g[0]
    assert all(a["numerators"][1] < b["numerators"][0] for a, b in zip(boxes, boxes[1:]))
    low, high = polynomial_interval(p, g)
    assert low > 0
    e = log2floor(low)-50
    gaps = [(g[0]-b, g[1]-a) for a, b in roots]
    return {
        "degree": len(p)-1, "primitive_ascending": p,
        "height": max(map(abs, p)), "l1": sum(map(abs, p)), "leading_bit_length": p[-1].bit_length(),
        "P_G": dyadic_outward(low, high, e),
        "root_intervals_ascending": boxes,
        "minus_log2_gaps_integer_bounds": [[-log2floor(b)-1, -log2floor(a)] for a, b in gaps],
        "minus_log2_monic_value_integer_bounds": [-log2floor(high/p[-1])-1, -log2floor(low/p[-1])],
    }


def finite_case(C, ns, g):
    p = primitive_polynomial(C, ns)
    return {"C": C, "block_sizes": ns, **certificate_fields(p, g, 48 + 8*sum(ns))}


def vandermonde(xs):
    return math.prod(b-a for a, b in itertools.combinations(xs, 2))


def discrete_cross_check(ns):
    """Compare every bordered determinant with an independent marked configuration sum."""
    r, size = len(ns), sum(ns)
    p = [-10**i for i in range(r)]
    nodes = [[(n+1+k)*10**i for k in range(n)] for i, n in enumerate(ns)]
    # This discrete check uses independent supports and outside points. In each
    # block every mass is one, and there are exactly n_i distinct ordinary atoms.
    rows = [(i,k) for i,n in enumerate(ns) for k in range(n)]
    matrix = [[sum(x**(k+j) for x in nodes[i]) for j in range(size)] for i,k in rows]
    count = 0
    for h in range(1, r+1):
        indices = list(itertools.combinations(range(r), h))
        for A, B in itertools.product(indices, repeat=2):
            match = dict(zip(B, A))
            bordered = [row + [p[b]**k if i == b else 0 for b in B]
                        for row, (i,k) in zip(matrix, rows)]
            bordered.extend([[-p[a]**j for j in range(size)] + [0]*h for a in A])
            direct = determinant(bordered)
            total = 0
            choices = [itertools.combinations(nodes[i], n-(i in B)) for i,n in enumerate(ns)]
            for particle_blocks in itertools.product(*choices):
                row_factors, global_nodes = [], []
                for i, block in enumerate(particle_blocks):
                    local = list(block)
                    global_nodes.extend(block)
                    if i in match:
                        local.append(p[i])
                        global_nodes.append(p[match[i]])
                    row_factors.append(vandermonde(local))
                total += math.prod(row_factors) * vandermonde(global_nodes)
            assert direct == total > 0
            count += 1
    return {"block_sizes": ns, "verified_nonempty_minors": count}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true", help="compare all fields with certificate.json")
    args = parser.parse_args()
    terms = 320
    g0, g1 = enclosure(terms)
    gbox = dyadic_outward(g0, g1, -300)
    g = tuple(F(x, 2**300) for x in gbox["numerators"])
    result = {
        "format": "A dyadic interval denotes 2^power_of_two times both integer endpoints.",
        "Catalan_Euler_terms": terms, "Catalan_interval": gbox,
        "discrete_minors": [discrete_cross_check(ns) for ns in ((2,4,2), (2,2,2,2))],
        "polynomials": [finite_case(C, ns, g) for C, ns in CASES],
    }
    data = json.dumps(result, indent=2) + "\n"
    if args.check:
        assert data == Path(__file__).with_name("certificate.json").read_text()
        print(f"Verified {len(CASES)} primitive polynomials and "
              f"{sum(d['verified_nonempty_minors'] for d in result['discrete_minors'])} ordered minors.")
    else:
        print(data, end="")


if __name__ == "__main__":
    main()
