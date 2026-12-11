"""Finite certificates for the rational matrices of Theorem 3."""
import argparse
from fractions import Fraction
from pathlib import Path


PAIRS = ((12, 18), (9, 21), (8, 22), (16, 14), (7, 23), (11, 19))
ROOTS = (PAIRS[0], PAIRS[1], PAIRS[2] + PAIRS[3], PAIRS[4] + PAIRS[5])
# Twice the log of each distance, in the basis specified in tame.md.
# Index zero omits the factor whose leading coefficient is one.
DELTA = (
    (0, 0, 0, 0, 0),
    (0, 0, 2, 0, 0),
    (0, 0, 0, 2, 0),
    (0, 0, 0, 0, 2),
    (0, 0, 0, 0, 0),
    (1, 0, 2, -2, -4),
    (1, 0, 0, 0, 0),
    (-1, 0, -2, 0, 4),
    (0, 1, 0, 0, 0),
    (1, 0, 0, 0, -2),
    (0, 0, 0, -2, 0),
    (0, 0, -2, 2, 0),
    (2, 0, 0, 0, 0),
)


def product(x, y):
    """Multiply in the basis 1, sqrt(2), sqrt(3), sqrt(6)."""
    result = [0] * 4
    for i, a in enumerate(x):
        for j, b in enumerate(y):
            result[i ^ j] += a * b * (1, 2, 3, 6)[i & j]
    return tuple(result)


def check_distances():
    # Recurrence for 2 cos(pi*j/12), then d_j^2 = 2 - 2 cos(pi*j/12).
    half = Fraction(1, 2)
    c = [(2, 0, 0, 0), (0, half, 0, half)]
    for _ in range(11):
        c.append(tuple(x - y for x, y in zip(product(c[1], c[-1]), c[-2])))
    squared = [tuple(a - b for a, b in zip(c[0], t)) for t in c]
    factors = [c[0], (3, 0, 0, 0)] + squared[1:4]
    for j in range(1, 13):
        exponents = list(DELTA[j])
        for k in range(2, 5):
            assert exponents[k] % 2 == 0
            exponents[k] //= 2
        left, right = squared[j], (1, 0, 0, 0)
        for f, e in zip(factors, exponents):
            for _ in range(-e):
                left = product(left, f)
            for _ in range(e):
                right = product(right, f)
        assert left == right, j


def delta(k, r):
    return DELTA[min(k % 24, -k % 24)][r]


def matrix(include_d, order):
    roots = ROOTS if include_d else ROOTS[:3]
    pairs = PAIRS if include_d else PAIRS[:4]
    width = 1 + len(pairs)
    indices = [(i, j) for i in range(len(roots)) for j in range(width)]

    def entry(i, j, t, r):
        if t is None:  # z = 0
            return -sum(delta(e, r) for e in roots[i]) if j == 0 else 0
        if j == 0:
            return 0
        a, b = pairs[j - 1]
        u = sum(delta(t - e, r) - delta(e, r) for e in roots[i])
        v = delta(t - a, r) - delta(t - b, r)
        return (int(t == a) - int(t == b)) * u - int(t in roots[i]) * v

    points = [None] + [a for a, b in pairs]
    rows = [[entry(i, j, t, r) for i, j in indices]
            for t in points for r in range(5)]
    derivatives = ((1, 2, 4, 8), (-3, -12, -32, -144))
    for derivative in derivatives[:order - 1]:
        for carrier in range(width):
            rows.append([derivative[i] if j == carrier else 0 for i, j in indices])
    return rows


def minor(rows, p):
    """Pivot modulo p. Record original rows in pivot order and their minor."""
    work = [[x % p for x in row] for row in rows]
    labels = list(range(len(rows)))
    cols = []
    det = 1
    for col in range(len(rows[0])):
        h = len(cols)
        pivot = next((j for j in range(h, len(work)) if work[j][col]), None)
        if pivot is None:
            continue
        labels[h], labels[pivot] = labels[pivot], labels[h]
        work[h], work[pivot] = work[pivot], work[h]
        det = det * work[h][col] % p
        inv = pow(work[h][col], -1, p)
        for j in range(h + 1, len(work)):
            factor = work[j][col] * inv % p
            work[j] = [(x - factor * y) % p for x, y in zip(work[j], work[h])]
        cols.append(col)
    return labels[:len(cols)], cols, det


def main():
    check_distances()
    out = ['All 12 squared distances verified in Q(sqrt(2),sqrt(3)).',
           'Minor indices start at zero. Rows are in pivot order.']
    for include_d in (False, True):
        for k in (1, 2, 3):
            rows = matrix(include_d, k)
            n = len(rows[0])
            selected, cols, det = minor(rows, 97)
            dim = (3 if include_d else 1) if k == 1 else int(include_d and k == 2)
            assert len(cols) == n - dim and det != 0
            out.append(f'D={include_d} K={k} shape={len(rows)}x{n} '
                       f'rank={len(cols)} det mod 97={det}')
            out.append('  rows ' + ' '.join(map(str, selected)))
            out.append('  cols ' + ' '.join(map(str, cols)))
            if dim:
                width = 7 if include_d else 5
                u = [-1] + [0] * (n - 1)
                u[width] = 3
                basis = [u]
                if include_d:
                    v = [0] * n
                    v[3 * width] = 1
                    t = [0] * n
                    for i, (a, b) in enumerate(((-2, -2), (0, 0), (5, -7), (1, -7))):
                        t[7*i+3:7*i+7] = [a, -a, b, -b]
                    basis = [u, v, t] if k == 1 else [[8*a - 5*b for a, b in zip(u, v)]]
                assert len(basis) == dim
                for vector in basis:
                    assert all(sum(a * b for a, b in zip(row, vector)) == 0
                               for row in rows)
                out.append(f'  Verified {dim} integer kernel vector(s) from Theorem 3.')
    return '\n'.join(out) + '\n'


if __name__ == '__main__':
    cli = argparse.ArgumentParser()
    cli.add_argument('--check', action='store_true')
    options = cli.parse_args()
    output = main()
    if options.check and output != Path(__file__).with_name('tame.txt').read_text():
        raise SystemExit('Replay differs from tame.txt')
    print(output, end='')
