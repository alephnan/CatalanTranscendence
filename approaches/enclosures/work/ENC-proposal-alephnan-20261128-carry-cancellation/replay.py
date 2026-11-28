"""Exact checks for primitive denominator loss along Catalan WZ rays."""

import argparse
import json
from fractions import Fraction
from functools import cache
from itertools import combinations
from math import factorial, gcd, isqrt, lcm, prod
from pathlib import Path

HERE = Path(__file__).resolve().parent
Q = Fraction


def step(n,k):
    return Q((-1)**(n+k)*16**n*factorial(n)**2*factorial(2*n),
             prod((2*k+2*j+1)**2 for j in range(2*n+1)))


def vertical_ratio(n,k):
    return -Q(16*(n+1)**2*(2*n+2)*(2*n+1),
              (2*k+4*n+3)**2*(2*k+4*n+5)**2)


def horizontal_ratio(n,k):
    return -Q((2*k+1)**2,(2*k+4*n+3)**2)


def multiplier(n,k):
    return Q(40*n*n+56*n+19+24*n*k+16*k+4*k*k,2*(2*k+4*n+3)**2)


def axis_data(last):
    result = []
    r,f = Q(0),Q(1)
    for n in range(last+1):
        result.append((r,f))
        r += f*multiplier(n,0)
        f *= vertical_ratio(n,0)
    return result


def make_endpoint(axis):
    @cache
    def at(n,k):
        r,f = axis[n]
        for j in range(k):
            r += f
            f *= horizontal_ratio(n,j)
        return r,f
    return at


def valuation(integer,p):
    if not integer:
        raise ValueError("infinite valuation")
    count = 0
    while integer%p==0:
        integer //= p
        count += 1
    return count


def odd(x):
    return x//(x & -x)


