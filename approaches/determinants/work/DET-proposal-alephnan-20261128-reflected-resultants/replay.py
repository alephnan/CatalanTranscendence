"""Verify local cycle types, rational trace residues and base trace signs."""

import argparse
from fractions import Fraction
from importlib.util import module_from_spec, spec_from_file_location
import json
from math import gcd, isqrt, lcm
from pathlib import Path


HERE = Path(__file__).resolve().parent
PREDECESSOR = HERE.parent / "DET-proposal-alephnan-20261124-pencil-roots"
SPEC = spec_from_file_location("litsey_base_pencils", PREDECESSOR / "replay.py")
BASE = module_from_spec(SPEC)
SPEC.loader.exec_module(BASE)
SIGNS = (0, 1, -1)


def require(condition, message):
    if not condition:
        raise ArithmeticError(message)


def monic(f, p):
    g = [v % p for v in f]
    while g and g[-1] == 0:
        g.pop()
    if g:
        inv = pow(g[-1], -1, p)
        g = [v * inv % p for v in g]
    return g


def polynomial_gcd(f, h, p):
    f, h = monic(f, p), monic(h, p)
    while h:
        for i in range(len(f) - 1, len(h) - 2, -1):
            lead = f[i] % p
            if lead:
                offset = i - len(h) + 1
                for j, v in enumerate(h[:-1]):
                    f[offset + j] -= lead * v
        f, h = h, monic(f[:len(h) - 1], p)
    return f


def factors_by_degree(f, p):
    """Count factors from deg gcd(f, X^(p^j)-X), checking squarefreeness."""
    derivative = [j * v for j, v in enumerate(f) if j]
    require(polynomial_gcd(f, derivative, p) == [1], "not squarefree")
    xj = [0, 1]
    parts = []
    for j in range(1, len(f)):
        xj = BASE.frobenius(xj, f, p)
        shifted = xj[:]
        shifted[1] -= 1
        total = len(polynomial_gcd(f, shifted, p)) - 1
        rest = total - sum(v for v in parts if j % v == 0)
        count, remainder = divmod(rest, j)
        require(count >= 0 and remainder == 0, "invalid distinct-degree count")
        parts.extend([j] * count)
        if sum(parts) == len(f) - 1:
            return parts
    raise ArithmeticError("factor degrees did not exhaust the polynomial")


def polynomial_data(A, S, p):
    require(p > 56 and all(p % t for t in range(2, isqrt(p) + 1)), "nonprime field")
    left, slope = [[[BASE.residue(v, p) for v in row] for row in block]
                   for block in (A, S)]
    records = []
    for sign in SIGNS:
        a = BASE.special(left, sign, p)
        s = BASE.special(slope, sign, p)
        values = [BASE.at(a, s, x, p) for x in range(56)]
        coefficients = BASE.interpolate(values[:54], p)
        require(all(BASE.evaluate(coefficients, x, p) == value
                    for x, value in enumerate(values)), "interpolation nodes")
        require(coefficients[-1] and coefficients[0], "lost endpoint coefficient")
        f = monic(coefficients, p)
        records.append({"sign": sign, "constant": coefficients[0],
                        "leading": coefficients[-1], "monic_ascending": f,
                        "factor_degrees": factors_by_degree(f, p)})
    return records


def product(a, b, p):
    c = [0] * (len(a) + len(b) - 1)
    for i, v in enumerate(a):
        for j, w in enumerate(b):
            c[i + j] += v * w
    return [v % p for v in c]


def reflected(f, trace, p):
    """Evaluate f(trace-X) by Horner's rule, with optional modular reduction."""
    g = []
    for c in reversed(f):
        h = [trace * v for v in g] + [0]
        h[0] += c
        for j, v in enumerate(g):
            h[j + 1] -= v
        g = h if p is None else [x % p for x in h]
    return g


