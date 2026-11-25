"""Replay local sharpness examples, finite contact ranks and the two key constants."""
import argparse
from fractions import Fraction as Q
from math import comb, factorial, gcd, lcm
from pathlib import Path


def multiply(left, right):
    result = {}
    for (i,a), x in left.items():
        for (j,b), y in right.items():
            key = i+j, a+b
            result[key] = result.get(key, 0) + x*y
    return {ij: v for ij, v in result.items() if v}


def poly_product(series, other, length):
    result = [Q(0)] * length
    for i,a in enumerate(series[:length]):
        if a:
            for j,b in enumerate(other[:length-i]):
                result[i+j] += a*b
    return result


def germ(length):
    return [Q((-1)**j, (2*j+1)**2) for j in range(length)]


def powers(degree, length):
    gs = [[Q(1)]]
    f = germ(length)
    for a in range(degree):
        gs.append(poly_product(gs[-1],f,length))
    return gs


def substituted(poly, degree, length):
    gs = powers(degree,length)
    result = [Q(0)] * length
    for (i,a), coeff in poly.items():
        for j,b in enumerate(gs[a][:length-i]):
            result[i+j] += coeff*b
    return result


def local_sharpness():
    checks = 0
    for p in (5,7,11,13,17,19,23):
        ell = (p-1)//2
        t0 = {(j,0): -a for j,a in enumerate(germ(ell))}
        t0[0,1] = 1
        t1 = {ij: p*p*x for ij,x in t0.items()}
        t1[ell,0] = -(-1)**ell
        poly = t1
        for t in range(1, 6):
            r = t*ell+1
            if p*p <= 2*r+1:
                break
            den = lcm(*(x.denominator for x in poly.values()))
            assert den % p
            integral = {ij: int(den*x) for ij,x in poly.items()}
            content = gcd(*integral.values())
            assert content % p
            profile = {ij: val//content for ij,val in integral.items()}
            initial = [sum(c*comb(a,b) for (j,a),c in profile.items() if j==0 and a>=b)
                       for b in range(t+1)]
            assert not any(initial[:t]) and initial[t] % (p*p) == 0 and initial[t] % (p**3)
            series = substituted(profile,t,r+1)
            assert not any(series[:r]) and series[r]
            checks += 1
            poly = multiply(poly,t0)
    return checks


def finite_ranks():
    # Directly count Taylor equations until they determine all coefficients.
    results = []
    for m, d in ((1,1), (3,1), (2,2), (3,2), (2,3), (3,3)):
        rank = (m+1)*(d+1)
        length = 2*rank
        gs = powers(d,length)
        pivots = {}
        for k in range(length):
            row = [gs[a][k-i] if 0<=k-i<len(gs[a]) else Q(0)
                   for i in range(m+1) for a in range(d+1)]
            for j in sorted(pivots):
                if row[j]:
                    pivot = pivots[j]
                    amount = row[j]
                    row = [x-amount*y for x,y in zip(row,pivot)]
            if any(row):
                j = next(j for j,x in enumerate(row) if x)
                pivots[j] = [x/row[j] for x in row]
            if len(pivots)==rank:
                dim = (d+1)*(d+2)//2
                assert 2*k <= 2*dim*m+(dim-1)*(dim+d)
                results.append((m,d,k))
                break
        else:
            raise AssertionError((m,d))
    return results


def constants():
    # log(1+exp(2)) = 2+log(1+exp(-2)); monotone, truncate log at odd/even orders.
    lower_e = sum((Q(2)**j / factorial(j) for j in range(25)), Q(0))
    upper_e = lower_e + Q(2)**25 / factorial(25) / (1-Q(2,26))
    yl,yu = 1/upper_e,1/lower_e
    lower = 2+sum((-1)**(j+1)*yl**j/j for j in range(1,19))
    upper = 2+sum((-1)**(j+1)*yu**j/j for j in range(1,20))
    rows = []
    for s,ratio,h in ((65,Q(19,12),Q(7,10)), (76,Q(3,2),Q(627,1000))):
        a,b = (4*(2*ratio-h-val)/s for val in (upper,lower))
        scale = 10**10
        lower_int = int(a*scale)
        upper_int = -((-b*scale).__floor__())
        assert 0 < upper_int-lower_int <= 2
        rows.append((s,lower_int,upper_int))
    return rows


def exponential_bounds(x, terms=50):
    """Rational bounds for exp(x), for nonnegative x below terms + 2."""
    assert 0 <= x < terms + 2
    lower = sum((x**j / factorial(j) for j in range(terms + 1)), Q(0))
    first_omitted = x**(terms + 1) / factorial(terms + 1)
    upper = lower + first_omitted / (1 - x / (terms + 2))
    return lower, upper


def projected_constants():
    # asinh(exp(c)/4) < x iff 2(exp(x)-exp(-x)) > exp(c).
    rows = ((31, Q(19, 12), Q(7, 10), Q(2870, 100000)),
            (65, Q(19, 12), Q(7, 10), Q(1369, 100000)),
            (76, Q(3, 2), Q(627, 1000), Q(1379, 100000)))
    for s, ratio, h, fraction in rows:
        c = Q(4, 5)
        x = c * ratio - h - s * fraction / 25
        lower, _ = exponential_bounds(x)
        _, upper = exponential_bounds(c)
        assert 2 * (lower - 1 / lower) > upper
    x = Q(19, 3) - Q(302514, 100000)
    lower, _ = exponential_bounds(x)
    _, upper = exponential_bounds(Q(4))
    assert 2 * (lower - 1 / lower) > upper
    scalar_bounds = ((24 * (Q(14, 3) - Q(447558, 100000)), Q(17**17, 7**7 * 20**10)),
                     (4 * (4 - Q(386918, 100000)), Q(27, 16)))
    for x, positive_rational in scalar_bounds:
        lower, _ = exponential_bounds(x)
        assert lower > positive_rational
    return rows


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--check',action='store_true')
    args = parser.parse_args()
    lines = [f'primitive examples attaining v_p(c_t)=2: {local_sharpness()}',
             f'direct contact maxima (y degree, X degree, maximum order): {finite_ranks()}',
             'bounds on forced single-factor contact fraction, scaled by 10^10:']
    lines.extend(f'  s={s}: {lo} < 10^10 fraction < {hi}' for s,lo,hi in constants())
    for s, _, _, fraction in projected_constants():
        lines.append(f'  projected multiplicity >=6, s={s}: contact fraction > {fraction}')
    lines.append('  products of linear profiles, ratio 19/12: height exponent > 3.02514')
    lines.append('  scalar normality for products: height exponent > 4.47558 at 19/12 and > 3.86918 at 3/2')
    text = '\n'.join(lines)+'\n'
    if args.check and text != Path(__file__).with_name('factor-profiles-output.txt').read_text():
        raise SystemExit('factor-profile certificate mismatch')
    print(text,end='')


if __name__ == '__main__':
    main()
