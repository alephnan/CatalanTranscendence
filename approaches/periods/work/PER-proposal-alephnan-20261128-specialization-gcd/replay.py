"""Replay the projected Hermite-Pade contact equations with exact arithmetic."""
from argparse import ArgumentParser
from fractions import Fraction
from importlib.util import module_from_spec, spec_from_file_location
import json
from math import gcd, lcm
from pathlib import Path

HERE = Path(__file__).resolve().parent
PREVIOUS = HERE.parent / "PER-proposal-alephnan-20261124-pade-large-prime-content"
spec = spec_from_file_location("prime_content_replay", PREVIOUS / "replay.py")
previous = module_from_spec(spec)
spec.loader.exec_module(previous)


def kernel_unit(matrix, prime, exponent):
    """Return the projective null line and its unit coordinate when rank is full."""
    modulus = prime**exponent
    rows = [[v % modulus for v in row] for row in matrix]
    row_count, columns = len(rows), len(rows[0])
    pivots = []
    for col in range(columns):
        r = len(pivots)
        pivot = next((i for i in range(r, row_count) if rows[i][col] % prime), None)
        if pivot is None:
            continue
        rows[pivot], rows[r] = rows[r], rows[pivot]
        inverse = pow(rows[r][col], -1, modulus)
        rows[r] = [inverse * a % modulus for a in rows[r]]
        for i, values in enumerate(rows):
            if i != r and values[col]:
                mult = values[col]
                rows[i] = [(a - mult*b) % modulus for a, b in zip(values, rows[r])]
        pivots.append(col)
        if len(pivots) == row_count:
            break
    if len(pivots) != columns-1:
        raise ValueError("projected matrix fails the full-rank condition")
    free = next(i for i in range(columns) if i not in pivots)
    vector = [0]*columns
    vector[free] = 1
    for i, col in enumerate(pivots):
        vector[col] = -rows[i][free] % modulus
    return vector, free


def cauchy_matrix(s):
    return [[Fraction(1, (2*(s+i)-j)**2) for j in range(2*s)]
            for i in range(1, 2*s)]


