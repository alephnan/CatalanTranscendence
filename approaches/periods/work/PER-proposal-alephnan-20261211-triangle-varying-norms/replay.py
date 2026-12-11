"""Replay the degree-2 triangle rate obstruction with exact arithmetic."""
import argparse
import json
import runpy
from fractions import Fraction
from itertools import combinations
from math import comb, factorial, gcd, isqrt, prod
from pathlib import Path

HERE = Path(__file__).resolve().parent
SLOPES = HERE.parent / "PER-proposal-alephnan-20261128-algebraic-slopes"
PREVIOUS = runpy.run_path(str(SLOPES / "replay.py"))
PRIME = 2017


def check(condition, message):
    if not condition:
        raise ArithmeticError(message)


def invariants(jets):
    _, a, b, c, d, e = jets
    first = a**2 * d + 2*b**3 - 3*a*b*c
    second = a**3 * e - a**2*b*d - (a*c-b**2)*(2*a*c+b**2)
    return first, second


def first_denominator(r):
    return 108716359680 * r**11 * (r-1)**4 * (r+1)**4 * (r-2)**12 * (2*r-1)**15


def mod_fraction(value):
    return value.numerator * pow(value.denominator, -1, PRIME) % PRIME


def modular_jets(point):
    """Extract six inverse coefficients from raw beta moments at r=point."""
    p = PRIME
    x = point**2 % p
    half = pow(2, -1, p)
    ratios = [None] + [mod_fraction(v) for v in
                        PREVIOUS["derivative_values"](Fraction(point), 12)[1:]]
    jets = []
    for order in range(1, 7):
        moment = [1] + [0]*order
        raw = [0]  # coefficient of z**order in the zeroth raw moment
        for i in range(2*order):
            factor = [x] + jets + [0]*(order-len(jets))
            factor[1] += half + i
            scaled = PREVIOUS["product"](moment, factor, order+1)
            moment = [scaled[0] % p]
            for j in range(1, order+1):
                moment.append((scaled[j]-(i+1)*moment[-1]) % p)
            raw.append(moment[order])
        residual = 0
        for j in range(1, 2*order+1):
            centered = sum(comb(j, i) * pow(-x, j-i, p) * raw[i] for i in range(j+1))
            residual += ratios[j] * centered * pow(factorial(j), -1, p)
        jets.append(-residual % p)
    return jets


def interpolate_remainder(samples, divisor):
    """Newton forward interpolation at 3,4,... in F_p[X]/(divisor)."""
    p = PRIME
    total = [0]*(len(divisor)-1)
    basis = [1]
    differences = samples
    for k in range(len(samples)):
        for j, value in enumerate(basis):
            total[j] = (total[j]+differences[0]*value) % p
        differences = [(b-a) % p for a, b in zip(differences, differences[1:])]
        inv = pow(k+1, -1, p)
        basis = PREVIOUS["product_mod"](basis, [-(3+k)*inv, inv], divisor, p)
    return PREVIOUS["trim"](total)


def jet_certificate():
    check(all(PRIME % d for d in range(2, isqrt(PRIME)+1)), "finite-field primality")
    data = json.loads((SLOPES / "certificate.json").read_text(encoding="utf-8"))
    numerator = data["coefficients_ascending_positive_leading"]
    check(len(numerator) == 52 and gcd(*numerator) == 1, "primitive degree-51 numerator")
    check(numerator[-1] % PRIME == 949, "leading coefficient lost in reduction")
    for j in range(1, 398):
        r = Fraction(j, 2*j+2)
        first, _ = invariants(PREVIOUS["inverse_jets"](r) + [0])
        check(first_denominator(r)*first == -PREVIOUS["horner"](numerator, r),
              "characteristic-zero first invariant")
    divisor = [v % PRIME for v in numerator]
    samples = []
    for point in range(3, 532):
        w = point*(point-1)*(point+1)*(point-2)*(2*point-1)
        check(w % PRIME, "sample is a pole")
        first, second = invariants(modular_jets(point))
        check((first*first_denominator(point) + PREVIOUS["horner"](divisor, point))
              % PRIME == 0, "raw-moment normalization")
        samples.append(pow(w, 88, PRIME)*second % PRIME)
    residue = interpolate_remainder(samples, divisor)
    degree = PREVIOUS["gcd_degree"](divisor, residue, PRIME)
    check((samples[:3], len(residue), residue[:3], residue[-3:], degree) ==
          ([1572, 783, 933], 51, [939, 1966, 1811], [1679, 733, 942], 0),
          "second invariant or Euclidean certificate differs")
    print("K: 397 rational evaluations; cleared degree <= 396; degree-51 leading residue 949.")
    print("J: 529 evaluations mod 2017; cleared degree <= 528; first three 1572 783 933.")
    print("Remainder degree 50; low coefficients 939 1966 1811; high 1679 733 942; gcd degree 0.")


