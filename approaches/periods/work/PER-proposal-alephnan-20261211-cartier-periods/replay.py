"""Exact author controls for the cubic Legendre recurrence. Python 3.10+."""

from fractions import Fraction as Q
from math import comb, gcd, isqrt, lcm, log
from pathlib import Path
import argparse
import json

HERE = Path(__file__).resolve().parent


def product(x, y):
    """Polynomials in u over Z[s,i], in the basis 1,s,i,si."""
    out = {}
    for (j, e, f), c in x.items():
        for (k, g, h), d in y.items():
            key = (j+k, e ^ g, f ^ h)
            z = c*d * (3 if e and g else 1) * (-1 if f and h else 1)
            out[key] = out.get(key, 0)+z
    return {k: v for k, v in out.items() if v}


def polynomial(x):
    if isinstance(x, dict):
        return x
    assert isinstance(x, int)
    return {(0, 0, 0): x} if x else {}


class Rat:
    """Unreduced exact rational functions over Q(s,i)."""

    def __init__(self, p=0, q=1):
        self.p = polynomial(p)
        self.q = polynomial(q) if self.p else polynomial(1)
        assert self.q and q

    def __add__(self, t):
        t = rat(t)
        p = product(self.p, t.q)
        for key, c in product(t.p, self.q).items():
            p[key] = p.get(key, 0)+c
            if not p[key]:
                del p[key]
        return Rat(p, product(self.q, t.q))

    __radd__ = __add__

    def __neg__(self):
        return Rat({k: -v for k, v in self.p.items()}, self.q)

    def __mul__(self, t):
        t = rat(t)
        if not self or not t:
            return Rat()
        return Rat(product(self.p, t.p), product(self.q, t.q))

    __rmul__ = __mul__

    def __bool__(self):
        return bool(self.p)

    def inv(self):
        return Rat(self.q, self.p)

    def __sub__(self, t):
        return self + (-t)

    def __truediv__(self, t):
        return self * rat(t).inv()

    def __rtruediv__(self, t):
        return t * self.inv()

    def __rsub__(self, t):
        return t + (-self)

    def __pow__(self, n):
        assert isinstance(n, int) and n >= 0
        a = Rat(1)
        for _ in range(n):
            a *= self
        return a

    def eq(self, t):
        return not (self - t)


def rat(n):
    return n if isinstance(n, Rat) else Rat(n)


class Jet:
    """Value and first two ordinary derivatives in u."""

    def __init__(self, x, d=0, h=0):
        self.x, self.d, self.h = rat(x), rat(d), rat(h)

    def __add__(self, t):
        t = jet(t)
        return Jet(self.x+t.x, self.d+t.d, self.h+t.h)

    __radd__ = __add__

    def __neg__(self):
        return Jet(-self.x, -self.d, -self.h)

    def __sub__(self, t):
        return self + (-t)

    def __rsub__(self, t):
        return t + (-self)

    def __mul__(self, t):
        t = jet(t)
        return Jet(self.x*t.x, self.d*t.x+self.x*t.d,
                   self.h*t.x+2*self.d*t.d+self.x*t.h)

    __rmul__ = __mul__

    def inv(self):
        if not self.x:
            raise ZeroDivisionError
        u = self.x.inv()
        return Jet(u, -u*u*self.d, u*u*(2*u*self.d*self.d-self.h))

    def __truediv__(self, t):
        return self * jet(t).inv()

    def __rtruediv__(self, t):
        return t * self.inv()

    def __pow__(self, n):
        assert isinstance(n, int) and n >= 0
        a = Jet(1)
        for _ in range(n):
            a = a * self
        return a


def jet(n):
    return n if isinstance(n, Jet) else Jet(n)


