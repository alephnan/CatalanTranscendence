"""Rational proof of the logarithmic-potential bounds in real.md."""

from collections import Counter
from fractions import Fraction as Q
from functools import lru_cache
from pathlib import Path

S = 6_000_000
A = 1 << 70
H = Q(11285, 1000)
RIGHT = 256*S


def atanh2(n, d):
    """A times 2 atanh(n/d), rounded down term by term."""
    assert 0 <= 3*n <= d
    z = n*A//d
    zsum = 0
    for j in range(28):
        zsum += z//(2*j+1)
        z = z*(n*n)//(d*d)
    return 2*zsum


LOG2 = atanh2(1, 3)


def integer_log(k):
    assert 0 < k < 1 << 32
    e = k.bit_length()-1
    return e*LOG2 + atanh2(k-2**e, k+2**e)


LOGS = integer_log(S)


@lru_cache(maxsize=20000)
def logarithm(k):
    return integer_log(k)-LOGS if k else 0


def trial():
    src = Path(__file__).with_name("density.txt").read_text()
    pieces = [tuple(map(int, row.split())) for row in src.splitlines()]
    assert len(pieces) == 96
    assert all(l < r and w > 0 for l, r, w in pieces)
    assert all(r <= a for (_, r, _), (a, _, _) in zip(pieces, pieces[1:]))
    assert all(-31*S//6 < l < r < -22*S//6 or 0 < l < r < RIGHT
               for l, r, _ in pieces)
    mass = sum((r-l)*w for l, r, w in pieces)
    assert all(2*S*w < mass for _, _, w in pieces)
    jumps = Counter()
    for l, r, w in pieces:
        jumps[l] += w
        jumps[r] -= w
    return pieces, mass, jumps


def check():
    pieces, mass, jumps = trial()
    total = sum(map(abs, jumps.values()))
    assert 20000*total**2*RIGHT**2 * 10**8 * 2 < A*mass**2
    square = sum(u*v*(x-y)**2*logarithm(abs(x-y))
                 for x, u in jumps.items() for y, v in jumps.items())
    energy = -Q(3, 2)-Q(square, 2*mass**2*A)
    assert energy-Q(1, 10**8) >= Q(154435, 100000)

    # Units of the potential are 1/(A*S*mass).
    coefficients = Counter({x: 2*S*w for x, w in jumps.items()})
    for i in (19, 22, 7):
        coefficients[-i*S//6] += mass
    for i in (0, 31, 34):
        coefficients[-i*S//6] -= mass
    s = 17*S//6
    unit = A*S*mass
    base = s*mass*logarithm(s) - 2*unit
    assert (20000 * (sum(map(abs, coefficients.values()))*300*S+s*mass)
            * 10**8 < unit)

    @lru_cache(maxsize=5000)
    def value(x):
        z = sum(c*(x-y)*logarithm(abs(x-y)) for y, c in coefficients.items())
        return Q(base+z, unit)-(H if x < 0 else 0)

    error = Q(1, 2000)
    rounding = Q(1, 10**8)
    lower, upper, bad = Q(-3714, 1000), Q(-37085, 10000), Q(-45, 10)
    left, middle, right = -31*S//6, -22*S//6, -7*S//6
    cuts = sorted({z for z in coefficients if z >= left} | {RIGHT})
    assert cuts[0] == left and cuts[-1] == RIGHT
    stack = [(l, r) for l, r in zip(cuts, cuts[1:]) if r <= right or l >= 0]
    count = 0
    vmax, vmin, worst = -100, 100, -100
    while stack:
        l, r = stack.pop()
        width = r-l
        assert width > 0
        bound = 0
        for y, c in coefficients.items():
            dist = max(l-y, y-r)
            assert dist >= 0
            # Eight times an upper bound for the chord error.
            z = 4*width
            if dist:
                z = min(z, (width**2+dist-1)//dist)
            bound += abs(c)*z
        if bound*error.denominator > 8*S*mass*error.numerator:
            mid = (l+r)//2
            assert l < mid < r
            stack.extend([(l, mid), (mid, r)])
            continue
        count += 1
        high = max(value(l), value(r)) + error + rounding
        vmax = max(vmax, high)
        if middle <= l < r <= right:
            worst = max(worst, high)
        if any(a <= l < r <= b for a, b, _ in pieces):
            vmin = min(vmin, min(value(l), value(r))-error-rounding)
    assert right < 0 and middle < right
    assert high_at_infinity()
    assert vmax <= upper and vmin >= lower and worst <= bad
    arch = Q(3, 2) + upper - Q(154435, 100000)
    print(f"Real certificate: {count} segments, {len(pieces)} density pieces")
    print("  max <= -3.7085, min on support >= -3.714, max on bad set <= -4.5")
    print("  energy >= 1.54435, archimedean charge <=", arch)
    return arch


def high_at_infinity():
    assert max(r for l, r, w in trial()[0]) <= 51*S
    assert RIGHT == 256*S
    return (-Q(17, 6) + Q(31**2+34**2, 72*256)
            + Q(2*256, 256-51)) < 0


if __name__ == "__main__":
    check()
