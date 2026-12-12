"""Check the two rational certificates and the irrationality-exponent threshold."""
from fractions import Fraction as Q
import arithmetic
import surface


def main():
    if not __debug__:
        raise RuntimeError('Use Python with assertions enabled.')
    arithmetic.run()
    surface.check()
    lower = Q(2193771, 10**6)
    upper = Q(2188478, 10**6)
    rho = Q(4474, 1000)
    n, b, g, h, k = 40, 6, 6, 3, 1
    assert (b+g, n+b, n+b+g+h, h+k, h-k) == (12, 46, 55, 4, 2)
    degree = Q(n-g-k, n)
    margin = lower-upper
    measure = degree*rho/margin
    assert margin == Q(5293, 10**6)
    assert measure == Q(3691050, 5293) < 698
    print('Degree per n, decay after clearing, exponent', degree, margin, measure)
    print('Coefficient norm upper exponent', degree*rho-margin)


if __name__ == '__main__':
    main()
