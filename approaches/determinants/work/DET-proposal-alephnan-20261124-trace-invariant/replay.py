"""Exact controls of trace-invariant Hankel polynomials from two filters."""
import argparse
from fractions import Fraction as Q
from importlib.util import module_from_spec, spec_from_file_location
import json
from math import comb, gcd, isqrt
from pathlib import Path
import sys

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[3]
sys.path.insert(0, str(ROOT))
from shared.catalan import enclosure


def load_determinants():
    path = HERE.parent / "DET-proposal-alephnan-20261122-growing-root-rates" / "replay.py"
    spec = spec_from_file_location("growing_hankel_tools", path)
    module = module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


DET = load_determinants()


def tail_prefix(j):
    return sum((Q((-1)**a, (2*a+1)**2) for a in range(j)), Q(0))


def compact_prefix(j):
    if j == 0:
        return Q(0)
    # Multiply 1-h^j by 2^j first. h=(y^2-y)/2.
    numerator = [0] * (2*j+1)
    numerator[0] = 2**j
    for b in range(j+1):
        numerator[j+b] = -(-1)**(j-b)*comb(j,b)
    quotient = []
    previous = 0
    for coefficient in numerator[:-1]:
        previous = coefficient - previous
        quotient.append(previous)
    if previous != numerator[-1]:
        raise ArithmeticError("Division by 1+y was not exact")
    return sum((Q(c, 2**j*(2*k+1)**2) for k,c in enumerate(quotient)), Q(0))


def compact_prefix_increment(j):
    """Alternative moment formula from (1-h)/(1+y)=1-y/2."""
    result = Q(0)
    for k in range(j+1):
        base = 2*(j+k)+1
        term = Q(1,base**2)-Q(1,2*(base+2)**2)
        result += (-1)**k*comb(j,k)*term
    return Q((-1)**j,2**j)*result


def polynomial(values, n):
    def evaluate(arg, method=DET.det_q):
        return method([[values[i+j]-arg for j in range(n)] for i in range(n)])
    intercept = evaluate(0)
    slope = evaluate(1)-intercept
    if slope >= 0 or evaluate(2) != intercept+2*slope:
        raise ArithmeticError("Wrong slope or affine interpolation")
    if n <= 4 and evaluate(-2, DET.det_naive) != intercept-2*slope:
        raise ArithmeticError("Cofactor control failed")
    return -intercept/slope


def log2_interval(low, high):
    if low <= 0 or high < low:
        raise ArithmeticError("Unresolved positive interval")
    def floor_log2(x):
        k = x.numerator.bit_length()-x.denominator.bit_length()
        return k if x >= Q(2)**k else k-1
    kl, kh = floor_log2(low), floor_log2(high)
    return [kl, kh if high == Q(2)**kh else kh+1]


def valuation(z, prime):
    if z == 0:
        raise ZeroDivisionError("zero has no finite valuation")
    count = 0
    while z%prime == 0:
        z //= prime
        count += 1
    return count


def primes_upto(bound):
    return [p for p in range(2, bound+1)
            if all(p%d for d in range(2, isqrt(p)+1))]


