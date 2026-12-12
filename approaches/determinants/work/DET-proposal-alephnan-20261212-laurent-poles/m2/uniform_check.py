"""Check affine restrictions of the normalized two-variable minors."""
from fractions import Fraction as Q
from math import isqrt

import finite


LINES = ((0, 0, 1, 0), (0, 0, 0, 1), (7, 0, 1, -4),
         (0, 7, 5, -4), (-5, 0, -9, 5))


def normalized(at_zero, at_one, n, r):
    """Use exact affine dependence on kappa before and after elimination."""
    size = len(at_zero)
    for low, high in zip(at_zero, at_one):
        intercept, dx = low[:size], low[size:]
        assert dx == high[size:]
        dk = [v-u for u, v in zip(intercept, high)]
        for j in range(r):
            assert intercept[n+j] == 0 and 4*dk[n+j] == dx[j]
            intercept[n+j] = dk[n+j]
            dk[n+j] = 0
        yield intercept, dx, dk


def restriction(block, line, p):
    def residue(v):
        return v.numerator * pow(v.denominator, -1, p) % p

    x, k, s, t = line
    rows = []
    for a, b, c in block:
        constant = [residue(u+x*v+k*w) for u, v, w in zip(a, b, c)]
        slope = [residue(s*v+t*w) for v, w in zip(b, c)]
        rows.append(constant+slope)
    return finite.modular(rows, p)


def check():
    if not __debug__:
        raise RuntimeError("Use Python with assertions enabled.")
    assert Q(2607750500, 10981803)-1 == Q(2596768697, 10981803) < Q("236.462")
    for shape in finite.SHAPES:
        n, _, _, _, _, r, _, _ = shape
        zero = finite.matrix(*shape, kappa=Q(0))
        one = finite.matrix(*shape, kappa=Q(1))
        full, reduced = [list(normalized(a, b, n, r)) for a, b in zip(zero, one)]
        for p in (1000003, 1000033):
            assert all(p % i for i in range(2, isqrt(p)+1))
            print("n, p, degree", n, p, n-r)
            for line in LINES:
                small = restriction(reduced, line, p)
                large = restriction(full, line, p)
                for coef in (small, large):
                    assert coef and coef[0] and coef[n-r]
                    assert not any(coef[n-r+1:])
                sign = 1 if small[0] == large[0] else -1
                assert all((x-sign*y) % p == 0 for x, y in zip(small, large))
                print(*line, sign, small[0], small[n-r])


if __name__ == "__main__":
    check()
