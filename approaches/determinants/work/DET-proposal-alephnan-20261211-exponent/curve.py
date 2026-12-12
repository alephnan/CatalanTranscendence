"""Exact complex disks and polynomial enclosures for the G239 node.

Every component and radius is an integer in units of 10^-20.  Approximate
polynomials serve as witnesses only.  All inclusions and bounds are exact.
"""
from math import comb, isqrt

if not __debug__:
    raise SystemExit("Run without -O. Assertions are certificate checks.")

S = 10**20


def ceildiv(a, b):
    return -(-a // b)


class Disk:
    """Disk of radius r/S about (x+i y)/S."""

    __slots__ = ("x", "y", "r")

    def __init__(self, x, y=0, r=0):
        self.x, self.y, self.r = x, y, r

    def point(self):
        return Disk(self.x, self.y)

    def upper(self):
        return isqrt(self.x**2 + self.y**2) + 1 + self.r

    def lower(self):
        return isqrt(self.x**2 + self.y**2) - self.r

    def conj(self):
        return Disk(self.x, -self.y, self.r)

    def __add__(self, other):
        if isinstance(other, int):
            return Disk(self.x + other*S, self.y, self.r)
        return Disk(self.x + other.x, self.y + other.y, self.r + other.r)

    __radd__ = __add__

    def __neg__(self):
        return Disk(-self.x, -self.y, self.r)

    def __sub__(self, other):
        return self + (-other)

    def __rsub__(self, other):
        return -self + other

    def __mul__(self, other):
        if isinstance(other, int):
            return Disk(self.x*other, self.y*other, self.r*abs(other))
        x = self.x*other.x - self.y*other.y
        y = self.y*other.x + self.x*other.y
        # |ab - a0 b0| <= |a| r_b + |b0| r_a
        r = self.upper()*other.r + (other.upper() - other.r)*self.r
        return Disk(x//S, y//S, ceildiv(r, S) + 2)

    __rmul__ = __mul__

    def inverse(self):
        lo = self.lower()
        assert lo > 0
        n = self.x**2 + self.y**2
        # |1/z - 1/z0| <= r / (|z0| (|z0|-r)).
        r = ceildiv(self.r*S*S, lo*(lo + self.r))
        return Disk(self.x*S*S//n, -self.y*S*S//n, r+2)

    def __truediv__(self, other):
        if isinstance(other, int):
            assert other > 0
            return Disk(self.x//other, self.y//other, ceildiv(self.r, other)+2)
        return self * other.inverse()


def ratio(a, b):
    return Disk(a*S) / b


def add(a, b):
    return [x+y for x, y in zip(a+[0]*(len(b)-len(a)), b+[0]*(len(a)-len(b)))]


def mul(a, b):
    result = [0]*(len(a)+len(b)-1)
    for i, ai in enumerate(a):
        for j, bj in enumerate(b):
            result[i+j] += ai*bj
    return result


def power(a, k):
    return [1] if k == 0 else mul(a, power(a, k-1))


def evaluate(a, x):
    result = 0
    for coefficient in reversed(a):
        result = result*x + coefficient
    return result


# G239 Coefficients.lean. These enclosures contain the source family box.
V0, V1, V2, V3 = (Disk(x*10**11, 0, 3*10**12) for x in
                  [-3036539677, -3063226069, 1929869654, 1608370399])
W = Disk(-752677316*10**11, 981438196*10**11, 4*10**12)
Y = Disk(570334024*10**11, 488774193*10**11, 4*10**12)
D = Disk(-16*S//10, -11*S//10)
B = -4*W - ratio(9, 10)
E = Disk(3*S//5, 22*S//5)
I = Disk(0, S)
A = 7*I/10
H = ratio(51, 50)


def quartic(V0=V0, V1=V1, V2=V2, V3=V3, W=W):
    """Ascending y coefficients after z = W + H u/(1+A u), cleared by (1+A u)^7."""
    a1, a2, a3, b1, b2, beta = (ratio(x, 232) for x in (89, 30, 315, 35, 12, 279))
    a0 = a3*a3 + 2*a3*b1
    a3c = 2*a1*beta + beta*beta
    a1c = a2*a2/2 - 2*a2*b2 - a0 - a3c - V0
    b0 = a3*a3*b1
    b4 = -a1*beta*beta
    b1c = -a2*a2*b2/2 - b0 - b4 - V1 - V2
    c0 = -(a2-b2)*a3*a3*a3 + (a1c+a0)*a3*a3 - (b1c+2*b0)*a3
    c2 = -((a2-b2)*beta*beta*beta + (V0+a3c)*beta*beta + (V2+2*b4)*beta)
    common = [1, -1, -1, 1]  # (z-1)^2 (z+1)
    rows = [
        [c0, V3, c2],
        [-b0, -b1c, -V1, -V2, -b4],
        mul([0, -1, 1], [a0, a1c, V0, a3c]),
        mul([0, 0, 1], mul(common, [-2*a3-b1, 2*a3+b1-a2+b2])),
        mul([0, 0, 0, -1, 1], common),
    ]
    numer = [W, W*A+H]
    denom = [1, A]
    basis = [mul(power(numer, i), power(denom, 7-i)) for i in range(8)]
    result = []
    for row in rows:
        poly = [Disk(0)]*8
        for x, p in zip(row, basis):
            poly = add(poly, [x*c for c in p])
        result.append(poly)
    return result


def shift_y(rows, p):
    """Coefficient polynomials of F(p(u)+v,u) in v."""
    out = [[Disk(0)] for _ in rows]
    for j, row in enumerate(rows):
        for i in range(j, -1, -1):
            out[i] = add(out[i], [comb(j, i)*x for x in row])
            if i:
                row = mul(row, p)
    return out


def transverse(rows, Y=Y):
    """Substitute Y + u v, divide by u² using the three node equations."""
    a, b, c, d, e = shift_y(rows, [Y])
    return [a[2:], b[1:], c, [Disk(0)]+d, [Disk(0), Disk(0)]+e]


def witness(rows, initial, degree=40):
    """Generate a point polynomial near a root. Rigor comes from certify()."""
    p = [initial.point()]
    for _ in range(3):
        f, df, *_ = shift_y(rows, p)
        p[0] = (p[0] - f[0]/df[0]).point()
    slope = shift_y(rows, p)[1][0]
    for k in range(1, degree+1):
        coeffs = [Disk(0)]*(k+1)
        for row in reversed(rows):
            coeffs = add(row, mul(coeffs, p))[:k+1]
        p.append((-coeffs[k]/slope).point())
    return p


def mass(poly):
    return sum(z.upper() for z in poly)


def residual(p, transformed, inv):
    # The polynomial f below is analytic in six normalized parameters.
    # Separate the first differences. An inflated disk bounds its mixed terms.
    def f(inputs):
        rows = quartic(*inputs[:5])
        if transformed:
            rows = transverse(rows, inputs[5])
        out = [Disk(0)]
        for row in reversed(rows):
            out = add(row, mul(out, p))
        return mul(inv, out)

    box = [V0, V1, V2, V3, W, Y]
    centre = [z.point() for z in box]
    base = f(centre)
    total = mass(base)
    for k, z in enumerate(box):
        shifted = centre[:]
        shifted[k] += Disk(z.r)
        total += mass(add(f(shifted), [-x for x in base]))

    scale = 1000000
    big = f([Disk(z.x, z.y, scale*z.r) for z in box])
    return total + ceildiv(8*mass(big), scale**2)


def certify(rows, p, error, transformed):
    """Rouché on every circle |v-p(u)|=error/S for |u|<=1."""
    _, df, c, d, e = shift_y(rows, p)
    inv = [df[0].inverse().point()]
    for k in range(1, 61):
        coeff = sum(z*xi for z, xi in zip(df[1:], reversed(inv)))
        inv.append((-coeff/df[0]).point())
    loss = mass(add(mul(inv, df), [-1]))
    lower = S-loss
    tail = sum(ceildiv(mass(mul(inv, row))*error**k, S**k)
               for k, row in enumerate((c, d, e), 2))
    value = residual(p, transformed, inv)
    print('  residual, linear, tail (10^-9 units)',
          ceildiv(value, S//10**9), lower*error*10**9//(S*S),
          ceildiv(tail, S//10**9))
    assert S*(value + tail) < lower*error


# Chebyshev midpoint numerators in G239/Curve/Loop (real, imaginary).
MIDPOINTS = {
    "unitU": (3016159385457299750476492, -3226304014447778639210728),
    "threeU": (1082468663667371764015240, -1946111969162576434085796),
    "oneU": (1454389161405699222959192, 2047590451455380287212572),
}


def sheets():
    rows = quartic()
    divided = transverse(rows)
    # Midpoint values of unitU, oneU and threeU in the source path model.
    def midpoint(x, y, radius):
        scale = 2*(2**80+51)
        return Disk(x*S//scale, y*S//scale, S//radius+2)
    slope1 = midpoint(*MIDPOINTS["unitU"], 1000)
    slope4 = midpoint(*MIDPOINTS["threeU"], 1000)
    value2 = midpoint(*MIDPOINTS["oneU"], 10000)
    p1 = witness(divided, slope1*H/D)
    p4 = witness(divided, slope4*H/D)
    p2 = witness(rows, value2)
    print("Rouche checks in sheet order 1, 4, 2")
    for p, initial, transformed in ((p1, slope1*H/D, True), (p4, slope4*H/D, True),
                                    (p2, value2, False)):
        assert (p[0]-initial).upper() < S//1000
        certify(divided if transformed else rows, p, S//1000, transformed)
    return p1, p4, p2


def lens(p1, p2):
    """Keep the first exponential branch dominant on the column disk."""
    difference = add(p2, [-Y] + [-x for x in p1])
    # f'(u) = H/(1+A u)^2. Truncate its series at m-1.
    m = 50
    kernel = [H]
    for k in range(1, m):
        kernel.append(-A*kernel[-1]*(k+1)/k)
    derivative = mul(difference, kernel)
    primitive = [Disk(0)] + [z/(k+1) for k, z in enumerate(derivative)]
    # Geometric series and integral of a radial derivative, uniformly in |u| <= 1.
    tail = ceildiv(mass(difference)*102*7**m*(3*m+10), 9*10**(m+1))
    errors = ceildiv(2*S*102, 1000*30)
    # +/- (1+i t)/(1-i t) for t in [-1,1]. Its speed is at most 2.
    steps = 512
    assert S % steps == 0
    peak = 0
    for j in range(-steps, steps+1):
        angle = Disk(0, j*S//steps)
        u = (1+angle)/(1-angle)
        for z in (u, -u):
            q = evaluate(primitive, z)
            peak = max(peak, q.x+q.r)
    bound = peak + ceildiv(mass(derivative), steps) + errors + tail
    print("Primitive upper bound in millionths", ceildiv(bound, S//10**6))
    assert 58*5*bound < 82*S
    assert 10**6*bound <= 269178*S


def segment(j, width):
    """Enclose t in [j,j+1]/width, z(t), R and V (in proof notation)."""
    assert S % (2*width) == 0
    t = Disk((2*j+1)*S//(2*width), 0, S//(2*width))
    direction = D + t*(B + t*E)
    z = W + t*direction
    assert z.lower() > 0 and (z-1).lower() > 0
    cap = (z.lower() + (z-1).lower())**2 - S*S
    assert cap > 0
    R = ceildiv(S*S, isqrt(cap))
    m = 4*S*S - (t*direction-7*I/5).upper()**2
    assert m > 0
    V = ceildiv(R*S, isqrt(m//2))
    return t, z, R, V


def curvature(p1, p4, width=1000):
    """Enclose -height'(t)/(2 v(t) v'(t)) across the rational mesh."""
    assert 18*width % 100 == 0
    bound = 100*S
    diff = add(p1, [-x for x in p4])
    for j in range(-18*width//100, 18*width//100):
        t, z, _, _ = segment(j, width)
        direction = D + t*(B + t*E)
        uu = direction/(H - A*t*direction)
        u = t*uu
        assert u.upper() < S
        derivative = D + t*(2*B + 3*t*E)
        a = -29*(evaluate(diff, u) + Disk(0, 0, 2*S//1000))*uu*derivative
        a = a / ((1+t/3)*(1+2*t/3))
        bound = min(bound, a.x-a.r)
    print("Curvature lower bound in thousandths", bound*1000//S)
    assert bound*1000 >= 53481*S


def decays(t, q):
    # Upper bound, in units 1/S, for exp(-q v(t)^2).
    arg = q*max(0, (t*(1+t/3)).lower())**2//S
    den = S
    for k in range(7, 0, -1):
        den = S + den*arg//(k*S)
    return ceildiv(S*S, den)


def pairs(width=1000):
    assert 18*width % 100 == 0
    parts = [segment(j, width) for j in range(-18*width//100, 18*width//100)]
    peak = [0, 0, 0, 0]
    weights = [(decays(t, 21), decays(t, 12)) for t, *_ in parts]
    for i, (t, z, rt, vt) in enumerate(parts):
        for j, (u, w, ru, vu) in enumerate(parts[:i+1]):
            q = ((D+B*(t+u)+E*(t*t+t*u+u*u))/(1+(t+u)/3)).upper()
            same = ceildiv(q*q*vt*vu, S**3)
            cross = ceildiv((z-w.conj()).upper()*rt*ru, S**2)
            peak[0] = max(peak[0], same)
            peak[1] = max(peak[1], cross)
            peak[2] = max(peak[2], ceildiv(same*weights[i][0]*weights[j][0], S*S))
            peak[3] = max(peak[3], ceildiv(cross*weights[i][1]*weights[j][1], S*S))
    print("Pair bounds in millionths", [ceildiv(x, S//10**6) for x in peak])
    assert all(x*1000 <= y*S for x, y in zip(peak, [1100, 300, 395, 215]))
    assert all(x*10**6 <= y*S for x, y in zip(peak, [1054660, 291959, 392515, 213582]))
