"""Replay the positive cutoff weights, local pivots, and primitive evaluations."""

import argparse
from collections import Counter, defaultdict
from fractions import Fraction
from itertools import accumulate, product
import json
from math import comb, gcd, isqrt, lcm
from pathlib import Path
import sys

PACKAGE = Path(__file__).resolve().parent
sys.path.insert(0, str(PACKAGE.parents[3]))
from shared.catalan import enclosure, polynomial_interval


def primes(limit):
    return [p for p in range(3, limit + 1, 2)
            if all(p % d for d in range(3, isqrt(p) + 1, 2))]


def mod(value, modulus):
    value = Fraction(value)
    return value.numerator * pow(value.denominator, -1, modulus) % modulus


def odd_part(value):
    return value // (value & -value)


class Cutoffs:
    def __init__(self, limit):
        self.a = [Fraction(1)]
        beta = [Fraction(1)]
        self.c = [Fraction(1)]
        harmonic, auxiliary = Fraction(), Fraction(1)
        for j in range(1, limit + 1):
            harmonic += Fraction(1, 2 * j + 1)
            if j > 1:
                auxiliary = (Fraction(2 * j + 1, 2 * j + 2) * auxiliary
                             + Fraction(1, (j + 1) ** 2))
            aj = -Fraction(2 ** (j - 1), j * (2 * j + 1) * comb(2 * j, j))
            self.a.append(aj)
            beta.append(aj * harmonic)
            self.c.append(aj * ((Fraction(1, 2 * j) + Fraction(1, j + 1))
                                * harmonic + auxiliary))
        self.A = list(accumulate(self.a))
        self.C = list(accumulate(self.c))
        self.e = [self.c[0] / 2]
        for cj in self.c[1:]:
            self.e.append((self.e[-1] + cj) / 2)
        self.D = list(accumulate(self.e))
        for j in range(min(limit, 65) + 1):
            if j:
                powers = [(Fraction((-1) ** k * comb(j - 1, k - 1), 2 ** j), 2 * k + 1)
                          for k in range(1, j + 1)]
                assert self.a[j] == sum(term / d for term, d in powers)
                assert beta[j] == sum(term / (d * d) for term, d in powers)
            assert self.c[j] == sum(self.a[i] * beta[j - i] for i in range(j + 1))

    def weighted(self, weights):
        return (sum((w * self.A[j] for j, w in weights.items()), Fraction()),
                sum((w * self.C[j] for j, w in weights.items()), Fraction()))


def positive_residues(data, limit):
    """Check jumps on both sides, the reflected residue, and its actual poles."""
    assert all(e > 0 for e in data.e)
    local = pivots = dense = square = 0
    for p in primes(2 * limit):
        if p < 5 or p * p <= 2 * limit + 1:
            continue
        k = (p - 1) // 2
        if k + 1 <= limit:
            lead = pow(-pow(2, -1, p), k, p)
            coeffs = [p * data.a[k], p * data.a[k + 1],
                      p * p * data.c[k], p * p * data.c[k + 1]]
            predicted = [1, Fraction(k, 2), 1, Fraction(k, 2) - Fraction(1, 6)]
            assert all(mod(x, p) == lead * mod(y, p) % p for x, y in zip(coeffs, predicted))
            pivots += 1
        if p - 1 <= limit:
            assert mod(p ** 3 * data.c[p - 1], p) == 1
        for i in range(limit + 1):
            r, t = divmod(i + 1, p)
            expected = data.D[r - 1] if r else Fraction()
            jump = data.e[r - 1] if r and not t else Fraction()
            assert mod(p ** 3 * data.C[i], p) == mod(expected + jump, p)
            assert (p * data.A[i]).denominator % p
            local += 1
        if p > limit:
            continue
        for seed in range(8):
            weights = {i: 1 + ((i + 3) * (seed + 11) + i * i) % 19
                       for i in range(seed, limit + 1) if (i + seed) % 5}
            weights[limit] = seed + 1
            u, v = data.weighted(weights)
            left = jump = Fraction()
            for i, w in weights.items():
                r, t = divmod(i + 1, p)
                if r:
                    left += w * data.D[r - 1]
                    if not t:
                        jump += w * data.e[r - 1]
            assert 0 < left and jump >= 0
            assert mod(p ** 3 * v, p) == mod(left + jump, p)
            if mod(left + jump, p):
                assert (v / u).denominator % (p * p) == 0
                square += 1
            dense += 1
    return dict(individual_residues=local, two_column_pivots=pivots,
                dense_arrays_at_primes=dense, nonzero_residues_forcing_squares=square)


