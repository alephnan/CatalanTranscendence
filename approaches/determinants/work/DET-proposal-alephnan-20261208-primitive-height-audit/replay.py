"""Exact controls for DET-0001 and the adjacent shifted Hermite–Padé prime band."""
from argparse import ArgumentParser
from fractions import Fraction
from importlib.util import module_from_spec, spec_from_file_location
import json
from math import comb, gcd
from pathlib import Path

if not __debug__:
    raise RuntimeError("Run without -O to enable the exact checks.")

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[3]
PREVIOUS = ROOT / "approaches/periods/work/PER-proposal-alephnan-20261128-hermite-height/replay.py"
spec = spec_from_file_location("primitive_height_predecessor", PREVIOUS)
height = module_from_spec(spec)
spec.loader.exec_module(height)


def determinant(matrix):
    """Integer determinant with exact fraction-free elimination and row pivoting."""
    rows = [list(row) for row in matrix]
    size = len(rows)
    sign = previous = 1
    for col in range(size - 1):
        pivot = next((i for i in range(col, size) if rows[i][col]), None)
        if pivot is None:
            return 0
        if pivot != col:
            rows[pivot], rows[col] = rows[col], rows[pivot]
            sign = -sign
        diagonal = rows[col][col]
        for i in range(col + 1, size):
            for j in range(col + 1, size):
                numerator = diagonal * rows[i][j] - rows[i][col] * rows[col][j]
                rows[i][j], rem = divmod(numerator, previous)
                assert rem == 0
            rows[i][col] = 0
        previous = diagonal
    return sign * rows[-1][-1]


def resultant(q, poly):
    t, m = len(q) - 1, len(poly) - 1
    assert q[-1] and poly[-1] and t > 0
    rows = [[0]*i + list(reversed(q)) + [0]*(m-1-i) for i in range(m)]
    rows += [[0]*i + list(reversed(poly)) + [0]*(t-1-i) for i in range(t)]
    return determinant(rows)


def resultant_controls():
    minimal = [1, -3, 1]
    f, g = 0, 1
    for k in range(1, 25):
        power = [0]*k + [1]
        multiple = [1, k-3, 1-3*k, k]
        assert resultant([-1, 2], power) == 1
        assert resultant(minimal, power) == 1
        assert resultant(minimal, multiple) == 0 and gcd(*multiple) == 1
        f, g = g, f + g
        assert abs(resultant([-1, 1, 1], [-f, g])) == 1
    assert resultant([-1, 2], [-1, 1, 2]) == 0
    assert resultant([-1, 2], [-2, -1, 1]) == -9
    assert resultant(minimal, [-3]) == 9
    return 99


def in_band(n, p):
    return p > 5 and n < p and 2*p <= 3*n


def upper_piece(n, p):
    return in_band(n, p) and 4*n <= 3*(p-1)


