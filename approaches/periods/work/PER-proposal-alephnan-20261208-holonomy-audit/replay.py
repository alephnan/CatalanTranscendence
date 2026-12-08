"""Exact controls for the ENC review, conductor-three reference and real cusp test."""

from fractions import Fraction as Q
from math import comb, isqrt, lcm
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[4]
sys.path.insert(0, str(ROOT))
from shared.catalan import enclosure


def decimal_box(lo, hi, places):
    scale = 10**places
    return (lo * scale).__floor__(), (hi * scale).__ceil__()


def centered_tail(offset, count):
    a = 2 * offset + 1
    total = Q(0)
    for n in range(count):
        moment = sum(Q((-2)**j * comb(n, j), (a + 2*j)**2)
                     for j in range(n + 1))
        total += Q(2, 3**(n+1)) * moment
    error = Q(1, a*a * 3**count)
    return total - error, total + error


def beta_bounds(offset, terms):
    a = 2 * offset + 1
    product = Q(1, a)
    reciprocal_sum = Q(1, a)
    partial = Q(0)
    for n in range(terms):
        partial += product * reciprocal_sum / 2**(n+1)
        product *= Q(2*n+2, a+2*n+2)
        reciprocal_sum += Q(1, a+2*n+2)
    half = product * reciprocal_sum / 2**(terms+1)
    return partial + half, partial + 2*half


def review_enclosure():
    count = 0
    for k in (0, 1, 2, 7, 55):
        independent_low, independent_high = centered_tail(k, 180)
        for n in (0, 1, 2, 5, 32, 64):
            low, high = beta_bounds(k, n)
            assert (low, high) == enclosure(n, offset=k)
            assert low < independent_low < independent_high < high
            width_cap = Q(1, (2*k+1)**2 * 2**(n+1))
            assert (high-low == width_cap) == (n == 0)
            assert high-low <= width_cap
            count += 1
    for k in range(12):
        left = centered_tail(k, 28)
        right = centered_tail(k+1, 28)
        term = Q(1, (2*k+1)**2)
        assert left[0]+right[0] < term < left[1]+right[1]
    expected = (9159655941772190150455, 9159655941772190150547)
    assert decimal_box(*beta_bounds(0, 64), 22) == expected
    true_box = decimal_box(*centered_tail(0, 70), 28)
    assert true_box == (9159655941772190150546035149, 9159655941772190150546035150)
    print(f"ENC: {count} strict independent containments; 12 shift sums")
    print("N=64 outward integers at scale 10^22:", *expected)
    print("Centered integral at scale 10^28:", *true_box)


def log_unit(value, count=36):
    """Bound log(value) for 1 <= value <= 2 by twice the atanh series."""
    assert 1 <= value <= 2
    s = (value-1) / (value+1)
    low = sum(2*s**(2*k+1) / (2*k+1) for k in range(count))
    tail = 2*s**(2*count+1) / ((2*count+1)*(1-s*s))
    return low, low+tail


def log_bounds(value):
    value = Q(value)
    assert value >= 1
    power = value.numerator.bit_length() - value.denominator.bit_length()
    if 2**power > value:
        power -= 1
    small = log_unit(value/2**power)
    two = log_unit(Q(2))
    return small[0]+power*two[0], small[1]+power*two[1]


def atan_bounds(inverse, terms):
    x = Q(1, inverse)
    first = sum((-1)**k * x**(2*k+1)/(2*k+1) for k in range(terms))
    second = first + (-1)**terms * x**(2*terms+1)/(2*terms+1)
    return min(first, second), max(first, second)


def pi_bounds():
    a, b = atan_bounds(5, 28)
    c, d = atan_bounds(239, 9)
    return 16*a-4*d, 16*b-4*c


def holonomy_numbers():
    types = [0, 2, 2]+[4]*11
    harmonics = [sum(Q(1,k) for k in range(1,j+1)) for j in range(1,7)]
    integral_at_two = 2*sum(harmonics[:5]) + Q(3,2)*harmonics[5]
    assert integral_at_two == Q(843,40)
    tau_sharp_cap = (12+integral_at_two)/98
    assert tau_sharp_cap == Q(27,80)
    tau = sum(Q((2*i+1)*b, 14**2) for i,b in enumerate(types)) + tau_sharp_cap
    assert tau == Q(16603, 3920)
    radius = 256*Q(5448339453535586608000000000, 8658833407565631122430056127)
    low, high = log_bounds(radius)
    cap = Q(11845, 1000)
    bound = decimal_box(cap/(high-tau), cap/(low-tau), 9)
    assert bound == (13993752895, 13993752896)
    assert 14*(low-tau) > cap
    print("CDT reference using J <= 11.845, rank cap at scale 10^9:", *bound)

    terms = 64
    gauss = sum(Q(comb(2*j, j)**2, 32**j) for j in range(terms))
    # Each hypergeometric coefficient is at most one.
    pi_lo, pi_hi = pi_bounds()
    c_lo = pi_lo*gauss**2/2
    c_hi = pi_hi*(gauss+Q(2, 2**terms))**2/2
    c_box = decimal_box(c_lo, c_hi, 12)
    assert c_box == (2188439615226, 2188439615227)
    deficit = decimal_box(Q(3, 2)-log_bounds(c_hi)[1],
                          Q(3, 2)-log_bounds(c_lo)[0], 9)
    assert deficit == (716811214, 716811215)
    print("Conductor 4 C* at scale 10^12:", *c_box)
    print("3/2 - log(C*) at scale 10^9:", *deficit)


def ode_coefficients(maximum, first_three):
    coefficients = list(map(Q, first_three))
    for n in range(3, maximum+1):
        new = ((4-32*(n-1)**2)*coefficients[-1]
               - 256*(n-2)**2*coefficients[-2]) / n**2
        coefficients.append(new)
    return coefficients


