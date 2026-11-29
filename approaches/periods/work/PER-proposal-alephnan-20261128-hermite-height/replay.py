"""Replay the local coefficient bounds and both primitive prime-index profiles."""
from argparse import ArgumentParser
from fractions import Fraction
from functools import cache
from importlib.util import module_from_spec, spec_from_file_location
import json
from math import gcd, lcm
from pathlib import Path
import sys

if not __debug__:
    raise RuntimeError("Run without -O so all exact comparisons execute.")

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[3]))
from shared.catalan import enclosure, polynomial_interval

BORDER = HERE.parent / "PER-proposal-alephnan-20261124-pade-large-prime-content"
spec = spec_from_file_location("hermite_border", BORDER / "replay.py")
border = module_from_spec(spec)
spec.loader.exec_module(border)


def valuation(value, p):
    if value == 0:
        return None
    power = 0
    while value % p == 0:
        power += 1
        value //= p
    return power


def rank_mod(rows, p):
    if not rows:
        return 0
    matrix = [[int(x) % p for x in row] for row in rows]
    used = 0
    for column in range(len(matrix[0])):
        pivot = next((i for i in range(used, len(matrix)) if matrix[i][column]), None)
        if pivot is None:
            continue
        matrix[used], matrix[pivot] = matrix[pivot], matrix[used]
        inverse = pow(matrix[used][column], -1, p)
        for i in range(used + 1, len(matrix)):
            factor = inverse * matrix[i][column] % p
            if factor:
                matrix[i] = [(x - factor*y) % p for x, y in zip(matrix[i], matrix[used])]
        used += 1
        if used == len(matrix):
            break
    return used


@cache
def moment_determinant(offset, size):
    rows = [[Fraction(1, (2*(offset+i+j)+1)**2) for j in range(size)]
            for i in range(size)]
    determinant = Fraction(1)
    for j in range(size):
        pivot = rows[j][j]
        assert pivot > 0
        determinant *= pivot
        for i in range(j + 1, size):
            factor = rows[i][j] / pivot
            for k in range(j + 1, size):
                rows[i][k] -= factor * rows[j][k]
    return determinant


def low_blocks(n, p):
    """Enumerate the selected tail Hankel matrices in every nonempty block."""
    h = (p - 1) // 2
    for s in range(p):
        u, r = divmod(h + s, p)
        c_indices = list(range(s if s else p, n + 1, p))
        if not c_indices:
            continue
        b_count = len(range(r, n + 1, p))
        last = (c_indices[-1] - s) // p
        offset = b_count - u - last
        size = len(c_indices)
        assert offset >= 0
        assert r + (b_count + size - 1)*p <= 3*n - h
        yield offset, size


def high_block(n, p):
    """Verify (8) against the double-pole matrix, with enough unit pivots."""
    h = (p - 1) // 2
    s = n - h
    powers = list(range(max(1, 3*s-h), s+1))
    if not powers:
        return 0, 0
    residues = list(range(n+1, min(p-1, 3*n-p)+1))
    assert len(residues) >= 2*len(powers)-1
    modulus = p*p

    def real_coefficient(i):
        assert (2*i + 1) % p
        return (-1)**i * pow((2*i + 1)**2, -1, modulus) % modulus

    matrix = []
    for r in residues:
        row = []
        for j in powers:
            index = r - h - j
            value = (real_coefficient(index+p) -
                     pow(9, -1, modulus)*real_coefficient(index)) % modulus
            predicted = (-10 * pow(36, -1, p) * (-1)**(r-h-j) *
                         pow((r+1-j)**2, -1, p)) % p
            assert value % p == predicted
            row.append(value)
        matrix.append(row)
    assert rank_mod(matrix, p) == len(powers)
    return len(residues), len(powers)


