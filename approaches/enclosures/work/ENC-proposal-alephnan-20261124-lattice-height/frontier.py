"""Two height-one witnesses per degree, checked using rational arithmetic."""
from fractions import Fraction
from math import gcd
from lattice import catalan_interval, power_intervals


def candidates(n):
    bits = n+48
    lo,hi = catalan_interval(bits)
    unit = 1 << bits
    powers = power_intervals(lo,hi,bits,n)
    a,b = powers[n]
    for sign in (-1,1):
        x = Fraction(lo+hi,2*unit)
        r = x + sign * Fraction(9*(a+b),4*unit)
        # Certify that the rational evaluation point is in the required band.
        gap_lo,gap_hi = ((r-Fraction(hi,unit),r-Fraction(lo,unit)) if sign>0
                         else (Fraction(lo,unit)-r,Fraction(hi,unit)-r))
        if not 4*Fraction(b,unit) < gap_lo <= gap_hi < 5*Fraction(a,unit):
            raise ArithmeticError("surrogate outside certified band")
        # Work over one common denominator for all powers to avoid a gcd per term.
        p,q = r.numerator,r.denominator
        residue = q**n
        power = residue
        coefficients = [-1]
        for _ in range(1,n):
            power = (power//q)*p
            digit = int(residue >= power)
            coefficients.append(digit)
            residue -= digit*power
        coefficients.append(1)
        lower = sum(c*(u if c<0 else l) for c,(l,u) in zip(coefficients,powers))
        upper = sum(c*(l if c<0 else u) for c,(l,u) in zip(coefficients,powers))
        if sign<0:
            abs_lo,abs_hi = lower,upper
        else:
            abs_lo,abs_hi = -upper,-lower
        if not 2*b < abs_lo <= abs_hi < 2800*a:
            raise ArithmeticError("failed sign or rate certificate")
        yield {"degree":n,"root_side":"above" if sign>0 else "below",
               "positive_exponents":[i for i,c in enumerate(coefficients) if c>0],
               "height":1,"l1":sum(map(abs,coefficients)),"content":gcd(*coefficients),
               "value_numerators":[lower,upper],"dyadic_denominator_bits":bits}


if __name__ == "__main__":
    import json
    for n in (128,256,512):
        for result in candidates(n):
            print(json.dumps(result,separators=(",",":")))
