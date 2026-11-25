"""Exact sign and finite orbit checks for the degree-4, 20, and 100 centers."""
from fractions import Fraction as Q
from math import factorial, isqrt


def quartic_sign(a, b):
    return (((a - 9 * b) * a + 26 * b**2) * a - 24 * b**3) * a + b**4


def quintuple(a, b):
    c = a - 2 * b
    return c**5 - 5 * c**3 * b**2 + 5 * c * b**4 + 2 * b**5, b**5


def orbit_sign(r, a, b):
    for _ in range(r - 1):
        a, b = quintuple(a, b)
    return quartic_sign(a, b)


def isolate(r, scale=4096):
    # The known degree equals the number of disjoint sign-changing boxes.
    changes = []
    old = orbit_sign(r, 0, scale)
    for i in range(1, 4 * scale + 1):
        new = orbit_sign(r, i, scale)
        assert old and new
        if (old > 0) != (new > 0):
            changes.append((Q(i - 1, scale), Q(i, scale)))
        old = new
    assert len(changes) == 4 * 5**(r - 1)
    return changes


def sqrt_upper(value, scale=2**30):
    floor = isqrt((value.numerator * scale**2) // value.denominator)
    return Q(floor + 1, scale)


def exp24T_lower(lo, hi):
    # exp(24 T) grows on [0,2] and decreases on [2,4].
    x = Q(1715728, 10**7)
    assert (3 - x)**2 > 8
    if lo >= 2:
        return hi**19 / (hi - 1)**24
    assert hi <= 2
    root = sqrt_upper(1 - lo / 2)
    v = max(Q(0), (1 - root) / (1 + root))
    return 8**19 * x**24 * (1 + v)**10 / (1 - x * v)**48


def check_orbit(r):
    boxes = isolate(r)
    denominator = 2**40
    product = 1
    for lo, hi in boxes:
        val = exp24T_lower(lo, hi)
        lower = (denominator * val.numerator) // val.denominator
        assert lower > 0
        product *= lower
    # Mean T >= log(101/100) > 1/200.
    d = len(boxes)
    assert product * 100**(24*d) > denominator**d * 101**(24*d)
    return d


def main():
    lam = Q(19, 24)
    assert Q(583, 100)**19 < Q(101, 25)**24
    assert (3 - Q(17, 100))**2 > 8
    assert 8**19 * (Q(343, 2000) * (1 + Q(3, 25) + Q(3, 25)**2/2))**24 > 1
    assert (3 - Q(343, 2000))**2 > 8
    upper_pi, lower_pi = Q(22, 7), Q(157, 50)
    assert sum(Q(33, 40)**j/factorial(j) for j in range(6)) > 1 + 4/lower_pi
    assert 1 - Q(1, 9) + Q(1, 25) - Q(1, 49) > Q(9, 10)
    haar = (-Q(3, 50) + 2*lam*Q(9, 10)/upper_pi
            + Q(227, 2400)*(1 - 2/lower_pi) - Q(33, 80))
    assert haar == Q(21067, 1381600)
    assert sum(Q(11, 10)**j/factorial(j) for j in range(6)) > 3
    assert haar - Q(4*5, 2*8*125) > Q(1, 200)
    for a, b in ((43,44), (1790,1791), (3330,3340), (3820,3830)):
        assert quartic_sign(a,1000) * quartic_sign(b,1000) < 0
    def u(v):
        return 8 * v / (1 + v)**2
    assert Q(44,1000) < u(Q(1,175))
    assert u(Q(1,2)) < Q(1790,1000) < Q(1791,1000) < u(Q(13,25))
    assert Q(17,100)**24 * 175**19 > 10**24
    assert (Q(17,100)*Q(3,2)**2/(1-Q(17,200))**2)**24 * Q(25,13)**19 > Q(3,4)**24
    print("Haar lower bound", haar, "> 0.015")
    for r in (1, 2, 3):
        print("r", r, "degree", check_orbit(r), "mean > log(101/100)")
    print("all r >= 4: discrepancy and Haar imply mean > 1/200")
    for degree, excluded in ((1001, 3), (100001, 5)):
        assert (25*(degree - 2))**38 > 6**48 * 51**(24*excluded)
        print("one-place unit degree", degree, "conditional relative degree >=", excluded + 1)


if __name__ == "__main__":
    main()
