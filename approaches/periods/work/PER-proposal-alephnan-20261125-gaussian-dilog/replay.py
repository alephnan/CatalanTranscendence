"""Exact checks for Gaussian small-argument reductions of Catalan's constant."""

import argparse
from collections import defaultdict
from fractions import Fraction as Q
from functools import cache
from heapq import heappop, heappush
from math import gcd, isqrt
from pathlib import Path
import sys

PACKAGE = Path(__file__).resolve().parent
sys.path.insert(0, str(PACKAGE.parents[3]))
from shared.catalan import enclosure


def norm(z):
    x, y = z
    return x * x + y * y


def children(w):
    x, y = w
    square = (x * x - y * y, 2 * x * y)
    if square[0] < 1:
        square = (1 - square[0], square[1])
    return (x + 1, y), square


def descend(radius):
    weights = defaultdict(Q, {(1, -1): Q(1)})
    work = [(2, (1, -1))]
    terminal = {}
    while work:
        magnitude, w = heappop(work)
        weight = weights.pop(w)
        if magnitude >= radius * radius:
            terminal[w] = weight
            continue
        for child, part in zip(children(w), (weight, weight / 2)):
            new_magnitude = norm(child)
            assert new_magnitude > magnitude
            assert child[0] >= 1 and child[1] <= -1
            if child not in weights:
                heappush(work, (new_magnitude, child))
            weights[child] += part
    return terminal


def canonical(z):
    for _ in range(4):
        if z[0] > 0 and z[1] >= 0:
            return z
        z = (-z[1], z[0])
    raise ValueError("zero has no factorization")


