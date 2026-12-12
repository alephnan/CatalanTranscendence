"""Finite checks of the two-frequency filter, prefix indices and congruences."""
import argparse
import json
from fractions import Fraction as Q
from math import gcd, isqrt, log, prod

SIZES = (64, 144, 256)
RATIOS = (Q(1), Q(-2), Q(2), Q(-7), Q(0), Q(1, 3), Q(1, 2), Q(5, 2))


def ceildiv(a, b):
    return -((-a) // b)


def nearest(num, den):
    if den < 0:
        num, den = -num, -den
    return (2*num + den) // (2*den)


def enclosures(bits):
    """Bounds on X and Y in units 1/scale, using only integer rounding."""
    scale = 1 << bits

    def atan(k):
        a = b = 0
        t = k
        for j in range(bits):
            d = t * (2*j+1)
            if d >= scale:
                return a-1, b+1
            signed = scale if j % 2 == 0 else -scale
            a += signed // d
            b += ceildiv(signed, d)
            t *= k*k
        raise AssertionError("insufficient terms")

    a, b = atan(5)
    c, d = atan(239)
    y = ((16*a-4*d)**2 // (16*scale), ceildiv((16*b-4*c)**2, 16*scale))
    lower = 0
    upper = 1
    a = b = c = d = scale
    for j in range(bits):
        if j:
            z = 2*j+1
            a, b = 2*j*a // z, ceildiv(2*j*b, z)
            c, d = (2*j*c+a) // z, ceildiv(2*j*d+b, z)
        lower += c >> (j+2)
        upper += ceildiv(d, 1 << (j+2))
    return (lower, upper), y, scale


def powers(n):
    """Map degrees to (prime, power), including both possible jumps."""
    ans = {}
    for p in range(3, n+1, 2):
        if any(p % i == 0 for i in range(3, isqrt(p)+1, 2)):
            continue
        q = p
        while q <= n:
            for j in q, 2*q:
                if j <= n:
                    assert j not in ans
                    ans[j] = (p, q)
            q *= p
    return ans


def chi(q):
    return 1 if q % 4 == 1 else -1


def divide(z, d):
    a, b = divmod(z, d)
    assert b == 0
    return a


def filter_values(data):
    """Functional on R_m, followed by multiplication by (4-x^2)^h."""
    n = len(data)-1
    a = [2*t for t in data]
    b = [x-2*y for x, y in zip(data[1:], data)]
    R = [a[0], b[0]]
    for _ in range(2, n+1):
        a, b = b, [x-2*y-z for x, y, z in zip(b[1:], b, a)]
        R.append(b[0])
    ans = [data[0]]
    for j in range(1, n+1):
        if j % 8 == 0:
            R = [2*R[i]-R[abs(i-2)]-R[i+2] for i in range(len(R)-2)]
        m = j-2*(j//8)
        ans.append(R[m]+isqrt(isqrt(j))*R[m-1])
    return ans


def rows(n, L):
    A, B, C = [1, 0], [0, L], [0, L]
    for j in range(2, n+1):
        z = 16*(j-1)**2
        A.append(divide(z*A[-2], j*j))
        B.append(divide(z*B[-2]+(L << (2*j-2)), j*j))
        C.append(divide(z*C[-2], j*j))
    return list(zip(*map(filter_values, (A, B, C))))


def projected(r, data, L, events):
    """Compare every computed prefix denominator to the predicted jump."""
    u, v = r.numerator, r.denominator
    g = gcd(2*v, u)
    B = [divide(2*v*b+u*c, g) for a, b, c in data]
    modulus = L
    info = {}
    den = [1]
    for j, b in enumerate(B):
        nxt = gcd(modulus, b)
        actual = modulus // nxt
        predicted = 1
        if j in events:
            p, q = events[j]
            omit = gcd(u+2*v*chi(q), p*p)
            predicted = p*p//omit if j == q else omit
        assert actual == predicted, (j, r, predicted, actual)
        if actual > 1:
            info[j] = (actual, nxt, pow(b//nxt, -1, actual))
        modulus = nxt
        if j:
            den.append(L//modulus)
    return B, info, den


def joint_events(events, data, L):
    """Verify (18) on every row and compute the inverse for each quotient."""
    info = {}
    local = {}
    for j, (_, b, c) in enumerate(data):
        if j in events:
            p, q = events[j]
            factor = L // gcd(L, q*q)
            while factor % p == 0:
                factor //= p
            power = (L//(q*q)) // factor
            delta = chi(q)
            is_first = j == q
            val = c if is_first else b-delta*c
            inv = pow(divide(val, power), -1, p*p)
            info[j] = (p*p, power, 0 if is_first else delta, inv)
            local[p] = (q, is_first)
        for p in {p for p, q in events.values()}:
            q, partial = local.get(p, (1, False))
            z = L//(q*q)
            ppart = 1
            while z % p == 0:
                ppart *= p
                z //= p
            assert b % ppart == c % ppart == 0
            if partial:
                assert (b-chi(q)*c) % (ppart*p*p) == 0
    return info


def interval(a, b, x, scale):
    return tuple(sorted(a*t+b*scale for t in x))


def mag(bounds):
    return max(abs(t) for t in bounds)


def errors(data, L, x, y, scale):
    return [max(mag(interval(L*a, b, x, scale)),
                mag(interval(L*a, c, y, scale))) for a, b, c in data]


def primitive(a, b, bounds, denominator):
    d = gcd(a, b)
    assert d and bounds[0]*bounds[1] > 0
    sign = 1 if (a or b) > 0 else -1
    A, B = sign*a//d, sign*b//d
    return dict(ascending=[B, A], degree=int(A != 0), height=max(abs(A), abs(B)),
                length=abs(A)+abs(B), content=d,
                enclosure=sorted(sign*t for t in bounds), divisor=d*denominator)


def positive(n, r, data, L, x, y, scale, pr):
    B, info, den = pr
    u, v = r.numerator, r.denominator
    g = gcd(2*v, u)
    xi = (2*v*x[0]+min(u*i for i in y), 2*v*x[1]+max(u*i for i in y))
    def evaluate(a, b):
        return interval(a*L, g*b, xi, scale)
    bounds = [evaluate(a, B[j]) for j, (a, _, _) in enumerate(data[:n+1])]
    assert all(lo*hi > 0 or lo == hi == 0 for lo, hi in bounds[1:])
    sg = [1 if lo > 0 else -1 for lo, hi in bounds]
    a, b = data[n][0]*sg[n], B[n]*sg[n]
    digits = {n: sg[n]}
    for j in reversed(info):
        if j > n:
            continue
        f, divisor, inv = info[j]
        w = sg[j]*((-sg[j]*divide(b, divisor)*inv) % f)
        if w:
            a += w*data[j][0]
            b += w*B[j]
            digits[j] = digits.get(j, 0)+w
    bint = divide(b, L)
    total = evaluate(a, b)
    assert 0 < total[0] <= total[1] and total[1]-total[0] < total[0] // 10**12
    rec = primitive(a, bint, total, g*L*scale)
    rec.update(n=n, slope=str(r), digits=digits, prefix=den[n])
    ln = lambda z: log(abs(z))-log(g*L*scale)
    assert min(map(abs, bounds[n])) > 10**12*(bounds[n][1]-bounds[n][0])
    values = [log(den[n])/n, log(abs(data[n][0]))/n, ln(mag(bounds[n]))/n,
              ln(total[1]), ln(total[1])-log(rec["content"]), log(rec["height"])/n]
    return values, rec


def det(v, w, z):
    return sum(i*j for i, j in zip(v, cross(w, z)))


def cross(v, w):
    return tuple(v[i-2]*w[i-1]-w[i-2]*v[i-1] for i in range(3))


def reduce_basis(H, x, y, scale):
    """Find a useful unimodular basis. Only the final inequalities certify it."""
    t = scale.bit_length() - 1 - H.bit_length() - 60
    assert t > 0
    X, Y, S = x[0] >> t, y[0] >> t, scale >> t
    def image(v):
        a, b, c = v
        return a*S, H*(a*X+b*S), H*(a*Y+c*S)
    def ip(v, w):
        return sum(a*b for a, b in zip(image(v), image(w)))
    def sub(v, q, w):
        return tuple(a-q*b for a, b in zip(v, w))
    e, f, h = (1, 0, 0), (0, 1, 0), (0, 0, 1)
    for _ in range(10000):
        ee = ip(e, e)
        f = sub(f, nearest(ip(e, f), ee), e)
        ef, ff = ip(e, f), ip(f, f)
        if 4*ff < 3*ee:
            e, f = f, e
            continue
        h = sub(h, nearest(ip(f, h)*ee-ip(e, h)*ef, ee*ff-ef**2), f)
        h = sub(h, nearest(ip(e, h), ee), e)
        if 4*(ip(h, h)*ee-ip(e, h)**2) < 3*(ff*ee-ef**2):
            f, h = h, f
            continue
        assert abs(det(e, f, h)) == 1
        return e, f, h
    raise AssertionError("reduction iteration limit")


K0 = 65536


def uniform_limit(data, info, error, L, scale):
    """Low indices for the infinite bound in uniform.md."""
    assert len(data) >= 257 and data[3][0] == -20 and info[3][0] == 9
    jump = lambda i: info[i][0] if i in info else 1
    weighted = 0
    for j in range(3, 256):
        ratio = ceildiv(abs(data[j+1][0])*jump(j+1), 2*abs(data[j][0]))
        w = max(1, ratio)+ceildiv(jump(j), 2)
        assert w <= 4*(j+1)**2
        weighted += w*error[j]
    assert weighted <= 29*L*scale


def digit_limit(n, data, info, error, L, scale):
    """Check the full strip inclusion at H=|A_n| for this finite degree."""
    W = [0]*(n+1)
    jump = lambda i: info[i][0] if i in info else 1
    W[n] = 1+ceildiv(jump(n), 2)
    for j in range(n-1, 2, -1):
        W[j] = ceildiv(abs(data[j+1][0])*jump(j+1), 2*abs(data[j][0])) + ceildiv(jump(j), 2)
    rem = ceildiv(jump(3)*abs(data[3][0]), 2)
    z = rem+1+ceildiv(sum(w*e for w, e in zip(W, error)), L*scale)
    assert data[:3] == [(1, 0, 0), (0, L, L), (4, -2*L, -3*L)]
    W[:3] = rem+8*z, 5*z, 2*z
    bound = max(ceildiv(w, (j+1)**2) for j, w in enumerate(W))
    assert bound <= K0
    return bound


def encode(target, n, data, info, L):
    """Represent a prescribed integral triple by descending through the jumps."""
    a, b, c = target
    b, c = b*L, c*L
    digits = [0]*(n+1)
    for j in range(n, 2, -1):
        h, f, g = data[j]
        d, w = 1, 0
        if j in info:
            d, power, delta, inv = info[j]
            val = b-delta*c if delta else c
            w = divide(val, power)*inv % d
        z = w+d*nearest(a-w*h, h*d)
        digits[j] = z
        a, b, c = a-z*h, b-z*f, c-z*g
        assert 2*abs(a) <= d*abs(h)
    b, c = divide(b, L), divide(c, L)
    digits[:3] = a-4*(b-c), 3*b-2*c, b-c
    assert all(abs(z) <= K0*(j+1)**2 for j, z in enumerate(digits))
    check = tuple(divide(sum(row[i]*z for row, z in zip(data, digits)), L if i else 1)
                  for i in range(3))
    assert check == target
    return digits


def certificate(n, data, info, error, L, x, y, scale):
    needed = digit_limit(n, data, info, error, L, scale)
    H = abs(data[n][0])
    U = reduce_basis(H, x, y, scale)
    detU = det(*U)
    assert abs(detU) == 1
    heights = sum(abs(a) for a, b, c in U)
    ex = sum(mag(interval(a, b, x, scale)) for a, b, c in U)
    ey = sum(mag(interval(a, c, y, scale)) for a, b, c in U)
    lower = min(2*H//heights, 2*scale//max(ex, ey))

    # One primitive functional yields an upper bound for every possible modulus.
    Hmax = K0*sum((j+1)**2*abs(data[j][0]) for j in range(n+1))
    radius = K0*sum((j+1)**2*error[j] for j in range(n+1))
    duals = [cross(U[i-2], U[i-1]) for i in range(3)]
    def upper_bound(p, u, v):
        assert gcd(p, u, v) == 1
        dist = max(abs(p*scale-u*z-v*t) for z in x for t in y)
        width = Hmax*dist*L+(abs(u)+abs(v))*radius
        return 1+2*(width//(L*scale))
    upper = min(upper_bound(*z) for z in duals)
    assert 1 < lower <= upper

    # A witness of (20) from the residue class of (0,k,k^2).
    k = 1 << ((lower.bit_length()-1)//3)
    modulus = k**3
    def center(z):
        return (z+modulus//2) % modulus - modulus//2
    factors = [center(detU*(q*k+r*k*k)) for p, q, r in duals]
    target = tuple(sum(c*row[i] for c, row in zip(factors, U)) for i in range(3))
    a, b, c = target
    assert max(mag(interval(a, b, x, scale)), mag(interval(a, c, y, scale))) <= scale
    assert abs(a) <= H and (a % modulus, b % modulus, c % modulus) == (0, k, k*k)
    digits = encode(target, n, data, info, L)
    return dict(n=n, bound=needed, lower=lower, upper=upper, k=k, basis=U,
                target=target, digits=digits, divisor=scale,
                errors=[interval(a, b, x, scale), interval(a, c, y, scale)])


def main(details):
    n = max(SIZES)
    events = powers(n)
    L = prod(p*p for j, (p, q) in events.items() if j == q)
    data = rows(n, L)
    x, y, scale = enclosures(5*n+150)
    assert 0 < min(*x, *y) < max(*x, *y) < scale
    info = joint_events(events, data, L)
    error = errors(data, L, x, y, scale)
    assert all(a for a, b, c in data[2:])
    uniform_limit(data, info, error, L, scale)
    print(f"degree 0..{n}, {len(info)} joint jumps, {len(RATIOS)*(n+1)} scalar prefixes")
    print("r N log(D)/N log|A|/N log|E|/N log(corr) log(prim) log(Hprim)/N")
    for r in RATIOS:
        pr = projected(r, data, L, events)
        if r in (1, 2, -2):
            for j in SIZES:
                values, record = positive(j, r, data, L, x, y, scale, pr)
                print(r, j, *(f"{z:.6f}" for z in values))
                if details:
                    print(json.dumps(record, sort_keys=True))
    print(f"K0={K0}, joint coverage at every modulus through lower")
    for j in SIZES:
        rec = certificate(j, data, info, error, L, x, y, scale)
        print(j, "sufficient K", rec["bound"], "lower", rec["lower"],
              "upper", rec["upper"], "k", rec["k"])
        if details:
            print(json.dumps(rec, sort_keys=True))
    print("All exact checks passed.")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--details", action="store_true")
    main(parser.parse_args().details)
