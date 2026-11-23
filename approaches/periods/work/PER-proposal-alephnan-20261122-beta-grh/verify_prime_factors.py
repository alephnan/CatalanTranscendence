"""Cross-check the published prime window with bordered determinants modulo p^2."""

from fractions import Fraction
from functools import lru_cache
from math import isqrt
from pathlib import Path

from prime_factors import local_kernel


@lru_cache(maxsize=None)
def rational_rows(n):
    last = 3*n + 1
    series = [Fraction((-1)**k, (2*k + 1)**2) for k in range(last + 1)]
    square = [sum(series[j]*series[k-j] for j in range(k + 1)) for k in range(last + 1)]
    columns = ([Fraction(1)] + [Fraction(0)]*last, series, square)
    return [
        [s[r-j] if j <= r else Fraction(0) for s in columns for j in range(n + 1)]
        for r in range(last + 1)
    ]


def det_mod_p2(rows, prime):
    modulus = prime**2
    size = len(rows)
    matrix = [row[:] for row in rows]
    product = 1
    for pos in range(size - 1):
        pivot = next(((r, c) for c in range(pos, size) for r in range(pos, size)
                      if matrix[r][c] % prime), None)
        if pivot is None:
            # The remaining square block has size at least two and every entry has a p.
            return 0
        r, c = pivot
        if pos != r:
            matrix[pos], matrix[r] = matrix[r], matrix[pos]
            product = -product
        if pos != c:
            for row in matrix:
                row[pos], row[c] = row[c], row[pos]
            product = -product
        pivot_row = matrix[pos]
        inverse = pow(pivot_row[pos], -1, modulus)
        product = product * pivot_row[pos] % modulus
        for row in matrix[pos+1:]:
            factor = row[pos] * inverse % modulus
            if factor:
                for j in range(pos+1, size):
                    row[j] = (row[j] - factor*pivot_row[j]) % modulus
                row[pos] = 0
    return product * matrix[-1][-1] % modulus


def bordered_values(n, prime):
    modulus = prime**2

    @lru_cache(maxsize=None)
    def residue(value, scale):
        x = scale * value
        return x.numerator * pow(x.denominator, -1, modulus) % modulus

    matrix = [
        [residue(x, modulus if 2*r+1 >= prime else 1) for x in row]
        for r, row in enumerate(rational_rows(n))
    ]
    values = []
    for block in range(3):
        border = [int(i == block) for i in range(3) for _ in range(n + 1)]
        values.append(det_mod_p2([*matrix, border], prime))
    return values


def verify():
    # These small matrices test row divisions that the measured Catalan window never used.
    for sample, rank, kernel in (
        ([[1, 0, 1], [0, 25, 50]], 1, [-1, -2, 1]),
        ([[5, 10, 0], [0, 5, 25]], 0, [10, -5, 1]),
    ):
        vector, modulus, residue_rank, content = local_kernel(sample, 5, 125)
        assert (residue_rank, content) == (rank, 2)
        assert vector == [x % modulus for x in kernel]

    first_section = Path(__file__).with_name("prime-factors.txt").read_text(encoding="utf-8").split("\n\n")[0]
    records = [list(map(int, row.split())) for row in first_section.splitlines()[1:]]
    pairs = [(n, p) for n in range(1, 25) for p in range(3*n+3, 6*n+4)
             if all(p % d for d in range(2, isqrt(p) + 1))]
    assert [(row[0], row[1]) for row in records] == pairs
    for n, p, rank, row_content, common, ea, eb, ec, a, b, c in records:
        vals = bordered_values(n, p)
        unit = next(v for v in vals if v % p)
        assert (rank, row_content, common) == (2*n + 1, 0, 0)
        assert all(vals), (n, p, "two digits did not resolve the exponents")
        assert [int(v % p == 0) for v in vals] == [ea, eb, ec]
        assert [v * pow(unit, -1, p) % p for v in vals] == [a, b, c]
    print(f"PASS: {3*len(records)} bordered determinants checked at {len(records)} index-prime pairs")


if __name__ == "__main__":
    verify()
