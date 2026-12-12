"""Unequal node charges for the short supports. Python 3.10+, standard library."""

from math import isqrt
from functools import lru_cache
from caps import BASE, S, kernels, up, linear, log_interval

# Total cells, active cells, floor for 1000 D, 10000 b, 1000 s,
# and first cells of the two densities, both in thousandths.
TRIALS = [
    (28, 16, 750, 1574, -423,
     [1000, 1000, 990, 349, 70],
     [1000, 1000, 1000, 1000, 1000, 1000, 1000, 1000,
      984, 816, 801, 808, 1000, 1000, 1000, 1000]),
    (24, 14, 765, 1572, -394,
     [1000, 1000, 833, 306, 13],
     [1000, 1000, 1000, 1000, 1000, 1000, 1000, 852,
      758, 748, 794, 1000, 1000, 1000]),
    (24, 15, 822, 1568, -313,
     [1000, 1000, 1000, 530, 315, 146],
     [1000, 1000, 1000, 1000, 1000, 1000, 887, 704,
      654, 627, 631, 660, 828, 1000, 1000]),
    (24, 16, 884, 1561, -245,
     [1000, 1000, 1000, 762, 437, 318, 219, 91],
     [1000, 1000, 1000, 1000, 1000, 1000, 729, 636,
      582, 552, 541, 549, 583, 655, 1000, 1000]),
]


@lru_cache(maxsize=None)
def fg(a):
    """S times f(a/BASE), g(a/BASE), with outward rounding."""
    if not a:
        return (0, 0), (0, 0)
    lo, hi = log_interval(BASE, abs(a))
    return (linear([a], [(S+lo, S+hi)], BASE),
            linear([a*a], [(3*S+2*lo, 3*S+2*hi)], 4*BASE**2))


def support(q, t, lower, b0, s, first, second, subdivisions):
    m = q*subdivisions
    assert BASE % m == 0 and BASE % 10000 == 0
    b = b0*BASE//10000
    assert 11*BASE <= 100*b <= 26*BASE
    assert len(first) <= t == len(second)
    a = first+[0]*(t-len(first))+[1000]*(q-t)
    d = second+[0]*(q-t)
    assert all(0 <= x <= 1000 for x in a+d)
    assert sum(a) == sum(d)
    w = [x+y for x, y in zip(a, d)]
    z = [x-y for x, y in zip(a, d)]
    c = [x-y for x, y in zip([0]+w, w+[0])]
    c[0] -= 2000
    diff = [x-y for x, y in zip(z+[0], [0]+z)]
    nodes = [i*(BASE//q) for i in range(q+1)]
    roots = [isqrt((b+x)*BASE*S*S) for x in nodes]
    assert linear(c, [(u, u+1) for u in roots], 2000*BASE)[0] >= 0

    def uv(x, which):
        return linear(c, [kernels(b+x, b+y)[which] for y in nodes], 2000)

    def vd(x, which):
        return linear(diff, [fg(x-y)[which] for y in nodes], 1000)

    energy = linear(c, [uv(y, 1) for y in nodes], 2000)[1]
    positive = 2*uv(0, 1)[1]
    signed = -linear(diff, [vd(y, 1) for y in nodes], 4000)[0]
    assert signed > 0
    prefix, suffix = [], []
    for j in range(m+1):
        x = j*(BASE//m)
        u = uv(x, 0)[0]
        lo, hi = vd(x, 0)
        left = up((1055+s)*S, 1000)-u-lo//2
        right = up((1055-s)*S, 1000)-u+up(hi, 2)
        if j <= t*subdivisions:
            prefix.append(max(0, left)+max(0, right))
        if j >= t*subdivisions:
            suffix.append(left)

    def trap(values):
        return up(2*sum(values)-values[0]-values[-1], 2*m)

    penalty = trap(prefix)+trap(suffix)
    lm, ls = log_interval(m, 1)[1], log_interval(6*m, 1)[1]
    err = up(sum(map(abs, c))*(4*(9*S+ls)+11*S+2*lm), 2000*m*m)
    err += up(sum(map(abs, diff))*9*(S+lm), 4000*m*m)
    result = 2110*t*S//(q*1000)-energy-positive-signed-penalty-err
    assert subdivisions < 64 or result*1000 > lower*S
    print(f"{t}/{q}", m, *(x*10**8//S for x in
                            (energy, positive, signed, penalty, err, result)))


if __name__ == "__main__":
    print("support mesh energy, positive, signed/4, node trap, error (upper), D lower")
    print("Last six columns in units of 1e-8, truncated for display.")
    for trial in TRIALS:
        for scale in (16, 32, 64):
            support(*trial, scale)
        kernels.cache_clear()
        fg.cache_clear()