def projection(n, p):
    """Return the squared Cauchy matrix, endpoint rows, and sorted pole indices."""
    assert upper_piece(n, p)
    h = (p - 1) // 2
    s = n - h
    q = 3*s - h - 1
    poles = sorted([2*k for k in range(s)] + [2*k+1 for k in range(q, s)])
    nodes = [2*(s+i) for i in range(1, h-s+1)]
    assert 1 <= q < s and len(nodes) == len(poles)-1 == p-n-1
    assert len(set(nodes + poles)) == len(nodes) + len(poles)
    rows = [[pow((x-j)**2, -1, p) for j in poles] for x in nodes]
    even = [(-1)**(j//2) if j % 2 == 0 else 0 for j in poles]
    odd = [(-1)**(j//2) if j % 2 else 0 for j in poles]
    return rows, even, odd, poles


def lower_projection(n, p):
    """The first projected rows on the part of the band with only J carriers."""
    assert in_band(n, p) and not upper_piece(n, p) and p not in (31, 47)
    h = (p-1)//2
    s = n-h
    t = 3*n-2*p
    poles = list(range(2*max(0, t-h+1), 2*s, 2))
    high = list(range(n+1, 2*h+1))
    middle = list(range(s, min(t, h-1)+1))
    nodes = [2*(r-h) for r in high] + [2*r+1 for r in middle]
    assert len(nodes) == len(poles)-1 and len(set(nodes)) == len(nodes)
    assert all(max(poles) < x < p for x in nodes)
    rows = [[pow((x-j)**2, -1, p) for j in poles] for x in nodes]
    # Compare the projected entries with the unsimplified lift at every regular pole.
    for i, r in enumerate(high+middle):
        for j, pole in enumerate(poles):
            k = pole//2
            a, b, c = (pow((2*(r-k+u*p)+1)**2, -1, p) for u in range(3))
            if i < len(high):
                value, multiplier = 3*a-9*b, -6
            else:
                value, multiplier = -9*c+4*b-2*pow(9, -1, p)*a, -47*pow(9, -1, p)
            assert (value-multiplier*rows[i][j]) % p == 0
    return rows, [(-1)**(j//2) for j in poles], poles


def rank_controls():
    scanned = 0
    lower_count = 0
    lower_exceptions = []
    a_exceptions, both_exceptions = [], []
    cutoff = 151
    for p in height.border.primes_upto(cutoff):
        for n in range((p+1)//2, p):
            if not in_band(n, p):
                continue
            if not upper_piece(n, p):
                if p in (31, 47):
                    continue
                rows, endpoint, poles = lower_projection(n, p)
                dimension = len(poles)
                nullity = dimension-height.rank_mod(rows, p)
                assert nullity**2 <= dimension
                if height.rank_mod(rows+[endpoint], p) < dimension:
                    lower_exceptions.append([n, p, nullity])
                lower_count += 1
                continue
            rows, even, odd, poles = projection(n, p)
            dimension = len(poles)
            k = dimension - height.rank_mod(rows, p)
            only_even = dimension - height.rank_mod(rows+[even], p)
            both = dimension - height.rank_mod(rows+[even, odd], p)
            assert k*k <= dimension and both*(both+1) <= dimension
            if only_even:
                a_exceptions.append([n, p, k, only_even])
            if both:
                both_exceptions.append([n, p, both])
            scanned += 1
    nodes = [-3, 0, 3]
    poles = [-2, -1, 1, 2]
    rows = [[pow((x-j)**2, -1, 19) for j in poles] for x in nodes]
    assert height.rank_mod(rows, 19) == 2
    ray = [[Fraction(1, d*d) for d in (7, 5, 3)],
           [Fraction(1, d*d) for d in (8, 6, 4)], [1, -1, 1]]
    a, b, c = ray[0]
    d, e, f = ray[1]
    g, h, i = ray[2]
    ray_det = a*(e*i-f*h)-b*(d*i-f*g)+c*(d*h-e*g)
    assert ray_det == Fraction(-11**2*29, 3175200)
    for p in height.border.primes_upto(cutoff):
        if p >= 53:
            actual, endpoint, _ = lower_projection(p-2, p)
            assert height.rank_mod(actual+[endpoint], p) == 3
    return dict(prime_limit=cutoff, upper_pairs=scanned, lower_pairs=lower_count,
                lower_endpoint_kernel=lower_exceptions, even_kernel=a_exceptions,
                both_kernel=both_exceptions, sharp_general_control=[19, 4, 2],
                ray_determinant=[ray_det.numerator, ray_det.denominator])


def unit_echelon(rows, prime, modulus, active, equations):
    """Eliminate unit pivots and retain triangular equations for back-substitution."""
    for col in list(active):
        pivot = next((i for i, row in enumerate(rows) if row[col] % prime), None)
        if pivot is None:
            continue
        row = rows.pop(pivot)
        unit_inverse = pow(row[col], -1, modulus)
        row = [val * unit_inverse % modulus for val in row]
        equations.append((col, row))
        active.remove(col)
        for other in rows:
            factor = other[col] % modulus
            if factor:
                for j in active:
                    other[j] = (other[j] - factor * row[j]) % modulus
                other[col] = 0
        if not rows:
            break


def null_line(equations, active, width, modulus):
    assert len(active) == 1 and len(equations) == width-1
    v = [0]*width
    v[active[0]] = 1
    for pivot, row in reversed(equations):
        v[pivot] = -sum(a*b for a, b in zip(row, v)) % modulus
    return v


def lifted_projection(n, p):
    """Solve the projected first two digits, with the actual free carrier columns."""
    rows, _, _, poles = projection(n, p)
    modulus = p*p
    h = (p-1)//2
    s = n-h
    exact_rows = []
    for i in range(1, h-s+1):
        values = []
        for j in poles:
            base = 2*(s+i)-j
            if j % 2:
                value = pow((base+2*p)**2, -1, modulus) + pow(9*base**2, -1, modulus)
                check = 10 * pow(9, -1, p)
            else:
                value = 3*pow((base+p)**2, -1, modulus) - 9*pow((base+3*p)**2, -1, modulus)
                check = -6
            assert (value - check*rows[i-1][len(values)]) % p == 0
            values.append(value % modulus)
        exact_rows.append(values)
    equations = []
    active = list(range(len(poles)))
    unit_echelon(exact_rows, p, modulus, active, equations)
    assert not exact_rows
    v = null_line(equations, active, len(poles), modulus)
    j_sum = sum(x*(-1)**(j//2) for j, x in zip(poles, v) if j % 2 == 0)
    u_sum = sum(x*(-1)**(j//2) for j, x in zip(poles, v) if j % 2)
    epsilon = (-1)**h
    entries = [9*epsilon*j_sum, epsilon*u_sum-9*j_sum, -u_sum-epsilon*j_sum]
    return [x % modulus for x in entries], dict(zip(poles, v))


def dense_scaled_line(n, p):
    """Resolve the primitive local kernel of the full Taylor system through p^5."""
    modulus = p**5
    f = []
    for i in range(3*n+1):
        base = 2*i+1
        if base % p:
            val = p*p * pow(base*base, -1, modulus)
        else:
            assert base % (p*p)
            val = pow((base//p)**2, -1, modulus)
        f.append(val % modulus)
    square = [sum(f[i]*f[k-i] for i in range(k+1)) % modulus for k in range(3*n+1)]
    rows = [[f[r-j] for j in range(n+1)] + [square[r-j] for j in range(1, n+1)]
            for r in range(n+1, 3*n+1)]
    width = 2*n+1
    equations = []
    active = list(range(width))
    profile = []
    while rows:
        previous = len(equations)
        unit_echelon(rows, p, modulus, active, equations)
        profile.append(len(equations)-previous)
        if rows:
            assert modulus > p and all(x % p == 0 for row in rows for x in row)
            rows = [[x//p for x in row] for row in rows]
            modulus //= p
    v = null_line(equations, active, width, modulus)
    b, c = v[:n+1], [0]+v[n+1:]
    a = [-sum(b[j]*f[r-j] + c[j]*square[r-j] for j in range(r+1)) % modulus
         for r in range(n+1)]
    assert any(x % p for x in a)
    return profile, modulus, a, b, c


def exceptional_controls():
    n, p = 70, 97
    profile, modulus, a, b, c = dense_scaled_line(n, p)
    assert profile == [114, 0, 26] and modulus >= p*p
    modulus = p*p
    scaled, carrier = lifted_projection(n, p)
    h = (p-1)//2
    free, scale = next((j, c[1+j//2] if j % 2 else c[h+1+j//2])
                       for j, x in carrier.items() if x % p)
    scale = scale * pow(carrier[free], -1, modulus) % modulus
    assert scale % p
    values = [sum(x*(-1)**i for i, x in enumerate(poly)) % modulus for poly in (a, b, c)]
    assert values == [scale*x % modulus for x in scaled]
    assert scaled == [3492, 4412, 1117]
    high = dict(smith_exponent_counts=profile, scaled_mod_9409=scaled,
                unscaled_evaluation_valuations=[1,2,4], gcd_valuation=1)
    n, p = 56, 71
    rows, endpoint, poles = lower_projection(n, p)
    assert len(poles) == 21 and height.rank_mod(rows, p) == 19
    assert height.rank_mod(rows+[endpoint], p) == 20
    profile, modulus, a, b, c = dense_scaled_line(n, p)
    assert profile == [92, 0, 19, 1] and modulus >= p
    unit = pow(c[n] % p, -1, p)
    vals = [(unit * sum(x*(-1)**j for j,x in enumerate(poly))) % p for poly in (a,b,c)]
    assert vals == [18, 18, 69]
    low = dict(smith_exponent_counts=profile, projected_rank=19, augmented_rank=20,
               columns=21, scaled_mod_71=vals, unscaled_evaluation_valuations=[0,2,4],
               gcd_valuation=0)
    return dict(n70_p97=high, n56_p71=low)


def independent_enclosure(terms):
    """Integrate the finite geometric expansion, using binomial sums of moments."""
    scale = 2**terms
    partial = tail = Fraction()
    previous = 0
    for j in range(terms+1):
        signed = (-1)**j * comb(terms, j)
        # Coefficient division of (2^terms - (1-y)^terms) by 1+y.
        coefficient = (scale if j == 0 else 0)-signed-previous
        denominator = (2*j+1)**2
        partial += Fraction(coefficient, denominator)
        tail += Fraction(signed, denominator)
        previous = coefficient
    assert previous == 0
    return (partial + tail/2)/scale, (partial + tail)/scale


def effective_product(n, d, cap):
    """Return exp(E'_{cap,n}) as an exact integer."""
    product = 1
    for p in height.border.primes_upto(2*n+1):
        if p == 2:
            continue
        valuation = height.valuation(d, p)
        if p > 5 and n < p and 3*p <= 4*n+1:
            valuation = max(0, valuation-2)
        product *= p**min(cap, valuation)
    return product


def exact_examples():
    records = []
    bounds = height.enclosure(384)
    assert bounds == independent_enclosure(384)
    primes = height.border.primes_upto(59)
    for n in (9, 12, 13, 16, 20, 21, 22, 25, 27):
        full = height.exact_polynomial(n)
        assert len(full) == 3 and gcd(*(v for row in full for v in row)) == 1
        # Orient the full tuple by the highest nonzero endpoint coefficient.
        raw = [sum(row) for row in full]
        if next(x for x in reversed(raw) if x) < 0:
            raw = [-x for x in raw]
            full = [[-x for x in row] for row in full]
        d = gcd(*raw)
        primitive = [x//d for x in raw]
        assert d > 0 and gcd(*primitive) == 1
        lower, upper = height.polynomial_interval(primitive, bounds)
        dyadic = height.binary_interval(lower, upper)
        assert Fraction(2)**dyadic[2] * dyadic[0] <= lower <= upper <= Fraction(2)**dyadic[2] * dyadic[1]
        locals_ = []
        for p in primes:
            if not in_band(n, p):
                continue
            raw_vals = [height.valuation(x, p) for x in raw]
            assert min(x for x in raw_vals if x is not None) == height.valuation(d, p)
            assert all(v % p**2 == 0 for v in full[1]) and all(v % p**4 == 0 for v in full[2])
            full_scaled = [raw[0], raw[1]//p**2, raw[2]//p**4]
            if upper_piece(n, p):
                scaled, _ = lifted_projection(n, p)
                pivot = next(i for i, x in enumerate(scaled) if x % p)
                unit = full_scaled[pivot] * pow(scaled[pivot], -1, p*p) % (p*p)
                assert unit % p and all((a-unit*b) % (p*p) == 0 for a, b in zip(full_scaled, scaled))
            else:
                epsilon = (-1)**((p-1)//2)
                a, b, c = full_scaled
                assert (a+epsilon*b) % (p*p) == (a+9*c) % (p*p) == 0
                v = height.valuation(d, p)
                for idx in (1, 2):
                    if primitive[idx]:
                        assert height.valuation(primitive[idx], p) >= max(0, 2*idx-max(0, v-2))
            locals_.append(dict(p=p, values_v=raw_vals, gcd_v=height.valuation(d, p)))
        records.append(dict(n=n, ascending=primitive, degree=max(i for i,x in enumerate(primitive) if x),
                            max_height=max(map(abs, primitive)), l1=sum(map(abs, primitive)),
                            value_dyadic=dyadic, specialization_gcd=d, band=locals_,
                            effective_prime_products=[effective_product(n, d, k) for k in (2, 4)]))
    return records


def run():
    counts = resultant_controls()
    ranks = rank_controls()
    return dict(sylvester_controls=counts, projected=ranks, local=exceptional_controls(),
                full_specializations=exact_examples())


if __name__ == "__main__":
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("--emit", action="store_true", help="print the full exact JSON certificate")
    args = parser.parse_args()
    data = run()
    if args.emit:
        print(json.dumps(data, indent=2))
    else:
        expected = json.loads((HERE/"certificate.json").read_text(encoding="utf-8"))
        if data != expected:
            raise SystemExit("Certificate mismatch")
        count = len(data["full_specializations"])
        ranks = data['projected']
        print(f"{data['sylvester_controls']} exact resultant controls; {ranks['lower_pairs']} lower and {ranks['upper_pairs']} upper rank checks")
        print(f"{count} full specialization gcds, coefficient triples and signed dyadic intervals verified")
        print("n=70 p=97: 114 unit pivots and 26 order-two pivots; raw valuations (1,2,4), v_97(d_70)=1")
        print("n=56 p=71: projected rank 19 on 20 rows, augmented rank 20 on 21 columns; v_71(d_56)=0")
