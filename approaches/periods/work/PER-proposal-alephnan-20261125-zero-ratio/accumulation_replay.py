"""Compare negative-index pole residues with the actual finite convolution cutoffs."""

from fractions import Fraction as Q
from math import prod


def valuation(integer):
    return (abs(integer) & -abs(integer)).bit_length()-1 if integer else None


def outer(d, j):
    return prod((Q(-d+i, -2*d+2*i+3) for i in range(1,j)), start=Q(1))


def residue(d):
    def kappa(m):
        return Q(2**(m-1)*prod(range(1,m-1)), prod(range(1,2*m-2,2)))

    # Compare the raw pole sum before cancellation with its positive expression.
    R = sum(outer(d,j)*kappa(d-j) for j in range(1,d-1))-outer(d,d-1)
    assert R == sum(outer(d,j)*kappa(d-j) for j in range(1,d-2)) > 0
    S = sum(outer(d,j) for j in range(1,d+1))
    assert S.numerator % 2 and S.denominator % 2
    A = R/S
    assert valuation(A.numerator)-valuation(A.denominator) >= d-2-d.bit_length()
    return A


def cutoffs(indices):
    """Return 4*C_n, 2*A_n modulo one common power of 2, directly by convolution."""
    endpoint = max(indices)
    precision = endpoint+120
    modulus = 1 << precision
    b = [2]
    sums = [2]
    a, h = 2, 0
    for j in range(1,endpoint+1):
        inverse = pow(2*j+1,-1,modulus)
        h = (h+inverse) % modulus
        a = (-inverse if j==1 else a*(j-1)*inverse) % modulus
        b.append(a*h % modulus)
        sums.append((sums[-1]+a) % modulus)
    result = {n: (sum(b[j]*sums[n-j] for j in range(n+1)) % modulus, sums[n])
              for n in indices}
    return modulus, result


def main():
    cases = [(d,t,u) for d in (5,7) for t,u in ((9,1),(10,1),(11,1),(10,3))]
    indices = {u*2**t-d for d,t,u in cases}
    modulus, pairs = cutoffs(indices)
    for d,t,u in cases:
        y = u*2**t
        A = residue(d)
        numerator, twiceA = pairs[y-d]
        raw_den = 2*twiceA
        assert numerator and raw_den % modulus
        v_r = valuation(numerator)-valuation(raw_den)
        assert v_r == valuation(A.numerator)-valuation(A.denominator)-t
        # The angular check uses only direct convolution coefficients and the
        # residue from the completely separate finite negative-index product.
        diff = (y*numerator*A.denominator-raw_den*A.numerator) % modulus
        if diff:
            v_diff = valuation(diff)-valuation(raw_den*A.denominator)
        else:
            v_diff = modulus.bit_length()-1-valuation(raw_den*A.denominator)
        assert v_diff >= t-1
        print(f"d={d} t={t} u={u} v2(r_n)={v_r} v2((n+d)r_n-A_d)>={v_diff}")
    for d in range(5,64,2):
        residue(d)
    print("Verified 30 nonzero rational residues and eight finite modular convolutions.")


if __name__ == "__main__":
    main()
