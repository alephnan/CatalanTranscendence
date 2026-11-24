"""Evaluate the good-prime part of primitive quadratic beta-Padé witnesses."""
from argparse import ArgumentParser
from ast import literal_eval
from fractions import Fraction as Q
import json
from math import gcd, lcm, isqrt, prod
from pathlib import Path
from sys import path

if not __debug__:
    raise RuntimeError("Run without -O: certificates use assertion checks.")

HERE = Path(__file__).resolve().parent
path.insert(0, str(HERE.parents[3]))
from shared.catalan import enclosure, polynomial_interval

PREDECESSOR = HERE.parent / "PER-proposal-alephnan-20261122-beta-grh"
LIMIT = 24
PRIME_LIMIT = 10_000
TERMS = 384


def series(last):
    f = [Q((-1)**j, (2*j+1)**2) for j in range(last+1)]
    s = [sum(f[j]*f[k-j] for j in range(k+1)) for k in range(last+1)]
    return f, s


def linearization(n, f, s):
    """B is free, C=c+(1-z)Q; H y = -c h for orders n+1..3n+1."""
    hmat, rhs, scales = [], [], []
    for r in range(n+1, 3*n+2):
        row = [f[r-j] for j in range(n+1)] + [s[r-j] - s[r-j-1] for j in range(n)]
        hmat.append(row)
        rhs.append(s[r])
        scales.append(lcm(*(v.denominator for v in row+[s[r]])))
    return hmat, rhs, scales


def bareiss_solve(hmat, h, scales):
    """Return det(H), and integer versions delta*y, delta for H y=-h."""
    def cleared(v, t):
        value = v*t
        assert value.denominator == 1
        return value.numerator

    rows = [[cleared(v,t) for v in row+[-rhs]] for row, rhs, t in zip(hmat, h, scales)]
    m = len(rows)
    sign = prev = 1
    for j in range(m-1):
        pivot_row = next((i for i in range(j, m) if rows[i][j]), None)
        if pivot_row is None:
            raise ArithmeticError("singular matrix")
        if pivot_row != j:
            rows[j], rows[pivot_row] = rows[pivot_row], rows[j]
            sign = -sign
        p = rows[j][j]
        for i in range(j+1, m):
            val = rows[i][j]
            for k in range(j+1, m+1):
                q, rem = divmod(rows[i][k]*p - val*rows[j][k], prev)
                assert rem == 0
                rows[i][k] = q
            rows[i][j] = 0
        prev = p
    delta = rows[-1][m-1]
    if delta == 0:
        raise ArithmeticError("singular matrix")
    xs = [0]*m
    for i in reversed(range(m)):
        num = delta*rows[i][-1] - sum(rows[i][j]*xs[j] for j in range(i+1, m))
        xs[i], rem = divmod(num, rows[i][i])
        assert rem == 0
    return Q(sign*delta, prod(scales)), xs, delta