def gaussian_check(s):
    rows = cauchy_matrix(s)
    scales = [lcm(*(x.denominator for x in row)) for row in rows]
    _, cols, last = previous.bareiss_solve([row[:-1] for row in rows],
                                           [row[-1] for row in rows], scales)
    full = cols + [last]
    common = gcd(*full)
    w = [v//common for v in full]
    assert all(sum(c*v for c, v in zip(row, w)) == 0 for row in rows)
    even = sum((-1)**k*w[2*k] for k in range(s))
    odd = sum((-1)**k*w[2*k+1] for k in range(s))
    return gcd(even, odd)


def second_matrix(s, p, exponent):
    modulus = p**exponent
    inv = lambda t: pow(t*t, -1, modulus)
    matrix = []
    for i in range(1, 2*s):
        u, jcols = [], []
        for k in range(s):
            b = 2*(s+i-k)
            a = b-1
            u.append((inv(a+2*p) + pow(9, -1, modulus)*inv(a)) % modulus)
            jcols.append((3*inv(b+p) - 9*inv(b+3*p)) % modulus)
        matrix.append(u + jcols)
    return matrix


def eval_modes(s, p, values):
    eps = (-1)**((p-1)//2)
    u = sum((-1)**k * values[k] for k in range(s))
    j = sum((-1)**k * values[s+k] for k in range(s))
    return [9*eps*j, eps*u-9*j, -u-eps*j]


def carrier(n, p, k):
    h = (p-1)//2
    s = n-h
    a, b, c = [[0]*(n+1) for _ in range(3)]
    if k < s:
        b[h+1+k], c[k+1] = -1, 1
    else:
        k -= s
        a[h+k], b[k], c[h+1+k] = 9, -9, 1
    return a, b, c


def truncated_product(a, b, last, p):
    result = [0]*(last+1)
    for i, x in enumerate(a):
        if x:
            for j in range(min(len(b), last-i+1)):
                result[i+j] += x*b[j]
    return [x % p for x in result]


def pivot_section(y, n, p):
    """R in the proof. Free c-coordinates are set to zero."""
    h = (p-1)//2
    s = n-h
    a, b, c = [[0]*(n+1) for _ in range(3)]
    for r in range(p):
        if r < s:
            a[r], b[r+h+1] = y[r], y[r+p]
        elif r < h:
            a[r], c[r+1] = y[r], y[r+p]
        elif r <= n:
            b[r-h] = 9*y[r+p] % p
            a[r] = (y[r]-b[r-h]) % p
        else:
            b[r-h] = y[r]
    return a, b, c


def third_digits(n, p):
    h = (p-1)//2
    s, last = n-h, 3*n
    assert s >= 1 and 3*s <= h and p > 5
    v = [pow((2*j+1)**2, -1, p) if j % p != h else 0 for j in range(last+1)]
    x = [0]*(last+1)
    x[h], x[h+p] = 1, pow(9, -1, p)
    xv = truncated_product(x, v, last, p)
    vv = truncated_product(v, v, last, p)
    def first(blocks):
        _, b, c = blocks
        bv = truncated_product(b, v, last, p)
        cxv = truncated_product(c, xv, last, p)
        return [(a+2*b) % p for a, b in zip(bv, cxv)]
    def evaluate(blocks):
        return [sum((-1)**j*a for j, a in enumerate(row)) % p for row in blocks]
    matrix = second_matrix(s, p, 3)
    corrections = []
    for col in range(2*s):
        blocks = carrier(n, p, col)
        section = pivot_section(first(blocks), n, p)
        second = truncated_product(blocks[2], vv, last, p)
        correction = [(a-b) % p for a, b in zip(second, first(section))]
        corrections.append(evaluate(section))
        for row in range(2*s-1):
            r = n+row+1
            delta = correction[r+p]-pow(9, -1, p)*correction[r]
            matrix[row][col] += p*p*delta
    vector, free = kernel_unit(matrix, p, 3)
    values = eval_modes(s, p, vector)
    for weight, column in zip(vector, corrections):
        for i in range(3):
            values[i] -= p*p*weight*column[i]
    return [v % p**3 for v in values], free


def original_triple(n):
    signed_f, signed_square = previous.series(3*n)
    f, square = [abs(v) for v in signed_f], [abs(v) for v in signed_square]
    rows = [[f[k-j] for j in range(n+1)] + [square[k-j] for j in range(1, n)]
            for k in range(n+1, 3*n+1)]
    rhs = [square[k-n] for k in range(n+1, 3*n+1)]
    scales = [lcm(*(x.denominator for x in row+[b])) for row, b in zip(rows, rhs)]
    _, roots, last = previous.bareiss_solve(rows, rhs, scales)
    b, c = roots[:n+1], [0]+roots[n+1:]+[last]
    a = [-sum(b[j]*f[k-j]+c[j]*square[k-j] for j in range(k+1))
         for k in range(n+1)]
    scale = lcm(*(v.denominator for v in a))
    raw = [[int(v*scale) for v in row] for row in (a,b,c)]
    content = gcd(*(v for row in raw for v in row))
    return [[v//content for v in row] for row in raw]


def original_check(n, p, raw):
    a, b, c = raw
    assert all(v % p**2 == 0 for v in b) and all(v % p**4 == 0 for v in c)
    actual = [a, [v//p**2 for v in b], [v//p**4 for v in c]]
    digits, free = third_digits(n, p)
    s, h = n-(p-1)//2, (p-1)//2
    free_c = 1+free if free < s else h+1+free-s
    scale = pow(actual[2][free_c], -1, p**3)
    expected = [scale*sum((-1)**j*v for j, v in enumerate(row)) % p**3
                for row in actual]
    assert digits == expected
    return dict(p=p, free_coordinate=free, scaled_evaluations_mod_p_cubed=digits)


def polynomial_record(n, triple, bounds, local):
    values = [sum((-1)**j*v for j, v in enumerate(row)) for row in triple]
    content = gcd(*values)
    degree = max(i for i, v in enumerate(values) if v)
    sign = 1 if values[degree] > 0 else -1
    coefficients = [sign*v//content for v in values]
    lower, upper = previous.polynomial_interval(coefficients, bounds)
    assert lower*upper > 0
    exponent = previous.floor_log2(min(abs(lower), abs(upper)))-10
    unit = Fraction(2)**exponent
    dyadic = [int(lower//unit), -int(-upper//unit), exponent]
    return dict(n=n, ascending=coefficients, degree=degree,
                height=max(map(abs, coefficients)), l1=sum(map(abs, coefficients)),
                specialized_gcd=content, value_dyadic=dyadic, local=local)


def main():
    if not __debug__:
        raise RuntimeError("checks require assertions")
    parser = ArgumentParser(description=__doc__)
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument("--check", action="store_true")
    mode.add_argument("--write", action="store_true")
    options = parser.parse_args()
    controls = 0
    records = []
    bounds = previous.enclosure(384)
    for n in range(4, 23):
        primes = [p for p in previous.primes_upto(2*n-1)
                  if p > 5 and 2*p >= 3*n+2]
        if primes:
            triple = original_triple(n)
            local = []
            for p in primes:
                local.append(original_check(n, p, triple))
                controls += 1
            records.append(polynomial_record(n, triple, bounds, local))
    gaussian = gaussian_check(30)
    assert gaussian == 2**29*587
    p, s = 587, 30
    vector, free = kernel_unit(second_matrix(s, p, 2), p, 2)
    values = [v % p**2 for v in eval_modes(s, p, vector)]
    assert free == 2*s-1
    assert all(v % p == 0 and v != 0 for v in values)
    out = "\n".join([
        f"{controls} original jointly primitive contact triples / prime pairs, 4 <= n <= 22",
        f"{3*controls} scaled evaluations modulo p^3 agree with the full rational systems",
        f"s=30 Gaussian component gcd = {gaussian} = 2^29 * 587",
        "n=323, p=587: projected rank 59 in 60 columns",
        f"last J-coordinate = 1, scaled evaluations modulo 587^2 = {values}",
        f"evaluations divided by 587 modulo 587 = {[v//p for v in values]}",
        "v_587(d_323) = 1",
    ]) + "\n"
    artifacts = {"output.txt": out, "controls.json": json.dumps(records, indent=2) + "\n"}
    for name, contents in artifacts.items():
        if options.write:
            (HERE/name).write_text(contents, encoding="utf-8")
        if options.check and (HERE/name).read_text(encoding="utf-8") != contents:
            raise SystemExit(name + " mismatch")
    print(out, end="")


if __name__ == "__main__":
    main()
