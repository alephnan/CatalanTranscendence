"""Certify lower bounds for the prime bands of all fixed stride-24 BBP vectors."""
import argparse
from collections import defaultdict
from fractions import Fraction
from functools import reduce
from itertools import combinations
from math import comb, gcd, isqrt, lcm
from pathlib import Path

UNITS = tuple(r for r in range(1, 25) if gcd(r, 24) == 1)
NONUNITS = tuple(j for j in range(1, 25) if gcd(j, 24) != 1)
FINAL = (8, 12, 16, 24)
SCALE = 10**12
TARGET = 104 * SCALE // 25
SECONDARY = 2 * SCALE
MODULUS = 1_000_003


def weight(h):
    # Always round down. A certificate crossing TARGET proves the rational bound.
    return (6 * SCALE) // (h * (h + 1))


def residue(h, r):
    return 1 + (h * r - 1) % 24


def support_lower(support, limit):
    """Minimum cost compatible with nonzero jumps, independently for each r."""
    costs = []
    for r in UNITS:
        zero, nonzero = 0, 100 * SCALE    # 48*SCALE bounds the entire sum
        for h in range(1, limit + 1):
            if residue(h, r) in support:
                zero, nonzero = nonzero, min(zero, nonzero)
            nonzero += weight(h)
        costs.append(min(zero, nonzero))
    return sum(costs)


