"""Rigorous comparisons of variable real caps. Python 3.10+, standard library."""

from functools import lru_cache
from math import isqrt, lcm

# r and certified D in thousandths, b in ten-thousandths, charges in thousandths.
TRIALS = [
    (1600, 1233, 1194, [
        1000, 1000, 1000, 837, 521, 434, 368, 325, 293, 270, 252, 239,
        228, 221, 216, 214, 213, 216, 222, 234, 251, 291, 306, 825]),
    (2110, 1505, 1546, [
        1000, 1000, 1000, 1000, 921, 597, 511, 442, 397, 363, 338, 319,
        305, 295, 288, 284, 284, 288, 297, 312, 337, 387, 463, 1000]),
    (3670, 2039, 2528, [
        1000, 1000, 1000, 1000, 1000, 1000, 1000, 1000, 954, 729, 663, 610,
        575, 550, 535, 527, 527, 536, 556, 596, 651, 912, 1000, 1000]),
]
S = 1 << 72
BASE = lcm(10000, 1536, 1792)


def up(a, b):
    return -((-a)//b)


def small_log(a, b):
    """Return outward integer bounds on S log(a/b) by 22 odd terms."""
    assert b <= a <= 2*b
    x, y = (a-b)*S//(a+b), up((a-b)*S, a+b)
    x2, y2 = x*x//S, up(y*y, S)
    total, hi = 0, 0
    for j in range(1, 45, 2):
        total += 2*x//j
        hi += up(2*y, j)
        x, y = x*x2//S, up(y*y2, S)
    return total, hi+up(18*S, 8*45*3**45)


LOG2 = small_log(2, 1)


def log_interval(a, b):
    assert a >= b > 0
    e = (a//b).bit_length()-1
    x, y = small_log(a, b << e)
    return x+e*LOG2[0], y+e*LOG2[1]


def interval_times(a, bounds):
    lo, hi = bounds
    return (a*lo, a*hi) if a >= 0 else (a*hi, a*lo)


def linear(coeff, pairs, den):
    lo = hi = 0
    for c, (l, h) in zip(coeff, pairs, strict=True):
        x, y = interval_times(c, (l, h))
        lo += x
        hi += y
    return lo//den, up(hi, den)


@lru_cache(maxsize=None)
def kernels(a, b):
    """Bounds on S J(a/BASE,b/BASE) and on S I(a/BASE,b/BASE)."""
    root = isqrt(a*b*S*S)
    delta = b-a
    if delta:
        low = (a+b)*S+2*root
        den = abs(delta)*S
        ell = (log_interval(low, den)[0], log_interval(low+2, den)[1])
    else:
        ell = (0, 0)
    assert 0 <= ell[0] <= ell[1]
    return (linear([2, delta], [(root, root+1), ell], BASE),
            linear([2*(a+b), -delta*delta], [(root, root+1), ell], 2*BASE**2))


def score(r, lower, b0, v, m):
    assert BASE % m == 0 and m % 24 == 0
    assert len(v) == 24 and all(0 <= t <= 1000 for t in v)
    b = b0*BASE//10000
    assert 11*BASE <= 100*b and 100*b <= 26*BASE
    coeff = [x-y for x, y in zip([0]+v, v+[0])]
    coeff[0] -= 1000
    nodes = [b+i*(BASE//24) for i in range(25)]
    terms = [(y, c) for y, c in zip(nodes, coeff) if c]
    nodes, coeff = zip(*terms)
    roots = [isqrt(y*BASE*S*S) for y in nodes]
    assert linear(coeff, [(u, u+1) for u in roots], BASE*1000)[0] >= 0

    def evaluate(x, which):
        return linear(coeff, [kernels(x, y)[which] for y in nodes], 1000)

    energy = linear(coeff, [evaluate(y, 1) for y in nodes], 1000)[1]
    positive = 2*evaluate(b, 1)[1]
    samples = [max(0, up(r*S, 1000)-2*evaluate(b+i*(BASE//m), 0)[0])
               for i in range(m+1)]
    trap = up(2*sum(samples)-samples[0]-samples[-1], 2*m)
    lm, ls = log_interval(m, 1)[1], log_interval(6*m, 1)[1]
    variation = sum(abs(c) for c in coeff)
    err = up(variation*(4*(9*S+ls)+11*S+2*lm), 1000*m*m)
    result = r*S//1000-energy-positive-trap-err
    assert m < 1536 or result*1000 > lower*S
    print(r, m, *(v*10**8//S for v in (energy, positive, trap, err, result)))


def main():
    print("1000r mesh   energy upper, positive upper, node trap upper, error upper, D lower")
    print("Last five columns in units of 1e-8, truncated for display.")
    for row in TRIALS:
        for m in (384, 768, 1536):
            score(*row, m)
        kernels.cache_clear()


if __name__ == "__main__":
    main()
