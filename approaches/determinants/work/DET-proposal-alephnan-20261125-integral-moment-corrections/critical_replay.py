"""Certify actual continued-fraction inputs, exact contents and a quadratic exclusion."""

import argparse
from fractions import Fraction as F
import json
from itertools import product
from math import gcd, isqrt
from pathlib import Path

from replay import add, enclosure, mul

HERE=Path(__file__).resolve().parent
BITS=98304
CASES=[('mediant',1,1), ('mediant',517,21375), ('mediant',9285,15673),
       ('shifted',13969,23267)]
BIG_DIGIT_INDEX=15453


def strict_enclosure(bits):
    """Outward fixed-point Euler transform, with a geometric bound for its tail."""
    scale = 1 << (bits + bits.bit_length() + 8)
    low = high = 0
    plain_low = plain_high = log_low = log_high = scale
    terms = bits + 6
    for n in range(1, terms + 1):
        low += log_low >> n
        high -= (-log_high) >> n
        even = 2 * n
        odd = even + 1
        low_numerator = (log_low * odd + plain_low) * even
        high_numerator = (log_high * odd + plain_high) * even
        log_low = low_numerator // (odd * odd)
        log_high = -((-high_numerator) // (odd * odd))
        plain_low = plain_low * even // odd
        plain_high = -((-plain_high * even) // odd)
    return low, high + (scale >> terms) + 1, scale


def quotients(num,den):
    while den:
        a,rem=divmod(num,den)
        yield a
        num,den=den,rem


def digits(encl):
    low,high,den=encl
    result=[]
    for a,b in zip(quotients(low,den),quotients(high,den)):
        if a!=b:
            break
        result.append(a)
    return result


def matrices(digit_list, needed, use_mediant):
    p_old,p_new,q_old,q_new=0,1,1,0
    result={}
    for j,k in enumerate(digit_list):
        p_old,p_new=p_new,k*p_new+p_old
        q_old,q_new=q_new,k*q_new+q_old
        if j in needed:
            assert j%2 and p_new*q_old-q_new*p_old==1
            if use_mediant:
                U=[-p_old,q_old]
                V=[-p_new-p_old,q_new+q_old]
            else:
                U=[-(p_new+4*p_old),q_new+4*q_old]
                V=[-(p_new+3*p_old),q_new+3*q_old]
            result[j]=(U,V,q_new)
        if len(result)==len(needed):
            break
    return result


def residue_class(row):
    U,V,N=row
    return tuple(x%2 for x in (*U,*V))


def class_pair_search(ds,prime,use_mediant=False):
    """Use (10) and the same mod-two class; return the earliest hit per prime."""
    root=next(x for x in range(1,prime) if x*x%prime==prime-1)
    modulus=2*prime
    p_old,p_new,q_old,q_new=0,1,1,0
    seen={}
    for j,k in enumerate(ds):
        p_old,p_new=p_new,(k*p_new+p_old)%modulus
        q_old,q_new=q_new,(k*q_new+q_old)%modulus
        if j%2==0:
            continue
        if use_mediant:
            a,b,c,d=q_old,(-p_old)%modulus,(q_new+q_old)%modulus,(-p_new-p_old)%modulus
        else:
            a,b,c,d=(q_new+4*q_old)%modulus,(-p_new-4*p_old)%modulus,(q_new+3*q_old)%modulus,(-p_new-3*p_old)%modulus
        parity=(a%2,b%2,c%2,d%2)
        for scalar in (root,-root):
            wanted=(*parity,scalar*(-2*a-5*c)%prime,scalar*(-2*b-5*d)%prime,
                    scalar*(a+3*c)%prime,scalar*(b+3*d)%prime)
            if wanted in seen:
                return seen[wanted],j
        seen.setdefault((*parity,a%prime,b%prime,c%prime,d%prime),j)
    return None


def dyadic(lower,upper,bits=32):
    assert 0<lower<=upper
    e=lower.numerator.bit_length()-lower.denominator.bit_length()-bits
    unit=F(2)**e
    return {'lower':int(lower//unit),'upper':int(-(-upper//unit)),'power_of_two':e}


def exact_pair(first, second, encl):
    U1, V1, N1 = first
    U2, V2, N2 = second
    assert residue_class(first) == residue_class(second)
    # Transform coordinates from (U1,V1) to (U2,V2).
    a, b, c, d = U1[1], U1[0], V1[1], V1[0]
    A, B, C, D = U2[1], U2[0], V2[1], V2[0]
    assert a*d - b*c == A*D - B*C == -1
    u, v = -A*d + B*c, A*b - B*a
    w, z = -C*d + D*c, C*b - D*a
    assert u*z - v*w == 1
    content = gcd(u + 3*w, v + 3*z - w, 2*w - z)
    assert (w*w + 1) % content == 0 and content % 2
    diagonal_product = mul(add(U1, V1, 2), add(U2, V2, 3))
    raw = add(diagonal_product, mul(V1, V2), -1)
    assert gcd(*raw) == content
    poly = [n // content for n in raw]
    q = poly[-1]
    assert q > 0 and all(x % 2 for x in poly)
    low, high, den = encl
    det_bounds = []
    for point in (low, high):
        x1 = U1[0] * den + U1[1] * point
        x2 = U2[0] * den + U2[1] * point
        y1 = V1[0] * den + V1[1] * point
        y2 = V2[0] * den + V2[1] * point
        assert min(x1, x2, y1, y2) > 0
        raw_value = x1*x2 + 3*x1*y2 + 2*y1*x2 + 5*y1*y2
        det_bounds.append(F(raw_value, content * den**2))
    # Recover the separated numerator independently at both endpoints by Horner.
    for x, value in zip((low, high), det_bounds):
        direct_num = (poly[2]*x + poly[1]*den)*x + poly[0]*den*den
        assert direct_num * value.denominator == value.numerator * den*den
    scores = [q * value for value in det_bounds]
    derivatives = [F(2 * q * x + poly[1] * den, den) for x in (low, high)]
    assert 0 < derivatives[0] < derivatives[1]
    jet_product = [s * derivative for s, derivative in zip(scores, derivatives)]
    discriminant = poly[1]**2 - 4 * poly[0] * q
    assert 0 < discriminant * (content * N1)**2 <= (2000 * N2)**2
    root_bound = isqrt(scores[1].denominator // scores[1].numerator)
    disc_max = (root_bound - 1)**2 - 1 if root_bound > 1 else 0
    a_exp = 2 * (min(N1, N2).bit_length() - 1) - 2
    return {
        'content': content,
        'height_bits': max(map(abs, poly)).bit_length(),
        'primitive_discriminant_bits': discriminant.bit_length(),
        'signed_PG': dyadic(*det_bounds),
        'signed_qPG': dyadic(*scores),
        'signed_product_of_divided_derivatives': dyadic(*jet_product),
        'largest_certified_discriminant': disc_max,
        'leading_limit_power_of_two': a_exp,
    }, poly


def multiply_matrix(left, right):
    return tuple(tuple(sum(left[i][k] * right[k][j] for k in range(2))
                       for j in range(2)) for i in range(2))


def transfer(word):
    state = ((1, 0), (0, 1))
    for digit in word:
        state = multiply_matrix(((digit, 1), (1, 0)), state)
    return state


def word_checks(digits):
    fixed = (3, 2, 1, 2, 1)
    W = transfer(fixed)
    assert W == ((37, 11), (27, 8))
    J0 = ((7, 11), (-5, -8))
    K = ((0, 1), (1, 1))
    inverse_K = ((-1, 1), (1, 0))
    checked = 0
    max_divisor = 0
    for length in (2, 4, 6, 8):
        for middle in product((1, 2), repeat=length):
            V = transfer(middle)
            WV = multiply_matrix(W, V)
            trace = WV[0][0] + WV[1][1]
            divisor = trace ** 2 + 1
            word = (2,) + middle + fixed + middle + fixed + middle + (2,)
            H = transfer(word)
            assert all((H[i][j] - trace * J0[i][j]) % divisor == 0
                       for i in range(2) for j in range(2))
            (u, v), (w, z) = multiply_matrix(multiply_matrix(K, H), inverse_K)
            assert gcd(u + 3*w, v + 3*z - w, 2*w - z) % divisor == 0
            checked += 1
            max_divisor = max(max_divisor, divisor)
    # Every full block must have two identifiable occurrences of the fixed gap.
    positions = [i for i in range(1, len(digits) - len(fixed) + 1)
                 if tuple(digits[i:i+len(fixed)]) == fixed]
    actual = []
    for x, start in enumerate(positions):
        for second in positions[x+1:]:
            length = second - start - len(fixed)
            initial = start - length - 1
            if length < 2 or length % 2 or initial < 2 or initial % 2:
                continue
            v = tuple(digits[initial+1:start])
            word = (2,) + v + fixed + v + fixed + v + (2,)
            if tuple(digits[initial:initial+len(word)]) == word:
                actual.append([initial-1, length])
    return {'synthetic_even_words': checked, 'largest_guaranteed_divisor': max_divisor,
            'actual_fixed_gap_occurrences': len(positions), 'actual_full_blocks': actual}


def build(search=False):
    ref=enclosure(150)
    small=strict_enclosure(80)
    assert F(small[0],small[2])<ref[0]<ref[1]<F(small[1],small[2])
    encl=strict_enclosure(BITS)
    assert (encl[1]-encl[0])*(1<<BITS)<encl[2]
    ds=digits(encl)
    all_rows={}
    for scheme in ('mediant','shifted'):
        needed={index for name,i,j in CASES if name==scheme for index in (i,j)}
        all_rows[scheme]=matrices(ds,needed,scheme=='mediant')
    cert=[]
    polynomials={}
    for scheme,i,j in CASES:
        left=all_rows[scheme][i]
        right=all_rows[scheme][j]
        result,poly=exact_pair(left,right,encl)
        name=f'polynomial-{scheme}-{i}-{j}.json'
        polynomials[name]={'ascending_hex':[hex(x) for x in poly], 'degree':2,
                           'height_hex':hex(max(map(abs,poly))),'length_hex':hex(sum(map(abs,poly)))}
        cert.append({'scheme':scheme,'indices':[i,j],'polynomial':name,**result})
    assert cert[-1]['content']==1949 and cert[1]['content']==1865
    assert class_pair_search(ds,1949)==(13969,23267)
    assert max(ds)==ds[BIG_DIGIT_INDEX]==69203
    p_old,p_new,q_old,q_new=0,1,1,0
    for k in ds[:BIG_DIGIT_INDEX]:
        p_old,p_new=p_new,k*p_new+p_old
        q_old,q_new=q_new,k*q_new+q_old
    l,h,d=encl
    e_min,e_max=q_new*l-p_new*d,q_new*h-p_new*d
    assert e_min*e_max>0 and max(abs(e_min),abs(e_max))*69203*q_new<d
    scalar=['-0x'+format(p_new,'x'),'0x'+format(q_new,'x')]
    name='polynomial-convergent-15452.json'
    polynomials[name]={'ascending_hex':scalar,'degree':1,'height_hex':hex(max(p_new,q_new)),
                       'length_hex':hex(p_new+q_new)}
    sign=1 if e_min>0 else -1
    magnitudes=sorted((F(sign*e_min,d),F(sign*e_max,d)))
    scalar_proof={'index':BIG_DIGIT_INDEX-1,'following_partial_quotient':69203,
                  'polynomial':name,'sign':sign,'absolute_interval':dyadic(*magnitudes),
                  'discriminant_upper':69202**2, 'leading_limit_power_of_two':2*(q_new.bit_length()-1)}
    if search:
        hits=[]
        for prime in range(5,2001,4):
            if all(prime%v for v in range(3,isqrt(prime)+1,2)):
                hit=class_pair_search(ds,prime)
                if hit:
                    hits.append((prime,hit))
        print('Prime-by-prime sweep through 2000:',hits)
    return {'fixed_point_bits':BITS,'common_CF_digits':len(ds),'prefix':ds[:24],
            'profiles':cert,'rational_crosscheck':scalar_proof,'word_tests':word_checks(ds)},polynomials


if __name__=='__main__':
    parser=argparse.ArgumentParser()
    parser.add_argument('--write',action='store_true')
    parser.add_argument('--search',action='store_true')
    args=parser.parse_args()
    data,records=build(args.search)
    records['critical-certificate.json']=data
    for name,record in records.items():
        out=json.dumps(record,indent=2)+'\n'
        path=HERE/name
        if args.write:
            path.write_text(out,encoding='utf-8')
        elif out!=path.read_text(encoding='utf-8'):
            raise SystemExit(f'{name} differs')
    s=data['profiles'][-1]
    print('Certified CF digits:',data['common_CF_digits'])
    print('Largest saved pair, content, discriminant and leading-bit cutoff:',
          s['indices'],s['content'],s['largest_certified_discriminant'],s['leading_limit_power_of_two'])
