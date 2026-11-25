"""Certify numerical inequalities for simultaneous Taylor matching over Q."""
from fractions import Fraction as Q
from math import isqrt


def positive_log_bounds(value, terms=80):
    """Bound log(value) by the atanh series and a geometric remainder."""
    if value < 1:
        raise ValueError("the positive-term logarithm bound requires value >= 1")
    ratio = (value - 1) / (value + 1)
    partial = 2 * sum(ratio**(2*j+1) / (2*j+1) for j in range(terms))
    first = 2 * ratio**(2*terms+1) / (2*terms+1)
    return partial, partial + first / (1-ratio**2)


def harmonic(n):
    return sum(Q(1,k) for k in range(1,n+1))


def main():
    s, lam, h = 76, Q(3,2), Q(627,1000)
    grid = 10**14
    root = isqrt(8*grid**2)
    assert root**2 < 8*grid**2 < (root+1)**2
    log_two_lo, log_two_hi = positive_log_bounds(Q(2))
    log_rho_lo, _ = positive_log_bounds(3 + Q(root,grid))
    _, log_rho_hi = positive_log_bounds(3 + Q(root+1,grid))
    denom = s + 1 - 2*lam
    cost = 2*lam**2*(harmonic(s) + harmonic(s-1))
    c_lo = (cost + 2*lam*log_two_lo) / denom
    c_hi = (cost + 2*lam*log_two_hi) / denom
    L_lo = lam*log_rho_lo - 2*log_two_hi
    L_hi = lam*log_rho_hi - 2*log_two_lo
    assert Q(625011,10**6) < c_lo <= c_hi < Q(625012,10**6) < h
    assert h < Q(628913,10**6) < L_lo/2 <= L_hi/2 < Q(628914,10**6)
    # L/lambda^2 <= log(rho)^2/(4*log(4)) < 1 for every lambda.
    assert log_rho_hi**2 < 8*log_two_lo
    print("s=76, lambda=3/2, h=627/1000, both Taylor orders floor(3n/2)")
    print("625011/10^6 < c < 625012/10^6 < h < 628913/10^6 < L/2 < 628914/10^6")
    print("Certified with 80 rational logarithm terms and a 10^-14 square-root grid.")


if __name__ == "__main__":
    main()
