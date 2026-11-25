"""Reproduce the positive moment corrections and primitive determinant profiles."""

import argparse
from fractions import Fraction as F
from itertools import combinations, permutations
import json
from math import comb, gcd, lcm, prod
from pathlib import Path
import sys

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[3]))
from shared.catalan import enclosure, polynomial_interval


def add(p, q, multiple=1):
    result = [0] * max(len(p), len(q))
    for i, a in enumerate(p):
        result[i] += a
    for i, a in enumerate(q):
        result[i] += multiple * a
    return result


def mul(p, q):
    result = [0] * (len(p) + len(q) - 1)
    for i, a in enumerate(p):
        for j, b in enumerate(q):
            result[i+j] += a*b
    return result


def divide_by_one_plus_t(h):
    A = sum((-1)**j * a for j, a in enumerate(h))
    remainder = h[-1]
    d = []
    for a in reversed(h[1:-1]):
        d.append(remainder)
        remainder = a-remainder
    if len(h)>1:
        d.append(remainder)
        d.reverse()
        assert add([A], mul(d, [1,1])) == h
    return A, d


def form(h):
    A, d = divide_by_one_plus_t(h)
    return A, sum((F(v,(2*j+1)**2) for j,v in enumerate(d)), F(0))


def correct(h):
    A, d = divide_by_one_plus_t(h)
    original = d[:]
    multiplier = []
    for j in reversed(range(len(d))):
        a, b = (j+1)//2, j//2
        modulus = (2*j+1)**2
        sign = (-1)**b
        e = 0 if modulus==1 else 2*((-d[j]*sign*pow(2,-1,modulus)) % modulus)
        assert e % 2 == 0 and 0 <= e < 2*modulus
        multiplier.append((j,e))
        for k in range(b+1):
            d[a+k] += e*(-1)**k*comb(b,k)
        assert d[j] % modulus == 0
    assert all(z % (2*j+1)**2 == 0 for j,z in enumerate(d))
    assert all((a-b)%2==0 for a,b in zip(d,original))
    output = add([A],mul(d,[1,1])) if d else [A]
    assert form(output) == (A,sum(z//(2*j+1)**2 for j,z in enumerate(d)))
    return output, multiplier


def shifted_cheb(n):
    prev = [1]
    curr = [-1,2]
    if n==0:
        return prev
    for _ in range(n-1):
        prev,curr = curr,add(mul([-2,4],curr),prev,-1)
    return curr


def odd_seed(A):
    assert A>=1 and A%2
    M = (A-1)//2
    h = [1]
    k = 0
    while M:
        M, digit = divmod(M,4)
        if digit:
            layer = [0]*(2*k) + [2*digit*(-1)**i*comb(2*k,i) for i in range(2*k+1)]
            h = add(h,layer)
        k += 1
    result, _ = correct(h)
    assert form(result)[0] == A
    return result


def det_poly(matrix):
    n = len(matrix)
    result = []
    for perm in permutations(range(n)):
        term = [1]
        for i,j in enumerate(perm):
            term = mul(term,matrix[i][j])
        parity = sum(perm[i]>perm[j] for i,j in combinations(range(n),2))
        result = add(result,term,(-1)**parity)
    return result


def compact_interval(p, interval, bits=28):
    lo, hi = polynomial_interval(p,interval)
    assert 0 < lo <= hi
    exponent = lo.numerator.bit_length()-lo.denominator.bit_length()-bits
    unit = F(2)**exponent
    return {'lower':int(lo//unit), 'upper':int(-(-hi//unit)), 'power_of_two':exponent}


def profile(rows, B, interval):
    r = len(rows)
    matrix = []
    for i,(A,b) in enumerate(rows):
        matrix.append([[B[i][j]+b,A] if j==i else [B[i][j]] for j in range(r)])
    J = det_poly(matrix)
    c = gcd(*J)
    assert c>0 and J[-1]>0
    P = [a//c for a in J]
    return {'ascending':P, 'degree':r, 'height':max(map(abs,P)), 'length':sum(map(abs,P)),
            'raw_content':c,'primitive_leading':P[-1], 'signed_interval':compact_interval(P,interval)}


def convergents(bounds):
    lo,hi = bounds
    previous_p,current_p,previous_q,current_q=0,1,1,0
    while lo.__floor__() == hi.__floor__():
        a=lo.__floor__()
        previous_p,current_p=current_p,a*current_p+previous_p
        previous_q,current_q=current_q,a*current_q+previous_q
        yield current_p,current_q
        if lo==a or hi==a:
            return
        lo,hi=1/(hi-a),1/(lo-a)


def modular_eval(p,x,ell):
    return sum(a*pow(x,k,ell) for k,a in enumerate(p))%ell


def scheduled(N,taus,interval):
    # Both chosen degree-two and degree-three reductions have no root in F_5.
    r=len(taus)
    ell=5
    C=[2,0,1] if r==2 else [1,1,0,1]
    assert all(modular_eval(C,x,ell) for x in range(ell))
    M=2*ell
    S=N+(1-N)%M
    assert S>=N
    slopes=[]
    uv=[]
    degrees=[]
    for i,tau in enumerate(taus):
        derivative=prod(i-j for j in range(r) if j!=i)%ell
        u_res=derivative*pow(modular_eval(C,i,ell),-1,ell)%ell
        v_res=i*u_res%ell
        u0=S**(tau-1)
        u0+=next(t for t in range(M) if (u0+t)%2 and (u0+t)%ell==u_res)
        v0=next(t for t in range(M) if t%2 and t%ell==v_res)
        found=False
        for k in range(N):
            u=u0+M*k
            v=v0+M*((S*u*interval[0]-562-S*v0)//(S*M))
            A=S*u
            b=-1-S*v
            if 561 < A*interval[0]+b and A*interval[1]+b < 661:
                found=True
                break
        assert found
        h=odd_seed(A)
        _,b0=form(h)
        shift=b-b0
        assert shift>=0 and shift.denominator==1 and shift.numerator%2==0
        h=add(h,[1,1],shift.numerator)
        assert form(h)==(A,b)
        uv.append((u,v))
        slopes.append((A,b))
        degrees.append(len(h)-1)
    B=[[1+int(i==j) for j in range(r)] for i in range(r)]
    D=profile(slopes,B,interval)
    assert D['raw_content']%S**(r-1)==0
    residual=D['raw_content']//S**(r-1)
    cross=[abs(ui*vj-uj*vi) for (ui,vi),(uj,vj) in combinations(uv,2)]
    assert all(z and z%ell for z in cross)
    assert (gcd(*(u for u,v in uv))*prod(cross))%residual==0
    monic=[(a*pow(D['primitive_leading'],-1,ell))%ell for a in D['ascending']]
    assert monic==C
    return {'N':N,'S':S,'exponents':taus,'u_v':uv,'input_degrees':degrees,**D}


def fixed_gcd_checks():
    # T_n(3) from its integer recurrence, independent of polynomial arithmetic.
    exteriors = [1, 3]
    for _ in range(2, 40):
        exteriors.append(6 * exteriors[-1] - exteriors[-2])
    rows = []
    for n in range(1, 25):
        h = shifted_cheb(n)
        reduced, _ = correct(mul(h, h))
        slope, intercept = form(reduced)
        assert slope == exteriors[n] ** 2
        rows.append((slope, int(intercept)))
    count = 0
    for m, (a, b) in enumerate(rows, 1):
        for n, (u, v) in enumerate(rows, 1):
            k = gcd(m, n)
            expected = exteriors[k] if m // k % 2 and n // k % 2 else 1
            assert gcd(exteriors[m], exteriors[n]) == expected
            for w, left, right in ((1, 2, 3), (3, 10, 11)):
                x, y = b + left, v + right
                content = gcd(a * u, a * y + u * x, x * y - w ** 2)
                assert w ** 2 * gcd(a, u) ** 2 % content == 0
                if a == u:
                    assert a * ((x - y) ** 2 + 4 * w ** 2) % content == 0
                else:
                    assert content ** 2 <= w ** 4 * a * u
                count += 1
    return count


def positive_matrix_check():
    # Trace pencil for X²+X-1. Keep the potentially high-degree correction sparse.
    A = ((2, -1), (-1, 3))
    B = ((1, -3), (-3, 4))
    k = 6
    coefficient = form([0] * k + [1])[1]
    residual = [[b - coefficient * a for a, b in zip(ra, rb)]
                for ra, rb in zip(A, B)]
    assert residual[0][0] > 0
    assert residual[0][0] * residual[1][1] > residual[0][1] ** 2
    odd = lcm(*(v.denominator for row in residual for v in row))
    assert odd % 2 == 1
    moment_matrix = [[int(odd ** 2 * v) for v in row] for row in residual]
    assert all(F(z, odd ** 2) == v
               for row_z, row_v in zip(moment_matrix, residual)
               for z, v in zip(row_z, row_v))
    pencil = [[[b, a] for a, b in zip(ra, rb)] for ra, rb in zip(A, B)]
    assert det_poly(pencil) == [-5, 5, 5]
    primitive = [-1, 1, 1]
    return {
        'correction_atom_degree': (odd - 1) // 2 + 1,
        'ascending': primitive,
        'degree': 2,
        'height': 1,
        'length': 3,
        'signed_interval': compact_interval(primitive, enclosure(96)),
    }


def build():
    interval=enclosure(650)
    # Exact pointwise checks supplement the positivity proof for varying seeds.
    layer_count=0
    stress=[]
    for n in range(1,33):
        h=shifted_cheb(n)
        h=mul(h,h)
        fixed, corrections=correct(h)
        assert form(h)[0]==form(fixed)[0]
        for p in range(13):
            t=F(p,12)
            difference=sum((x-y)*t**j for j,(x,y) in enumerate(zip(fixed,h)))
            assert 0<=difference<=272
        layer_count+=len(corrections)
        if n in (4,8,12,24):
            stress.append([n,form(h)[1].denominator,form(fixed)[1].denominator])
    B=[[2,1],[1,3]]
    cheb=[]
    for ns in ((2,4),(4,8),(4,12),(8,16)):
        rows=[]
        for n in ns:
            h=shifted_cheb(n)
            h,_=correct(mul(h,h))
            A,b=form(h)
            rows.append((A,int(b)))
        cheb.append({'indices':ns,**profile(rows,B,interval)})
    qs=[q for p,q in convergents(interval) if 2000<q<50000]
    assert len(qs)>=2
    schedules=[scheduled(qs[0],[2,2],interval),scheduled(qs[1],[2,3],interval),
               scheduled(qs[0],[2,2,2],interval),scheduled(qs[1],[2,3,4],interval)]
    return {'fixed_exterior_gcd_tests':fixed_gcd_checks(),'matrix_realization':positive_matrix_check(),
            'corrected_layers':layer_count,'supremum_point_checks':32*13,'odd_denominators':stress,
            'chebyshev':cheb,'scheduled':schedules}


if __name__=='__main__':
    parser=argparse.ArgumentParser()
    parser.add_argument('--write',action='store_true')
    args=parser.parse_args()
    output=json.dumps(build(),indent=2)+'\n'
    path=HERE/'profiles.json'
    if args.write:
        path.write_text(output,encoding='utf-8')
    elif output!=path.read_text(encoding='utf-8'):
        raise SystemExit('profiles differ from exact certificate')
    print('Exact moment and determinant profiles verified.')
