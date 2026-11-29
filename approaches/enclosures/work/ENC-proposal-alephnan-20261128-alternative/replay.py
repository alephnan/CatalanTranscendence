"""Replay the rational Wilf–Zeilberger endpoint and primitive-height certificates."""

import argparse
import json
import sys
from fractions import Fraction
from functools import cache
from itertools import permutations, product
from math import comb, factorial, gcd, isqrt, lcm, prod
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[3]))
from shared.catalan import enclosure, polynomial_interval

Q = Fraction


def valuation(value, p=2):
    """Finite valuation of a nonzero rational."""
    value = Q(value)
    if not value:
        raise ValueError("valuation requires a nonzero rational")

    def order(integer):
        count = 0
        while integer % p == 0:
            integer //= p
            count += 1
        return count

    return order(value.numerator) - order(value.denominator)


def horizontal(n, k):
    sign = -1 if (n + k) % 2 else 1
    numerator = sign * 2 ** (4 * n) * factorial(n) ** 2 * factorial(2 * n)
    denominator = prod((2 * k + 2 * j + 1) ** 2 for j in range(2 * n + 1))
    return Q(numerator, denominator)


def vertical(n, k):
    poly = 40*n*n + 56*n + 19 + 24*n*k + 16*k + 4*k*k
    return horizontal(n, k) * Q(poly, 2 * (2*k + 4*n + 3) ** 2)


def rows(max_n, width):
    start = Q(0)
    for n in range(max_n + 1):
        endpoint, step = start, horizontal(n, 0)
        for k in range(width(n) + 1):
            yield n, k, endpoint, step
            endpoint += step
            step *= -Q((2*k + 1) ** 2, (2*k + 4*n + 3) ** 2)
        start += vertical(n, 0)


@cache
def trunc(weight, length):
    return sum((Q((-1)**j, (2*j + 1)**weight) for j in range(length)), Q(0))


@cache
def harmonic(length):
    return sum((Q(1, j) for j in range(1, length + 1)), Q(0))


def partial_fraction(n, k):
    central = comb(2*n, n)
    answer = Q(0)
    for j in range(2*n + 1):
        coefficient = Q((-1)**(n+j) * comb(2*n, j)**2, central)
        upper = k + j
        answer += coefficient * (
            trunc(2, upper) + (harmonic(j) - harmonic(2*n-j)) * trunc(1, upper)
        )
    return answer


def primes_up_to(limit):
    return [
        p for p in range(3, limit + 1, 2)
        if all(p % d for d in range(3, isqrt(p) + 1, 2))
    ]


def residue(value, p):
    return (value.numerator * pow(value.denominator, -1, p)) % p


