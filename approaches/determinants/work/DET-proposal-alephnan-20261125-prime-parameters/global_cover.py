"""Certify the continuous mixed-shape obstruction on a rational box cover."""
from collections import Counter
from functools import lru_cache
from hashlib import sha256

from replay import Interval, Q, arck, check, log, pole_curves, weighted_lower


X = (Q(1, 16), Q(1))
Y = (Q(9, 10), Q(99, 100))
S = (Q(1, 64), Q(511, 512))
TARGET = Q(1, 2)


def sector_coefficients():
    """Every coefficient multiplies a nonnegative monomial in the shape."""
    cap = lambda interval: log((interval[1]-interval[0])/4)
    flip = lambda interval: (1-interval[1], 1-interval[0])
    mean = lambda interval: sum(interval)/2
    kx, ky = arck(X), arck(Y)
    half_log2 = Q(1, 2)*log(2)
    vals = (cap(X)+half_log2, cap(Y)+half_log2, cap(S), log(kx),
            log(arck((1+X[0], 1+X[1]))), log(ky), log(arck(flip(Y))),
            log(arck(S)), log(arck(flip(S))), log(kx+ky),
            -log(1+mean(X)*mean(S)), -log(1-mean(Y)*mean(S)))
    denominator = 2**32
    return tuple(Q((c.lo * denominator).__floor__(), denominator) for c in vals)


C = sector_coefficients()
CURVATURE = max(0, C[0]+C[1]-2*C[3]-C[9])


@lru_cache(None)
def trial_at(b, q, h, g):
    d = 1-g
    monomials = (d*d, g*g, 1, d*(b+q+2*g), d*h, g*(1+b+q), g*h,
                 b, q, d*g, d, g)
    return sum(a*b for a, b in zip(C, monomials))


def trial_lower(b, q, h, g):
    # At each allowed g both column weight coefficients are nonpositive.
    # The minimum in h is attained at an endpoint. Interpolate in g, retaining
    # the signed quadratic remainder uniformly for both h endpoint polynomials.
    candidate = min(trial_at(b.hi, q.hi, endpoint, fraction)
                    for endpoint in (h.lo, h.hi) for fraction in (g.lo, g.hi))
    return candidate - CURVATURE*(g.hi-g.lo)**2/4


@lru_cache(None)
def pole_minorant(b, q, h, g_lo, g_hi):
    profiles, _ = pole_curves(1, b, q, g_lo, h, support_g=g_hi)
    return sum(part.area() for part in profiles)


def lower_bound(region):
    b, q, h, g = region
    pole = pole_minorant(b.lo, q.lo, h.lo, g.lo, g.hi)
    height = weighted_lower(1, b, q, g, h).lo
    return 2*pole + height + trial_lower(*region)


def segment(point, axis, interval):
    return point[:axis] + (interval,) + point[axis+1:]


def run():
    zero = Q(0)
    condition = (Interval(zero, Q(20)),)*3 + (Interval(zero, Q(1, 2)),)
    stack = [condition]
    counts = Counter()
    minimum = None
    max_depth = 0
    digest = sha256()
    while stack:
        region = stack.pop()
        if sum(item.lo for item in region[:3]) >= 20:
            counts["exterior"] += 1
            continue
        bound = lower_bound(region)
        if bound > TARGET:
            counts["certified"] += 1
            minimum = bound if minimum is None else min(minimum, bound)
            digest.update((",".join(f"{t.lo}:{t.hi}" for t in region) + "\n").encode())
            continue
        counts["splits"] += 1
        axis = max(range(4), key=lambda i: (region[i].hi-region[i].lo)*(4 if i == 3 else 1))
        a, b = region[axis].lo, region[axis].hi
        check(b-a > Q(1, 2**16), "unresolved compact parameter cell")
        mid = (a+b)/2
        max_depth = max(max_depth, mid.denominator.bit_length()-1)
        stack.append(segment(region, axis, Interval(mid, b)))
        stack.append(segment(region, axis, Interval(a, mid)))
    check(counts["certified"] + counts["exterior"] == counts["splits"] + 1,
          "incomplete binary partition")
    check(minimum is not None and minimum > Q("0.500045"),
          "direct leaves fall short of the reported strict lower bound")
    print("continuous shape box leaves:", counts["certified"])
    print("exterior leaves settled analytically:", counts["exterior"])
    print("rational bisections:", counts["splits"])
    print("largest dyadic endpoint denominator: 2^" + str(max_depth))
    print("smallest checked lower bound, rounded down to 1e-6:",
          f"{(minimum*10**6).__floor__()}/1000000")
    print("smallest checked lower bound, exact:", minimum)
    print("ordered certified-box SHA256:", digest.hexdigest())


if __name__ == "__main__":
    run()
