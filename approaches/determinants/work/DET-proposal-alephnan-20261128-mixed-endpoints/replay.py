"""Exact mixed-endpoint checks for the real Catalan criterion."""

import argparse
import json
import sys
from fractions import Fraction
from functools import cache
from itertools import islice, permutations
from math import factorial, gcd, isqrt, prod
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[3]))
from shared.catalan import enclosure, polynomial_interval

F = Fraction


def v2_integer(number):
    if not number:
        raise ValueError("the zero valuation is infinite")
    return (number & -number).bit_length() - 1


def v2(value):
    value = F(value)
    return v2_integer(value.numerator) - v2_integer(value.denominator)


def at_two(value):
    return F(2) ** -v2(value) if value else F(0)


def axis_data(last):
    """Build the WZ vertical axis by rational multiplication."""
    data = []
    start = F(0)
    step = F(1)
    for n in range(last + 1):
        data.append((start, step))
        start += step * F(40*n*n + 56*n + 19, 2*(4*n+3)**2)
        step *= -F(16*(n+1)**2*(2*n+2)*(2*n+1), (4*n+3)**2*(4*n+5)**2)
    return data


def row_segment(axis, n, last):
    start, step = axis[n]
    for k in range(last + 1):
        yield start, step
        start += step
        step *= -F((2*k+1)**2, (2*k+4*n+3)**2)


def endpoint(axis, n, k):
    return next(islice(row_segment(axis, n, k), k, None))


def horizontal_direct(n, k):
    numerator = (-1)**(n+k)*2**(4*n)*factorial(n)**2*factorial(2*n)
    return F(numerator, prod((2*k+2*j+1)**2 for j in range(2*n+1)))


def bottom_path(n, k):
    answer = sum((F((-1)**j, (2*j+1)**2) for j in range(k)), F(0))
    for s in range(n):
        numerator = 40*s*s + 56*s + 19 + 24*s*k + 16*k + 4*k*k
        answer += horizontal_direct(s, k) * F(numerator, 2*(2*k+4*s+3)**2)
    return answer


def predicted_distance(n, k, gap):
    base = 8*n - 3*n.bit_count()
    if gap % 2:
        return base
    half = gap//2
    return base + 3 + v2_integer(half) + v2_integer(k+n+half)


def separation(axis):
    same = different = direct = 0
    largest_bonus = (0, 0, 0, 0)
    rows = []
    for n in range(21):
        row = list(row_segment(axis, n, 65))
        rows.append(row)
        for k in range(33):
            for gap in range(1, 33):
                actual = v2(row[k+gap][0] - row[k][0])
                assert actual == predicted_distance(n, k, gap)
                bonus = actual - (8*n-3*n.bit_count())
                if bonus > largest_bonus[0]:
                    largest_bonus = (bonus, n, k, gap)
                same += 1
        if n <= 7:
            for k in range(19):
                r, f = row[k]
                assert r == bottom_path(n,k)
                assert f == horizontal_direct(n,k)
                direct += 1
    for n in range(1, 20):
        for m in range(n+1, 21):
            for k in (0,5,13,31):
                for ell in (0,7,16,32):
                    assert v2(rows[n][k][0] - rows[m][ell][0]) == 8*n-3*n.bit_count()-1
                    different += 1
    means = centered = 0
    for a in range(-8, 9):
        for length in range(1, 26):
            values = [a+2*h for h in range(length)]
            for j in range(16):
                total = sum(x**j for x in values)
                if total:
                    assert v2(F(total, length)) >= 0
                means += 1
            center = a+length-1
            if center:
                for m in range(8):
                    total = sum(x**(2*m+1) for x in values)
                    assert v2(F(total, length*center)) >= 0
                    centered += 1
    return {"same_row":same, "different_row":different, "bottom_paths":direct,
            "integer_means":means, "centered_odd_means":centered,
            "largest_excess_n_k_gap":largest_bonus}