def residue_controls(data, p, all_traces):
    twist = (-1) ** ((p - 1) // 2)
    f = [1]
    for record in data:
        g = [c * twist**j % p for j, c in enumerate(record["monic_ascending"])]
        f = product(f, g, p)
    require(len(polynomial_gcd(f, [j * c for j, c in enumerate(f) if j], p)) == 1,
            "reductions of the base polynomials overlap")
    if all_traces:
        hits = [r for r in range(p) if len(polynomial_gcd(f, reflected(f, r, p), p)) > 1]
        require(not hits, "a pair has rational residue at the positive control")
        return {"prime": p, "mod_four_twist": twist, "residues_checked": p,
                "rational_pair_sums": hits}
    roots = [v for v in range(p) if BASE.evaluate(f, v, p) == 0]
    require(roots, "no rational root at the negative control")
    z = roots[0]
    r = 2 * z % p
    common = polynomial_gcd(f, reflected(f, r, p), p)
    require(r != 0 and len(common) > 1, "failed to reflect known unit root")
    return {"prime": p, "mod_four_twist": twist, "scaled_rational_root": z,
            "residue_of_index_squared_times_trace": r,
            "reflected_gcd_monic_ascending": common}


def reflection_at_zero(A, S):
    p = 1009
    records = []
    for sign in SIGNS:
        a, s = [BASE.special([[BASE.residue(v, p) for v in row] for row in mat],
                             sign, p) for mat in (A, S)]
        zero = BASE.at(a, s, 0, p)
        records.append([BASE.at(a, s, j, p) * pow(zero, -1, p) % p for j in (1, -1)])
    require(not {r[0] for r in records}.intersection(r[1] for r in records),
            "the nine reflected rational pencils were not separated")
    return {"prime": p, "signs": list(SIGNS), "constant_one_at_plus_one_minus_one": records}


def base_trace(A, S, sign):
    """Evaluate the leading two coefficients by fraction-free dual-number elimination."""
    def rows(block):
        return [[x + sign * y for x, y in zip(a, b)] for a, b in zip(block, block[1:])]

    a, s = rows(A), rows(S)
    for r in range(5):
        partner, multiple = (10 - r, 1) if sign == 0 else (9 - r, sign)
        a[r] = [x - multiple * y for x, y in zip(a[r], a[partner])]
        s[r] = [x - multiple * y for x, y in zip(s[r], s[partner])]
        require(not any(s[r]), "dependent slope row did not vanish")
    center, tangent = [], []
    for i, (left, slope) in enumerate(zip(a, s)):
        b, c = (left, [0] * len(left)) if i < 5 else (slope, left)
        den = lcm(*(x.denominator for x in b + c))
        b, c = [int(x * den) for x in b], [int(x * den) for x in c]
        common = gcd(*b, *c)
        center.append([v // common for v in b])
        tangent.append([v // common for v in c])
    before, d_before = 1, 0
    for i in range(len(center) - 1):
        pivot = next((j for j in range(i, len(center)) if center[j][i]), None)
        require(pivot is not None, "leading determinant was singular")
        if pivot != i:
            for mat in center, tangent:
                mat[i], mat[pivot] = mat[pivot], mat[i]
        top, d_top = center[i][i], tangent[i][i]
        for r in range(i + 1, len(center)):
            left, d_left = center[r][i], tangent[r][i]
            for j in range(i + 1, len(center)):
                v = top * center[r][j] - left * center[i][j]
                dv = (d_top * center[r][j] + top * tangent[r][j]
                      - d_left * center[i][j] - left * tangent[i][j])
                center[r][j], remainder = divmod(v, before)
                require(not remainder, "inexact determinant pivot")
                tangent[r][j], remainder = divmod(dv - d_before * center[r][j], before)
                require(not remainder, "inexact differentiated pivot")
        before, d_before = top, d_top
    trace = Fraction(-tangent[-1][-1], center[-1][-1])
    require(48 < trace < 49, "trace sign or row convention")
    return {"sign": sign, "trace_hex_numerator_denominator":
            [hex(trace.numerator), hex(trace.denominator)]}


def density(k, t):
    forbidden = {a * b for a in range(1, k + 1) for b in range(1, t + 1)}
    prob = [Fraction(1)]
    for n in range(1, 54):
        prob.append(sum((prob[n - j] for j in range(1, n + 1) if j not in forbidden),
                        Fraction()) / n)
    d = prob[53]**3
    return [d.numerator, d.denominator]


def small_additive_resultants():
    """Form all coefficients for a degree-three control by exact Sylvester determinants."""
    from base_matrices import rational_determinant

    def sylvester(f, h):
        n, m = len(f) - 1, len(h) - 1
        rows = [[0] * i + f[::-1] + [0] * (m - 1 - i) for i in range(m)]
        rows += [[0] * i + h[::-1] + [0] * (n - 1 - i) for i in range(n)]
        return rational_determinant(rows, 1)

    def interpolate(values):
        f = [Fraction(0)] * len(values)
        basis, denominator = [1], 1
        for j in range(len(values)):
            for i, b in enumerate(basis):
                f[i] += values[0] * b / denominator
            values = [b - a for a, b in zip(values, values[1:])]
            basis = [v - j * w for v, w in zip([0] + basis, basis + [0])]
            denominator *= j + 1
        require(all(c.denominator == 1 for c in f), "nonintegral Sylvester coefficient")
        return [int(c) for c in f]

    def valuation(x):
        require(x != 0, "unexpected zero in finite valuation")
        v = 0
        while x % 5 == 0:
            x //= 5
            v += 1
        return v

    def at(f, x):
        y = 0
        for c in reversed(f):
            y = y * x + c
        return y

    def primitive_record(f):
        # The first two alternating partial sums give 8/9 < G < 1.
        lower = upper = Fraction(0)
        for j, c in enumerate(f):
            values = (c * Fraction(8, 9)**j, Fraction(c))
            lower += min(values)
            upper += max(values)
        return {"primitive_ascending": f, "height": max(map(abs, f)),
                "length": sum(map(abs, f)), "value_at_G_rational_interval":
                [[q.numerator, q.denominator] for q in (lower, upper)]}

    p = [1, 0, 25**2, 25**3]
    require(not any((v**3 + v**2 + 1) % 5 == 0 for v in range(5)),
            "the scaled cubic should be irreducible")
    compound, records = p, []
    for k in (2, 3):
        degree = 3**k
        values = [sylvester(p, reflected(compound, t, None)) for t in range(degree + 1)]
        compound = interpolate(values)
        content = gcd(*compound)
        primitive = [c // content for c in compound]
        require(valuation(content) == 2 * (k - 1) * degree, "additive content")
        require(valuation(primitive[-1]) == 2 * degree, "primitive leading coefficient")
        record = {"summands": k, "degree": degree, "content_at_5": valuation(content),
                  "primitive_leading_at_5": valuation(primitive[-1]), **primitive_record(primitive)}
        if k == 2:
            results = []
            for e in range(4):
                den = 5**e
                value = den**degree * at(compound, Fraction(1, den))
                require(value.denominator == 1, "denominator missing in the trace resultant")
                v = valuation(int(value))
                require(v == (2 + min(e, 2)) * degree, "reflected resultant valuation")
                results.append(v)
            record["valuations_at_trace_denominators_1_5_25_125"] = results
        else:
            require(at(primitive, Fraction(-1, 25)) == 0, "complete cubic orbit has wrong trace")
        records.append(record)
    return {"prime": 5, "input": primitive_record(p), "additive_polynomials": records}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--print", action="store_true", help="print the recomputed record")
    args = parser.parse_args()
    A, S = BASE.actual_base()
    fields = (83, 89, 97, 331, 457)
    data = {str(q): polynomial_data(A, S, q) for q in fields}
    parity_masks = []
    for q in (83, 89, 97):
        cycles = [record["factor_degrees"] for record in data[str(q)]]
        parity_masks.append(sum(((53 - len(pattern)) % 2) << i
                                for i, pattern in enumerate(cycles)))
    span = {0}
    for mask in parity_masks:
        span |= {v ^ mask for v in span}
    require(len(span) == 8, "sign quotient is not generated")
    isolated = []
    for q, component, length in ((83, 0, 47), (97, 1, 17), (83, 2, 19)):
        cycles = [record["factor_degrees"] for record in data[str(q)]]
        require(length in cycles[component] and
                sum(d % length == 0 for row in cycles for d in row) == 1,
                "cycle was not isolated")
        exponent = lcm(*(d for row in cycles for d in row if d != length))
        require(gcd(exponent, length) == 1, "power erases the isolated cycle")
        isolated.append({"prime": q, "component": SIGNS[component],
                         "cycle_length": length, "power": exponent})
    result = {
        "determinant_nodes_per_polynomial": 56, "fields": data,
        "parity_bit_masks_zero_plus_minus": parity_masks, "isolated_cycles": isolated,
        "normalized_reflection_at_zero": reflection_at_zero(A, S),
        "trace_unit_control": residue_controls(data["457"], 457, True),
        "trace_cancellation_control": residue_controls(data["331"], 331, False),
        "exact_base_traces": [base_trace(A, S, sign) for sign in SIGNS],
        "small_exact_resultants": small_additive_resultants(),
        "exact_densities": [{"max_summands": k, "max_residue_degree": t,
                            "numerator_denominator": density(k, t)}
                            for k, t in ((1, 1), (2, 1), (2, 2), (3, 2), (1, 52), (52, 52))]
    }
    require(density(52, 1) == [1, 53**3] and density(1, 52) == [1, 53**3],
            "53-cycle density")
    if args.print:
        print(json.dumps(result, indent=2))
    else:
        expected = json.loads((HERE / "certificate.json").read_text(encoding="utf-8"))
        require(result == expected, "saved certificate mismatch")
        print("15 determinant factorizations, three exact traces, all 457 rational residues,"
              " a cancellation at 331, two additive resultants and six densities matched.")


if __name__ == "__main__":
    main()
