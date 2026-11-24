"""Independent rational checks for the golden evaluation and Eisenstein examples."""
from fractions import Fraction as Q
from math import comb, isqrt


def arctan_reciprocal(q, terms=42):
    value = sum(Q((-1)**k, (2*k+1)*q**(2*k+1)) for k in range(terms))
    adjacent = value + Q((-1)**terms, (2*terms+1)*q**(2*terms+1))
    return min(value, adjacent), max(value, adjacent)


def golden():
    scale = 1 << 128
    a = isqrt(5 * scale**2)
    assert a**2 < 5 * scale**2 < (a+1)**2
    q0, q1 = Q(a, scale)-2, Q(a+1, scale)-2
    ar5 = arctan_reciprocal(5)
    ar239 = arctan_reciprocal(239)
    pi0, pi1 = 16*ar5[0]-4*ar239[1], 16*ar5[1]-4*ar239[0]
    # log(phi) = 2 atanh((phi-1)/(phi+1)) = 2 atanh(q).
    terms = 34
    log0 = 2*sum(q0**(2*k+1)/(2*k+1) for k in range(terms))
    log1 = 2*sum(q1**(2*k+1)/(2*k+1) for k in range(terms))
    log1 += 2*q1**(2*terms+1)/((2*terms+1)*(1-q1**2))
    raw0 = sum(q0**(2*k)/(2*k+1)**2 for k in range(terms))
    raw1 = sum(q1**(2*k)/(2*k+1)**2 for k in range(terms))
    raw1 += q1**(2*terms)/((2*terms+1)**2*(1-q1**2))
    closed0 = (pi0**2 - 18*log1**2)/(24*q1)
    closed1 = (pi1**2 - 18*log0**2)/(24*q0)
    assert max(raw0, closed0) <= min(raw1, closed1)
    assert max(raw1, closed1) - min(raw0, closed0) < Q(1, 2**115)
    print('Golden-center direct and closed-form intervals agree within 2^-115.')


def eisenstein():
    assert Q(1, 6)*(1-Q(1,100))**2/(1+Q(1,500))**2 > Q(1,7)
    for d, excluded_degree in ((1000, 2), (10**6, 6)):
        assert sum(comb(d, j)*Q(2,d)**j for j in range(4)) > 5
        assert (4*d)**19 > (7 * 5**excluded_degree)**24
        print(f'd={d}: the short-lift hypothesis would force relative degree > {excluded_degree}.')


if __name__ == '__main__':
    golden()
    eisenstein()
