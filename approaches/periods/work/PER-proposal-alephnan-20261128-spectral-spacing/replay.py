"""Exact checks of the Hermite splitting and of primitive triangle pencils."""

from fractions import Fraction as Q
import json
from math import comb, gcd, prod
from pathlib import Path
import sys

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[3]
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(HERE.parent / "PER-proposal-alephnan-20261122-triangle-hankel"))

import pencil
from shared.catalan import enclosure, polynomial_interval


def det(rows):
    return pencil.determinant(rows)


def det_derivative(rows, velocities):
    return sum(det(rows[:i] + [velocity] + rows[i + 1:])
               for i, velocity in enumerate(velocities))


def hermite_at(n, t):
    previous, current = Q(1), t
    if n == 0:
        return previous
    for j in range(1, n):
        previous, current = current, t * current - j * previous
    return current


def hankel_moments(n, moment, shift=0):
    return [[moment[i + j + shift] for j in range(n)] for i in range(n)]


def check_splitting():
    checks = 0
    for u in (Q(1, 4), Q(1, 3), Q(1, 2)):
        q, s = u**2 / (1 + u**2), u / (1 + u**2)
        w = 1 - 2 * q
        # Constant and linear coefficients of standardized beta moments in e.
        gaussian, first = [Q(1), Q(0)], [Q(0), w / (2 * s)]
        for j in range(1, 21):
            gaussian.append(j * gaussian[j - 1])
            first.append((j + Q(1, 2)) * w * gaussian[j] / s + j * first[j - 1])
        for n in range(1, 9):
            gram, gram1 = hankel_moments(n, gaussian), hankel_moments(n, first)
            denominator = det(gram)
            gram_change = det_derivative(gram, gram1)
            for slope, curvature in ((Q(-2), Q(3, 5)), (Q(1), Q(0)), (Q(2, 7), Q(-3))):
                # Evaluate the full differentiated Gram determinant. This uses
                # the moments directly and includes the beta Gram normalizer.
                c0 = w * (4*n - 1) / 6 + s*s * curvature / (2*slope)
                c2 = w / 3 + s*s * curvature / (2*slope)
                for t in (Q(-2), Q(-1), Q(0), Q(2, 3), Q(1), Q(5, 2)):
                    rows = [[t * gram[i][j] - gaussian[i+j+1]
                             for j in range(n)] for i in range(n)]
                    velocities = [[t * gram1[i][j] - first[i+j+1]
                                   - s * curvature / (2*slope) * gaussian[i+j+2]
                                   for j in range(n)] for i in range(n)]
                    h = hermite_at(n, t)
                    dh = n * hermite_at(n - 1, t)
                    assert det(rows) == denominator * h
                    observed = (det_derivative(rows, velocities) - h * gram_change) / denominator
                    predicted = -((c0 + c2*t*t) * dh - c2*n*t*h) / s
                    assert observed == predicted
                    checks += 1
    return checks


def check_beta():
    checks = 0
    for m, h in ((9, 1), (20, 3), (43, 10), (100, 12), (111, 13)):
        q = Q(h, m)
        a, total = h + Q(1, 2), m + 1
        raw = [Q(1)]
        for k in range(20):
            raw.append(raw[-1] * (a+k) / (total+k))
        centered = [sum(comb(j,k)*(-q)**(j-k)*raw[k] for k in range(j+1))
                    for j in range(21)]
        for j in range(20):
            rhs = (j + Q(1, 2)) * (1 - 2*q) * centered[j]
            if j:
                rhs += j*q*(1-q)*centered[j-1]
            assert (m+1+j)*centered[j+1] == rhs
            checks += 1
    return checks


def rational_center(r):
    return r*(3*r**3-4*r**2+r-1) / (4*(r-2)*(2*r-1))