def sparse_rows(n, p, r):
    """Build the three reduced fixed rows directly by truncated convolution."""
    h = (p-1)//2
    modulus = p*p
    f = [0]*(3*n+1)
    for index in range(h, len(f), p):
        multiple = (2*index+1)//p
        f[index] = (-1)**index * pow(multiple*multiple, -1, modulus) % modulus
    square = [0]*len(f)
    poles = list(range(h, len(f), p))
    for i in poles:
        for j in poles:
            if i+j < len(f):
                square[i+j] = (square[i+j]+f[i]*f[j]) % modulus
    columns = [(typ, j) for typ in range(3) for j in range(int(typ == 2), n+1)
               if (j + typ*h) % p == r]
    rows = []
    for power in range(r, 3*n+1, p):
        row = []
        for typ, j in columns:
            if typ == 0:
                value = int(power == j)
            elif power < j:
                value = 0
            else:
                value = (f if typ == 1 else square)[power-j]
            row.append(value)
        rows.append(row)
    return columns, rows


def prime_ray(p, n):
    """Find residue nullities and test the claimed full-modulus relation."""
    h = (p-1)//2
    epsilon = (-1)**h
    nullity = 0
    for r in range(p):
        cols, rows = sparse_rows(n, p, r)
        loss = len(cols)-rank_mod(rows, p)
        nullity += loss
        if n == h and r == h:
            assert cols == [(0,h),(1,0)] and loss == 1
            vector = [-epsilon,1]
        elif n == p-1 and r == p-2:
            assert cols == [(0,r),(1,r-h),(2,p-1)] and loss == 1
            vector = [-9,9*epsilon,1]
        else:
            assert not loss or p == 31
            continue
        assert all(sum(a*b for a,b in zip(row, vector)) % (p*p) == 0 for row in rows)
    return nullity