def cubic_identities(u, s, i):
    lam = (s+i)/2
    p = u*(1+i)

    def coordinates(b):
        v = b/(1+i)
        P = 1+2*v+2*v**2
        x = v*(1-2*v+2*v**2)/P
        w = 2*b/(1+b**2)
        t = (1-b**2)/(1+b**2)
        d = P/((1-v*(1-s))*(1+b**2))
        return x, w, t, d

    def rhs(w, v, a):
        return a**2/v-i*a**2/w-i*a/(w*(1+w))+i/(v*(1+v))

    x, w, v, d = coordinates(p)
    t = w*w
    xjet = x
    x, w, v, dval, p = x.x, w.x, v.x, d.x, p.x
    X, W, V, D = coordinates((1+i*p)/(1-i*p))
    assert X.eq(x) and W.eq(1/v) and V.eq(-i*w/v)
    assert xjet.d.eq((1-2*u.x-2*u.x**2)**2/(1+2*u.x+2*u.x**2)**2)
    assert D.eq(dval/(lam*v))
    f = rhs(w, v, lam)
    assert (-rhs(W, V, lam)/v**3).eq(lam*f)
    W, V = -i*w/v, 1/v
    sign = -lam**2/V-i*lam**2/W+i*lam/(W*(1+W))+i/(V*(1+V))
    assert (-sign/v**3).eq(-rhs(w, v, (-s+i)/2))
    mult = x/xjet.d
    deriv = 1-mult*xjet.h/xjet.d
    F = 1-10*x-2*x*x
    assert F.eq((1-2*u.x-2*u.x**2)**3/(1+2*u.x+2*u.x**2)**2)
    C = F*dval*(mult*t.d)**2/(t.x*(1-t.x))
    assert not (C*f-8*(1+s)*x)
    for y, l in ((Jet(1), Jet(-1)/4), (t, 1-9*t/4), (t*t, 4*t-25*t*t/4)):
        a = d*y
        first = mult*a.d
        second = mult*(deriv*a.d+mult*a.h)
        value = F*second+((-10+2*s)*x-4*x*x)*first-((3-s)*x+2*x*x)*a.x
        assert not (value-C*l.x)


def legendre_identities(u):
    """Test the three operator pullbacks on 1, z, z²."""
    def apply_L(y, t):
        first = y.d/t.d
        second = (y.h-first*t.h)/t.d**2
        return t.x*(1-t.x)*second+(1-2*t.x)*first-y.x/4

    for t, z, scale, factor in (
            (u*u, 4*u/(1+u)**2, 1/(1+u), (1-u.x)/(u.x*(1+u.x)**2)),
            (1-u*u, 1/u**2, 1/u, -1/u.x**3),
            (1-u*u, 1-1/u**2, 1/u, -1/u.x**3)):
        for y in (Jet(1), z, z*z):
            assert apply_L(scale*y, t).eq(factor*apply_L(y, z))


def check_identities():
    u = Rat({(1, 0, 0): 1})
    s = Rat({(0, 1, 0): 1})
    i = Rat({(0, 0, 1): 1})
    legendre_identities(Jet(u, 1))
    cubic_identities(Jet(u, 1), s, i)
    print("Symbolic identities over Q(sqrt(3),i)(u) verified")


def mul(x, y):
    return x[0]*y[0]+3*x[1]*y[1], x[0]*y[1]+x[1]*y[0]


def norm(x):
    return x[0]**2 - 3*x[1]**2


def ratio(b, a):
    return tuple(t/norm(a) for t in mul(b, (a[0], -a[1])))


def cn(n):
    return 10*n*(n-1)+3, 1-2*n


def sequences(size):
    a = [(Q(1), Q(0)), (Q(3), Q(-1))]
    b = [(Q(0), Q(0)), (Q(1, 2), Q(1, 2))]
    for n in range(2, size+1):
        for seq in (a, b):
            u = mul(cn(n), seq[-1])
            seq.append(tuple((t+2*(n-1)**2*z)/n**2 for t, z in zip(u, seq[-2])))
    return a, b


def val(t):
    assert t
    x, y = abs(t.numerator), t.denominator
    return (x & -x).bit_length()-(y & -y).bit_length()


def dyadic(a, b):
    for n in range(1, 32, 2):
        x, y = mul(cn(n), cn(n+1))
        assert ((x+2*n**4) % 32, y % 32) == (16, 0)
    rho = -sum(Q(4**j, (2*j+1)*comb(2*j, j))**2 for j in range(256))/4
    for n in range(257):
        k, r = divmod(n, 4)
        assert val(norm(a[n])) == -n + 4*n.bit_count()+2*(0, -1, 1, 0)[r]
        x, y = ratio(b[n], a[n])
        goal = 8*k-4*k.bit_count()-(2 if r < 2 else 4)
        assert val(norm((x-rho, y))) == 2*goal
    print("Dyadic precision for n=0 through 256 verified")


def mod(q, d):
    """Rational residue whenever the denominator is invertible."""
    return (q.numerator * pow(q.denominator, -1, d)) % d