def sharp_array(data, n):
    occupied = set()
    blocks = []
    chosen = []
    weights = Counter({n: 1})
    for p in primes(2 * n):
        k = (p - 1) // 2
        if p < 5 or p * p <= 2 * n + 1 or k + 1 > n:
            continue
        levels = [k, k + 1] + ([p - 1] if p - 1 <= n else [])
        if not occupied.isdisjoint(levels):
            continue
        occupied.update(levels)
        chosen.append(p)
        if p - 1 <= n:
            blocks.append((p - 1, p, True))
        blocks.append((k, p, False))
        for j in levels:
            weights[j - 1] += p - 1
    u, v = data.weighted(weights)
    for j, p, cubic in sorted(blocks, reverse=True):
        if cubic:
            scalar = mod(p ** 3 * data.c[j], p)
            moves = [(-mod(p ** 3 * v, p) * pow(scalar, -1, p)) % p]
        else:
            d00, d01 = mod(p * data.a[j], p), mod(p * data.a[j + 1], p)
            d10, d11 = mod(p * p * data.c[j], p), mod(p * p * data.c[j + 1], p)
            target_u, target_v = 1 - mod(p * u, p), -mod(p * p * v, p)
            inverse = pow((d00 * d11 - d01 * d10) % p, -1, p)
            moves = [(inverse * (d11 * target_u - d01 * target_v)) % p,
                     (inverse * (d00 * target_v - d10 * target_u)) % p]
        for offset, move in enumerate(moves):
            level = j + offset
            weights[level - 1] -= move
            weights[level] += move
            u += move * data.a[level]
            v += move * data.c[level]
    assert all(w >= 0 for w in weights.values())
    assert (u, v) == data.weighted(weights)
    for p in chosen:
        assert mod(p * u, p) == 1
        assert (p * v).denominator % p and (v / u).denominator % p
    return weights, u, v, chosen


def operator_coefficients(j):
    return [-j * j * (j + 1),
            2 * (j + 1) * (3 * j * j + 9 * j + 5),
            -(2 * j + 5) * (6 * j * j + 27 * j + 26),
            2 * (j + 4) * (2 * j + 5) * (2 * j + 7)]


def forcing(j):
    return j * (3 * j ** 4 - 10 * j ** 3 - 199 * j * j - 584 * j - 488)


def operator_denominator(j):
    return (j + 2) * (j + 3) * (j + 4) * (2 * j + 3) * (2 * j + 5) * (2 * j + 7)


def symbolic_operator(data):
    for j in range(1, 65):
        coefficients = operator_coefficients(j)
        alpha, beta, tau, eta, s = [Fraction(1)], [Fraction(1)], [Fraction()], [Fraction()], []
        for i in range(4):
            x = j + i
            s.append(Fraction(1, 2 * x) + Fraction(1, x + 1))
            if i < 3:
                alpha.append(alpha[-1] * Fraction(x, 2 * x + 3))
                ratio = Fraction(2 * x + 3, 2 * x + 4)
                beta.append(ratio * beta[-1])
                tau.append(ratio * tau[-1] + Fraction(1, (x + 2) ** 2))
                eta.append(eta[-1] + Fraction(1, 2 * x + 3))
        first = [b * a for b, a in zip(coefficients, alpha)]
        assert sum(first) == sum(x * y for x, y in zip(first, beta)) == 0
        assert sum(x * y for x, y in zip(first, s)) == 0
        last = sum(x * (y * z + t) for x, y, z, t in zip(first, s, eta, tau))
        assert operator_denominator(j) * last == forcing(j)
        actual = sum(b * data.c[j + i] for i, b in enumerate(coefficients))
        assert actual == data.a[j] * last
    assert forcing(-2) == -24 and forcing(Fraction(-3, 2)) == Fraction(519, 32)
    # Multiplication by [prod_{r=0}^5(j+r) prod_{r=0}^4(2j+2r+3)]^4
    # clears the four rational identities. Growth at infinity is O(j^9)
    # before clearing, hence the resulting polynomial degrees are at most 53.
    return dict(distinct_integer_arguments=64, rational_identities=4, cleared_degree_bound=53)