def build():
    for j in range(32):
        if compact_prefix(j+1)-compact_prefix(j) != compact_prefix_increment(j):
            raise ArithmeticError("Independent compact prefix difference failed")
    g_low, g_high = enclosure(210)
    records, prime_records, spectrum, window = [], [], [], []
    minors = {}
    primes = [p for p in primes_upto(97) if p >= 11]
    rational_traces = [Q(0),Q(2)]
    for r in rational_traces:
        e = int(2*g_low > r)
        if not e and 2*g_high >= r:
            raise ArithmeticError("Trace not separated")
        y_endpoints = [g*g-r*g for g in (g_low, g_high)]
        if g_low < r/2 < g_high:
            raise ArithmeticError("Need to include the vertex")
        for mode in ("folded", "unfolded", "compact"):
            def prefix(m):
                if mode == "compact":
                    return compact_prefix(m+e)
                return tail_prefix((2*m if mode == "folded" else m)+e)
            last_index = ((max(primes)+1)//2 if mode=="unfolded" else (max(primes)+3)//4) + 2
            samples = [prefix(m) for m in range(2*last_index+1)]
            values = [s*s-r*s for s in samples]
            selected = set(range(1,19)) if mode!="compact" else set(range(1,10))
            for p in primes:
                m = next(k for k,s in enumerate(samples) if s.denominator%p==0)
                expected = ((p+1-2*e+3)//4 if mode=="folded"
                            else (p+1+3)//4-e)
                if mode == "unfolded":
                    expected = (p+1)//2-e
                if m != expected or valuation(samples[m].denominator,p) != 2:
                    raise ArithmeticError("First prime crossing mismatch")
                n = m+1
                if n <= 14:
                    selected.add(n)
                # Compute the primitive p-slope lower bound directly at the
                # boundary by inverting the anti-triangular matrix modulo p.
                scaled = []
                for s in samples[:2*n-1]:
                    a = s*p*p
                    residue = (a.numerator*pow(a.denominator,-1,p))%p
                    scaled.append(residue*residue%p)
                first = scaled[m]
                inverse = []
                for j in range(n):
                    total = sum(scaled[m+j-i]*inverse[i] for i in range(j))
                    inverse.append((1-total)*pow(first,-1,p)%p)
                relative = sum(inverse)%p
                if mode!="compact" and relative!=1:
                    raise ArithmeticError("Unexpected step inverse")
                if n<=14:
                    prime_records.append((str(r),mode,p,n,relative))
            for n in sorted(selected):
                root = polynomial(values,n)
                a,b = root.denominator,-root.numerator
                if gcd(a,b)!=1:
                    raise ArithmeticError("Failed primitive normalization")
                low = -(a*max(y_endpoints)+b)
                high = -(a*min(y_endpoints)+b)
                proof_bits = log2_interval(low, high)
                if mode != "compact":
                    for prime in primes:
                        m = (prime+1-2*e+3)//4
                        gap = n-1-m
                        c = 8*m+2*e+1-2*prime
                        outside = 3*prime <= 8*n+4 or 8*gap+c+6 >= prime
                        if mode == "unfolded":
                            m = (prime+1)//2-e
                            gap = n-1-m
                            c = 3-2*e
                            outside = 3*prime <= 4*n+4 or 4*gap+c+2 >= prime
                        if gap < 0 or outside:
                            continue
                        if (mode,gap,c) not in minors:
                            def entry(k):
                                if mode == "unfolded":
                                    den = 2*k+c
                                    return Q(1,den**2)+Q(1,(den+2)**2)
                                den = 4*k+c
                                return (Q(1,den**2)-Q(1,(den+2)**2)
                                        -Q(1,(den+4)**2)+Q(1,(den+6)**2))
                            minors[mode,gap,c] = DET.det_q([[entry(i+j) for j in range(gap)]
                                                      for i in range(gap)])
                        minor = minors[mode,gap,c]
                        if minor <= 0 or minor.denominator % prime == 0:
                            raise ArithmeticError("Invalid rational residual minor")
                        val = valuation(a,prime)
                        if minor.numerator % prime and val != 4:
                            raise ArithmeticError("Incorrect window prediction")
                        residue = minor.numerator * pow(minor.denominator,-1,prime) % prime
                        window.append([str(r),mode,n,prime,m,gap,c,residue,val])
                if n<=9:
                    records.append(dict(trace=str(r), filter=mode, n=n,
                                        ascending=[b,a], degree=1,
                                        height=max(a,abs(b)), length=a+abs(b),
                                        negative_value_dyadic_exponents=proof_bits,
                                        lifted_X=dict(ascending=[b, -int(r)*a, a],
                                                      degree=2, height=max(abs(b),abs(int(r)*a),a),
                                                      length=abs(b)+abs(int(r)*a)+a)))
                for rr,which,p,size,u in prime_records:
                    if (rr,which,size)==(str(r),mode,n):
                        val=valuation(a,p)
                        if val<4 or (u and val!=4):
                            raise ArithmeticError("Incorrect primitive p-valuation")
                        spectrum.append([str(r),mode,n,p,u,val])
    return dict(degree_one_polynomials_in_Y=records, prime_valuations=spectrum, tail_prime_windows=window)


def main():
    parser=argparse.ArgumentParser()
    parser.add_argument("--write",action="store_true")
    option=parser.parse_args()
    data=build()
    path=HERE/"certificate.json"
    encoded=json.dumps(data,indent=2)+"\n"
    if option.write:
        path.write_text(encoded)
    elif path.read_text()!=encoded:
        raise ArithmeticError("Certificate changed")
    print(f"{len(data['degree_one_polynomials_in_Y'])} primitive forms, "
          f"{len(data['prime_valuations'])} boundary prime valuations, "
          f"{len(data['tail_prime_windows'])} tail window checks; exact replay passed.")


if __name__=="__main__":
    main()