def symbolic_certificate():
    from sympy import QQ
    from sympy.polys.fields import field

    _, r = field("r", QQ)
    source = runpy.run_path(str(SLOPES / "conic_check.py"))
    jets = source["inverse_jets"](r, 5)
    first, second = invariants(jets)
    degrees = [(q.numer.degree(), q.denom.degree()) for q in [first, second]]
    common = first.numer.gcd(second.numer)
    check(degrees == [(51, 46), (77, 69)] and common.degree() == 0, "symbolic gcd")
    print("Q(r), centered moments: K degrees (51,46), J degrees (77,69), numerator gcd degree 0.")


def determinant(rows):
    matrix = [[Fraction(v) for v in row] for row in rows]
    size = len(matrix)
    result = Fraction(1)
    for i in range(size):
        pivot = next((j for j in range(i, size) if matrix[j][i]), None)
        if pivot is None:
            return Fraction(0)
        if pivot != i:
            matrix[i], matrix[pivot] = matrix[pivot], matrix[i]
            result = -result
        value = matrix[i][i]
        result *= value
        for j in range(i+1, size):
            ratio = matrix[j][i]/value
            for k in range(i+1, size):
                matrix[j][k] -= ratio*matrix[i][k]
    return result


def determinant_controls():
    nodes = [Fraction(1, m) for m in (10, 11, 12, 13, 14, 15)]
    vandermonde = prod(b-a for a, b in combinations(nodes, 2))
    quotients = [determinant([[z**e for e in (0, 1, 2, 3, 4, last)] for z in nodes])
                 / vandermonde for last in (5, 6)]
    check(quotients == [1, sum(nodes)] and sum(nodes) == Fraction(1959, 4004),
          "Vandermonde signs or missing exponent")
    points = [(33, 8)]
    for _ in range(5):
        m, h = points[-1]
        points.append((33*m+136*h, 8*m+33*h))
    check(all(m*m-17*h*h == 1 for m, h in points), "Pell recurrence")
    three = determinant([[1, m, h] for m, h in points[:3]])
    six = determinant([[m*m, m, 1, h, h*h, m*h] for m, h in points])
    check((three, six) == (-512, 0), "conic negative control")
    print("Vandermonde quotients 1 and 1959/4004; Pell controls: three rows -512, six rows 0.")


def affine_moments(last):
    a, b = [Fraction(0)], [Fraction(1)]
    root = Fraction(0)
    for n in range(last):
        root += Fraction(16**n * factorial(n)**2 * factorial(2*n) * (6*n+5),
                         factorial(4*n+3))
        j = n+1
        b.append(Fraction(comb(2*j, j), 4**j))
        a.append(-root*b[-1])
    return a, b