def prime_power_moves(data, m):
    n = 4 * m
    constraints = defaultdict(list)
    double, simple, retained, active, skipped_pivots = {}, {}, [], [], []
    for p in primes(2 * n):
        if (p in (3, 173) or p * p <= 2 * n + 1 or (m + 1) % p == 0
                or abs(p - n) <= 4 or abs(p - 2 * n) <= 4):
            continue
        k = (p - 1) // 2
        if p <= n:
            j1 = ((m + 2 + p - 1) // p) * p - 1
            if not mod(p ** 3 * data.c[j1], p):
                skipped_pivots.append(p)
                continue
            constraints[j1].append((p, "cubic"))
            j = ((m + 3 + p - 1) // p) * p - 2
            assert m + 1 <= j <= n - 3
            double[p] = j
        if data.a[m + 1].denominator % p:
            j0 = m + 1 + ((k - (m + 1)) % p)
            assert m + 2 <= j0 and j0 + 2 <= n
            assert all(data.a[i].denominator % p for i in range(m + 1, j0))
            constraints[j0].append((p, "first"))
            simple[p] = j0 - 1
        else:
            active.append(p)
        if p > n:
            constraints[k + 1].append((p, "difference"))
        retained.append(p)
    return constraints, double, simple, retained, active, skipped_pivots


def compound(j, mode):
    divisor = j + 2 if mode == "double" else 2 * j + 3
    scale = operator_denominator(j) // divisor
    return {j + i: scale * b for i, b in enumerate(operator_coefficients(j))}


def saturation_array(data, m):
    n = 4 * m
    constraints, double, simple, retained, active, skipped = prime_power_moves(data, m)
    weights = Counter([m, n])
    first_moduli = {}
    for j, rows in constraints.items():
        modulus = 1
        for p, _ in rows:
            assert gcd(modulus, p) == 1
            modulus *= p
        first_moduli[j] = modulus
        weights[j - 1] += modulus - 1
    for mode, table in (("double", double), ("simple", simple)):
        for p, j in table.items():
            for i, b in compound(j, mode).items():
                weights[i - 1 if b >= 0 else i] += (p - 1) * abs(b)
    u, v = data.weighted(weights)
    for j, rows in sorted(constraints.items(), reverse=True):
        move, modulus = 0, 1
        for p, kind in rows:
            if kind == "cubic":
                current, step = p ** 3 * v, p ** 3 * data.c[j]
            elif kind == "first":
                current, step = p * u, p * data.a[j]
            else:
                k = (p - 1) // 2
                ratio = p * data.c[k] / data.a[k]
                current = p * p * v - ratio * p * u
                step = p * p * data.c[j] - ratio * p * data.a[j]
            required = -mod(current, p) * pow(mod(step, p), -1, p)
            move += modulus * (((required - move) * pow(modulus, -1, p)) % p)
            modulus *= p
        assert modulus == first_moduli[j] and 0 <= move < modulus
        weights[j - 1] -= move
        weights[j] += move
        u += move * data.a[j]
        v += move * data.c[j]
    assert all((p * p * v).denominator % p for p in retained)
    assert all(u.denominator % p for p in retained if p not in active)
    assert all((p * v).denominator % p for p in retained if p > n)
    for mode, table in (("double", double), ("simple", simple)):
        for p, j in sorted(table.items(), key=lambda pair: -pair[1]):
            factor = p * p if mode == "double" else p
            divisor = j + 2 if mode == "double" else 2 * j + 3
            step = data.a[j] * forcing(j) / divisor
            move = (-mod(factor * v, p) * pow(mod(factor * step, p), -1, p)) % p
            coefficients = compound(j, mode)
            assert sum(b * data.a[i] for i, b in coefficients.items()) == 0
            assert sum(b * data.c[i] for i, b in coefficients.items()) == step
            for i, b in coefficients.items():
                weights[i - 1] -= move * b
                weights[i] += move * b
            v += move * step
    assert all(w >= 0 for w in weights.values()) and weights[m] > 0 and weights[n] > 0
    assert data.weighted(weights) == (u, v)
    common = lcm(odd_part(u.denominator), odd_part(v.denominator))
    for p in retained:
        forbidden_power = p * p if p in active else p
        assert common % forbidden_power
    summary = dict(large_primes_tested=retained, allowed_single_poles=active,
                   finite_pivots_omitted=skipped,
                   shared_first_step_levels=sum(len(rows) > 1 for rows in constraints.values()),
                   surviving_single_poles=[p for p in active if not common % p],
                   incr_odd_denominator=odd_part(data.a[m + 1].denominator))
    return weights, u, v, summary


def polynomial_fixture(weights, u, v, bounds):
    value = v / u
    p, q = value.numerator, value.denominator
    assert p > 0 and q > 0 and gcd(p, q) == 1
    error_low, error_high = polynomial_interval([-p, q], bounds)
    assert error_low > 0 or error_high < 0
    scale = 1 << 32
    lo = (error_low * scale).__floor__()
    hi = (error_high * scale).__ceil__()
    assert lo > 0 or hi < 0
    return dict(weights=[[i, w] for i, w in sorted(weights.items()) if w],
                mass=sum(weights.values()), primitive_ascending=[-p, q],
                degree=1, height=max(p, q), coefficient_l1=p + q,
                polynomial_interval=dict(lower=lo, upper=hi, denominator=scale),
                common_odd_denominator=lcm(odd_part(u.denominator), odd_part(v.denominator)))


def top_half_exhaustion(data):
    arrays = hits = misses = 0
    for values in product((0, 1, 6), repeat=6):
        if values[-1] == 0:
            continue
        weights = dict(zip((6, 9, 13, 16, 18, 21), values))
        u, v = data.weighted(weights)
        for p in (13, 17, 19):
            test = 2 * weights.get(p - 1, 0) + sum(w for i, w in weights.items() if i >= p)
            assert mod(2 * p ** 3 * v, p) == test % p
            if test % p:
                assert (v / u).denominator % (p * p) == 0
                hits += 1
            else:
                misses += 1
        arrays += 1
    return dict(arrays=arrays, cubic_units=hits, zero_cubic_residues=misses)


def report():
    data = Cutoffs(240)
    result = dict(local_checks=positive_residues(data, 150),
                  exhaustive_top_half=top_half_exhaustion(data),
                  shift_operator=symbolic_operator(data),
                  sharp=[], full=[])
    bounds = enclosure(2048)
    for n in (42, 96, 180):
        weights, u, v, chosen = sharp_array(data, n)
        row = polynomial_fixture(weights, u, v, bounds)
        row.update(N=n, primes_coprime_to_primitive_denominator=chosen)
        result["sharp"].append(row)
    for m in (14, 30, 60):
        weights, u, v, summary = saturation_array(data, m)
        row = polynomial_fixture(weights, u, v, bounds)
        row.update(N=4 * m, m=m, **summary)
        result["full"].append(row)
    return result


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--check", action="store_true")
    args = parser.parse_args()
    result = report()
    frozen = PACKAGE / "certificate.json"
    if args.check:
        if json.loads(frozen.read_text(encoding="utf-8")) != result:
            raise SystemExit("certificate differs from its exact reconstruction")
        print(json.dumps(result["local_checks"], sort_keys=True))
        print(json.dumps(result["exhaustive_top_half"], sort_keys=True))
        print("Verified three sharp-mass arrays and three full-height arrays against the certificate.")
    else:
        print(json.dumps(result, indent=2))