def check_centers():
    for r in (Q(1, 3), Q(2, 5), Q(3, 11), Q(7, 17)):
        difference = r*(r-1)*(r+1)*(7*r*r+2) / (2*(r-2)*(r+2)*(2*r-1)*(2*r+1))
        assert rational_center(r) - rational_center(-r) == difference != 0
    candidates = [(u, v) for v in range(3, 37) for u in range(1, (v+1)//2)
                  if 2*u<v and gcd(u,v)==1]
    for u, v in candidates:
        assert (3*v*v*rational_center(Q(u,v))).denominator > 1
    return len(candidates)


def evaluate(coefs, x):
    value = Q(0)
    for a in reversed(coefs):
        value = value*x + a
    return value


def signed_intervals(coefs):
    degree = len(coefs) - 1
    for scale in (32, 128, 512):
        brackets = []
        last = Q(-8)
        last_sign = evaluate(coefs, last) > 0
        for tick in range(-8*scale + 1, 2*scale + 1):
            t = Q(tick, scale)
            value = evaluate(coefs, t)
            assert value
            if (value > 0) != last_sign:
                low, high = last, t
                sign_low = last_sign
                while high - low > Q(1, 2**22):
                    mid = (low+high)/2
                    mid_value = evaluate(coefs, mid)
                    assert mid_value
                    if (mid_value > 0) == sign_low:
                        low = mid
                    else:
                        high = mid
                brackets.append([str(low), str(high)])
            last, last_sign = t, value > 0
        if len(brackets) == degree:
            return brackets
    raise AssertionError("disjoint signed brackets did not exhaust the degree")


def independent_det(matrix):
    rows = [row.copy() for row in matrix]
    determinant = Q(1)
    for k in range(len(rows)):
        pivot = next((i for i in range(k,len(rows)) if rows[i][k]), None)
        if pivot is None:
            return Q(0)
        if pivot != k:
            rows[k], rows[pivot] = rows[pivot], rows[k]
            determinant *= -1
        value = rows[k][k]
        determinant *= value
        for i in range(k+1,len(rows)):
            factor = rows[i][k] / value
            for j in range(k+1,len(rows)):
                rows[i][j] -= factor * rows[k][j]
    return determinant


def polynomials():
    left, right = enclosure(320)
    scale = 2**128
    bounds = Q(left*scale // 1, scale), Q(-((-right*scale)//1), scale)
    records = []
    for n, h, k in ((2,3,21), (3,6,42), (4,9,55), (6,12,84)):
        pairs = pencil.weighted_pairs(n,h,k)
        coefs = pencil.primitive_polynomial(pairs,n)
        assert len(coefs)==n+1 and coefs[-1]>0 and gcd(*coefs)==1
        leading = independent_det(pencil.hankel([v for _,v in pairs], n))
        for x in (Q(-3,2),Q(1,7),Q(7,5)):
            det_at_x = independent_det(pencil.hankel([u+v*x for u,v in pairs], n))
            assert leading*evaluate(coefs,x) == coefs[-1]*det_at_x
        lo, hi = polynomial_interval(coefs,bounds)
        assert 0 < lo <= hi
        # Outward rounding to plain integers keeps even large positive
        # primitive evaluations easy to inspect.
        integers = [lo//1, -((-hi)//1)]
        assert integers[0]>0
        records.append(dict(n=n,h=h,k=k,ascending=coefs,degree=n,height=max(map(abs,coefs)),
                            length=sum(map(abs,coefs)),P_G_closed_interval=integers,
                            signed_root_brackets=signed_intervals(coefs)))
    return records


def main():
    report = dict(gram_derivatives=check_splitting(), centered_moments=check_beta(),
                  rational_center_pairs=check_centers(), primitive_pencils=polynomials())
    result = json.dumps(report, indent=2) + "\n"
    if sys.argv[1:] == ["--emit"]:
        print(result, end="")
    elif sys.argv[1:]:
        raise SystemExit("usage: replay.py [--emit]")
    else:
        assert (HERE / "certificate.json").read_text(encoding="utf-8") == result
        print(f"{report['gram_derivatives']} full Gram derivatives, {report['centered_moments']} beta moments, "
              f"{report['rational_center_pairs']} rational pairs and four primitive pencils verified")


if __name__ == "__main__":
    main()