def coordinates(first, second):
    a, q = first.numerator, first.denominator
    b, s = second.numerator, second.denominator
    vector = (q*s,a*s,q*b,a*b)
    assert gcd(*vector)==1
    return vector


def forms_at_infinity(x, target):
    d,u,v,w = x
    return (d, u-target*d, v-target*d, w-target*(u+v)+target**2*d)


def forms_at_two(x):
    d,u,v,w = x
    return d,u,u-v,w


def floor_fraction(x):
    return x.numerator//x.denominator


def ceil_fraction(x):
    return -floor_fraction(-x)


def logarithmic_bits(value):
    """Return the two consecutive rational powers of two enclosing a value."""
    value = F(value)
    assert value > 0
    exponent = value.numerator.bit_length() - value.denominator.bit_length()
    if value < F(2)**exponent:
        exponent -= 1
    assert F(2)**exponent <= value < F(2)**(exponent+1)
    return [exponent, exponent+1]


def forms_and_polynomials(axis):
    g_interval = enclosure(550)
    fixtures = [
        (1,0,1,1), (1,1,1,3), (1,0,2,1), (1,2,5,3), (2,1,5,2),
        (2,1,10,7), (3,2,15,10), (4,0,5,4), (5,1,5,8), (7,6,8,3),
    ]
    records = []
    checks = 0
    for n,k,m,ell in fixtures:
        (r,f),(s,h) = endpoint(axis,n,k),endpoint(axis,m,ell)
        x = coordinates(r,s)
        d,u,v,w = x
        assert max(map(abs,x)) == max(abs(r.numerator),r.denominator)*max(abs(s.numerator),s.denominator)
        if n >= 2 and m >= 2:
            assert max(map(abs,x)) == d
        distance = v2(r-s)
        local_product = prod(map(at_two,forms_at_two(x)))
        assert local_product==F(2)**(-5-distance)
        for test in (F(7,8),F(17,19),F(59,64),F(113,128)):
            arch = prod(map(abs,forms_at_infinity(x,test)))
            scalar = r.denominator**2*abs(r-test)*s.denominator**2*abs(s-test)
            assert arch==scalar**2
            assert arch*local_product==(scalar**2)*F(2)**(-5-distance)
            checks += 1
        coeff = [w,-u-v,d]
        assert gcd(*coeff)==1 and coeff[-1]>0
        left,right = polynomial_interval(coeff,g_interval)
        precision = 2**72
        outward = [floor_fraction(precision*left),ceil_fraction(precision*right)]
        assert outward[0]>0 or outward[1]<0
        # A direct integral enclosure checks the two-sided rational cutoff.
        intervals = [(g_interval[0]-value,g_interval[1]-value) for value in (r,s)]
        errors = []
        for lo,hi in intervals:
            assert lo*hi > 0
            errors.append(sorted((abs(lo),abs(hi))))
        z = F(2)**(-5-distance)*(d**2*f*h)**2
        low = local_product*(d**2*errors[0][0]*errors[1][0])**2
        high = local_product*(d**2*errors[0][1]*errors[1][1])**2
        assert z/16 < low <= high < z
        records.append({"n_k_m_ell":[n,k,m,ell],"ascending":coeff,"degree":2,
                        "height":max(map(abs,coeff)),"l1":sum(map(abs,coeff)),
                        "P_G_times_2_to_72_outward":outward,
                        "W":distance,"tensor_upper_log2":logarithmic_bits(z)})
    return {"exact_form_products":checks,"polynomials":records}


def determinant4(rows):
    value = 0
    for order in permutations(range(4)):
        inversions = sum(x>y for i,x in enumerate(order) for y in order[i+1:])
        value += (-1)**inversions * prod(rows[j][i] for j,i in enumerate(order))
    return value


def primes(first, last):
    return [p for p in range(max(3,first),last+1)
            if all(p%d for d in range(2,isqrt(p)+1))]


