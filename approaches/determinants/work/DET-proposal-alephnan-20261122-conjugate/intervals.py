"""Outward dyadic arithmetic for the Catalan enclosure and its polynomial images."""


def ceil_div(x, y):
    return -((-x) // y)


def catalan_ball(bits):
    """Return integers l,u with l/2^bits <= G <= u/2^bits, using ENC-0001."""
    if bits < 1:
        raise ValueError("positive precision required")
    unit = 1 << bits
    jl = ju = il = iu = unit  # J_0, I_0
    lower = upper = 0
    for n in range(bits):
        lower += il >> (n + 1)
        upper += -((-iu) >> (n + 1))
        k = 2 * (n + 1)
        d = k + 1
        il = (k * (d * il + jl)) // (d * d)
        iu = ceil_div(k * (d * iu + ju), d * d)
        jl = k * jl // d
        ju = ceil_div(k * ju, d)
    # Remaining positive sum is at most 2^-bits since I_n <= 1.
    return lower, upper + 1


def multiply(left, right, bits):
    a, b = left
    c, d = right
    products = (a * c, a * d, b * c, b * d)
    return min(products) >> bits, -((-max(products)) >> bits)


def evaluate(coeffs, argument, bits):
    low = high = coeffs[-1] << bits
    for coeff in reversed(coeffs[:-1]):
        low, high = multiply((low, high), argument, bits)
        low += coeff << bits
        high += coeff << bits
    return low, high


def absolute(ball):
    a, b = ball
    if a <= 0 <= b:
        return 0, max(-a, b)
    return min(abs(a), abs(b)), max(abs(a), abs(b))


def compact(ball, bits, digits=48):
    """Outward endpoints [lo,hi]*2^exponent with short integer significands."""
    a, b = ball
    shift = max(0, max(abs(a), abs(b)).bit_length() - digits)
    return [a >> shift, ceil_div(b, 1 << shift), shift - bits]


def dyadic_center(bits):
    """The exact lower dyadic endpoint floor(2^bits G)/2^bits."""
    guard = 32
    lower, upper = catalan_ball(bits + guard)
    if (lower >> guard) != (upper >> guard):
        raise ArithmeticError("center needs more guard bits")
    return lower >> guard


def translate(coeffs, center, bits):
    """Coefficients of 2^(bits*m) P((center+Z)/2^bits)."""
    degree = len(coeffs) - 1
    shifted = [coeffs[-1]]
    for k in range(degree - 1, -1, -1):
        shifted = [
            center * value + prev
            for value, prev in zip(
                shifted + [0], [coeffs[k] << (bits * (degree - k))] + shifted
            )
        ]
    return shifted


def root_radius(shifted, bits):
    """All roots lie within 2^-e of G, from domination on a circle about a dyadic center."""

    def dominates(e):
        r = (1 << (bits - e)) - 1  # allow for the displacement of the center from G
        total = 0
        for coeff in reversed(shifted[:-1]):
            total = total * r + abs(coeff)
        return total < abs(shifted[-1]) * r ** (len(shifted) - 1)

    if not dominates(0):
        raise ValueError("no unit disk certificate")
    low, high = 0, bits
    while high - low > 1:
        mid = (low + high) // 2
        if dominates(mid):
            low = mid
        else:
            high = mid
    return low