def interior_connection():
    """Evaluate the four source germs independently of the ENC endpoints."""
    a_coeff = ode_coefficients(128, (1, 4, -28))
    b_coeff = ode_coefficients(128, (0, 1, -3))
    for n in range(2, 129):
        determinant = b_coeff[n]*a_coeff[n-1] - b_coeff[n-1]*a_coeff[n]
        assert determinant == Q(64*256**(n-2), n*n*(n-1)**2)
    w = Q(7,8)
    t, z = w*w, 1-w*w

    def gauss_at(y, count):
        partial = sum(Q(comb(2*j,j)**2,16**j)*y**j for j in range(count))
        return w*partial, w*(partial+y**count/(1-y))

    a_lo, a_hi = gauss_at(z, 16)
    c_lo, c_hi = gauss_at(t, 80)
    d_sum = sum(Q(4**j, (2*j+1)*comb(2*j,j))**2*t**j for j in range(80))
    d_lo, d_hi = -t*(d_sum+t**80/(1-t))/4, -t*d_sum/4
    b_mid = sum(value*(-z/16)**n for n,value in enumerate(b_coeff[:42]))
    # For b_n in z=-16x the recurrence multipliers are bounded by 2 and 1.
    # Induction gives |b_n| <= (5/2)^n/40 for n>=1.
    ratio = 5*z/2
    b_err = ratio**42/(40*(1-ratio))
    pi_lo, pi_hi = pi_bounds()
    n_lo = d_lo+pi_lo**2*c_lo/16-b_mid-b_err
    n_hi = d_hi+pi_hi**2*c_hi/16-b_mid+b_err
    assert n_lo > 0
    bounds = decimal_box(n_lo/a_hi, n_hi/a_lo, 8)
    assert bounds == (45798279, 45798280)
    print("Real connection (D+pi^2 C/16-B)/A at x=-15/1024, scale 10^8:", *bounds)


def change_parameter(series):
    """Substitute h=z/(1+4z^2). Its formal inverse is also integral."""
    maximum = len(series)-1
    answer = [Q(0)]*(maximum+1)
    answer[0] = series[0]
    for n in range(1, maximum+1):
        if series[n]:
            for k in range((maximum-n)//2+1):
                answer[n+2*k] += series[n] * (-4)**k * comb(n+k-1, k)
    return answer


def parity_series(maximum):
    m = maximum//2
    b_x = ode_coefficients(m, (0, 1, -3))
    even = [Q(0)]*(maximum+1)
    for k in range(m+1):
        even[2*k] = (-1)**k * b_x[k]

    # sqrt(1-16h^2) and the series for D(16h^2), after its odd prefactor.
    root = [Q(1)]
    for j in range(1, m+1):
        root.append(root[-1]*Q(8*(2*j-3), j))
    shifted_moments = [16**j * Q(4**j, (2*j+1)*comb(2*j, j))**2
                       for j in range(m+1)]
    odd = [Q(0)]*(maximum+1)
    for k in range((maximum+1)//2):
        odd[2*k+1] = -sum(root[k-j]*shifted_moments[j] for j in range(k+1))
    return change_parameter(even), change_parameter(odd)


def odd_part(n):
    return n // (n & -n)


def prime(n):
    return n >= 2 and all(n % k for k in range(2, isqrt(n)+1))


def residue(x, p):
    assert x.denominator % p
    return x.numerator * pow(x.denominator, -1, p) % p


def parity_controls():
    maximum = 254
    even, odd = parity_series(maximum)
    den_even = den_odd = 1
    odd_lcm = [1]
    for n in range(1, maximum+1):
        odd_lcm.append(lcm(odd_lcm[-1], odd_part(n)))
        den_odd = lcm(den_odd, odd[n].denominator)
        den_even = lcm(den_even, even[n].denominator)
        assert den_odd == odd_lcm[n]**2
        assert odd_part(den_even) == odd_lcm[n//2]**2
        if n in (16, 32, 64):
            e = decimal_box(*[v/n for v in log_bounds(odd_part(den_even))], 6)
            o = decimal_box(*[v/n for v in log_bounds(den_odd)], 6)
            print(f"N={n}, log(prefix denominator)/N times 10^6: even {e}, odd {o}")
    count = 0
    for p in range(3, maximum+1, 2):
        if not prime(p):
            continue
        q = p
        while q <= maximum:
            character = (-1)**((q-1)//2)
            assert residue(q*q*odd[q], p) == p-1
            if q+2 <= maximum:
                assert residue(q*q*odd[q+2], p) == 4 % p
            if 2*q <= maximum:
                assert residue(q*q*even[2*q], p) == -character % p
            q *= p
            count += 1
        if 2*(p+2) <= maximum:
            rows = [(residue(p*p*even[2*n], p), residue(p*p*odd[n], p))
                    for n in (p, p+1, p+2)]
            chi = (-1)**((p-1)//2)
            assert rows == [(-chi % p, p-1), (4*chi % p, 0), (-4*chi % p, 4 % p)]
            determinant = rows[1][0]*rows[2][1] - rows[1][1]*rows[2][0]
            assert determinant % p == 16*chi % p != 0
            if p <= 7:
                print(f"p={p}: aligned rows {rows}; determinant mod p={determinant % p}")
    assert odd[1:10:2] == [Q(-1), Q(44,9), Q(-2384,225), Q(419264,11025),
                           Q(-11305216,99225)]
    print(f"Parity: both cumulative denominator controls through {maximum}; {count} odd prime powers")


if __name__ == "__main__":
    review_enclosure()
    holonomy_numbers()
    interior_connection()
    parity_controls()