@cache
def odd_factor(index):
    fac = factorial(index)
    return odd(fac//gcd(fac,lcm(*range(1,index+2))))


def normalized_steps(n,k,h,d):
    f = Q(1)
    for s in range(n,n+h):
        yield f*multiplier(s,k)
        f *= vertical_ratio(s,k)
    for j in range(k,k+d):
        yield f
        f *= horizontal_ratio(n+h,j)


def cancellation(endpoint):
    count = terms = strong = bottom = 0
    example = None
    for n in (1,4,9,15):
        for k in (0,2,11):
            r,f = endpoint(n,k)
            direct = sum((Q((-1)**j,(2*j+1)**2) for j in range(k)),Q(0))
            direct += sum((step(j,k)*multiplier(j,k) for j in range(n)),Q(0))
            assert r==direct and f==step(n,k)
            bottom += 1
            for h in (0,1,2,3,7,13,19):
                for d in (0,1,3,11,17):
                    if not (h or d):
                        continue
                    dv = prod((2*k+4*s+3)**2*(2*k+4*s+5)**2 for s in range(n,n+h))
                    dh = prod((2*j+4*(n+h)+3)**2 for j in range(k,k+d))
                    den = 2*dv*dh
                    common = (odd_factor(h-1) if h else 1)**4*odd_factor(d)**2
                    assert den%common==0
                    values = list(normalized_steps(n,k,h,d))
                    for value in values:
                        cleared = den*value
                        assert cleared.denominator==1 and cleared.numerator%common==0
                        terms += 1
                    delta = sum(values,Q(0))
                    other,_ = endpoint(n+h,k+d)
                    assert delta and f*delta==other-r
                    assert (den//common)%delta.denominator==0
                    count += 1
                    if common>1:
                        strong += 1
                        record = [n,k,h,d,common,den.bit_length(),(den//common).bit_length()]
                        if example is None or common>example[4]:
                            example=record
    return {"rectangles":count,"cleared_summands":terms,"nontrivial_common_factors":strong,
            "independent_bottom_paths":bottom,
            "largest_sample_n_k_h_d_common_original_bits_reduced_bits":example}


def primes(limit):
    return [p for p in range(3,limit+1,2)
            if all(p%d for d in range(3,isqrt(p)+1,2))]


def prime_cells(n,k,p):
    a,v = divmod(n,p)
    m,y = divmod(k+(p-1)//2,p)
    r = 2*n%p
    return a,m,(2*v)//p,y+r>=p,y+r==p-1


def residue(x,p):
    return x.numerator*pow(x.denominator,-1,p)%p


def loss_charges(endpoint):
    stats = dict.fromkeys(("base_primes","protected","carry","boundary_removed",
                           "coarse_zero_removed","protected_losses","carry_losses",
                           "shared_carry_losses","cell_changes","surpluses",
                           "weighted_charge_comparisons"),0)
    example = []
    for t in (Q(0),Q(1,4),Q(5,7),Q(1),Q(7,4)):
        for n in range(12,66,3):
            k = int(t*n)
            r,f = endpoint(n,k)
            ray = [(h,int(t*(n+h))-k) for h in (0,1,2,4,7,9,12,16,21,26)]
            grid = [(0,1),(0,5),(1,0),(2,6),(4,0),(7,3),(0,12)]
            offsets = tuple(dict.fromkeys(ray+grid))
            pairs = [endpoint(n+h,k+d) for h,d in offsets]
            changes = [(s-r)/f for s,_ in pairs]
            assert len(set(changes))==len(changes)
            for p in primes(2*k+4*n):
                a,m,half,carry,boundary = prime_cells(n,k,p)
                if p<=2*abs(2*m-1)+8*(a+2):
                    continue
                stats["base_primes"]+=1
                if boundary:
                    assert (2*k+4*n+1)%p==0
                    stats["boundary_removed"]+=1
                    continue
                exponent = 2+half if carry else 2
                vf = valuation(abs(f.numerator),p)-valuation(f.denominator,p)
                if not carry:
                    coarse,small_step=endpoint(a,m)
                    coarse+=Q(half,2)*small_step
                    assert coarse>0
                    assert residue(p*p*r,p)==(-1)**((p-1)//2)*residue(coarse,p)%p
                    if coarse.numerator%p==0:
                        stats["coarse_zero_removed"]+=1
                        continue
                    assert valuation(r.denominator,p)==2 and vf==-half
                else:
                    assert valuation(r.denominator,p)<=exponent and vf==-exponent
                stats["carry" if carry else "protected"]+=1
                lost = []
                mass = 0
                for i,((at,_),(h,d)) in enumerate(zip(pairs,offsets)):
                    exp = valuation(at.denominator,p)
                    if prime_cells(n+h,k+d,p)[3]!=carry:
                        stats["cell_changes"]+=1
                    if exp>exponent:
                        stats["surpluses"]+=1
                    if exp<exponent:
                        mass+=exponent-exp
                        lost.append(i)
                        if not carry:
                            assert changes[i] and changes[i].denominator%p==0
                if carry:
                    stats["carry_losses"]+=len(lost)
                    charged = 0
                    for i,j in combinations(lost,2):
                        diff = changes[j]-changes[i]
                        assert diff and diff.numerator%p==0
                        charged += 1
                        if len(example)<6 and not any(e[-1]==p for e in example):
                            example.append([n,k,list(offsets[i]),list(offsets[j]),p])
                    stats["shared_carry_losses"]+=charged
                    assert mass<=exponent+3*charged
                else:
                    stats["protected_losses"]+=len(lost)
                    assert mass<=2*sum(x.denominator%p==0 for x in changes)
                stats["weighted_charge_comparisons"]+=1
    assert stats["carry_losses"] and stats["protected_losses"] and stats["shared_carry_losses"]
    assert stats["cell_changes"] and stats["surpluses"]
    return {"counts":stats,"shared_carry_loss_examples_n_k_offsets_p":example}


def cubics(t):
    """Intervals in z=1/x over one period with a third admissible prime power."""
    period = t.denominator
    cuts = {Q(0),Q(period)}
    for slope,shift in ((Q(2),Q(0)),(t,Q(1,2)),(t+2,Q(1,2))):
        if not slope:
            continue
        for j in range(-1,int(slope*period+shift)+2):
            at = (j-shift)/slope
            if 0<at<period:
                cuts.add(at)
    intervals = []
    cuts = sorted(cuts)
    for left,right in zip(cuts,cuts[1:]):
        z = (left+right)/2
        if z%1>=Q(1,2) and (t*z+Q(1,2))%1+(2*z)%1>=1:
            intervals.append((left,right))
    return intervals


def floor(x):
    return x.numerator//x.denominator


def ceil(x):
    return -floor(-x)


def integral(t,periods=1024,scale=10**10):
    intervals = cubics(t)
    period = t.denominator
    denominator=lcm(*(v.denominator for bounds in intervals for v in bounds))
    modulus=denominator*period
    coefficients=[0]*modulus
    for a,b in intervals:
        coefficients[int(denominator*a)%modulus]+=1
        coefficients[int(denominator*b)%modulus]-=1
    assert sum(coefficients)==0 and any(coefficients)
    for count in range(1,5):
        harmonic=sum((Q(denominator*coefficients[j%modulus],j)
                      for j in range(1,count*modulus+1) if coefficients[j%modulus]),Q(0))
        cells=sum((1/(index*period+a)-1/(index*period+b)
                   for index in range(count) for a,b in intervals),Q(0))
        assert harmonic==cells
    low = high = 0
    for index in range(periods):
        for a,b in intervals:
            assert a>0
            area = 1/(index*period+a)-1/(index*period+b)
            low+=floor(scale*area)
            high+=ceil(scale*area)
    high+=ceil(Q(scale,periods*period))
    base = 2*(2*t+4)
    lo,hi = base+Q(low,scale),base+Q(high,scale)
    if t==Q(5,7):
        assert Q(11524,1000)<lo<hi<Q(11525,1000)
    return {"period":period,"periods":periods,
            "periodic_harmonic_modulus":modulus,"harmonic_prefix_checks":4,
            "positive_z_intervals":[[str(a),str(b)] for a,b in intervals],
            "Lambda_times_10_to_6_outward":[floor(10**6*lo),ceil(10**6*hi)]}


def primitive_samples(endpoint):
    records=[]
    for n in (7,14,28,56,112,192):
        q=endpoint(n,5*n//7)[0].denominator
        other=endpoint(5*n,25*n//7)[0].denominator
        integer=q*other
        records.append({"n":n,"q_bits":q.bit_length(),"q_5n_bits":other.bit_length(),
                        "product_bits":integer.bit_length(),
                        "old_cutoff_bits":(3_051_642**n).bit_length(),
                        "higher_cutoff_bits":(4_844_179**n).bit_length(),
                        "below_larger_cutoff":integer<=4_844_179**n})
    assert all(not item["below_larger_cutoff"] for item in records)
    return records


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--emit",action="store_true",help="print the certificate")
    args=parser.parse_args()
    endpoint=make_endpoint(axis_data(5*192))
    cert={"displacements":cancellation(endpoint),"loss_charges":loss_charges(endpoint),
          "full_rate":{str(t):integral(t) for t in (Q(0),Q(5,7),Q(1),Q(2))},
          "primitive_samples":primitive_samples(endpoint)}
    rendered=json.dumps(cert,indent=2)+"\n"
    if args.emit:
        print(rendered,end="")
    else:
        if rendered!=(HERE/"certificate.json").read_text(encoding="utf-8"):
            raise SystemExit("certificate differs")
        print("Certificate matched.")
        print("Cleared summands:",cert["displacements"]["cleared_summands"])
        print("Prime charges:",cert["loss_charges"]["counts"]["weighted_charge_comparisons"])
        print("Lambda(5/7) times 10^6:",cert["full_rate"]["5/7"]["Lambda_times_10_to_6_outward"])


if __name__=="__main__":
    main()
