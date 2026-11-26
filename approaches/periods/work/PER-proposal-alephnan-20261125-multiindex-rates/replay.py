"""Exact checks for unequal indices, local contents and the large coefficient box."""

import argparse
import hashlib
import json
from fractions import Fraction as Q
from functools import lru_cache
from math import comb, gcd, isqrt, lcm, prod
from pathlib import Path
import sys

PACKAGE = Path(__file__).resolve().parent
ROOT = PACKAGE.parents[3]
sys.path.insert(0, str(ROOT))
from shared.catalan import enclosure


def v2(x):
    x = Q(x)
    if not x:
        raise ValueError("requires nonzero input")
    a, b = abs(x.numerator), x.denominator
    return (a & -a).bit_length() - (b & -b).bit_length()


def ceil_div(a, b):
    return -(-a // b)


@lru_cache
def odd_lcm(m):
    return lcm(*range(1, 2*m, 2))


@lru_cache
def dyadic(bits):
    """Compute 2 eta modulo 2^bits by the Ramanujan term ratio."""
    modulus = 1 << bits
    term = 1
    total = 0
    j = 0
    while 2*j - j.bit_count() < bits:
        total = (total + term) % modulus
        term = term * 2*(j+1)*(2*j+1)*pow((2*j+3)**2, -1, modulus) % modulus
        j += 1
    return total


def signed_valuation(two_value, bits):
    f = Q(two_value)
    assert f.denominator % 2
    mod = 1 << bits
    r = (f.numerator*pow(f.denominator, -1, mod) - dyadic(bits)) % mod
    assert r, "increase the independent Ramanujan precision"
    return v2(r)-1


@lru_cache
def real_boxes(bits):
    """Dyadic outward rounding in the two positive ENC-0001 moment recurrences."""
    scale = 1 << bits
    plain_lo = plain_hi = log_lo = log_hi = scale
    left = right = plain_left = plain_right = 0
    for j in range(bits):
        y = 1 << (j+1)
        left += log_lo // y
        right += ceil_div(log_hi, y)
        plain_left += plain_lo // y
        plain_right += ceil_div(plain_hi, y)
        t, d = 2*j+2, 2*j+3
        log_lo = t*(d*log_lo+plain_lo)//d**2
        log_hi = ceil_div(t*(d*log_hi+plain_hi), d**2)
        plain_lo = t*plain_lo//d
        plain_hi = ceil_div(t*plain_hi, d)
    # All remaining original moments are at most one.
    right += 1
    return (Q(plain_left, scale), Q(plain_right+1, scale)), (Q(left, scale), Q(right, scale))


def real_box(bits):
    return real_boxes(bits)[1]


def profile(a, b):
    m = a+b
    L = odd_lcm(m)
    w = comb(2*a, a)*comb(2*b, b)
    weights = [w]
    for k in range(m):
        numerator = w*(m-k)*(2*k+2*a+1)*(2*k+2*b+1)
        w, remainder = divmod(numerator, (k+1)*(2*k+1)**2)
        assert not remainder
        weights.append(w)
    W = sum(weights)
    tail = W
    N = 0
    for j in range(m):
        tail -= weights[j]
        N += (-1)**j * (L//(2*j+1))**2 * tail
    C = gcd(*weights)
    C >>= v2(C)
    value = Q(N, L**2 * W)
    assert 0 < value < 1
    U = (W >> v2(W)) // C
    P = 2*L**2*U*value
    if m % 2 == 0:
        assert v2(W) == m+a.bit_count()+b.bit_count()
        assert P.denominator == 1 and P.numerator % 2 == 1
    return weights, C, value, U, P


def primes(n):
    sieve = bytearray([1])*(n+1)
    sieve[:2] = b"\0\0"
    for p in range(2, isqrt(n)+1):
        if sieve[p]:
            sieve[p*p::p] = bytes((n-p*p)//p+1)
    return [p for p in range(2, n+1) if sieve[p]]


def convergents(x):
    a, b = x.numerator, x.denominator
    p0, q0, p1, q1 = 0, 1, 1, 0
    while b:
        z, remainder = divmod(a, b)
        p0, q0, p1, q1 = p1, q1, z*p1+p0, z*q1+q0
        yield p1,q1
        a, b = b, remainder


def closest_bounded_denominator(x, bound):
    """Smallest ||q x|| for 1 <= q <= bound, by convergents of a rational."""
    p, q = 0, 1
    for next_p, next_q in convergents(x):
        if next_q > bound:
            break
        p, q = next_p, next_q
    return abs(q*x-p), q


def floor_log2(x):
    assert x > 0
    x = Q(x)
    k = x.numerator.bit_length()-x.denominator.bit_length()
    return k if x >= Q(2)**k else k-1


def window(m):
    """A superset of all primitive candidates is a two-dimensional lattice strip."""
    bits = 7*m+80
    low, high = real_box(bits)
    midpoint = (low+high)/2
    # One common dyadic grid for the archimedean *linear* error.
    scale = 1 << bits
    norm_sum = error_grid = 0
    valuations = []
    signs = []
    numerators = []
    profile_digest = hashlib.sha256()
    for b in range(ceil_div(m, 3), m//2+1):
        a = m-b
        _, _, value, U, P = profile(a, b)
        assert value < low or value > high
        signs.append(value < low)
        numerators.append(P.numerator)
        for integer in (b, U, P.numerator):
            chunk = integer.to_bytes((integer.bit_length()+7)//8, "big")
            profile_digest.update(len(chunk).to_bytes(8, "big") + chunk)
        norm_sum += U
        cap = max(abs(low-value), abs(high-value)) * 2*U*scale
        error_grid += ceil_div(cap.numerator, cap.denominator)
        valuations.append(signed_valuation(2*value, 4*m+65))
    t = 1+min(valuations)
    two_t = 1 << t
    lattice_slope = (dyadic(t)-2*midpoint)/two_t
    def exclusion(t_power):
        bound = norm_sum << t_power
        distance, denom = closest_bounded_denominator(lattice_slope, bound)
        # |p-2Gu| <= 2T sum U_b |G-r_b|, and |2u(G-mid)| <= bound*(high-low).
        upper = Q(error_grid << t_power, scale)+bound*(high-low)
        floor = two_t * distance
        return floor > upper, denom, floor / upper

    power = m//8
    excluded, denom, margin = exclusion(power)
    # Report the largest certified exponent; larger boxes remain undecided by this test.
    best = -1
    left, right = 0, 2*m
    while left <= right:
        at = (left+right)//2
        if exclusion(at)[0]:
            best = at
            left = at+1
        else:
            right = at-1
    assert best < 2*m and (power <= best) == excluded
    # Direct arithmetic dual: from convergents close to the strip's balanced scale.
    L = odd_lcm(m)
    half_mod = L*L
    modulus = 2*half_mod
    inverse = pow(1 << (t-1), -1, half_mod)
    candidates = set()
    for p, q in convergents(lattice_slope):
        if q > 1:
            if q % 2 == 0:
                candidates.add(q//2)
            else:
                ip = pow(p, -1, q)
                candidates.add(q//2 * ip % q)
                candidates.add((q//2+1) * ip % q)
        if q > (norm_sum << (max(0, best)+m//8+6)):
            break
    def mass_for(v):
        h = (v*inverse) % half_mod
        if h % 2 == 0:
            h += half_mod
        mass = sum(abs((h*n+half_mod) % modulus - half_mod) for n in numerators)
        return mass, h
    mass, dual = min(mass_for(v) for v in candidates)
    # For this explicit odd h, sum |z_i|d_i < half_mod prevents any odd target.
    assert mass > 0
    dual_power = ((half_mod-1)//mass).bit_length()-1
    assert dual % 2 == 1 and (1 << power)*mass < half_mod
    return {"m": m, "profiles": len(valuations), "columns_sha256": profile_digest.hexdigest(),
            "rational_below_G":sum(signs),"rational_above_G":len(signs)-sum(signs),
            "dyadic_lattice_bits": t, "requested_coefficient_bits": power,
            "requested_box_excluded": excluded, "floor_log2_margin": floor_log2(margin),
            "convergent_denominator_bits": denom.bit_length(),
            "largest_certified_coefficient_power": best, "explicit_odd_dual": dual,
            "dual_l1_residue_mass": mass, "certified_power_by_dual": dual_power}


def log_interval(x):
    """Rigorous rational log bounds after range reduction to [1,2)."""
    k = floor_log2(x)
    reduced = x/Q(2)**k
    def series(z):
        u = (z-1)/(z+1)
        u2 = u*u
        term = u
        total = Q(0)
        for j in range(28):
            total += term/(2*j+1)
            term *= u2
        return 2*total, 2*total+2*term/(57*(1-u2))
    ll, lh = series(reduced)
    l2, h2 = series(Q(2))
    return ll + k*(l2 if k >= 0 else h2), lh + k*(h2 if k >= 0 else l2)


def real_rate_table():
    def bisect(poly, l, u, increasing):
        for _ in range(55):
            x=(l+u)/2
            if (poly(x)<0) == increasing:
                l=x
            else:
                u=x
        return l,u
    table = {}
    for q in (Q(1,10),Q(1,5),Q(1,4),Q(1,3),Q(2,5),Q(1,2)):
        p,d=1-q,q*(1-q)
        P=lambda w:2*w**3-(1-d)*w+d
        l,u=bisect(lambda x:-P(-x),Q(0),Q(1),True)
        hlo=p*log_interval(1+l/p)[0]+q*log_interval(1+l/q)[0]-log_interval(1-l)[1]
        hhi=p*log_interval(1+u/p)[1]+q*log_interval(1+u/q)[1]-log_interval(1-u)[0]
        if 2*(1-d)**3>27*d*d:
            negative=next(q+(p-q)*i/1000 for i in range(1,1000) if P(q+(p-q)*i/1000)<0)
            l,u=bisect(P,q,negative,False)
            flo=p*log_interval((p-u)/p)[0]+q*log_interval((l-q)/q)[0]-log_interval(1+u)[1]
            fhi=p*log_interval((p-l)/p)[1]+q*log_interval((u-q)/q)[1]-log_interval(1+l)[0]
            lower,upper=hlo-fhi,hhi-flo
            regime="real residues"
            assert lower>0 and upper<3*hlo/2
        else:
            lower,upper=3*hlo/2,3*hhi/2
            regime="conjugate pair"
        l2,u2=log_interval(Q(2))
        def bit_millionths(lo, hi):
            lo *= 10**6/u2
            hi *= 10**6/l2
            return [lo.numerator//lo.denominator, ceil_div(hi.numerator,hi.denominator)]
        table[str(q)]={"regime":regime,"G_rate_millionths_of_one_bit":bit_millionths(lower,upper),
                      "pi4_rate_millionths_of_one_bit":bit_millionths(3*hlo-upper,3*hhi-lower)}
    return table


def cubic_checks():
    def divisors(n):
        pairs=[(i,n//i) for i in range(1,isqrt(n)+1) if n%i==0]
        return {k for pair in pairs for k in pair}
    count=0
    for D in range(2,25):
        for b in range(1,D//2+1):
            if gcd(b,D)>1:
                continue
            a=D-b
            for sign in (1,-1):
                for v in divisors(a*b):
                    for w in divisors(2*D**2):
                        t=sign*Q(v,w)
                        assert 2*D*D*t**3-(D*D-a*b)*t+a*b != 0
            count+=1
    return count


def real_constants():
    bounds = {}
    for q in (Q(1, 3), Q(1, 2)):
        p, d = 1-q, q*(1-q)
        l, u = Q(0), Q(1)
        for _ in range(50):
            x = (l+u)/2
            if 2*x**3-(1-d)*x-d < 0:
                l = x
            else:
                u = x
        # Each of the three terms in h increases with the saddle x.
        lower = p*log_interval(1+l/p)[0] + q*log_interval(1+l/q)[0] - log_interval(1-l)[1]
        upper = p*log_interval(1+u/p)[1] + q*log_interval(1+u/q)[1] - log_interval(1-u)[0]
        bounds[str(q)] = [int(lower*10**6), ceil_div((upper*10**6).numerator,
                                                       (upper*10**6).denominator)]
    assert bounds["1/3"][0] > 2210000 and bounds["1/2"][1] < 2246000
    return bounds


def rounded_transition():
    """Certify both signs and an interval for the quotient of the actual errors."""
    result = []
    for m in (32, 64, 128, 256, 512, 1024):
        b = 2*m - (isqrt(12*m*m)+1)//2
        weights, _, r2, _, _ = profile(m-b, b)
        L = odd_lcm(m)
        total = sum(weights)
        moment = tail = 0
        for k in range(m, 0, -1):
            tail += weights[k]
            term = tail * (L//(2*k-1))
            moment += term if k % 2 else -term
        r1 = Q(moment, total*L)
        pi_bounds, g_bounds = real_boxes(7*m+80)
        sign = (-1)**b
        p_lo, p_hi = sorted(sign*(u-r1) for u in pi_bounds)
        g_lo, g_hi = sorted(sign*(u-r2) for u in g_bounds)
        assert p_lo>0 and g_lo>0
        low, high = 10**6*g_lo/p_hi, 10**6*g_hi/p_lo
        result.append({"m":m, "b":b, "common_sign":sign,
                       "G_over_pi4_error_millionths":[low.numerator//low.denominator,
                                                      ceil_div(high.numerator,high.denominator)]})
    return result


def certificate():
    for bits in (20, 43, 71):
        expected = enclosure(bits+12)
        actual = real_box(bits)
        assert actual[0] < expected[0] < expected[1] < actual[1]
    # Independent tiny brute force, including negative slopes and bound-one cases.
    for y in range(-25, 26):
        for d in range(1, 19):
            x = Q(y, d)
            for limit in (1, 3, 7, 12):
                minval = min(abs(j*x-round(j*x)) for j in range(1, limit+1))
                assert closest_bounded_denominator(x, limit)[0] == minval
    # Matrix-independent checks of the multiplicative moment and all large prime factors.
    prime_count = dyadic_count = profiles = 0
    examples = []
    for m in range(2, 85, 2):
        for b in range(m//2+1):
            a = m-b
            weights, content, value, U, P = profile(a, b)
            profiles += 1
            for prime in primes(2*m+2):
                if prime*prime <= 4*m+1:
                    continue
                carry = m//prime-a//prime-b//prime
                expect = int(2*(m % prime) < prime and carry == 1)
                assert (content % prime == 0) == bool(expect) and content % prime**2
                prime_count += 1
            assert not any(prime*prime > 4*m+1 and content % prime == 0
                           for prime in primes(4*m+3) if prime > 2*m+2)
            numerator_scale = Q(1, 4**m)
            if m <= 12:
                for j in range(a):
                    partial = sum((-1)**k*w*numerator_scale/(2*(k+j)+1)
                                  for k, w in enumerate(weights))
                    assert partial == 0
                    derivative = sum((-1)**k*w*numerator_scale/(2*(k+j)+1)**2
                                     for k, w in enumerate(weights))
                    assert (derivative == 0) == (j < b)
            valuation = signed_valuation(2*value, 4*m+65)
            good = (1 << (v2(m)-1)) > (m+1).bit_length()+4
            if good:
                assert valuation == 3*m-2*a.bit_count()-2*b.bit_count()-1
                dyadic_count += 1
            if (a,b) in ((5,1),(13,1),(8,2),(12,4),(12,6),(25,7),(43,21)):
                low, high = real_box(8*m+32)
                p0, q0 = value.numerator, value.denominator
                lo, hi = low*q0-p0, high*q0-p0
                assert lo*hi > 0
                sign = 1 if lo > 0 else -1
                e0, e1 = floor_log2(min(abs(lo),abs(hi))),floor_log2(max(abs(lo),abs(hi)))
                assert e0 == e1
                examples.append({"a":a, "b":b, "primitive_ascending":[-p0,q0],
                                 "height":q0,"length":p0+q0,"sign":sign,
                                 "abs_linear_interval_dyadic_exponents":[e0,e1+1],
                                 "dyadic_error_valuation":valuation,
                                 "digit_prediction":3*m-2*a.bit_count()-2*b.bit_count()-1})
    major_totals = (32, 64, 120, 180, 256, 384, 512, 1024)
    windows = {m:window(m) for m in (*range(2, 257, 2), 384, 512, 1024)}
    assert all(w["requested_box_excluded"] for w in windows.values())
    small_duals = [
        [m, windows[m]["explicit_odd_dual"], windows[m]["certified_power_by_dual"]]
        for m in range(2, 257, 2)
    ]
    return {"checked_even_profiles":profiles, "large_prime_content_valuations":prime_count,
            "dyadic_profiles_in_proved_stratum":dyadic_count, "h_intervals_in_millionths":real_constants(),
            "primitive_examples":examples,"sample_shape_rates":real_rate_table(),
            "rounded_critical_examples":rounded_transition(),
            "directly_irreducible_shape_cubics":cubic_checks(),
            "all_even_2_to_256_duals_m_h_bits":small_duals,
            "affine_congruence_boxes":[windows[m] for m in major_totals]}


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true", help="regenerate the exact certificate")
    args = parser.parse_args()
    data = certificate()
    raw = json.dumps(data, indent=2)+"\n"
    target = PACKAGE/"certificate.json"
    if args.write:
        target.write_text(raw, encoding="utf-8")
    elif target.read_text(encoding="utf-8") != raw:
        raise SystemExit("certificate mismatch")
    print(f"{data['checked_even_profiles']} exact profiles, {data['large_prime_content_valuations']} prime checks")
    for row in data["affine_congruence_boxes"]:
        print(f"m={row['m']} profiles={row['profiles']} box_excluded={row['requested_box_excluded']} "
              f"coefficient_bits={row['requested_coefficient_bits']} certified_through={row['largest_certified_coefficient_power']}")