def primes_upto(k):
    flags = bytearray(b"\1")*(k+1)
    for i in range(2, isqrt(k)+1):
        if flags[i]:
            flags[i*i::i] = bytes((k-i*i)//i+1)
    return [i for i in range(2, k+1) if flags[i]]


def rough(k, cutoff):
    assert k
    k = abs(k)
    for p in primes_upto(cutoff):
        while k % p == 0:
            k //= p
    return k


def witness(n):
    f, s = series(3*n+2)
    H, h, scales = linearization(n, f, s)
    det, x, delta = bareiss_solve(H, h, scales)
    b, q = x[:n+1], x[n+1:]
    c = [delta+q[0]] + [q[i]-q[i-1] for i in range(1,n)] + [-q[-1]]
    def term(k):
        return sum(b[j]*f[k-j] + c[j]*s[k-j] for j in range(min(k, n)+1))
    a = [-term(k) for k in range(n+1)]
    assert all(term(k) == 0 for k in range(n+1, 3*n+2))
    assert term(3*n+2) != 0
    assert sum(c) == delta
    specialized = (sum(a), sum(b), sum(c))
    scale = lcm(*(Q(v).denominator for v in specialized))
    integers = [int(v*scale) for v in specialized]
    content = gcd(*integers) * (1 if integers[2]>0 else -1)
    primitive = tuple(v//content for v in integers)
    ratios = [Q(v, delta) for v in specialized]
    assert gcd(*primitive) == 1 and primitive[2] > 0
    assert primitive[2] == lcm(ratios[0].denominator, ratios[1].denominator)
    R = rough(primitive[2], 6*n+3)
    raw = rough(det.numerator, 6*n+3)
    assert raw % R == 0
    return primitive, R, raw//R, det

def floor_log2(x):
    """Exact floor(log_2(x)) for a positive rational."""
    x = Q(x)
    if x <= 0:
        raise ValueError("positive argument required")
    e = x.numerator.bit_length() - x.denominator.bit_length()
    return e if x >= Q(2)**e else e-1


def power_band(low, high):
    e = floor_log2(low)
    if low > high or high >= Q(2)**(e+1):
        raise ArithmeticError("interval not separated in one dyadic bin")
    return e


def analytic_arithmetic_checks(n, det, residual):
    """Check the finite squared, rational form of all factors of the bound."""
    m, W = 2*n+1, 3*n*n+n
    h = (3*n).bit_length()  # ceil(log_2(3n+1))
    E = max(0, 2*W-(3*n+1)*h-n)
    K = 20+80*n*n
    odd_lcm = [1]*(6*n+4)
    for k in range(1, len(odd_lcm)):
        odd_lcm[k] = lcm(odd_lcm[k-1], k if k % 2 else 1)
    V = prod(odd_lcm[2*r+1]**2 for r in range(n+1, 3*n+2))
    V *= prod(odd_lcm[3*n+2-j]**2 for j in range(n))
    assert V % det.denominator == 0 and V % 2 == 1
    numer = abs(det.numerator)
    v2 = (numer & -numer).bit_length()-1
    assert E <= v2
    assert det*det*4**(2*W) <= (m*K*K)**m
    assert (residual*2**E*4**W)**2 <= V*V*(m*K*K)**m
    return v2, E


def previous_checkpoints():
    old = (PREDECESSOR / "prime-factors.txt").read_text(encoding="utf-8")
    rows = old.split("residual_after_primes_through_6n_plus_3\n", 1)[1].splitlines()
    prior = {n: (cb, rb, r) for n, cb, rb, r in (map(int, row.split()) for row in rows)}
    assert sorted(prior) == list(range(1, 7))
    old = (PREDECESSOR / "certificate.txt").read_text(encoding="utf-8")
    coeff = [literal_eval(row.removeprefix("coefficients=")) for row in old.splitlines()
             if row.startswith("coefficients=")]
    assert len(coeff) == 6
    return prior, coeff


def records():
    prior, old_coeff = previous_checkpoints()
    G_bounds = enclosure(TERMS)
    primes = primes_upto(PRIME_LIMIT)
    for n in range(1, LIMIT+1):
        P, R, cancelled, det = witness(n)
        a, b, c = P
        if n <= 6:
            assert tuple(old_coeff[n-1]) == P
            assert (c.bit_length(), R.bit_length(), R) == prior[n]
        v2, E = analytic_arithmetic_checks(n, det, R)
        low, high = polynomial_interval(P, G_bounds)
        if low > 0:
            sign = 1
        elif high < 0:
            sign = -1
            low, high = -high, -low
        else:
            raise ArithmeticError(f"unresolved sign at n={n}")
        # Archimedean bound for the matched real border, using a certified
        # upper endpoint for |det(H) P(G)/c| (not dividing two upper bounds).
        m2, K, W2 = 2*n+2, 20+80*n*n, 3*n*n+4*n+1
        assert (det*high/c)**2 * 4**(2*W2) <= (m2*K*K)**m2
        norm = sum(map(abs, P))
        hits = []
        for p in primes:
            if p <= 6*n+3 or det.numerator % p:
                continue
            t, d = det.numerator, 0
            while t % p == 0:
                t //= p
                d += 1
            hits.append([p, d])
        yield {
            "n": n, "degree": 2, "order": 3*n+2, "ascending": list(P),
            "height": max(map(abs, P)), "l1": norm, "rough_leading": R,
            "rough_bits": R.bit_length(), "leading_bits": c.bit_length(),
            "rough_border_over_rough_leading": cancelled,
            "border_v2": v2, "proved_v2_floor": E, "border_num_bits": abs(det.numerator).bit_length(),
            "border_den_bits": det.denominator.bit_length(), "good_border_primes_le_10000": hits,
            "value_sign": sign, "value_abs_floor_log2": power_band(low, high),
            "monic_value_abs_floor_log2": power_band(low/c, high/c),
            "rough_score_floor_log2": power_band(R*R*low/c, R*R*high/c),
            "score_floor_log2": power_band(norm*low, norm*high),
        }


def filenames():
    return [HERE / f"certificate-{i:02d}-{i+7:02d}.jsonl" for i in range(1, LIMIT+1, 8)]


def run(check):
    data = list(records())
    for i, file in enumerate(filenames()):
        chunk = data[8*i:8*(i+1)]
        output = "".join(json.dumps(row, separators=(",", ":"))+"\n" for row in chunk)
        if check:
            if output != file.read_text(encoding="utf-8"):
                raise SystemExit(f"mismatch in {file.name}")
        else:
            print(output, end="")
    if check:
        count = sum(len(row["good_border_primes_le_10000"]) for row in data)
        print(f"PASS: {LIMIT} primitive triples, six inherited checkpoints, "
              f"{LIMIT} good-part comparisons and real-score intervals; {count} small-sieve hits")


if __name__ == "__main__":
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true", help="compare with exact saved records")
    run(parser.parse_args().check)