def prime_blocks(a, b):
    checks = blocks = pairs = gaps = poles = 0
    slopes = [0, 1, -1, Q(3, 2), Q(-3, 2)]
    for p in (5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43):
        chi = (-1)**((p-1)//2)
        unit = [mod(norm(a[n]), p) != 0 for n in range(p)]
        for m in range(p):
            prev = -1
            for j in range(p):
                n = m*p+j
                for seq, scale, sign in ((a, 1, 1), (b, p**2, chi)):
                    x, y = seq[m]
                    expected = mul(a[j], (sign*x, sign*chi*y))
                    for z, e in zip(seq[n], expected):
                        d = z*scale-e
                        assert d.denominator % p and d.numerator % p == 0
                    checks += 1

                if not (m and unit[m]):
                    continue
                # A full residue modulo p^2 is constant when only j changes.
                a0, a1 = [mod(t, p**2) for t in a[n]]
                b0, b1 = [mod(t*p**2, p**2) for t in b[n]]
                num = mul((b0, b1), (a0, -a1))
                if j:
                    predicted = mul(initial, (a0, a1))
                    assert (b0-predicted[0]) % p**2 == (b1-predicted[1]) % p**2 == 0
                    blocks += 1
                if not unit[j]:
                    continue
                inv = pow(a0*a0-3*a1*a1, -1, p**2)
                data = tuple(t*inv % p**2 for t in num)
                if j == 0:
                    initial = data
                    u, v = ratio(b[m], a[m])
                else:
                    assert data == initial
                    pairs += 1
                    gaps += int(j > prev+1)
                prev = j
                for r in slopes:
                    witness = mod(chi*u+r*v, p)
                    assert mod(data[0]+r*data[1], p) == witness
                    poles += int(witness != 0)
    assert gaps > 0
    print("Full prime-block pair checks, primes 5 through 43", checks)
    print("Undivided block checks mod p^2", blocks)
    print("Within-block residues mod p^2", pairs, "with unit gaps", gaps)
    print("Detected projected double poles for the five slopes", poles)


def catalan_interval():
    # Integral of -log(y)/(1+y^2). The geometric remainder is at most 2^-800.
    mass, harmonic, total = Q(1), Q(0), Q(0)
    for j in range(800):
        if j:
            mass *= Q(2*j, 2*j+1)
        harmonic += Q(1, 2*j+1)
        total += mass*harmonic/2**(j+1)
    d = 2**800
    k = int(total*d)
    return Q(k, d), Q(k+2, d)


def constant_intervals():
    def atan_bound(q):
        lo = sum(Q((-1)**j, (2*j+1)*q**(2*j+1)) for j in range(200))
        return lo, lo+Q(1, 401*q**401)

    a, b = atan_bound(5)
    c, d = atan_bound(239)
    pi_low, pi_high = 16*a-4*d, 16*b-4*c
    t = 2**800
    k = isqrt(3*t*t)
    return (pi_low**2/32, pi_high**2/32), (Q(k, t), Q(k+1, t))


def real_errors(n, x, y, low, high, gamma, roots):
    def decay(values):
        a, b = min(values), max(values)
        assert a*b > 0
        rates = [(log(z.denominator)-log(abs(z.numerator)))/n for z in (a, b)]
        assert abs(rates[1]-rates[0]) < 1e-10
        return rates[0]

    rates = []
    for sign in (1, -1):
        values = [g/2-x+sign*s*(c-y) for g in (low, high)
                  for s in roots for c in gamma]
        assert all(((-1)**n)*sign*z > 0 for z in values)
        rates.append(decay(values))
    rates.append(decay([low/2-x, high/2-x]))
    print("n", n, "real error rates", *(f"{v:.6f}" for v in rates))


def witness(n, t, low, high):
    p, q = t.numerator, t.denominator
    interval = [q*low-p, q*high-p]
    assert gcd(p, q) == 1 and q > 0 and interval[0]*interval[1] > 0
    return dict(n=n, degree=1, ascending=[-p, q], height=max(abs(p), q),
                l1=abs(p)+q, at_G=[str(z) for z in interval])


def controls(check):
    a, b = sequences(43**2)
    check_identities()
    dyadic(a, b)
    prime_blocks(a, b)
    low, high = catalan_interval()
    gamma, roots = constant_intervals()
    data = []
    seen = set()
    for n in range(1, 257):
        x, y = ratio(b[n], a[n])
        slope = x/y
        assert slope > 0 and slope not in seen
        seen.add(slope)
        if n not in (40, 80, 120):
            continue
        real_errors(n, x, y, low, high, gamma, roots)
        data.append(witness(n, 2*x, low, high))
        v = (*a[n], *b[n])
        den = lcm(*(t.denominator for t in v))
        nums = [int(t*den) for t in v]
        d = gcd(*nums)
        rates = [(log(den)-log(d))/n, log(max(map(abs, nums))//d)/n]
        rates += [log((x+r*y).denominator)/n for r in (0, 1, -1, Q(3, 2), Q(-3, 2))]
        print("n", n, "rates", *(f"{z:.6f}" for z in rates))
    print("Distinct positive slope ratios through n=256")
    path = HERE / "witnesses.json"
    payload = json.dumps(data, indent=2)+"\n"
    if check:
        assert path.read_text(encoding="utf-8") == payload
    else:
        path.write_text(payload, encoding="utf-8")
    print("Verified", len(data), "primitive slope-zero controls")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true")
    controls(parser.parse_args().check)
