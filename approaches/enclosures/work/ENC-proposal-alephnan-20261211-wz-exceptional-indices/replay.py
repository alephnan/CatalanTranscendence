"""Exact rate and common-prime interval checks for the WZ two-hit obstruction."""

from fractions import Fraction
from itertools import product

F = Fraction
SLOPE = F(5, 7)
CAP = F(3849, 250)
P_MIN = F(1, 4)
Z_MAX = 37


def log_series(x):
    """Enclose log(x) for 1 <= x <= 2 by a positive atanh series."""
    assert 1 <= x <= 2
    z = (x - 1) / (x + 1)
    value = sum((2 * z**j / j for j in range(1, 48, 2)), F(0))
    tail = 2 * z**49 / (49 * (1 - z * z))
    return value, value + tail


def log_bounds(integer):
    power = integer.bit_length() - 1
    low, high = log_series(F(integer, 1 << power))
    log2_low, log2_high = log_series(F(2))
    return low + power * log2_low, high + power * log2_high


def linear_log(terms, constant=0):
    low = high = F(constant)
    for coefficient, integer in terms:
        left, right = log_bounds(integer)
        low += coefficient * (left if coefficient > 0 else right)
        high += coefficient * (right if coefficient > 0 else left)
    return low, high


def check_rates():
    # H=(19 log 19 - 5 log 5 - 14 log 7)/7 and A=2H-2 log 2.
    entropy_terms = [(F(19, 7), 19), (-F(5, 7), 5), (-2, 7)]
    error_terms = [(2 * weight, integer) for weight, integer in entropy_terms]
    a_low, a_high = linear_log(error_terms + [(-2, 2)])
    k_low, k_high = linear_log(error_terms + [(6, 2)])
    h_low, h_high = linear_log(
        [(-weight, integer) for weight, integer in error_terms] + [(-4, 2)],
        4 * SLOPE + 8,
    )
    log2_low, log2_high = log_bounds(2)
    c_low, c_high = log_bounds(4_844_179)
    assert F("4.5149653403") < a_low < a_high < F("4.5149653404")
    assert F("2.1832944334") < h_low < h_high < F("2.1832944335")
    assert F("10.0601427848") < k_low < k_high < F("10.0601427849")
    assert F("15.3932883359") < c_low < c_high < F("15.3932883360")
    assert c_high < 3 * a_low + 8 * log2_low / 3
    assert 3 * a_high + 8 * log2_high / 3 < CAP
    numerator = 19**342
    denominator = 5**90 * 7**252 * 2**70
    scaled = 4_844_179**21 * denominator
    assert scaled < numerator < 4_844_180**21 * denominator
    rounding_gap = F(numerator - scaled, 21 * numerator)
    assert rounding_gap > F(16, 10**8) > F(8, 6*(10_000_000+1))
    assert CAP - 5 * h_low < F("4.480") and CAP - h_low < F("13.214")
    assert 6 * F("10.060") / CAP - 1 > F("2.92")
    assert F("13.214") / (F("10.060") - F("4.480")) < F("2.37")
    assert (5 * F("10.060") - F("13.214")) / F("4.480") > F("8.25")
    carry_low, _ = linear_log(entropy_terms + [(2, 2)])
    room_high = c_high - 6 * h_low
    assert room_high < F("2.293522")
    assert 6 * carry_low - room_high > F("23.72802353")
    assert 1 - room_high / (6 * carry_low) > F("0.91186")

    # At two distinct slopes, A(2)=10 log 2 while the second rate is 2A(5/7).
    assert 0 < 2 * a_low - 10 * log2_high
    assert 2 * a_high - 10 * log2_low < F("2.100") < 8 * log2_low
    # A model at m/n=10: individual floors and the two *original* hit budgets.
    model = [F(11, 5), F(13), F(221, 5), F(219, 2)]
    rows = [1, 5, 10, 50]
    assert all(height >= row * h_high for row, height in zip(rows, model))
    assert model[0] + model[1] < c_low and model[2] + model[3] < 10 * c_low
    for i, row in enumerate(rows):
        for j in range(i + 1, len(rows)):
            if (i, j) == (1, 2):
                assert model[i] + model[j] > row * k_high + F("6.656")
            else:
                assert max(model[i], model[j]) > row * k_high
    # Distinct rows in a hypothetical exact 5-chain can tolerate any possible gcd.
    assert h_high < F(5, 2) and 15 < c_low and F(25, 2) > k_high
    assert a_high < 8 * F(2, 3) * log2_low + F(1312, 1365)
    print("Certified rates: 4.5149653403 < A < 4.5149653404;"
          " 2.1832944334 < h < 2.1832944335")
    print("Original cutoff: 15.3932883359 < log(4844179) < 15.3932883360;"
          " both symmetric thresholds < 15.396")
    print("A valid fixed symmetric bidegree for the integer test: d=10000000")


