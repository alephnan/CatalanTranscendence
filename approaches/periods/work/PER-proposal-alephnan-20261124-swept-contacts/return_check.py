"""Exact local controls for the two successive prime-class returns."""
from argparse import ArgumentParser
from fractions import Fraction as Q
from math import factorial
from pathlib import Path


def product(a, b, size):
    result = [Q(0)] * size
    for i, x in enumerate(a[:size]):
        if x:
            for j, y in enumerate(b[:size-i]):
                result[i+j] += x*y
    return result


def logarithm(poly, size):
    """Formal log of a polynomial of constant term one, using p (log p)' = p'."""
    assert poly[0] == 1
    deriv = [Q(0)] * size
    for i in range(size-1):
        value = (i+1)*poly[i+1] if i+1 < len(poly) else 0
        deriv[i] = value - sum(poly[j]*deriv[i-j] for j in range(1, min(i+1, len(poly))))
    return [Q(0)] + [Q(deriv[i], i+1) for i in range(size-1)]


def curve(size, x, z, k0):
    """Return y, X, Z, K and one mixed cubic along the formal solution."""
    b = [Q(1)] + [Q(2*(-1)**i) for i in range(1, size)]
    y = [Q(2*(-1)**((i-1)//2)) if i % 2 else Q(0) for i in range(size)]
    angle = [Q((-1)**((i-1)//2), i) if i % 2 else Q(0) for i in range(size)]
    ell = [Q(2, i) if i % 2 else Q(0) for i in range(size)]
    integral = [Q(2, i)*sum(angle[1:i:2]) if i and i % 2 == 0 else Q(0)
                for i in range(size)]
    inner = [a*z + t for a, t in zip(ell, integral)]
    inner[0] += x
    X = product(b, inner, size)
    angle[0] += z
    Z = product(b, angle, size)
    # 1 + u(1-u)/64 = [ (1+v²)² - v(1+v)²/32 ] / (1+v²)².
    nlog = logarithm([1, Q(-1,32), Q(31,16), Q(-1,32), 1], size)
    dlog = logarithm([1, 0, 1], size)
    K = [a-2*t for a,t in zip(nlog, dlog)]
    K[0] += k0
    # X^3+y X Z K + 2 Z^2. The highest w-degree attained is six.
    cube = product(product(X, X, size), X, size)
    mixed = product(product(y, X, size), product(Z, K, size), size)
    square = product(Z, Z, size)
    return [y, X, Z, K, [a+t+2*v for a,t,v in zip(cube, mixed, square)]]


def mod(value, p):
    q = Q(value)
    return q.numerator * pow(q.denominator, -1, p) % p


def return_checks():
    controls = []
    for p in (11, 13, 17, 19):
        chi = (-1)**((p-1)//2)
        count = 0
        for x, z, k in ((3, -2, 5), (Q(5,3), Q(7,2), 0)):
            jets = curve(7*p, x, z, k)
            reduced = [[[mod(p**a * jet[a*p+i], p) for a in range(7)]
                        for i in range(p)] for jet in jets]
            # Seven distinct nodes distinguish every polynomial of degree <= 6.
            for w in range(7):
                expected = curve(p, x+2*z*w+chi*w*w, z+chi*w, k-Q(w,32))
                for component, jet in enumerate(expected):
                    for i, value in enumerate(jet):
                        assert sum(t*pow(w,a,p) for a,t in enumerate(reduced[component][i])) % p == mod(value,p)
                        count += 1
        controls.append(f"p={p}, sign={chi:+d}: {count} reduced Taylor coefficients at interpolation nodes.")
    return controls


def transverse_checks():
    c = Q(-1,32)
    count = 0
    for z, w, chi in ((-3, 2, 1), (7, -1, -1), (2, 5, 1), (0, 3, -1)):
        alpha = Q(7,3)
        x0, z0, k0 = alpha+2*z*w+chi*w*w, z+chi*w, c*w
        x, Z, K = [x0,2*z0,-chi], [z0,-chi], [k0,c]
        zk, kk = product(Z,K,3), product(K,K,3)
        b = [v-2*t/c+chi*k/c**2 for v,t,k in zip(x,zk,kk)]
        b[0] -= alpha
        assert b == [0,4*chi*w,2*chi]
        # Q=1+Z²; compare the first surviving coefficient of B^a Q.
        q = product(Z,Z,3)
        q[0] += 1
        for a in range(1,6):
            q = product(b,q,12)
            assert q[:a] == [0]*a and q[a] == (4*chi*w)**a*(1+z0*z0)
            count += 1
    return count


def finite_rates():
    d, s = 2, 2**96
    # Exact strict upper logarithms via lower exponential Taylor sums.
    for x, endpoint in ((Q(7,10),2), (Q(3),20), (Q(6),192)):
        assert sum(x**i/factorial(i) for i in range(16)) > endpoint
    hs = 1+96*Q(7,10)
    vs = 2*hs+6
    ns = (s+1)*(s+2)*(s+3)//6
    h = 2*(64*(2*hs+3*Q(7,10))+8*Q(7,10))/(ns-8)
    exponent = 2**41*(d*s+1)*(1+98*Q(7,10))
    u = d*(1+exponent)
    tau = 1/(4*(u*vs+3))
    assert u*h < Q(1,4) and h < tau/(16*s)
    t = tau/(16*s*(vs+2))
    power = 1+int(t/(4*h))
    assert power == 231 and 4*d*power < s
    return f"d=2, s=2^96: power of each irreducible factor >= {power}, combined degree >= {4*d*power}."


def main():
    parser = ArgumentParser()
    parser.add_argument("--check", action="store_true")
    args = parser.parse_args()
    if not __debug__:
        raise SystemExit("Run without Python optimization, to enable exact assertions.")
    rows = return_checks()
    rows.append(f"Opposite-class first nonzero coefficients: {transverse_checks()}.")
    rows.append(finite_rates())
    output = "\n".join(rows) + "\n"
    if args.check and Path(__file__).with_name("return-output.txt").read_text(encoding="utf-8") != output:
        raise SystemExit("Return certificate differs from the recorded output.")
    print(output, end="")


if __name__ == "__main__":
    main()