def primitive(vector):
    divisor = reduce(gcd, vector, 0)
    if not divisor:
        return tuple(vector)
    if next(x for x in vector if x) < 0:
        divisor = -divisor
    return tuple(x // divisor for x in vector)


def eliminate(vector, row, pivot):
    return primitive([row[pivot] * x - vector[pivot] * y for x, y in zip(vector, row)])


def reduce_row(vector, basis):
    for pivot, row in basis:
        if vector[pivot]:
            vector = eliminate(vector, row, pivot)
    return tuple(vector)


def extend_basis(row, basis):
    pivot = next(i for i, x in enumerate(row) if x)
    updated = [(i, eliminate(old, row, pivot) if old[pivot] else old)
               for i, old in basis]
    return tuple(sorted(updated + [(pivot, row)]))


def prefix_rows(support, limit):
    totals = defaultdict(int)
    for r in UNITS:
        chi = 1 if r % 8 in (1, 7) else -1
        entries = [Fraction(0)] * len(support)
        row = ()
        for h in range(1, limit + 1):
            j = residue(h, r)
            if j in support:
                entries[support.index(j)] += (Fraction(2) ** ((j - 24 - h) // 2)
                                               * chi**h / h**2)
                multiple = lcm(*(x.denominator for x in entries))
                row = primitive([int(x * multiple) for x in entries])
            if any(row):
                totals[row] += weight(h)
    return totals


def arrangements(support, limit, target):
    """Cover all full-support vectors with cost below target by rational kernels."""
    dimension = len(support)
    coordinates = {tuple(int(i == j) for i in range(dimension)) for j in range(dimension)}
    empty = (0,) * dimension
    leaves = set()

    def visit(totals, basis, nonzeros, cost):
        cost += sum(w for v, w in totals.items() if v in nonzeros)
        if cost >= target:
            return
        remaining = {v: w for v, w in totals.items() if v not in nonzeros}
        if not remaining:
            leaves.add(basis)
            return

        # Weight only affects the order of this exhaustive binary split.
        row = max(remaining, key=remaining.get)
        amount = remaining.pop(row)
        equations = extend_basis(row, basis)
        inequations = {reduce_row(v, equations) for v in nonzeros}
        if empty not in inequations:
            merged = defaultdict(int)
            for v, w in remaining.items():
                new = reduce_row(v, equations)
                if any(new):
                    merged[new] += w
            visit(merged, equations, inequations, cost)
        visit(remaining, basis, nonzeros | {row}, cost + amount)

    visit(prefix_rows(support, limit), (), coordinates, 0)
    return leaves


def kernel_generators(basis, dimension):
    pivot_rows = dict(basis)
    for free in range(dimension):
        if free not in pivot_rows:
            x = [(-Fraction(pivot_rows[i][free], pivot_rows[i][i]) if i in pivot_rows
                  else Fraction(i == free)) for i in range(dimension)]
            den = lcm(*(a.denominator for a in x))
            yield primitive([int(a * den) for a in x])


def residual_planes(v):
    a, b, c, _ = v
    return (a == c == 0, c == 0 and 9*a + 4*b == 0, a == 0 and b + 36*c == 0)


def modular_lower(v, limit):
    coefficients = dict(zip(FINAL, v))
    result = 0
    for r in UNITS:
        chi = 1 if r % 8 in (1, 7) else -1
        acc = 0
        for h in range(1, limit + 1):
            j = residue(h, r)
            if coefficients.get(j, 0):
                acc += (coefficients[j] * chi**h * pow(2, (j - 24 - h) // 2, MODULUS)
                        * pow(h*h, -1, MODULUS))
                acc %= MODULUS
            if acc:
                result += weight(h)
    return result


def arithmetic_checks():
    # Verify the closed form against complete reduced sums, using varied supports.
    tests = 0
    vectors = [{1: 2, 3: -1, 8: 7, 13: 9, 24: -1}, {8: 64, 24: -9},
               {8: 4, 12: -9, 24: -3}, {12: 3, 24: 1}, {24: -5}]
    for coefficients in vectors:
        partial = Fraction(0)
        for n in range(1, 25):
            partial += sum(Fraction(c, 4096**n * (24*(n-1) + j)**2)
                           for j, c in coefficients.items())
            for p in range(isqrt(24*n) + 1, 24*n + 1):
                if p <= 3 or any(p % d == 0 for d in range(2, isqrt(p) + 1)):
                    continue
                chi = 1 if p % 8 in (1, 7) else -1
                target = 0
                for h in range(1, 24*n//p + 1):
                    j = residue(h, p)
                    target += (coefficients.get(j, 0) * chi**h *
                               pow(2, (j-24-h)//2, p) * pow(h*h, -1, p))
                actual = partial * p*p
                assert actual.numerator * pow(actual.denominator, -1, p) % p == target % p
                tests += 1
    intervals = 0
    for end in range(1, 101):
        for width in range(1, end + 1):
            above = lcm(*range(1, width+1)) * comb(end, width)
            assert above % lcm(*range(end-width+1, end+1)) == 0
            intervals += 1
    return tests, intervals


def certificate():
    assert not any(MODULUS % i == 0 for i in range(2, isqrt(MODULUS) + 1))
    options = [s for k in range(1, len(NONUNITS)+1) for s in combinations(NONUNITS, k)]
    counts = [len(options)]
    for limit in (24, 96):
        options = [s for s in options if support_lower(set(s), limit) < TARGET]
        counts.append(len(options))

    rays = set()
    seen = set()
    for s in options:
        leaves = arrangements(s, 160, TARGET)
        if leaves:
            seen.add(s)
        if s != (24,):
            assert not arrangements(s, 160, SECONDARY), s
        else:
            assert leaves == {()}
        for basis in leaves:
            assert set(s) <= set(FINAL) and not {8, 16} <= set(s)
            space = tuple(tuple(v[s.index(j)] if j in s else 0 for j in FINAL)
                          for v in kernel_generators(basis, len(s)))
            if any(all(residual_planes(v)[k] for v in space) for k in range(3)):
                continue
            assert len(space) == 1
            rays.add(space[0])

    stages = [len(rays)]
    for limit in (240, 1000, 13000):
        rays = {v for v in rays if modular_lower(v, limit) < TARGET}
        stages.append(len(rays))
    assert rays == {(0, 0, 4, -9), (64, 0, 0, -9)}
    val_checks, interval_checks = arithmetic_checks()
    return '\n'.join([
        f'nonunit supports before jump test, after H=24, after H=96: {counts}',
        f'supports still represented at H=160: {sorted(seen)}',
        'uniform bound 2 for all nonzero vectors: finite H=160 except the single 24th coordinate',
        f'projective rays outside the three planes at H=160,240,1000,13000: {stages}',
        f'remaining rays in (8,12,16,24) coordinates: {sorted(rays)}',
        f'complete-sum prime congruences checked: {val_checks}',
        f'consecutive-interval lcm divisibilities checked: {interval_checks}',
    ]) + '\n'


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--check', action='store_true')
    args = parser.parse_args()
    data = certificate()
    if args.check and data != Path(__file__).with_name('certificate.txt').read_text():
        raise SystemExit('certificate mismatch')
    print(data, end='')