def protected(n,k,p):
    return (k+(p-1)//2)%p + (2*n)%p < p


def common_reductions(axis):
    """Try independent compact slope configurations and finite numerator exceptions."""
    checked = omitted = 0
    witnesses = []
    excluded = []
    coarse_cache = {}
    for n in range(12,49):
        indices = ((n,0),(n,n//2),(n,n),(4*n//3,2*n//3),
                   (2*n,n//3),(3*n,5*n//2))
        endpoints = [(i,j,endpoint(axis,i,j)[0]) for i,j in indices]
        for first,(a,b,r) in enumerate(endpoints):
            for c,d,s in endpoints[first+1:]:
                x = coordinates(r,s)
                for p in primes(max(7,3*n//4),2*n):
                    legal = True
                    for row,column in ((a,b),(c,d)):
                        u,v = divmod(row,p)
                        m = (column+(p-1)//2)//p
                        if p <= 2*abs(2*m-1)+8*(u+2) or not protected(row,column,p):
                            legal = False
                            break
                        coarse_key = (u,m,2*v//p)
                        if coarse_key not in coarse_cache:
                            start,step = endpoint(axis,u,m)
                            coarse_cache[coarse_key] = start+F(coarse_key[2],2)*step
                        coarse = coarse_cache[coarse_key]
                        if coarse.numerator%p==0:
                            legal = False
                            omitted += 1
                            break
                    if not legal:
                        if (r.denominator%p == 0) != (s.denominator%p == 0):
                            if len(excluded)<3 and not any(item[-1]==p for item in excluded):
                                excluded.append([a,b,c,d,p])
                        continue
                    assert r.denominator%(p*p)==0 and r.denominator%(p**3)!=0
                    assert s.denominator%(p*p)==0 and s.denominator%(p**3)!=0
                    assert all(value%p==0 for value in x[:3]) and x[3]%p
                    checked += 1
                    if len(witnesses)<5 and not any(item[-1]==p for item in witnesses):
                        witnesses.append([a,b,c,d,p])
    assert checked and excluded
    return {"simultaneously_protected":checked,"coarse_numerator_exceptions":omitted,
            "positive_examples_n_k_m_ell_p":witnesses,
            "only_one_denominator_divisible_examples_n_k_m_ell_p":excluded}


def fixed_ray(axis):
    threshold = 3_051_642
    scale = F(19**114,5**30*7**84*2**28)
    assert threshold**7 < scale < (threshold+1)**7
    fixtures = sorted(set(range(1,21)) | {24,32,48,64,96,112,128,144,160,176,192})
    vectors = []
    rows = []
    shared = hits = determinant_checks = 0
    for n in fixtures:
        k,m,ell = 5*n//7,5*n,25*n//7
        (r,f),(s,h) = endpoint(axis,n,k),endpoint(axis,m,ell)
        x = coordinates(r,s)
        q,big_q = r.denominator,s.denominator
        total = x[0]
        distance = v2(r-s)
        assert distance==8*n-3*n.bit_count()-1
        z = F(2)**(-5-distance)*(total**2*f*h)**2
        if n <= 20:
            vectors.append(x)
            if len(vectors)>=4:
                assert determinant4(vectors[-4:])
                determinant_checks += 1
        protected_primes = []
        # At very small indices a proportional prime can divide the coarse numerator.
        for p in primes(20*n//21+1, (50*n-1)//51):
            assert 20*n < 21*p and 51*p < 50*n
            assert protected(n,k,p) and protected(m,ell,p)
            if p <= 2*abs(2*((ell+(p-1)//2)//p)-1)+8*(m//p+2):
                continue
            assert q%(p*p)==0 and q%(p**3)!=0
            assert big_q%(p*p)==0 and big_q%(p**3)!=0
            assert x[3]%p and all(value%p==0 for value in x[:3])
            protected_primes.append(p)
            shared += 1
        meets = total <= threshold**n
        hits += meets
        if n in (1,2,4,8,16,32,64,96,128,160,192):
            rows.append({"n":n,"q1_bits":q.bit_length(),"q2_bits":big_q.bit_length(),
                         "common_divisor_bits":gcd(q,big_q).bit_length(),
                         "Q_bits":total.bit_length(),"cutoff_bits":(threshold**n).bit_length(),
                         "meets_integer_cutoff":meets,
                         "first_scalar_upper_log2":logarithmic_bits(q*q*abs(f)),
                         "second_scalar_upper_log2":logarithmic_bits(big_q*big_q*abs(h)),
                         "tensor_upper_log2":logarithmic_bits(z),
                         "shared_interval_primes_checked":protected_primes})
    return {"integer_cutoff":threshold,"rows_tested":fixtures,
            "finite_cutoff_hits":hits,"nonzero_4_by_4_determinants":determinant_checks,
            "shared_squared_primes":shared,"samples":rows}


def add(a,b):
    return a[0]+b[0],a[1]+b[1]


def scale(c, interval):
    values = (c*interval[0], c*interval[1])
    return min(values),max(values)


@cache
def unit_log(x):
    assert 1 <= x <= 2
    z = (x-1)/(x+1)
    terms = 32
    lo = 2*sum((z**(2*j+1)/(2*j+1) for j in range(terms)),F(0))
    return lo, lo+2*z**(2*terms+1)/((2*terms+1)*(1-z*z))


def log_interval(x):
    x = F(x)
    power = 0
    while x < 1:
        x *= 2
        power -= 1
    while x >= 2:
        x /= 2
        power += 1
    return add(unit_log(x),scale(power,unit_log(F(2))))


def logs():
    two = log_interval(2)
    b = scale(8,two)

    def h(t):
        if not t:
            return scale(2,two)
        return add(scale(t+2,log_interval(t+2)),scale(-t,log_interval(t)))

    def rate(t):
        return scale(2,add(h(t),scale(-1,two)))

    def phi(t):
        return add((4*t+8,4*t+8),add(scale(-3,h(t)),scale(-3,two)))

    edge,t = F(21,10),F(5,7)
    a = rate(t)
    checks = {
        "nearby_row_height_lower":
            add(scale(4,add(phi(edge),(-F(1,10),-F(1,10)))),scale(-1,b)),
        "nearby_row_distance_lower":
            add(scale(3,b),scale(-2,add(scale(F(4,3),rate(edge)),scale(-1,rate(F(0)))))),
        "slope_5_over_7_real_rate":a,
        "slope_5_over_7_phi":phi(t),
        "fixed_pair_height_cutoff":add(scale(3,a),scale(2,two)),
        "illustrative_mixed_saving":add(b,(-F(24,5),-F(24,5))),
        "illustrative_large_denominator_minus_det_lower":
            add(scale(F(3,2),a),add((F(1),F(1)),scale(-1,b))),
    }
    assert checks["nearby_row_height_lower"][0]>F(1,2)
    assert checks["nearby_row_distance_lower"][0]>F(1,2)
    assert checks["illustrative_mixed_saving"][0]>0
    assert checks["illustrative_large_denominator_minus_det_lower"][0]>0
    return {"scale":10**6,"outward_intervals":{
        name:[floor_fraction(10**6*lo),ceil_fraction(10**6*hi)]
        for name,(lo,hi) in checks.items()}}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--emit",action="store_true",help="print the exact certificate")
    args = parser.parse_args()
    axis = axis_data(5*192)
    record = {"separation":separation(axis),"tensor":forms_and_polynomials(axis),
              "common_reductions":common_reductions(axis),
              "fixed_ray":fixed_ray(axis),"log_rates":logs()}
    rendered = json.dumps(record,indent=2)+"\n"
    if args.emit:
        print(rendered,end="")
        return
    if rendered != (HERE/"certificate.json").read_text(encoding="utf-8"):
        raise SystemExit("certificate differs")
    print("Certificate matched.")
    print("Same-row and different-row checks:",record["separation"]["same_row"],
          record["separation"]["different_row"])
    print("Fixed ray:",len(record["fixed_ray"]["rows_tested"]),"rows,",
          record["fixed_ray"]["finite_cutoff_hits"],"cutoff hits.")


if __name__ == "__main__":
    main()