def ceil_fraction(value):
    return -((-value.numerator) // value.denominator)


def floor_fraction(value):
    return value.numerator // value.denominator


def endpoints(bounded_g):
    # With 260 terms the first omitted Ramanujan error has valuation
    # 2*260 - s_2(260) - 1 > the largest WZ error tested below.
    ramanujan = sum((
        Q(4**j, 2 * (2*j + 1)**2 * comb(2*j, j)) for j in range(260)
    ), Q(0))
    selected = {(1,0), (1,1), (2,0), (3,1), (4,10), (5,28),
                (6,6), (8,20), (10,36), (12,12), (16,60)}
    counts = dict.fromkeys(("endpoints", "dyadic", "partial_fractions",
                            "path_squares", "bottom_first", "real_sign_bounds",
                            "prime_residues", "prime_square_survivals",
                            "numerator_exceptions", "lcm_divisibilities",
                            "cross_determinants"), 0)
    witnesses = []
    samples = []
    all_values = set()
    earlier = None
    primes = primes_up_to(2 * 6 * 48 + 1)
    lcmtable = [1]
    for j in range(1, 800):
        lcmtable.append(lcm(lcmtable[-1], j))
    for n, k, r, f in rows(48, lambda j: max(8, 6*j)):
        counts["endpoints"] += 1
        assert r not in all_values
        all_values.add(r)
        expected = 8*n - 3*n.bit_count() - 1
        assert valuation(ramanujan-r) == expected
        if n:
            assert valuation(r.denominator) == 1
        counts["dyadic"] += 1
        if n <= 13 and k <= 30:
            w = vertical(n, k)
            assert horizontal(n+1, k)-f == vertical(n, k+1)-w
            counts["path_squares"] += 1
            assert r == trunc(2,k) + sum((vertical(j,k) for j in range(n)), Q(0))
            counts["bottom_first"] += 1
            assert r == partial_fraction(n,k)
            counts["partial_fractions"] += 1
        # Rational intervals verify sign and strict moment bounds for every
        # point for which the enclosure is narrow enough at the chosen grid.
        if n <= 16:
            if f > 0:
                assert r+f/2 < bounded_g[0] <= bounded_g[1] < r+f
            else:
                assert r+f < bounded_g[0] <= bounded_g[1] < r+f/2
            counts["real_sign_bounds"] += 1
        assert comb(2*n,n)*lcmtable[2*k+4*n+1]**2 % r.denominator == 0
        counts["lcm_divisibilities"] += 1
        if n and k:
            for p in primes:
                if p > 2*k-1:
                    break
                m = ((2*k-1)//p+1)//2
                if not m or p <= 2*m-1 or (2*m+1)*p <= 2*k+4*n-1:
                    continue
                chi = 1 if p%4 == 1 else -1
                pred = chi * residue(trunc(2,m), p) % p
                actual = residue(p*p*r,p)
                assert pred == actual
                counts["prime_residues"] += 1
                if pred:
                    assert valuation(r.denominator,p) == 2
                    counts["prime_square_survivals"] += 1
                else:
                    counts["numerator_exceptions"] += 1
                    if len(witnesses)<5:
                        witnesses.append([n,k,m,p,valuation(r.denominator,p)])
        if (n,k) in selected:
            coeff = (-r.numerator, r.denominator)
            assert gcd(*coeff) == 1
            low, high = polynomial_interval(coeff, bounded_g)
            scale = 2**128
            left, right = floor_fraction(scale*low), ceil_fraction(scale*high)
            assert right < 0 or left > 0
            samples.append({
                "n": n, "k": k, "ascending": list(coeff), "degree": 1,
                "height": max(map(abs,coeff)), "l1": sum(map(abs,coeff)),
                "P_G_times_2_to_128_outward": [left,right],
                "valuation_2_R_minus_eta": expected
            })
        if n and earlier is not None:
            other_n, other = earlier
            cross = r.numerator*other.denominator-other.numerator*r.denominator
            assert cross
            if n != other_n:
                assert valuation(cross) == 8*other_n-3*other_n.bit_count()-1+2
            else:
                assert valuation(cross) >= expected+3
            counts["cross_determinants"] += 1
        if n:
            earlier = (n,r)
    assert witnesses and len(samples) == len(selected)
    return {"counts": counts, "exceptional_examples_n_k_m_p_vq": witnesses,
            "primitive_polynomials": samples}


@cache
def small_endpoint(a, m, half):
    return partial_fraction(a, m) + Q(half,2)*horizontal(a,m)


@cache
def carry_prefixes(p, r):
    rows = [0]
    term = 1
    for ell in range(r):
        rows.append((rows[-1]+term)%p)
        ratio = (r-ell)*pow(ell+1,-1,p)%p
        term = -term*ratio*ratio%p
    if p < 50:
        for z, value in enumerate(rows):
            assert value == sum((-1)**i*comb(r,i)**2 for i in range(z))%p
    return tuple(rows)


@cache
def first_carry_residue(n, p, m):
    ell = (p-1)//2
    k0 = m*p-ell
    j0 = p-(2*n)%p-1
    delta = 2*(n%p)//p
    unit = p**(2+delta)*horizontal(n,k0+j0)
    assert valuation(unit,p)==0
    return residue(unit,p)



def prime_cells():
    counts = dict.fromkeys(("carry_comparisons", "protected_residues",
                            "protected_half_steps", "unit_residues",
                            "zero_residues", "vertical_blocks",
                            "factorial_valuations", "carry_residues",
                            "cubic_survivals", "cubic_cancellations"), 0)
    classes = set()
    witnesses = []
    primes = primes_up_to(600)
    for n,k,endpoint,_ in rows(36,lambda n:6*n):
        upper = 2*k+4*n
        for p in primes:
            if p > upper:
                break
            a,v = divmod(n,p)
            m,y = divmod(k+(p-1)//2,p)
            h = 2*m-1
            no_carry = y+(2*n)%p < p
            carry = upper//p-(k+2*n)//p-(2*k)//p+k//p-(2*n)//p
            assert carry in (0,1) and no_carry == (carry == 0)
            counts["carry_comparisons"] += 1
            if p <= 2*abs(h)+8*(a+2):
                continue
            half = (2*v)//p
            if not no_carry:
                r = (2*n)%p
                z = y+r-p+1
                prefix = carry_prefixes(p,r)[z]
                initial = (1-half)*(-1)**((p-1)//2)*small_endpoint(a,m,0)
                predicted = (residue(initial,p)+first_carry_residue(n,p,m)*prefix)%p
                assert residue(p**(2+half)*endpoint,p) == predicted
                counts["carry_residues"] += 1
                if half:
                    assert (valuation(endpoint.denominator,p)==3) == bool(prefix)
                    key = "cubic_survivals" if prefix else "cubic_cancellations"
                    counts[key] += 1
                continue
            coarse = small_endpoint(a,m,half)
            classes.add((a,m,half))
            assert coarse > 0
            actual = residue(p*p*endpoint,p)
            assert actual == (-1)**((p-1)//2)*residue(coarse,p)%p
            counts["protected_residues"] += 1
            counts["protected_half_steps"] += half
            if actual:
                assert valuation(endpoint.denominator,p) == 2
                counts["unit_residues"] += 1
            else:
                counts["zero_residues"] += 1
                if len(witnesses)<4:
                    witnesses.append([n,k,p,a,m,half,valuation(endpoint.denominator,p)])
    for p in primes_up_to(101):
        for u in range(4):
            for m in range(5):
                h = 2*m-1
                if p <= 2*abs(h)+8*(u+2):
                    continue
                chi = (-1)**((p-1)//2)
                k0 = m*p-(p-1)//2
                half = residue(p*p*vertical(u*p+(p-1)//2,k0),p)
                last = residue(p*p*vertical((u+1)*p-1,k0),p)
                assert half == residue(chi*horizontal(u,m)/2,p)
                assert (half+last)%p == residue(chi*vertical(u,m),p)
                counts["vertical_blocks"] += 1
    for n in range(1,11):
        for k in range(4*n+1):
            upper = 2*k+4*n
            t,rem = divmod(factorial(upper)*factorial(k),
                           factorial(k+2*n)*factorial(2*k)*factorial(2*n))
            assert rem == 0
            for p in [2]+primes_up_to(upper):
                tot = 0
                power = p
                while power <= upper:
                    increment = (upper//power-(k+2*n)//power-(2*k)//power
                                 +k//power-(2*n)//power)
                    assert increment in (0,1)
                    tot += increment
                    power *= p
                assert tot == valuation(t,p)
                counts["factorial_valuations"] += 1
    return {"counts":counts,"distinct_coarse_classes":len(classes),
            "finite_zero_residue_examples":witnesses}



def central_height_samples():
    """Factor the actual denominator at three rows close to the worst slope."""
    samples = []
    for n in (48, 96, 192):
        k = 5*n//7
        endpoint = sum((vertical(j,0) for j in range(n)),Q(0))
        step = horizontal(n,0)
        for j in range(k):
            endpoint += step
            step *= -Q((2*j+1)**2,(2*j+4*n+3)**2)
        upper = 2*k+4*n
        counts = [0,0]
        mass = [1,1]
        small = 2**valuation(endpoint.denominator)
        for p in primes_up_to(upper):
            exponent = valuation(endpoint.denominator,p)
            if p*p <= upper:
                small *= p**exponent
                continue
            carries = upper//p-(k+2*n)//p-(2*k)//p+k//p-(2*n)//p
            mass[carries] *= p**exponent
            counts[carries] += bool(exponent)
        assert small*mass[0]*mass[1] == endpoint.denominator
        samples.append({"n":n,"k":k,"q_bits":endpoint.denominator.bit_length(),
                        "carry_free_primes_in_q":counts[0],
                        "carry_primes_in_q":counts[1],
                        "carry_free_factor_bits":mass[0].bit_length(),
                        "carry_factor_bits":mass[1].bit_length(),
                        "small_prime_factor_bits":small.bit_length()})
    return samples



def unit_log_bounds(x, terms=32):
    """Atanh series for log(x), for 1 <= x <= 2."""
    assert 1 <= x <= 2
    z = (x-1)/(x+1)
    value = 2*sum((z**(2*j+1)/(2*j+1) for j in range(terms)),Q(0))
    rem = 2*z**(2*terms+1)/((2*terms+1)*(1-z*z))
    return value, value+rem


def add(x,y):
    return x[0]+y[0],x[1]+y[1]


def scale(c,x):
    a,b=c*x[0],c*x[1]
    return min(a,b),max(a,b)


def log_bounds(x):
    x = Q(x)
    power = 0
    while x >= 2:
        x /= 2
        power += 1
    while x < 1:
        x *= 2
        power -= 1
    return add(unit_log_bounds(x), scale(power,unit_log_bounds(Q(2))))


def rate(t):
    return scale(2,add(add(scale(t+2,log_bounds(t+2)),
                           scale(-t,log_bounds(t))),scale(-1,log_bounds(2))))


def compare_constants():
    small, outer, joint = Q(51,100), Q(19,20), Q(263,100)
    log_two = log_bounds(2)
    b = scale(8,log_two)

    def phi(t):
        # Phi=4t+8-3(A/2+log2)-3log2.
        return add((4*t+8,4*t+8),
                   add(scale(Q(-3,2),rate(t)),scale(-6,log_two)))

    def derivative(t):
        return add((Q(4),Q(4)),scale(-3,log_bounds(1+2/t)))

    x = Q(4,3)
    exp_left = sum((x**j/factorial(j) for j in range(41)),Q(0))
    exp_right = exp_left+x**41/factorial(41)/(1-x/42)
    log_left = log_bounds(1-1/exp_left)[0]
    log_right = log_bounds(1-1/exp_right)[1]
    shortfall = add(add(scale(9,log_two),(Q(-8),Q(-8))),
                    scale(-6,(log_left,log_right)))
    checks = {
        "phi_at_0510":phi(small),
        "minus_phi_at_0511":scale(-1,phi(Q(511,1000))),
        "minus_phi_at_0949":scale(-1,phi(Q(949,1000))),
        "phi_at_0950":phi(outer),
        "minus_derivative_at_0510":scale(-1,derivative(small)),
        "derivative_at_0950":derivative(outer),
        "joint_margin_at_2630":add(scale(2,phi(joint)),scale(-1,b)),
        "50_times_gap_numerator_minus_147_times_denominator":
            add(scale(50,add(scale(2,b),rate(small))),scale(-147,rate(outer))),
        "dyadic_exponent_minus_archimedean_at_0950":
            add(b,scale(-1,rate(outer))),
        "maximum_height_shortfall":shortfall,
        "three_fortieths_minus_shortfall":
            add((Q(3,40),Q(3,40)),scale(-1,shortfall)),
    }
    compact={}
    for name,(left,right) in checks.items():
        assert left > 0
        compact[name]=[floor_fraction(10**6*left),ceil_fraction(10**6*right)]
    return {"scale": 10**6,"outward_intervals":compact}


def absolute_p(x,p):
    return Q(p)**(-valuation(x,p)) if x else Q(0)


def echelon(matrix, order):
    """Return rows and row operations, using the largest available pivot."""
    dim = len(matrix)
    entries = [list(map(Q,matrix[i])) for i in order]
    operations = [[Q(i==j) for j in range(dim)] for i in range(dim)]
    result=[]
    for i in range(dim):
        row = entries[i]
        pivot = max(j for j, value in enumerate(row) if value)
        result.append((pivot, row[:], operations[i][:]))
        for j in range(i+1,dim):
            ratio=entries[j][pivot]/row[pivot]
            entries[j]=[a-ratio*b for a,b in zip(entries[j],row)]
            operations[j]=[a-ratio*b for a,b in zip(operations[j],operations[i])]
    assert {p for p,_,_ in result} == set(range(dim))
    return result


def dot(row,u):
    return sum(c*x for c,x in zip(row,u))


def rational_forms():
    # Fixed local forms on the three integer difference coordinates (r=4).
    matrix=((1,2,-1),(2,-1,1),(-1,1,2))
    count=exceptional=0
    min_ratio=None
    for p in (2,3,5):
        tables={order:echelon(matrix,order) for order in permutations(range(3))}
        for u in product(range(-4,5), repeat=3):
            local=[absolute_p(dot(row,u),p) for row in matrix]
            order=tuple(sorted(range(3),key=local.__getitem__))
            eliminated=tables[order]
            if any(not dot(row,u) for _,row,_ in eliminated):
                exceptional+=1
                continue
            constant=Q(1)
            cap_product=1
            for pos,(j,row,ops) in enumerate(eliminated):
                assert dot(row,u)==sum(
                    coeff*dot(matrix[orig],u) for coeff,orig in zip(ops,order))
                cap=max(1,*map(abs,u[:j+1]))
                cap_product*=cap
                den=lcm(*(entry.denominator for entry in row))
                factor=(den*absolute_p(den,p)*sum(map(abs,row))
                        *max(absolute_p(a,p) for a in ops))
                assert local[order[pos]]*cap*factor >= 1
                constant/=factor
            ratio=prod(local)*cap_product/constant
            assert ratio>=1
            count+=1
            min_ratio=ratio if min_ratio is None else min(min_ratio,ratio)
    return {"prime_places_tested_separately":[2,3,5], "difference_dimension":3,
            "matrix":matrix,"admissible_checks":count,"kernel_cases":exceptional,
            "minimum_exact_margin":str(min_ratio)}


def minimum_polynomial_order(poly, degree):
    """Multiplicity of T^degree-2 by exact monic polynomial division."""
    poly = list(poly)
    order = 0
    while True:
        while poly and not poly[-1]:
            poly.pop()
        if not poly:
            raise ValueError("zero polynomial has no finite order")
        if len(poly) <= degree:
            return order
        remainder = poly[:]
        quotient = [0] * (len(poly) - degree)
        for i in reversed(range(len(quotient))):
            leading = remainder[i + degree]
            quotient[i] = leading
            remainder[i] += 2 * leading
        if any(remainder[:degree]):
            return order
        order += 1
        poly = quotient


def power_lifts():
    sharp = mixed = homogeneous = 0
    for d in range(1, 17):
        for e in range(1, 10):
            # T^e-2 is irreducible at 2 by Eisenstein's criterion.
            basis = []
            for i in range(d + 1):
                j, ell = divmod(i, e)
                row = [0] * (d + 1)
                for h in range(j + 1):
                    row[ell + e*h] = comb(j, h) * (-2)**(j-h)
                basis.append(row)
            maximum = sum(d-e*j+1 for j in range(1, d//e+1))
            assert sum(minimum_polynomial_order(p, e) for p in basis) == maximum
            sharp += 1
            # Each step preserves independence by an elementary row operation.
            for i in range(3 * (d+1)):
                j, ell = i%(d+1), (i+1)%(d+1)
                basis[j] = [a + (-1)**i*b for a,b in zip(basis[j], basis[ell])]
                assert sum(minimum_polynomial_order(p,e) for p in basis) <= maximum
                mixed += 1
    for n,k,r,_ in rows(4,lambda n:2*n):
        for d in range(1,7):
            av, bv = Q(3,4), Q(1,2)
            if r == av or r == bv:
                continue
            q = r.denominator
            arch = prod(abs(q**d*(r-av)**j) for j in range(d+1))
            dyadic = prod(absolute_p(q**d*(r-bv)**j,2) for j in range(d+1))
            scalar = q*q*absolute_p(q,2)**2*abs(r-av)*absolute_p(r-bv,2)
            assert arch*dyadic == scalar**(d*(d+1)//2)
            homogeneous += 1
    return {"max_degree":16,"coefficient_field_degrees":list(range(1,10)),
            "sharp_bases":sharp,"invertible_basis_changes":mixed,
            "homogeneous_product_identities":homogeneous}



def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--emit",action="store_true",help="write JSON to stdout")
    args=parser.parse_args()
    certificate={"endpoints":endpoints(enclosure(900)),
                 "prime_cells":prime_cells(),
                 "central_height_samples":central_height_samples(),
                 "log_inequalities":compare_constants(),
                 "rational_local_forms":rational_forms(),
                 "power_lifts":power_lifts()}
    result=json.dumps(certificate,indent=2,ensure_ascii=True)+"\n"
    if args.emit:
        sys.stdout.write(result)
    else:
        expected=(HERE/"certificate.json").read_text(encoding="utf-8")
        if result != expected:
            raise SystemExit("certificate differs")
        print("Certificate matched.")
        print(json.dumps(certificate["endpoints"]["counts"],sort_keys=True))
        print("Rational local-form checks:",
              certificate["rational_local_forms"]["admissible_checks"])


if __name__ == "__main__":
    main()
