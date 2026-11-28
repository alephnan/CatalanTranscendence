"""Optional symbolic identities and numerical diagnostics using the exact affine moments."""

import sys
from math import comb
from pathlib import Path

import mpmath as mp
import sympy as sp

from rounding_recheck import NUMERATOR, check

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "PER-proposal-alephnan-20261122-triangle-hankel"))
from pencil import moment_pairs


def symbolic_derivatives():
    r = sp.symbols("r", positive=True)
    V = 1 - 2*r**2/(1-r)
    L = (2-r)/(2*r**2*(1-r))

    def dx(expr):
        return sp.diff(expr, r)/(2*r)

    # F=(pi/2) atanh(sqrt(V)), so F'=(pi/4) dx(V)/((1-V)*sqrt(V)).
    check(sp.cancel(dx(V)/(1-V) + L) == 0, "first derivative")
    R2 = sp.cancel(dx(L)/L - dx(V)/(2*V))
    R3 = sp.cancel(dx(R2) + R2**2)
    R4 = sp.cancel(dx(R3) + R2*R3)
    x, half = r**2, sp.Rational(1, 2)
    q, b = x*(1-x), 1-2*x
    u = -q*R2/2
    delta0 = x-half+u
    delta1 = u-(u**2+b*u-2*q)*R2/2 - q*(3*u+2*b)*R3/6 - q**2*R4/8
    numerator = sum(value*r**j for j, value in enumerate(NUMERATOR))
    denomin = 192*r**2*(r-2)**3*(r-1)*(r+1)*(2*r-1)**3
    check(sp.cancel(delta0-r*(3*r**3-4*r**2+r-1)/(4*(r-2)*(2*r-1))) == 0,
          "first inverse correction")
    check(sp.cancel(delta1-numerator/denomin) == 0, "second inverse correction")


def density(t):
    return mp.pi/2 * mp.atanh(mp.sqrt(1-2*t/(1-mp.sqrt(t))))


def numerical_checks():
    mp.mp.dps = 70
    moments = moment_pairs(800)
    count = 0
    for numerator, denominator in ((1, 16), (1, 9), (4, 25)):
        x = mp.mpf(numerator)/denominator
        q, b = x*(1-x), 1-2*x
        f1, f2, f3, f4 = [mp.diff(density, x, n) for n in range(1, 5)]
        for delta in (0, 1):
            u = delta+mp.mpf("0.5")-x
            C1 = u*f1+q*f2/2
            C2 = -u*f1 + (u*u+b*u-2*q)*f2/2 + q*(3*u+2*b)*f3/6 + q*q*f4/8
            residuals = []
            for scale in (8, 16, 32):
                m, h = scale*denominator, scale*numerator+delta
                k = m-h
                constant = mass = 0
                for i in range(k+1):
                    weight = (-1)**i*comb(k, i)
                    a, b_i = moments[h+i]
                    constant += weight*a
                    mass += weight*b_i
                root = -constant/mass
                observed = mp.catalan - mp.mpf(root.numerator)/root.denominator
                residuals.append(abs(m*m*(observed-density(x)-C1/m) - C2))
                count += 1
            print(f"x={numerator}/{denominator}, delta={delta}: "
                  + ", ".join(mp.nstr(error, 8) for error in residuals))
    print(f"{count} exploratory absolute residuals |m^2*(lambda-F-C1/m)-C2|.")


if __name__ == "__main__":
    print(f"SymPy {sp.__version__}, mpmath {mp.__version__}")
    symbolic_derivatives()
    print("Three rational-function identities matched, including both inverse corrections.")
    numerical_checks()
