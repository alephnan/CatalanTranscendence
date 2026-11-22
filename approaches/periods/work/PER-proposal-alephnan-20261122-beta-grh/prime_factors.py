"""Prime factors of the three primitive coefficients of the Catalan Padé pilot."""

from argparse import ArgumentParser
from functools import lru_cache
from fractions import Fraction
from itertools import accumulate
from pathlib import Path

from replay import odd_primes, pade_polynomial, square_series


PACKAGE = Path(__file__).resolve().parent
PILOT_LIMIT = 24
HEADER = "n p rank_mod_p row_content specialization_content v_A v_B v_C proj_A proj_B proj_C"


def scaled_system(n, prime, modulus):
    """Eliminate A using the first n+1 equations and clear the only polar rows."""
    last = 3*n + 1
    pole = (prime - 1) // 2
    sign = (-1)**pole
    regular = [0 if j == pole else (-1)**j * pow((2*j + 1)**2, -1, modulus) % modulus
               for j in range(last + 1)]
    square = [value % modulus for value in square_series(regular)]
    scaled_f = [prime**2 * v % modulus for v in regular]
    scaled_f[pole] = sign % modulus
    scaled_square = [prime**2 * v % modulus for v in square]
    for j in range(pole, last + 1):
        scaled_square[j] = (scaled_square[j] + 2*sign*regular[j - pole]) % modulus

    rows = []
    for r in range(n + 1, last + 1):
        pair = (regular, square) if r < pole else (scaled_f, scaled_square)
        rows.append([series[r - j] for series in pair for j in range(n + 1)])
    return rows, regular[:n+1], square[:n+1]


def local_kernel(rows, prime, modulus):
    """Lift a kernel line, allowing nonunit rows. Return None if more digits are needed."""
    cols = list(range(len(rows[0])))
    pivots = []
    rank_mod_p = len(rows)
    row_content = 0
    for start in range(len(rows)):
        while True:
            position = next(((r, c) for c in cols for r in range(start, len(rows))
                             if rows[r][c] % prime), None)
            if position is not None:
                break
            rank_mod_p = min(rank_mod_p, start)
            if modulus == prime:
                return None
            # Pivot columns are already zero below the pivot. Each active row can
            # be divided by p, consuming one digit and one p in every maximal minor.
            for r in range(start, len(rows)):
                rows[r] = [v // prime for v in rows[r]]
            row_content += len(rows) - start
            modulus //= prime

        r, c = position
        rows[start], rows[r] = rows[r], rows[start]
        inverse = pow(rows[start][c], -1, modulus)
        pivot_row = [v * inverse % modulus for v in rows[start]]
        rows[start] = pivot_row
        for r in range(start + 1, len(rows)):
            factor = rows[r][c]
            if factor:
                rows[r] = [(a - factor*b) % modulus for a, b in zip(rows[r], pivot_row)]
        cols.remove(c)
        pivots.append(c)

    free, = cols
    vector = [0] * len(rows[0])
    vector[free] = 1
    for row, c in reversed(list(zip(rows, pivots))):
        vector[c] = -sum(v*x for v, x in zip(row, vector)) % modulus
    return vector, modulus, rank_mod_p, row_content


def valuation(value, prime):
    if value == 0:
        raise ValueError("Valuation of zero has no finite exponent")
    exponent = 0
    while value % prime == 0:
        value //= prime
        exponent += 1
    return exponent


def projective(values, prime):
    unit = next(v for v in values if v % prime)
    multiplier = pow(unit, -1, prime)
    return tuple(v * multiplier % prime for v in values)


def prime_record(n, prime):
    for precision in (3, 6, 12, 24):
        modulus = prime**precision
        rows, regular, square = scaled_system(n, prime, modulus)
        kernel = local_kernel(rows, prime, modulus)
        if kernel is None:
            continue
        vector, modulus, rank, row_content = kernel
        b, c = vector[:n+1], vector[n+1:]
        # A is the negative Taylor polynomial of BF+CF^2 through order n.
        f_sums = list(accumulate(regular))
        square_sums = list(accumulate(square))
        a_at_one = -sum(b[j]*f_sums[n-j] + c[j]*square_sums[n-j] for j in range(n + 1))
        values = [v % modulus for v in (a_at_one, sum(b), sum(c))]
        if 0 in values:
            continue
        powers = [valuation(v, prime) for v in values]
        content = min(powers)
        primitive_powers = tuple(e - content for e in powers)
        reduction = projective([v // prime**content for v in values], prime)
        if rank == 2*n + 1 and (row_content or content):
            raise ArithmeticError("Full residue rank contradicts positive common content")
        return (n, prime, rank, row_content, content, *primitive_powers, *reduction)
    raise ArithmeticError(f"Unresolved at n={n}, p={prime} after 24 input digits")


@lru_cache(maxsize=None)
def exact_triple(n):
    last = 3*n + 4
    f = [Fraction((-1)**j, (2*j+1)**2) for j in range(last + 1)]
    _, coefficients = pade_polynomial(n, f, square_series(f), Fraction(1))
    return coefficients


def format_record(record):
    return " ".join(map(str, record))


def leading_cofactor(n):
    """Remove every input-denominator prime from the exact pilot's leading coefficient."""
    leading = exact_triple(n)[-1]
    residual = leading
    for prime in [2, *odd_primes(3, 6*n + 3)]:
        residual //= prime**valuation(residual, prime)
    return leading.bit_length(), residual.bit_length(), residual


def certificate():
    lines = [HEADER]
    for n in range(1, PILOT_LIMIT + 1):
        for prime in odd_primes(3*n + 3, 6*n + 3):
            record = prime_record(n, prime)
            if n <= 6:
                triple = exact_triple(n)
                assert record[5:8] == tuple(valuation(v, prime) for v in triple)
                assert record[8:] == projective(triple, prime)
            lines.append(format_record(record))
    count = len(lines) - 1
    lines.extend(["", "n leading_bits residual_bits residual_after_primes_through_6n_plus_3"])
    for n in range(1, 7):
        lines.append(format_record((n, *leading_cofactor(n))))
    return count, "\n".join(lines) + "\n"


if __name__ == "__main__":
    parser = ArgumentParser(description=__doc__)
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument("--pair", nargs=2, type=int, metavar=("N", "P"), help="compute one eligible prime")
    mode.add_argument("--check", action="store_true", help="compare the bounded scan with its certificate")
    args = parser.parse_args()
    if args.pair is not None:
        n, prime = args.pair
        if n < 1 or not 3*n+2 < prime <= 6*n+3 or prime not in odd_primes(prime, prime):
            parser.error("N must be positive and P a prime with 3N+2 < P <= 6N+3")
        print(HEADER)
        print(format_record(prime_record(n, prime)))
    else:
        count, result = certificate()
        if args.check:
            if result != (PACKAGE / "prime-factors.txt").read_text(encoding="utf-8"):
                raise SystemExit("Prime-factor certificate mismatch")
            print(f"PASS: {count} index-prime pairs through n={PILOT_LIMIT} and six leading cofactors")
        else:
            print(result, end="")
