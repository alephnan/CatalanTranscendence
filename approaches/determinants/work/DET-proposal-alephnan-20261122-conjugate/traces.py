"""Uniform test over real reflections h/a-G with a bounded trace denominator."""

from fractions import Fraction

from intervals import absolute, dyadic_center, translate


def farey_gap(left, right, unit, limit):
    """True only if [left/unit,right/unit] lies strictly between Farey neighbours."""
    center = Fraction(left + right, 2 * unit)
    if center.denominator <= limit:
        return False
    n, d = center.as_integer_ratio()
    h0, k0, h1, k1 = 0, 1, 1, 0
    while d:
        quotient, remainder = divmod(n, d)
        k2 = k0 + quotient * k1
        if k2 > limit:
            break
        h0, k0, h1, k1 = h1, k1, h0 + quotient * h1, k2
        n, d = d, remainder
    t = (limit - k0) // k1
    h2, k2 = h0 + t * h1, k0 + t * k1
    if h1 * k2 > h2 * k1:
        h1, k1, h2, k2 = h2, k2, h1, k1
    if (
        h2 * k1 - h1 * k2 != 1
        or k1 + k2 <= limit
        or not (0 < k1 <= limit and 0 < k2 <= limit)
    ):
        raise ArithmeticError("invalid Farey neighbours")
    return h1 * unit < left * k1 and right * k2 < h2 * unit


def scaled_horner(coefficients, left, right, denominator_bits):
    """Interval coefficients and a nonnegative interval argument [left,right]/2^b."""
    if left < 0 or right < left:
        raise ValueError("nonnegative interval required")
    lo, hi = coefficients[-1]
    for lower, upper in reversed(coefficients[:-1]):
        lo = lower + ((lo * (right if lo < 0 else left)) >> denominator_bits)
        hi = upper - ((-hi * (right if hi > 0 else left)) >> denominator_bits)
    return lo, hi


def bounded_traces(
    coeffs, abs_value, radius_exponent, proximity_exponent, limit_bits, weight_bits=0
):
    """Certify 2^(weight_bits*m)|P(G) P(h/a-G)|>1 over a trace denominator box."""
    s = 2 * limit_bits + 128
    den = 1 << s
    v = dyadic_center(s)
    shifted = translate(coeffs, v, s)
    degree = len(coeffs) - 1
    limit = 1 << limit_bits
    lam, _, val_exp = abs_value
    val_exp += degree * weight_bits
    if (
        lam <= 0
        or proximity_exponent <= radius_exponent + 1
        or s <= radius_exponent + 2
    ):
        raise ValueError("inadequate exterior separation")
    # Outside |t-2v/den|<2^(1-e), distance from t-G to each root is
    # >=2^-e - 2/den > 2^-proximity_exponent.
    stats = {
        "denominator_bits": limit_bits,
        "weight_bits": weight_bits,
        "center_bits": s,
        "annuli": 0,
        "value_leaves": 0,
        "farey_leaves": 0,
        "splits": 0,
        "max_depth": 0,
    }
    for j in range(radius_exponent - 1, s - 1):
        power = s - j
        outer = 1 << power
        if farey_gap(2 * v - outer, 2 * v + outer, den, limit):
            stats["central_radius_exponent"] = j
            stats["central_reason"] = "Farey gap"
            return stats
        if weight_bits and j % 8 == 0:
            # For the central interval use |Z|<=outer+1. After the last root
            # has been passed the triangle bound can certify the entire core.
            tail = 0
            for coeff in reversed(shifted[1:]):
                tail = tail * (outer + 1) + abs(coeff)
            lower = abs(shifted[0]) - tail * (outer + 1)
            if lower > 0 and lower * lam > 1 << (s * degree - val_exp):
                stats["central_radius_exponent"] = j
                stats["central_reason"] = "constant term"
                return stats
        for sign in (1, -1):
            stats["annuli"] += 1
            raw = [
                (-x if sign < 0 and i % 2 else x) << (power * i)
                for i, x in enumerate(shifted)
            ]
            keep = 2 * limit_bits + 2 * degree + 96
            scale = max(0, max(abs(x).bit_length() for x in raw) - keep)
            interval_coeffs = [(x >> scale, -((-x) >> scale)) for x in raw]
            exponent = scale - s * degree + val_exp
            stack = [(outer // 2, outer, 0)]
            while stack:
                lo, hi, depth = stack.pop()
                stats["max_depth"] = max(stats["max_depth"], depth)
                if sign > 0:
                    left, right = 2 * v + lo, 2 * v + hi
                    arg_lo, arg_hi = lo - 1, hi
                else:
                    left, right = 2 * v - hi, 2 * v - lo
                    arg_lo, arg_hi = lo, hi + 1
                bounds = scaled_horner(interval_coeffs, arg_lo, arg_hi, power)
                low_product = absolute(bounds)[0] * lam
                if low_product and (
                    (low_product << exponent) > 1
                    if exponent >= 0
                    else low_product > 1 << (-exponent)
                ):
                    stats["value_leaves"] += 1
                    continue
                if farey_gap(left, right, den, limit):
                    stats["farey_leaves"] += 1
                    continue
                mid = (lo + hi) // 2
                if mid == lo:
                    raise ArithmeticError(
                        f"unresolved closed trace cell at j={j}, depth={depth}"
                    )
                stats["splits"] += 1
                stack.extend([(lo, mid, depth + 1), (mid, hi, depth + 1)])
    raise ArithmeticError("central trace cell unresolved")
