"""Exact checks of the pullback and the dyadic endpoint normalization."""

from fractions import Fraction
from math import comb, factorial


def dyadic_residue(number, modulus):
    assert number.denominator % 2 == 1
    return number.numerator * pow(number.denominator, -1, modulus) % modulus


def moment(j):
    return Fraction(4**j, (2*j+1)*comb(2*j,j))


def raw_coefficient(k):
    if k == 0:
        return Fraction(1)
    return sum(Fraction((-1)**j*comb(k-1,j-1), 2**k*(2*j+1)**2)
               for j in range(1,k+1))


def transformed_coefficient(k):
    # (2-u) times c_j u^j (2-u)^j / (2(2j+1)).
    return sum(moment(j)*Fraction((-1)**(k-j)*comb(j+1,k-j)*2**(2*j+1-k),
                                  2*(2*j+1))
               for j in range(k//2,k+1) if 0 <= k-j <= j+1)


def normalized_euler(k):
    values = [1]
    for a in range(1,k+1):
        values.append(-sum(comb(a,t)*values[t] for t in range(a) if (a-t)%2 == 0))
    return values[-1]


def weight_at_one(k):
    values = [(2*t+1)**k for t in range(1,k+2)]
    total = Fraction(1)
    for j in range(1,k+2):
        total += Fraction((-1)**j*values[0],2**j)
        values = [b-a for a,b in zip(values,values[1:])]
    return total


def main():
    for k in range(46):
        assert raw_coefficient(k) == transformed_coefficient(k)
    for k in range(31):
        assert 2*weight_at_one(k) == normalized_euler(k)

    # Bound v2([u^k]f)>=v2((k-1)!)-1 for all k>=1 using the
    # finite-difference proof. Its increasing lower bound certifies the tail.
    cutoff = 150
    bits = 120
    modulus = 2**bits
    assert (cutoff-1) - (cutoff-1).bit_count() >= bits
    raw = 2*sum(raw_coefficient(k) for k in range(cutoff))
    ramanujan = sum(moment(j)/(2*j+1) for j in range(cutoff))
    reflected = -sum(moment(j)**2 for j in range(cutoff))
    assert 2*cutoff-cutoff.bit_count() >= bits
    expected = int("e635118835d684c6835894948845db",16)
    assert all(dyadic_residue(a,modulus) == expected for a in (raw,ramanujan,reflected))
    # Exact algebraic checks for the positive constant in (4).
    # Bound 3+sqrt(8) from below and e^(9/5) by the exponential
    # series and a geometric upper estimate on its tail.
    lower = Fraction(5828,1000)
    assert (lower-3)**2 < 8
    x = Fraction(9,5)
    degree = 14
    upper_exp = sum(x**i/factorial(i) for i in range(degree+1))
    upper_exp += x**(degree+1)/factorial(degree+1)/(1-x/(degree+2))
    assert lower**19 * 2**7 > (4*upper_exp)**12
    print("46 rational pullback coefficients and 31 integer-weight interpolants checked")
    print(f"three independent truncations give 2 eta = 0x{expected:x} modulo 2^{bits}")
    print("the high-contact scalar height rate exceeds 1.80 at 19/12")


if __name__ == "__main__":
    main()