@cache
def factors(z):
    """Valuations modulo the four units by exact Gaussian trial division."""
    z = canonical(z)
    if z == (1, 0):
        return {}
    largest_norm = isqrt(norm(z))
    for x in range(1, isqrt(largest_norm) + 1):
        for y in range(isqrt(largest_norm - x * x) + 1):
            d = x * x + y * y
            if d == 1:
                continue
            re = z[0] * x + z[1] * y
            im = z[1] * x - z[0] * y
            if re % d == 0 and im % d == 0:
                return combine(factors((x, y)), factors((re // d, im // d)))
    return {z: 1}


def combine(left, right, scale=1):
    result = left.copy()
    for key, value in right.items():
        result[key] = result.get(key, 0) + scale * value
        if not result[key]:
            del result[key]
    return result


def wedge(left, right):
    result = defaultdict(int)
    for p, a in left.items():
        for q, b in right.items():
            if p < q:
                result[p, q] += a * b
            if q < p:
                result[q, p] -= a * b
    return {key: value for key, value in result.items() if value}


def boundary(x, y, b):
    den = factors((b, 0))
    z = combine(factors((x, y)), den, -1)
    one_minus = combine(factors((b - x, -y)), den, -1)
    return wedge(z, one_minus)


def odd_boundary(x, y, b):
    return combine(boundary(x, y, b), boundary(x, -y, b), -1)


def column_rank(columns):
    basis = {}
    for column in columns:
        row = {k: Q(v) for k, v in column.items()}
        while row:
            first = min(row)
            if first in basis:
                row = combine(row, basis[first], -row[first])
            else:
                divisor = row[first]
                basis[first] = {k: v / divisor for k, v in row.items()}
                break
    return len(basis)


def truncated(x, y, degree, terms):
    """Real and imaginary parts of a Taylor partial sum."""
    re, im = Q(1), Q(0)
    sr = si = Q(0)
    for k in range(1, terms + 1):
        re, im = re * x - im * y, re * y + im * x
        sr += re / k**degree
        si += im / k**degree
    return sr, si


@cache
def real_log(z, terms):
    return truncated(z, Q(0), 1, terms)[0]


def log_norm_parts(n, radius):
    e = n.bit_length() - 1
    j, rem = divmod(radius * n, 1 << e)
    v = Q(rem, radius * n)
    assert radius <= j < 2 * radius and 0 <= v < Q(1, radius)
    # The products of the individual (1-z)^(-1) telescope exactly.
    assert 2**e * Q(j, radius) / (1 - v) == n
    return e, j, v


def enclose_value(terminal, radius):
    """Evaluate the holomorphic formula independently of its five-term derivation."""
    terms = 90
    tail = Q(1, radius**terms * (radius - 1))
    scale = 2**145
    lo = hi = 0
    for (x, y), weight in terminal.items():
        n = x * x + y * y
        re, im = Q(x, n), Q(-y, n)
        dilog = truncated(re, im, 2, terms)[1]
        arg = truncated(re, im, 1, terms)[1]
        e, j, v = log_norm_parts(n, radius)
        log_n = (
            e * sum(real_log(Q(1, k), terms) for k in range(radius + 1, 2 * radius + 1))
            + sum(real_log(Q(1, k), terms) for k in range(radius + 1, j + 1))
            + real_log(v, terms)
        )
        log_error = (e * radius + j - radius + 1) * tail
        product_error = abs(log_n) * tail + abs(arg) * log_error + log_error * tail
        mid = weight * (dilog + log_n * arg / 2)
        error = weight * (tail + product_error / 2)
        lo += ((mid - error) * scale).__floor__()
        hi += ((mid + error) * scale).__ceil__()
    return Q(lo, scale), Q(hi, scale)


def residue_steps(radius, terminal):
    """Check monodromy rank by uncontaminated step rows, without floating point."""
    dyadic = 1 << ((radius // 2).bit_length() - 1)
    xs = list(range(dyadic, 9 * dyadic // 8 + 1))
    cutoffs = []
    removed = set()
    for x in xs:
        w = (x * x - 1, -2 * x)
        assert w in terminal
        exponent, j, v = log_norm_parts(norm(w), radius)
        assert exponent == 4 * (dyadic.bit_length() - 1)
        cutoffs.append(j)
        if v and v.numerator == 1 and radius < v.denominator <= 2 * radius:
            removed.add(v.denominator)
    differences = []
    for previous, current in zip(cutoffs, cutoffs[1:]):
        assert current - previous >= 8
        k = next((s for s in range(previous + 1, current + 1) if s not in removed), None)
        if k is not None:
            row = [int(k <= cutoff) for cutoff in cutoffs]
            differences.append(tuple(i for i in range(1, len(row)) if row[i] != row[i-1]))
    assert all(len(row) == 1 for row in differences)
    assert len(set(differences)) == len(differences) and 64 * len(differences) >= 7 * dyadic
    return len(differences)


def report():
    rows = []
    target = enclosure(130)
    for radius in (2, 4, 8, 16, 32, 47, 63, 70, 127, 128, 512):
        leaves = descend(radius)
        den = max(c.denominator for c in leaves.values())
        assert all(c > 0 and den % c.denominator == 0 for c in leaves.values())
        assert 2**den < radius**4 and len(leaves) <= 2 * radius**2
        assert all(radius**2 <= norm(w) < (radius**2 + 1)**2 for w in leaves)
        for w in leaves:
            log_norm_parts(norm(w), radius)
        summary = f"R={radius}: arguments={len(leaves)}, common_den={den}, max_norm={max(map(norm, leaves))}"
        if radius <= 16:
            left, right = enclose_value(leaves, radius)
            assert left < target[1] and target[0] < right
            assert right - left < Q(1, 2**85)
            summary += ", interval width < 2^-85, intersects ENC-0001"
        if radius <= 32:
            columns = [odd_boundary(x, -y, norm((x, y))) for x, y in leaves]
            circuit = {}
            for column, weight in zip(columns, leaves.values()):
                circuit = combine(circuit, column, weight)
            assert not circuit
            summary += f", antisymmetric rank={column_rank(columns)}"
        if radius >= 32:
            summary += f", certified independent monodromy rows={residue_steps(radius, leaves)}"
        rows.append(summary)
    expected = {(0, 1, 1), (0, -1, 1), (1, 1, 1), (1, -1, 1), (1, 1, 2), (1, -1, 2)}
    tested = 0
    found = set()
    for b in range(1, 17):
        for x in range(-2*b, 2*b + 1):
            for y in range(-2*b, 2*b + 1):
                if y == 0 or gcd(gcd(x, y), b) != 1:
                    continue
                tested += 1
                if not odd_boundary(x, y, b):
                    found.add((x, y, b))
    assert found == expected
    rows.append(f"Rationalized Gaussian wedge: {len(found)} vanishing antisymmetric symbols in {tested} reduced nonreal arguments")
    assert all(odd_boundary(0, 1, b) for b in range(2, 501))
    assert not combine(odd_boundary(0, 5, 10), odd_boundary(4, 2, 10), 2)
    assert odd_boundary(0, 5, 10) and odd_boundary(4, 2, 10)
    rows.append("499 nonzero unit-alphabet columns; the two nonzero columns at b=10 cancel with weights 1 and 2")
    alphabet = [(x, y) for x in range(-2, 3) for y in (1, 2)]
    ranks = {b: column_rank([odd_boundary(x, y, b) for x, y in alphabet]) for b in range(3, 101)}
    deficient = [(b, rank) for b, rank in ranks.items() if rank < len(alphabet)]
    rows.append(f"Ten fixed numerator pairs, 3 <= b <= 100: deficient denominator/rank pairs {deficient}")
    return "\n".join(rows) + "\n"


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--check", action="store_true", help="compare with the archived exact summary")
    args = parser.parse_args()
    output = report()
    if args.check and output != (PACKAGE / "output.txt").read_text(encoding="utf-8"):
        raise SystemExit("the exact replay disagrees with output.txt")
    print(output, end="")
