"""Exact length-by-length minimization at a real number in (0,1)."""
from bisect import bisect_right
from dataclasses import dataclass


class PowerBounds:
    """Outward integer bounds for scale*x**e over a closed rational interval."""

    def __init__(self, interval, scale, limit):
        lo, hi = interval
        if not 0 < lo <= hi < 1 or scale < 2 or limit < 1:
            raise ValueError("need an interval inside (0,1), a scale and a power limit")
        self.scale = scale
        base_lo = int(lo * scale)
        base_hi = -((-hi * scale) // 1)
        self.low = [scale]
        self.high = [scale]
        for _ in range(limit):
            self.low.append(self.low[-1] * base_lo // scale)
            self.high.append(-(-self.high[-1] * base_hi // scale))
        self.neg_high = [-value for value in self.high]

    def term(self, exponent, sign):
        if sign == 1:
            return self.low[exponent], self.high[exponent]
        return -self.high[exponent], -self.low[exponent]

    def evaluate(self, terms):
        lo = hi = 0
        for exponent, sign in terms:
            a, b = self.term(exponent, sign)
            lo += a
            hi += b
        return lo, hi


def magnitude(interval):
    lo, hi = interval
    return max(0, lo, -hi), max(-lo, hi)


def degree_cap(powers, previous_lower, tolerance):
    """If a last unit is beyond the cap, the triangle inequality excludes it."""
    required = previous_lower - tolerance
    if required <= 0:
        raise ValueError("trial tolerance must be below the preceding minimum")
    first_excluded = bisect_right(powers.neg_high, -required)
    if first_excluded == len(powers.high):
        raise ValueError("increase power table to certify an infinite tail")
    return first_excluded - 1


def tail_pairs(powers, cap, shift):
    """Index the final two signed units by a rounded value (including repeats)."""
    pairs = {}
    for e in range(cap + 1):
        for f in range(e, cap + 1):
            for s in (-1, 1):
                for t in (-1, 1):
                    if e == f and s != t:
                        continue
                    anchor = s * powers.low[e] + t * powers.low[f]
                    pairs.setdefault(anchor >> shift, []).append((e, s, f, t))
    return pairs


@dataclass
class SearchResult:
    candidates: list
    prefixes: int = 0


def near_zero(powers, length, cap, tolerance):
    """Enumerate all possibly in-band length-exact polynomials through cap.

    Store one signed unit per coefficient unit in increasing exponent order.
    Equal exponents use a single sign. A positive constant fixes overall sign.
    """
    if length < 1 or not 0 <= cap < len(powers.low) or tolerance < 0:
        raise ValueError("invalid finite search bounds")
    width = max(powers.high[i] - powers.low[i] for i in range(cap + 1))
    # A prefix interval has width at most length*width. At most two bins meet
    # the enlarged target, including when the target crosses a negative boundary.
    shift = (2 * tolerance + (length + 4) * width + 1).bit_length()
    pairs = tail_pairs(powers, cap, shift) if length >= 3 else {}
    terms = [(0, 1)]
    result = SearchResult([])

    def visit(lo, hi, left):
        result.prefixes += 1
        last, last_sign = terms[-1]
        if left == 0:
            if magnitude((lo, hi))[0] <= tolerance:
                result.candidates.append((tuple(terms), (lo, hi)))
            return
        distance = max(0, lo, -hi)
        if distance > tolerance + left * powers.high[last]:
            return
        if left == 2:
            lower = -hi - tolerance - 2 * width
            upper = -lo + tolerance + 2 * width
            for bucket in range(lower >> shift, (upper >> shift) + 1):
                for e, s, f, t in pairs.get(bucket, ()):
                    if e < last or (e == last and s != last_sign):
                        continue
                    a, b = powers.term(e, s)
                    c, d = powers.term(f, t)
                    value = (lo + a + c, hi + b + d)
                    if magnitude(value)[0] <= tolerance:
                        units = tuple(terms) + ((e, s), (f, t))
                        result.candidates.append((units, value))
            return
        # If all remaining units start at e, their total magnitude is <= left*x**e.
        need = (distance - tolerance + left - 1) // left
        stop = bisect_right(powers.neg_high, -need, lo=last, hi=cap + 1)
        for e in range(last, stop):
            signs = (last_sign,) if e == last else (-1, 1)
            for sign in signs:
                a, b = powers.term(e, sign)
                terms.append((e, sign))
                visit(lo + a, hi + b, left - 1)
                terms.pop()

    visit(powers.scale, powers.scale, length - 1)
    return result


def extend(powers, previous):
    """Choose a trial upper bound using one later power opposite the residual."""
    lo, hi = powers.evaluate(previous)
    if lo <= 0 <= hi:
        raise ValueError("preceding witness has unresolved sign")
    sign = -1 if lo > 0 else 1
    midpoint_twice = abs(lo + hi)
    start = previous[-1][0] + 1
    exponent = min(range(start, len(powers.low)), key=lambda e: abs(
        powers.low[e] + powers.high[e] - midpoint_twice))
    trial = previous + ((exponent, sign),)
    return magnitude(powers.evaluate(trial))[1]


def minimum(powers, length, previous, previous_lower):
    tolerance = extend(powers, previous)
    cap = degree_cap(powers, previous_lower, tolerance)
    result = near_zero(powers, length, cap, tolerance)
    if not result.candidates:
        raise ArithmeticError("trial polynomial missing")
    ordered = sorted(result.candidates, key=lambda item: magnitude(item[1])[1])
    winner, value = ordered[0]
    lower, upper = magnitude(value)
    if lower == 0 or upper > tolerance:
        raise ArithmeticError("unresolved sign or inclusion of winning polynomial")
    if any(magnitude(other)[0] <= upper for _, other in ordered[1:]):
        raise ArithmeticError("increase precision to separate competing minima")
    return winner, value, cap, tolerance, result

