"""Exact checks of the constants in covering.md. Run with assertions enabled."""

from fractions import Fraction as Q
from math import factorial


def log_lower(x, terms):
    """Positive truncation for x > 1."""
    assert x > 1
    v = (x - 1) / (x + 1)
    return 2 * sum(v ** (2*j + 1) / (2*j + 1) for j in range(terms))


def landau_constant():
    gamma_bound = 8 * sum(
        Q((-16)**k, factorial(k) * (4*k + 1)) for k in range(49)
    ) + Q(1, 8 * 2**16)
    pi_lower = 4 * (4 * (Q(1, 5) - Q(1, 3 * 5**3)) - Q(1, 239))
    assert gamma_bound < Q(363, 100)
    assert pi_lower > Q(157, 50)
    c = Q(89, 20)
    assert Q(363, 100)**4 / (4 * Q(157, 50)**2) < c
    return c


def verify():
    c = landau_constant()
    r = Q(1, 51**2)
    q = (1 + r) / (1 - r)
    k = Q(9, 2)
    assert q - 1 == Q(1, 1300)
    assert max(c + q - 1, c * q) < k
    e_high = sum(Q(1, factorial(j)) for j in range(5)) + Q(6, 5 * factorial(5))
    assert e_high < Q(11, 4) and Q(11, 4)**4 / Q(5, 4) < 51
    assert 1 + c / Q(15, 4) < Q(11, 5)
    assert Q(11, 5) < sum(Q(4, 5)**j / factorial(j) for j in range(4))

    a_min, b_min = Q(17, 10), Q(4, 25)
    root_lower = Q(106, 25)
    assert root_lower**2 < 18
    assert log_lower(51 / (2 * k), 4) > a_min
    assert log_lower(root_lower * Q(5, 4) / k, 1) > b_min
    assert log_lower(6 / k, 1) > b_min
    gap = Q(1, 8)
    assert a_min > gap
    det_lower = (a_min - gap) * (b_min - gap) - Q(1, 5)**2
    assert det_lower == Q(121, 8000) > 0
    print("Universal determinant lower bound after subtracting", gap, "I exceeds", det_lower)
    print("H  R0_upper  R1_upper  exp(C0)_lower  exp(C1)_lower")
    for h in (Q(0), Q(1), Q(3), Q(10**7)):
        m = h.numerator + h.denominator
        r0 = k / (51 * (h + 1))
        r1 = k * (h + 1) / (h + 2)
        ea = 1 / (2 * r0)
        eb = max(root_lower, m) / r1
        assert log_lower(ea, 4) > a_min and log_lower(eb, 1) > b_min
        if h == 1:
            assert r1 == 3
        print(h, r0, r1, ea, eb)


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions for this check.")
    verify()
