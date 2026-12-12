"""Replay the G239 minor bounds. Python 3.10+, standard library only."""
import argparse
import math
import re
from fractions import Fraction as Q
from pathlib import Path

import curve


def log_box(x):
    """Rational bounds for log(x) when 0 < x <= 1, via atanh."""
    assert 0 < x <= 1
    shift = 0
    while x < Q(1, 2):
        x *= 2
        shift += 1

    def log_lower(y):
        assert 1 <= y <= 2
        q = (y-1)/(y+1)
        return 2*sum(q**k/k for k in range(1, 32, 2))

    hi = -log_lower(1/x) - shift*log_lower(Q(2))
    # Every atanh series has q <= 1/3. Its first omitted power is 33.
    tail = Q(2, 33*3**33) / (1-Q(1, 9))
    return hi - (1+shift)*tail, hi


def tangent(a, A, c, x, y, large):
    """Evaluation and gradient enclosures at a support point."""
    delta = Q(11, 10)
    edge = Q(1, 5)
    assert A*edge < 2*a*c
    assert A*58 < 2*a
    assert x <= edge and y <= edge

    def log_term(t):
        return log_box(A*t/(2*a))

    def value(t):
        return t*(delta+t*(log_term(t)[1]/2-Q(3, 4)))

    def box_gradient(t, u):
        return tuple(delta + t*(l-1) + u*h
                     for l, h in zip(log_term(t), log_box(c)))

    bound = value(x) + value(y) + x*y*log_box(c)[1]
    if large:
        assert x == edge and box_gradient(x, 0)[1] < 0
    # Maximize the upper tangent on the edge or square. An increment
    # to the left requires a lower bound for the corresponding gradient.
    for t, u in [(y, x)] + ([] if large else [(x, y)]):
        lo, hi = box_gradient(t, u)
        bound += max(-t*lo, (edge-t)*hi)
    ceiling = curve.ceildiv(bound.numerator*10**6, bound.denominator)
    print("Tangent upper bound in millionths", ceiling)
    assert ceiling <= (111248 if large else 112642)
    assert bound < Q(113, 1000)


def controls():
    degree, eta, rho = 53, Q("54.68745"), Q("278.376313578")
    omega, delta = Q(3, 5), Q("0.00000029")
    v7 = degree*rho/(eta-4*degree*delta)
    assert Q("269.78696") < v7 < Q("269.787") < 270
    for exponent in (Q("269.787"), Q(270)):
        lam = exponent/rho
        assert 0 < omega < lam and 0 < delta < Q(1, 3) and 0 < eta < 2*degree
        assert (lam-omega)*(eta+2*degree*(1-3*delta)) > degree
        assert 2*(omega-delta*(2*lam-omega)) > 1
        assert eta*lam > degree+4*degree*delta*lam
    degree, rho = Q(211, 4), Q("265.483")
    eta = Q("6519.75127") - Q("6461.151039")
    assert degree*rho/eta < Q("238.9791")
    print(f"Source rate controls v7 {float(v7):.9f}, G239 {float(degree*rho/eta):.9f}")
    # First control the part of the loop outside the critical arcs.
    assert 40 - (8 + 58*Q(".002")*16)/2 > 35
    assert 3 - (1 + 58*Q(".0011")*16)/2 > Q("1.98")
    assert 35 * Q(".18")**2 > Q("1.1")
    assert 53 - (21+12)*Q(1, 5) >= 46
    tangent(53, Q("1.1"), Q(".30"), Q(".2"), Q(".11"), True)
    tangent(46, Q(".395"), Q(".215"), Q(".10767"), Q(".10767"), False)
    rho -= Q("1.1")
    assert eta - degree*rho/Q("238.5225") > Q(".1311002")
    assert eta - degree*rho/Q("238.45") > Q(".1133228")
    eta -= Q(".113")
    mu = Q("238.45")
    assert degree/eta < Q(".901907") < Q(".901910") < mu/rho
    assert degree*rho/eta < mu < Q("238.5225")
    print(f"New ratio {float(degree*rho/eta):.9f}, normalized gap {float(eta):.6f}")


def samples():
    # Display only. Evaluate the finite product for two equal groups.
    print("N k log-Gaussian-factor/N² log((dN)!)/N²")
    for N in (4000, 16000, 64000):
        k = N*108//1000
        log_integral = (k/2 * math.log(math.pi) - k*k/2 * math.log(46*N)
                        - k*(k-1)/2 * math.log(2)
                        + math.fsum(math.lgamma(j+1) for j in range(1, k+1)))
        both = (2*k*N*1.1 + k*k*math.log(.215) + k*(k-1)*math.log(.395)
                + 2*log_integral)
        print(N, k, f"{both/N**2:.8f}", f"{math.lgamma(211*N//4+1)/N**2:.8f}")


def check_inputs(path):
    """Optional transcription check of two files at the cited upstream revision."""
    base = path / "lean-4.37/CatalanCore/Uniform/Root/G239/Curve/Loop"
    unit = (base / "CompactUnitData.lean").read_text(encoding="utf8")
    root = (base / "RootData.lean").read_text(encoding="utf8")

    def raw(name):
        lines = (unit+"\n"+root).splitlines()
        line, = [s for s in lines if s.startswith("def "+name+" :")]
        if name in curve.MIDPOINTS:
            assert "Kernel.Poly := ⟨88,8,0,127,255," in line
        return [int(x, 16) for x in re.findall(r"-?0x[0-9a-f]+", line)]

    scale, = raw("unitScale")
    assert scale == 2**80+51
    assert "def familyDelta : ℕ := unitScale/200000000+1" in root
    radius = scale//200000000 + 1
    coords = raw("unitCentre")
    assert len(coords) == 10
    for z, i in zip((curve.V0, curve.V1, curve.V2, curve.V3, curve.W, curve.Y),
                    (0, 1, 2, 3, 6, 8)):
        def distance(value, j):
            extra = radius if j == 0 else 5*radius
            return abs(scale*value - curve.S*coords[j]) + curve.S*extra
        dx = distance(z.x, i)
        dy = distance(z.y, i+1) if i >= 6 else 0
        assert dx*dx+dy*dy <= (scale*z.r)**2

    def centre_value(n):
        # T_j(0) cycles through 1,0,-1,0.
        return sum((((n >> (88*i)) % 2**88) - 2**87)
                   * (1, 0, -1, 0)[abs(i-127) % 4] for i in range(255))

    for key, values in curve.MIDPOINTS.items():
        assert tuple(centre_value(n) for n in raw(key)) == values
    print("Upstream loop box and three midpoint numerators match.")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--source", type=Path, help="local root of the cited Litsey source")
    args = parser.parse_args()
    if args.source:
        check_inputs(args.source)
    controls()
    samples()
    p1, p4, p2 = curve.sheets()
    curve.lens(p1, p2)
    curve.curvature(p1, p4)
    curve.pairs()