def protected_cells():
    """Open intervals in z=row/p on which the floor pair is fixed."""
    cells = []
    for i in range(75):
        for j in range(28):
            a = max(F(i, 2), F(7 * (2*j - 1), 10), F(7, 38))
            b = min(F(i + 1, 2), F(7 * (2*j + 1), 10),
                    F(7 * (2*i + 2*j + 1), 38), F(Z_MAX))
            if a < b:
                cells.append((a, b))
    cells.sort()
    assert len(cells) == 94
    assert all(b <= c for (_, b), (c, _) in zip(cells, cells[1:]))
    return cells


def common_mass(cells, left, right):
    """Twice the total certified common length in y=p/n for a ratio box."""
    first = [(5/b, 5/a) for a, b in cells]
    second = [(right/b, left/a) for a, b in cells]
    intervals = []
    for (lo1, hi1), (lo2, hi2) in product(first, second):
        lo = max(P_MIN, lo1, lo2)
        hi = min(hi1, hi2)
        if lo < hi:
            intervals.append((lo, hi))
    intervals.sort()
    assert all(b <= c for (_, b), (c, _) in zip(intervals, intervals[1:]))
    return 2 * sum((hi - lo for lo, hi in intervals), F(0))


def is_protected(z):
    def frac(value):
        return value - value.numerator // value.denominator
    return z > F(7, 38) and frac(2*z) + frac(SLOPE*z + F(1, 2)) < 1


def prime_axis_intervals(scales, low):
    """Partition the prime axis at every relevant floor jump for each scale."""
    upper = (2 * SLOPE + 4) * min(scales)
    cuts = {low, upper}
    for scale in scales:
        for coefficient, offset in [(2, F(0)), (SLOPE, F(1, 2)),
                                    (2 + SLOPE, F(1, 2))]:
            for j in range(1, int(coefficient*scale/low + offset) + 1):
                y = coefficient * F(scale) / (j - offset)
                if low < y < upper:
                    cuts.add(y)
    cuts = sorted(cuts)
    protected = []
    for a, b in zip(cuts, cuts[1:]):
        z = 2 / (a + b)
        if all(is_protected(scale*z) for scale in scales):
            if protected and protected[-1][1] == a:
                a, _ = protected.pop()
            protected.append((a, b))
    return protected


def check_concave_bounds():
    """Second certificate using p/(5n); pooled widths are concave in m/(5n)."""
    bands = prime_axis_intervals([1], F(1, 25))
    assert len(bands) == 63
    ends = [F(33, 20), F(9, 5), F(181, 100), F(183, 100)]
    floors = []
    for left, right in zip(ends, ends[1:]):
        at_left = at_right = F(0)
        for (a, b), (c, d) in product(bands, repeat=2):
            lo_width = min(b, left*d) - max(a, left*c)
            hi_width = min(b, right*d) - max(a, right*c)
            if min(lo_width, hi_width) >= 0:
                at_left += 2 * lo_width
                at_right += 2 * hi_width
        for lam, mass in [(left, at_left), (right, at_right)]:
            h_low, k_low = F("2.18329"), F("10.06014")
            required = (CAP-h_low)/5 + (CAP-5*h_low)*lam - k_low
            floors.append((mass-required) * 100_000 // 1)
    assert floors == [99543, 994, 20887, 12080, 11511, 795]
    print("Separate three-block certificate: endpoint surpluses per 5n "
          "in units of 1e-5 (rounded down):", *floors)


def check_geometry():
    cells = protected_cells()
    margins = []
    for i in range(825, 915):
        left, right = F(i, 100), F(i+1, 100)
        mass = common_mass(cells, left, right)
        margin = mass + F("50.300") - F("13.214") - F("4.480") * right
        assert margin > F("0.00652")
        margins.append((margin, i, mass))
    worst, box, mass = min(margins)
    assert box == 914
    assert worst == F(10986044677742442293641820226931250592397273080077,
                      1683186918039120616116696772959519719183160685620000)
    print("94 protected cells; 90 ratio boxes; minimum in [9.14, 9.15]")
    print(f"Exact minimum surplus: {worst}")

    # Standalone ratio-three comparison from no-carry intervals in z=n/p.
    intervals = [(F(1, 2), F(21, 38)), (F(7, 10), F(91, 114)),
                 (F(5, 6), F(35, 38))]
    widths = [2 * (1/a - 1/b) for a, b in intervals]
    assert widths == [F(8, 21), F(32, 91), F(8, 35)]
    for a, b in intervals:
        for s in (1, 3):
            for coefficient, offset in [(2, F(0)), (SLOPE, F(1, 2)),
                                        (2 + SLOPE, F(1, 2))]:
                lo, hi = s*coefficient*a + offset, s*coefficient*b + offset
                assert lo.numerator // lo.denominator + 1 >= hi
            assert is_protected(s * (a + b) / 2)
    assert sum(widths) == F(1312, 1365)
    intervals = prime_axis_intervals([5, 10], P_MIN)
    through_ten = 2 * sum((b - a for a, b in intervals), F(0))
    assert F("6.15560") < through_ten < F("6.15561")
    assert through_ten + 2*P_MIN < F("6.656")
    print("Ratio 3 common-square lower rate: 1312/1365")
    print("Ratio 10 protected common-square rate < 6.656; rate models pass")


if __name__ == "__main__":
    check_rates()
    check_geometry()
    check_concave_bounds()