def triangle_witnesses():
    a, b = affine_moments(72)
    records = []
    for m, shifts in [(24, (3, 4)), (48, (7, 8)), (72, (10, 11))]:
        for h in shifts:
            k = m-h
            weights = [(-1)**i * comb(k, i) for i in range(k+1)]
            u = sum(w*a[h+i] for i, w in enumerate(weights))
            v = sum(w*b[h+i] for i, w in enumerate(weights))
            check(v == Fraction(comb(2*h, h)*comb(2*k, k), 4**m*comb(m, h)),
                  "independent beta normalization")
            root = -u/v
            B, A = root.numerator, root.denominator
            R = B*B-2*A*B-A*A
            check(R == (B-A)**2-2*A*A and B < A and R, "quadratic resultant")
            primes = []
            for p in range(max(11, k+1, 2*(h+1))+1, m):
                if any(p % q == 0 for q in range(2, isqrt(p)+1)):
                    continue
                chi = (-1)**((p-1)//2)
                check(A % (p*p) == 0 and (A//(p*p)) % p, "forced denominator order")
                check((6*B+5*chi*(A//(p*p))) % p == 0 and R % p, "signed forced residue")
                primes.append(p)
            left, right = Fraction(8*A, 9)-B, A-B
            check(0 < left < right, "positive interval at G")
            records.append(dict(m=m, h=h, k=k, ascending=[-B, A], degree=1,
                                height=max(abs(B), A), l1=abs(B)+A,
                                P_at_G_open=[str(left), str(right)], R=R,
                                floor_1000_root=1000*B//A, floor_1000_R_over_A2=1000*R//(A*A),
                                floor_log2_abs_R=abs(R).bit_length()-1, forced_primes=primes))
    check([r["floor_1000_R_over_A2"] for r in records] == [682,-518,141,-447,429,-2],
          "test-root bracketing or signed control")
    return records


def direct_witness_check(records):
    """Evaluate the original affine recurrence at 0 and 1 using adjacent differences."""
    for row in records:
        m, h, k = row["m"], row["h"], row["k"]
        values = []
        for point in (0, 1):
            moments = [Fraction(point)]
            for j in range(1, m+1):
                q = Fraction(4**(j-1)*factorial(2*j-2)**2*(6*j-1),
                             factorial(4*j-3)*4*j*(4*j-1))
                moments.append(Fraction(2*j-1, 2*j)*moments[-1] - q)
            differences = moments[h:]
            for _ in range(k):
                differences = [left-right for left, right in zip(differences, differences[1:])]
            values.append(differences[0])
        root = -values[0] / (values[1]-values[0])
        check(row["ascending"] == [-root.numerator, root.denominator],
              "independent affine reconstruction")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--emit-witnesses", action="store_true", help="emit exact test polynomials as JSON")
    parser.add_argument("--symbolic", action="store_true", help="regenerate the two invariants over Q(r)")
    args = parser.parse_args()
    if args.symbolic:
        symbolic_certificate()
        return
    records = triangle_witnesses()
    if args.emit_witnesses:
        print(json.dumps(records, indent=2))
        return
    check(json.loads((HERE/"witnesses.json").read_text(encoding="utf-8")) == records,
          "witness file differs from exact reconstruction")
    direct_witness_check(records)
    probe = records[1]
    B, A = -probe["ascending"][0], probe["ascending"][1]
    check((A//23**2 % 23, B % 23, probe["R"] % 23) == (13, 7, 3)
          and 5**2 % 23 == 2, "split-prime probe")
    window = (67, 71, 73, 79, 83)
    roots = (19, 14, 4, 23, 34)
    level = 281*337
    check(level == 473**2-2*254**2 and gcd(473, 254) == 1
          and all((t*t-level) % p == 0 for p, t in zip(window, roots)),
          "separate local norm tests")
    jet_certificate()
    determinant_controls()
    print("Six primitive pairs matched adjacent differences at X=0 and X=1.")
    print("Split prime 23: A/23^2, B, R have residues 13, 7, 3.")
    print("Separate local tests: 94697 = 281*337 = 473^2-2*254^2; five square roots verified.")
    print("m h floor(1000 B/A) floor(1000 R/A^2) floor(log2 |R|) forced primes")
    for r in records:
        print(r["m"], r["h"], r["floor_1000_root"], r["floor_1000_R_over_A2"],
              r["floor_log2_abs_R"], ",".join(map(str, r["forced_primes"])))


if __name__ == "__main__":
    main()
