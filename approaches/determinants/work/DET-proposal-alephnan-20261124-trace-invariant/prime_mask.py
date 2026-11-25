"""Replay the finite compressed-pencil obstruction and its direct moment controls."""
import argparse
from hashlib import sha256
from math import comb, isqrt
from pathlib import Path
from subprocess import PIPE, Popen, run
from tempfile import TemporaryDirectory

from replay import DET, compact_prefix

HERE = Path(__file__).resolve().parent


def primes_through(limit):
    return [p for p in range(11, limit + 1, 2)
            if all(p % d for d in range(3, isqrt(p) + 1, 2))]


def mod_rational(value, modulus):
    return value.numerator * pow(value.denominator, -1, modulus) % modulus


def invertible(moments, offset, size, prime):
    rows = [moments[offset + i:offset + i + size] for i in range(size)]
    for col in range(size):
        pivot = next((j for j in range(col, size) if rows[j][col] % prime), None)
        if pivot is None:
            return False
        rows[col], rows[pivot] = rows[pivot], rows[col]
        factor = pow(rows[col][col], -1, prime)
        for j in range(col + 1, size):
            multiplier = rows[j][col] * factor % prime
            rows[j][col + 1:] = [(v - multiplier * w) % prime
                                 for v, w in zip(rows[j][col + 1:], rows[col][col + 1:])]
    return True


def direct_checks():
    # These masks come from exact rational prefix integrals, with no binomial-tail
    # recurrence or finite-field recurrence synthesis.
    size_limit = 24
    prefixes = [compact_prefix(j) for j in range(2 * size_limit)]
    expected = {}
    for prime in primes_through(113):
        size = min(size_limit, prime - 1)
        reduced = [mod_rational(prime**2 * s, prime) for s in prefixes[:2 * size]]
        for j, entry in enumerate(reduced):
            total = 0
            for odd in (1, 3, 5, 7):
                cutoff = (odd * prime - 1) // 2
                tail = sum(comb(j, a) for a in range(max(0, cutoff + 1 - j), j + 1))
                total += (-1)**cutoff * pow(odd, -2, prime) * tail
            if entry != total * pow(2, -j, prime) % prime:
                raise ArithmeticError(f"Direct binomial mask disagrees at {(prime, j)}.")
        moments = [entry**2 % prime for entry in reduced]
        for shift in (0, 1):
            for n in range(1, size + 1):
                expected[prime, shift, n] = invertible(moments, shift, n, prime)
    prime, size = 59, 17
    entries = [mod_rational(prime**4 * (s**2 - 2 * s), prime**2)
               for s in prefixes[:2 * size - 1]]
    matrix = [entries[i:i + size] for i in range(size)]
    differences = [x - 2 * y + z for x, y, z in zip(entries, entries[1:], entries[2:])]
    cofactor = [differences[i:i + size - 1] for i in range(size - 1)]
    if (DET.det_int(matrix) % prime**2, DET.det_int(cofactor) % prime) != (413, 53):
        raise ArithmeticError("Expected a third power at the interior singularity.")
    return expected


def check_masks(output, limit, controls):
    # Every reported prime applies over an interval minus its listed exceptions.
    # Multiplicative differences reconstruct the product at each n exactly.
    additions = [[1] * (limit + 2) for _ in range(2)]
    removals = [[1] * (limit + 2) for _ in range(2)]
    digest = sha256()
    regular_count = 0
    for prime in primes_through(4 * limit):
        for shift in (0, 1):
            line = next(output)
            digest.update(line.encode("ascii"))
            p, e, start, stop, *missing = map(int, line.split())
            if (p, e, start, stop) != (prime, shift, (p + 4) // 4 + 1 - e, min(p - 1, limit)):
                raise ArithmeticError("Unexpected prime window.")
            if missing != sorted(set(missing)) or any(item < start or item > stop for item in missing):
                raise ArithmeticError("Invalid list of singular sizes.")
            holes = set(missing)
            for n in range(1, min(24, stop) + 1):
                if (p, e, n) in controls and controls[p, e, n] != (start <= n and n not in holes):
                    raise ArithmeticError(f"Direct determinant disagrees at {(p, e, n)}.")
            if start <= stop:
                regular_count += stop - start + 1 - len(missing)
                additions[e][start] *= p
                removals[e][stop + 1] *= p
                for n in missing:
                    removals[e][n] *= p
                    additions[e][n + 1] *= p
    if next(output, None) is not None:
        raise ArithmeticError("Unexpected output after last prime.")

    last_failures = []
    last_integer_failures = []
    for e in (0, 1):
        product = 1
        last_unit = last_exponential = last_integer = 0
        for n in range(1, limit + 1):
            product, remainder = divmod(product * additions[e][n], removals[e][n])
            if remainder:
                raise ArithmeticError("Inexact prime product update.")
            bound = 2**26 * n**4 * 254**(2 * (n - 1))
            slope_lower = product**4
            if n < 155 and slope_lower <= 2**19 * n**4 * 34**(2 * (n - 1)):
                last_integer = n
            if slope_lower <= bound:
                last_unit = n
            if slope_lower**2 <= 2**n * bound**2:
                last_exponential = n
        last_failures.append((last_unit, last_exponential))
        last_integer_failures.append(last_integer)
        if last_integer >= 18 or last_unit >= 155 or (limit >= 494 and last_exponential >= 494):
            raise ArithmeticError(f"Finite target missed at shift {e}.")
    if limit == 5000:
        expected_digest = "a052ca361853816ff0b9818932b16418a5e8492bdaf8d31a1d8568b568dbc3fb"
        if regular_count != 8437533 or digest.hexdigest() != expected_digest:
            raise ArithmeticError("Full prime-window data differs from the recorded run.")
    print(f"Sizes 1..{limit}, {regular_count} regular (p,e,n) triples.")
    print(f"Last failed comparisons (unit, exponential), shifts 0 and 1: {last_failures}.")
    print(f"Last integer-trace failures below size 155: {last_integer_failures}.")
    print(f"SHA-256 of prime-window rows: {digest.hexdigest()}")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--limit", choices=(300, 1200, 5000), type=int, default=300)
    parser.add_argument("--direct-only", action="store_true")
    args = parser.parse_args()
    controls = direct_checks()
    print(f"Checked {len(controls)} original-prefix determinants through n=24 and p=113.")
    if args.direct_only:
        return
    with TemporaryDirectory() as temp:
        executable = Path(temp) / "prime-mask"
        run(["c++", "-std=c++17", "-O3", str(HERE / "prime_mask.cpp"), "-o", str(executable)],
            check=True)
        with Popen([executable, str(args.limit)], stdout=PIPE, text=True) as process:
            check_masks(iter(process.stdout), args.limit, controls)
            if process.wait():
                raise RuntimeError("Prime-mask enumeration failed.")


if __name__ == "__main__":
    main()