def exact_polynomial(n):
    f, square = border.series(3*n)
    rows = [[f[r-j] for j in range(n+1)] + [square[r-j] for j in range(1,n)]
            for r in range(n+1, 3*n+1)]
    last = [square[r-n] for r in range(n+1, 3*n+1)]
    scales = [lcm(*(x.denominator for x in row+[rhs])) for row,rhs in zip(rows,last)]
    _, vector, top = border.bareiss_solve(rows, last, scales)
    b = vector[:n+1]
    c = [0]+vector[n+1:]+[top]

    def coefficient(r):
        return sum(b[j]*f[r-j]+c[j]*square[r-j] for j in range(min(n,r)+1))

    a = [-coefficient(i) for i in range(n+1)]
    assert all(coefficient(i) == 0 for i in range(n+1,3*n+1))
    denominator = lcm(*(x.denominator for x in a))
    full = [[int(denominator*x) for x in poly] for poly in [a,b,c]]
    content = gcd(*(x for poly in full for x in poly))
    return [[x//content for x in poly] for poly in full]


def binary_interval(lower, upper):
    """Return signed rational endpoints in the common unit 2**exponent."""
    assert lower*upper > 0
    exponent = border.floor_log2(min(abs(lower),abs(upper)))-10
    unit = Fraction(2)**exponent
    return [int(lower//unit), -int(-upper//unit), exponent]


def example(n, bounds):
    full = exact_polynomial(n)
    raw = [sum(poly) for poly in full]
    d = gcd(*raw)
    highest = next(x for x in reversed(raw) if x)
    sign = 1 if highest > 0 else -1
    coeffs = [sign*x//d for x in raw]
    assert gcd(*coeffs) == 1
    # Literal specialization commutes with evaluation at three rational X.
    for x in [Fraction(-4, 3), Fraction(2,5), Fraction(11,7)]:
        lifted = sum(sum(row[j]*x**i for i,row in enumerate(full)) for j in range(n+1))
        assert sum(y*x**i for i,y in enumerate(coeffs)) == sign*lifted/d
    primes = []
    for p in border.primes_upto(2*n+1):
        if p < 7 or p*p <= 6*n+1:
            continue
        if p <= n:
            minors = [moment_determinant(e,k) for e,k in low_blocks(n,p)]
            if any(x.numerator % p == 0 for x in minors):
                continue
        powers = [min(valuation(y,p) for y in row if y) for row in full]
        assert powers[0] == 0 and powers[1] >= 2 and powers[2] >= 4
        raw_vals = [valuation(x,p) for x in raw]
        final_vals = [valuation(x,p) for x in coeffs]
        assert all(v-valuation(d,p) == w for v,w in zip(raw_vals,final_vals))
        if n == p-1 and p != 31:
            assert final_vals == [0,2,4]
            a,b,c = coeffs
            scale = c//p**4
            assert (a+9*scale) % (p*p) == (b//p**2-9*(-1)**((p-1)//2)*scale) % (p*p) == 0
            if pow(13, (p-1)//2, p) == p-1:
                assert (b*b-4*a*c) % p**4 == 0
                assert pow((b*b-4*a*c)//p**4,(p-1)//2,p) == p-1
        if 2*n+1 == p:
            assert final_vals[:2] == [0,2] and final_vals[2] >= 6
        primes.append([p,powers,raw_vals,final_vals])
    if n == 11:
        test = next(record for record in primes if record[0] == 19)
        assert test[2:] == [[1,2,4],[0,1,3]]
    lower,upper = polynomial_interval(coeffs,bounds)
    return dict(n=n, ascending=coeffs, degree=max(i for i,x in enumerate(coeffs) if x),
                height=max(map(abs,coeffs)), l1=sum(map(abs,coeffs)), value_dyadic=binary_interval(lower,upper),
                specialization_gcd=d, local_records=primes)


def run():
    upper_pairs = upper_equations = upper_unknowns = lower_blocks = 0
    lower_pairs = lower_singular = 0
    singular = []
    rays = []
    primes = [p for p in border.primes_upto(113) if p >= 7]
    for p in primes:
        for n in range((p-1)//2, p):
            count, unknowns = high_block(n,p)
            upper_pairs += 1
            upper_equations += count
            upper_unknowns += unknowns
        for n in range(p,6*p+1):
            blocks = list(low_blocks(n,p))
            lower_blocks += len(blocks)
            lower_pairs += 1
            for e,k in sorted(set(blocks)):
                det = moment_determinant(e,k)
                if det.numerator % p == 0 or det.denominator % p == 0:
                    lower_singular += 1
                    if len(singular)<6:
                        singular.append([n,p,e,k])
        pair = [p,prime_ray(p,(p-1)//2),prime_ray(p,p-1)]
        assert pair[1] == 1
        assert (pair[2]>1) == (p == 31)
        rays.append(pair)
    bounds = enclosure(384)
    fixed = [example(n,bounds) for n in (3,6,9,11,18,21,24)]
    return dict(upper_index_prime_pairs=upper_pairs, second_lift_equations=upper_equations,
                second_lift_unknowns=upper_unknowns, lower_index_prime_pairs=lower_pairs,
                lower_residue_blocks=lower_blocks, lower_nonunit_or_nonintegral_instances=lower_singular,
                first_lower_exceptions=singular, ray_nullities=rays, examples=fixed)


if __name__ == "__main__":
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("--emit", action="store_true", help="write the exact JSON to standard output")
    args = parser.parse_args()
    result = run()
    rendered = json.dumps(result, indent=2)+"\n"
    if args.emit:
        sys.stdout.write(rendered)
    else:
        expected = (HERE/"certificate.json").read_text(encoding="utf-8")
        if rendered != expected:
            raise SystemExit("Certificate mismatch")
        print(f"{result['upper_index_prime_pairs']} upper index/prime pairs, "
              f"{result['second_lift_equations']} second-lift equations, "
              f"{result['lower_residue_blocks']} lower residue blocks, "
              f"{2*len(result['ray_nullities'])} index rays and "
              f"{len(result['examples'])} full primitive polynomials verified.")
