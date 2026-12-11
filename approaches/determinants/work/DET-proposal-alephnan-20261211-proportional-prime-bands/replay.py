"""Exact finite certificates for the endpoint planes and their arithmetic consequences."""
from fractions import Fraction
from hashlib import sha256
from math import isqrt
from pathlib import Path
import sys

from extra_checks import check_embeddings, check_odd, check_rates
from witnesses import check_witnesses, valuation


AUXILIARY_PRIME = 1_000_003
MAX_QUOTIENT = 32
RESIDUE_DIGEST = "b572627f35aa7c7d269e77cc74d1457203f2e6d33c5ae23e43033a9b8178a5c6"


def columns_for(m, side):
    """List (series, shift) in the order P, Qf, Rf², with increasing shifts."""
    if side == "-":
        degrees, first_r = (m - 1, m, m), 0
    elif side == "0":
        degrees, first_r = (m, m, m), 0
    else:
        assert side == "+"
        degrees, first_r = (m, m + 1, m + 1), 1
    return [(i, j) for i, degree in enumerate(degrees)
            for j in range(first_r if i == 2 else 0, degree + 1)]


def endpoint_row(columns, coordinate):
    return [(-1)**j if i == coordinate else 0 for i, j in columns]


def jets(columns, modulus=None):
    count = len(columns) - 2
    if modulus is None:
        f = [Fraction(1, (2 * i + 1)**2) for i in range(count)]
    else:
        f = [pow((2 * i + 1)**2, -1, modulus) for i in range(count)]
    square = [sum(f[j] * f[k-j] for j in range(k+1)) for k in range(count)]
    coefficients = [[1] + [0] * (count-1), f, square]
    return [[coefficients[i][k-j] if j <= k else 0
             for i, j in columns] for k in range(count)]


def determinant(rows, prime):
    matrix = [[v % prime for v in row] for row in rows]
    size = len(matrix)
    assert all(len(row) == size for row in matrix)
    value = 1
    for j in range(size):
        pivot = next((i for i in range(j, size) if matrix[i][j]), None)
        if pivot is None:
            return 0
        if pivot != j:
            matrix[j], matrix[pivot] = matrix[pivot], matrix[j]
            value = -value
        lead = matrix[j][j]
        value = value * lead % prime
        inverse = pow(lead, -1, prime)
        for i in range(j+1, size):
            if matrix[i][j]:
                factor = matrix[i][j] * inverse % prime
                matrix[i][j] = 0
                matrix[i][j+1:] = [(x - factor*y) % prime
                                     for x, y in zip(matrix[i][j+1:], matrix[j][j+1:])]
    return value


def check_prototypes(show_rows):
    prime = AUXILIARY_PRIME
    assert all(prime % d for d in range(2, isqrt(prime)+1))
    report = []
    for m in range(MAX_QUOTIENT+1):
        for side in (("0", "+") if m == 0 else ("-", "0", "+")):
            columns = columns_for(m, side)
            matrix = jets(columns, prime) + [endpoint_row(columns, 0)]
            ab = determinant(matrix + [endpoint_row(columns, 1)], prime)
            ac = determinant(matrix + [endpoint_row(columns, 2)], prime)
            assert ab and ac, (m, side, ab, ac)
            report.append(f"{m} {side} {ab} {ac}\n")
    digest = sha256("".join(report).encode("ascii")).hexdigest()
    assert digest == RESIDUE_DIGEST
    if show_rows:
        print("".join(report), end="")
    print(f"{len(report)} rational jet spaces, {2*len(report)} nonzero determinants modulo {prime}")
    print(f"Residue table SHA-256 {digest}")


def check_plane(m, side, normal):
    """Check independently over Q that the proposed normal belongs to the jet row space."""
    columns = columns_for(m, side)
    rows = [[Fraction(x) for x in row] for row in jets(columns)]
    target = [Fraction(normal[i] * (-1)**j) for i, j in columns]
    pivot = 0
    for j in range(len(columns)):
        index = next((i for i in range(pivot, len(rows)) if rows[i][j]), None)
        if index is None:
            continue
        rows[index], rows[pivot] = rows[pivot], rows[index]
        lead = rows[pivot][j]
        unit_row = [x / lead for x in rows[pivot]]
        for i in range(pivot+1, len(rows)):
            factor = rows[i][j]
            rows[i] = [x - factor*y for x, y in zip(rows[i], unit_row)]
        factor = target[j]
        target = [x - factor*y for x, y in zip(target, unit_row)]
        pivot += 1
    assert pivot == len(rows) and not any(target), (m, side, normal)


def check_digits():
    normals = [(0, "0", (1, 1, 1)), (0, "+", (10, 9, 9)),
               (1, "-", (3004, 2754, 2529)),
               (1, "0", (4454028, 4079178, 3734953)),
               (1, "+", (54246708, 49689414, 45517603))]
    for m, side, normal in normals:
        check_plane(m, side, normal)
    # In the n=44, p=17 plane, epsilon=+1. These are local algebra controls.
    p = 17
    cases = [(p**3, p, 68), (p**4, p**2, p**2),
             (p**5, p**3, p**2), (p**6, p**4, p**2),
             (p**7, p**5, p**2)]
    from math import gcd
    observed = []
    for a, b, c in cases:
        assert (196*a + 200*b + c) % p**2 == 0
        true_gcd = gcd(a, p**2*b, p**4*c)
        assert gcd(true_gcd, p**6) == gcd(a, p**2*b, p**6)
        observed.append((valuation(true_gcd, p), valuation(p**4*c//true_gcd, p)))
    assert observed == [(3, 2), (4, 2), (5, 1), (6, 0), (6, 0)]
    assert gcd(cases[-1][0], p**2*cases[-1][1]) % p**7 == 0
    print("5 small rational normals verified; formal (gcd, primitive leading) valuations",
          observed)


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run with assertions enabled")
    args = sys.argv[1:]
    if any(arg not in {"--residues", "--emit-witnesses"} for arg in args):
        raise SystemExit("usage: replay.py [--residues] [--emit-witnesses]")
    check_embeddings()
    check_prototypes("--residues" in args)
    check_odd()
    check_rates(Path(__file__).resolve().parent)
    check_digits()
    check_witnesses(Path(__file__).resolve().parent, "--emit-witnesses" in args)
