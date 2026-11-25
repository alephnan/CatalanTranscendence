"""Check the odd-prime detection formula and the integer obstructions."""

from fractions import Fraction
from math import comb, isqrt, prod

from replay import explicit_jets


def primes_up_to(limit):
    return [p for p in range(3, limit+1, 2)
            if all(p % d for d in range(3, isqrt(p)+1, 2))]


def residue(value, p):
    return value.numerator * pow(value.denominator, -1, p) % p


def partials(coefficients):
    values = []
    total = Fraction(0)
    for term in coefficients:
        total += term
        values.append(total)
    return values


def replay():
    limit = 140
    a, _, c = explicit_jets(limit+1)
    aa, cc = partials(a), partials(c)
    h = [Fraction(comb(2*j, j), 8**j*(2*j+1)) for j in range(limit+1)]
    sums = partials(h)
    tt = [x+(s-x)/2 for x, s in zip(h, sums)]
    primes = primes_up_to(2*limit+1)
    exceptional = {}
    detected, singles, interpolated = 0, 0, 0
    mixes = ((0, 1), (1, 1), (1, 2), (2, 3), (3, 7))
    for n in range(1, limit+1):
        exceptional[n] = set()
        for p in primes:
            if not n+1 < p <= 2*n+1:
                continue
            k = (p-1)//2
            j = n-k
            factor = pow(-pow(2, -1, p), k, p)
            assert residue(p*p*cc[n], p) == factor*residue(tt[j], p) % p
            assert (p*aa[n]).denominator % p
            if residue(tt[j], p):
                assert (cc[n]/aa[n]).denominator % p == 0
                detected += 1
            else:
                exceptional[n].add(p)
            singles += 1
            if p <= n+2:
                continue
            denominators = []
            for x, y in mixes:
                numer = y*cc[n]+x*c[n+1]
                denom = y*aa[n]+x*a[n+1]
                assert residue(p*p*numer, p) == factor*residue(
                    y*tt[j]+x*(tt[j+1]-tt[j]), p) % p
                denominators.append((numer/denom).denominator)
            for i, (x, y) in enumerate(mixes):
                for t, (b, v) in enumerate(mixes[:i]):
                    assert (denominators[i]*denominators[t]*(v*x-y*b)*(3*n+4)) % p == 0
                    interpolated += 1
    compared, shared_hits = 0, 0
    for n in range(1, limit):
        for gap in range(1, min(17,limit-n)+1):
            x = Fraction(2*n+1, 2)
            u, d = [], []
            for i in range(gap):
                u.append(int((2*x+2*i+1)**2))
                d.append(int(4*(x+i+1)*(2*x+2*i+3)))
            ratios = [Fraction(prod(u[:i]),prod(d[:i])) for i in range(gap+1)]
            for i in range(1,gap+1):
                simplified = Fraction(n+1,n+i+1)*prod(
                    Fraction(n+s,2*n+2*s+1) for s in range(1,i+1))
                assert ratios[i] == simplified
            difference = -Fraction(1,2) + sum(ratios[1:-1], Fraction(0))/2 + ratios[-1]
            obstruction = 2*difference*prod(d)
            assert -Fraction(1,2) < difference < 0 and obstruction.denominator == 1
            common = exceptional[n] & exceptional[n+gap]
            for p in common:
                assert obstruction.numerator % p == 0 and difference.numerator % p == 0
                if gap == 1:
                    assert (3*n+4) % p == 0
                shared_hits += 1
            compared += 1
    # Reconstruct both singular input series directly from the original powers of Y.
    first = [Fraction(1)]
    second = [Fraction(1)]
    for j in range(1,limit+2):
        terms = [(Fraction((-1)**k*comb(j-1,k-1),2**j),2*k+1)
                 for k in range(1,j+1)]
        first.append(sum(c/d for c,d in terms))
        second.append(sum(c/d**2 for c,d in terms))
    orig_c = [sum(first[k]*second[j-k] for k in range(j+1)) for j in range(limit+2)]
    orig_sum = partials(orig_c)
    e = [orig_c[0]/2]
    for c_j in orig_c[1:]:
        e.append((c_j+e[-1])/2)
    dd = partials(e)
    assert all(z>0 for z in dd)
    frobenius, protected = 0, 0
    for n in range(4,limit+1):
        for p in primes:
            if p>n or p*p<=2*n+3:
                continue
            ell,t = divmod(n+1,p)
            target = dd[ell-1] if t else dd[ell-1]+e[ell-1]
            assert residue(p**3*orig_sum[n],p) == residue(target,p)
            frobenius += 1
            if t not in (0,p-1) and residue(dd[ell-1],p):
                assert residue(p**3*orig_c[n+1],p) == 0
                for x,y in mixes:
                    if y%p:
                        num = y*orig_sum[n]+x*orig_c[n+1]
                        den = y*aa[n]+x*a[n+1]
                        assert (num/den).denominator % (p*p) == 0
                        protected += 1
    print(f'{frobenius} directly reconstructed double-pole residues and {protected} prime-square protections.')
    print(f'{singles} exact prime coefficients, including {detected} forced primitive denominators.')
    print(f'{compared} nonzero difference numerators and simplified rational products; '
          f'{shared_hits} shared prime occurrences.')
    print(f'{interpolated} determinant congruences for five different neighboring interpolations.')


if __name__ == '__main__':
    replay()
