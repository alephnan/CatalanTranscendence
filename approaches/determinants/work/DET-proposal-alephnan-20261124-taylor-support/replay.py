"""Reconstruct two actual residual polynomials and audit the denominator bounds."""
from fractions import Fraction as F
from math import comb, factorial, isqrt, lcm
from pathlib import Path
import sys

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "DET-proposal-alephnan-20261122-prime-factors"))
from base_matrices import base_matrix, chebyshev_rows, determinant_mod, rational_moments, row_form


def require(flag, message):
    if not flag:
        raise ArithmeticError(message)


def mod(x, p):
    return x.numerator * pow(x.denominator, -1, p) % p


def trim(f):
    while f and not f[-1]:
        f.pop()
    return f


def rem(f, g, p):
    f = f[:]
    inv = pow(g[-1], -1, p)
    while len(f) >= len(g):
        scale = f[-1] * inv % p
        offset = len(f) - len(g)
        for i, a in enumerate(g):
            f[i + offset] = (f[i + offset] - scale * a) % p
        trim(f)
    return f


def coprime(f, g, p):
    while g:
        f, g = g, rem(f, g, p)
    return len(f) == 1


def product(f, g, p):
    """Kronecker multiplication with no carries between coefficient slots."""
    width = ((min(len(f),len(g))*(p-1)**2).bit_length()+7)//8
    def pack(values):
        return int.from_bytes(b"".join(x.to_bytes(width,"little") for x in values),"little")
    count = len(f)+len(g)-1
    raw = (pack(f)*pack(g)).to_bytes(width*count,"little")
    return [int.from_bytes(raw[i:i+width],"little")%p for i in range(0,len(raw),width)]


def power(f, k, p):
    g = [1]
    while k:
        if k%2:
            g = product(g,f,p)
        k //= 2
        if k:
            f = product(f,f,p)
    return g


def interp(values, p):
    polynomial = [0]*len(values)
    basis = [1]
    for k in range(len(values)):
        for j,c in enumerate(basis):
            polynomial[j] = (polynomial[j]+c*values[0]) % p
        values = [(b-a)%p for a,b in zip(values,values[1:])]
        extended = [0]+basis
        for j,c in enumerate(basis):
            extended[j] = (extended[j]-k*c)%p
        basis = [c*pow(k+1,-1,p)%p for c in extended]
    return polynomial


def evaluate(f, t, p):
    acc = 0
    for a in reversed(f):
        acc = (acc*t+a)%p
    return acc


def actual_polynomials(p, A):
    cheb = chebyshev_rows(53,1)
    def asin(i):
        return mod(F(comb(i,i//2),2**i),p) if i>=0 and i%2==0 else 0
    arc = {i:asin(i) for i in range(-80,81)}
    S = []
    for r in range(59):
        terms = row_form(cheb[abs(r-5)],74,3)
        S.append([4*sum(c*sum((-1)**v*comb(3,v)*arc[i-k-v-9] for v in range(4))
                         for i,c in terms)%p for k in range(58)])
    A = [[mod(x,p) for x in row] for row in A]
    polynomials = []
    for sign in (0,1,-1):
        def det(y):
            matrix = [[A[r][j]+sign*A[r+1][j]+y*(S[r][j]+sign*S[r+1][j])
                       for j in range(58)] for r in range(58)]
            return determinant_mod(matrix,p)
        f = interp([det(x) for x in range(54)],p)
        require(f[0] and f[-1] and evaluate(f,p-1,p)==det(p-1),"extra determinant node")
        polynomials.append(f)
    return polynomials


def support(p,A):
    C,B,D = actual_polynomials(p,A)
    radical = product(C,product(B,D,p),p)
    deriv = [(i*radical[i])%p for i in range(1,len(radical))]
    require(coprime(radical,trim(deriv),p),"all three base factors squarefree and disjoint")
    twist = (-1)**((p-1)//2)
    condensed = product(C,power(product(B,D,p),(p-1)//2,p),p)
    # Affine center t with nonnegative valuation shifts Y by p^2*t, which is
    # zero on reduction. The nonzero scalar in the source has no support effect.
    c = [value*pow(twist,j,p)%p for j,value in enumerate(condensed)]
    indices = [i for i,x in enumerate(c) if x]
    distances = [b-a for a,b in zip(indices,indices[1:])]
    require(indices[0]==0 and indices[-1]==53*p and max(distances)<=159,"support gap")
    for y in (2,3,7):
        expected = evaluate(C,twist*y,p)*pow(evaluate(B,twist*y,p)*evaluate(D,twist*y,p),(p-1)//2,p)
        require(evaluate(c,y,p)==expected%p,"independent specialization")
    print(f"index={p} degree={indices[-1]} nonzero={len(indices)} maximum_jump={max(distances)}")


def denominator_test(H):
    first, second = rational_moments(H)
    L = lcm(*range(1,H+1))
    D = 2**(H+6*H.bit_length())*L**2
    require(all(D%v.denominator==0 for array in (first,second) for row in array for v in row),
            "mixed-moment denominator check")
    print(f"height={H} rational_moment_entries={2*H**2} common_denominator=verified")


def rate_test():
    # For r>1 expand log r = 2 sum y^(2k+1)/(2k+1), y=(r-1)/(r+1).
    def log_bound(r):
        y = (r-1)/(r+1)
        low = 2*sum(y**(2*k+1)/(2*k+1) for k in range(50))
        return low, low+2*y**101/(101*(1-y*y))
    scale = 10**15
    upper_radical = F(isqrt(2*scale**2)+1,scale)
    low_l2,l2 = log_bound(F(2))
    _,lr = log_bound(1+upper_radical)
    delta = F(18,5)
    lower = F(29061,7)-1560-312*delta-(597+336*delta-2*delta**2)*l2-53*delta*lr
    require(lower>F(65932,1000),"certified exponential rate")
    print("block_rate_at_18_over_5 > 65.932 (rational logarithm bounds)")


    rho = F(278376313578, 10**9)
    leading = F(29061,7) - 780 + 569*low_l2
    rational_node = (F(29061,7) - 780 - 156*delta
                     + (569-168*delta+delta**2)*l2 - delta*rho)
    require(569-168*delta+delta**2<0 and rational_node>F(179198,100), "rational-node rate")
    require(leading-delta*rho>F(27638174,10000)
            and leading+F(5468745,100000)>F(38206595,10000), "finite-difference rates")
    print("rational grid block rates > 1791.98 and > 2763.8174; actual-G selected-center cancellation rate > 3820.6595")


def difference_test():
    # Take a full alternating-coefficient polynomial and evaluate the quotient
    # by its defining Taylor formula, without using the leading-term identity.
    m = 17
    coeffs = [(-1)**n*(n+2) for n in range(m+1)]
    x = F(4,5)
    step = F(1,71)
    for k in range(m):
        j = m-k
        def quotient(t):
            return sum(coeffs[n]*comb(n,i)*t**(n-i)*(x-t)**(i-j)
                       for i in range(j,m+1) for n in range(i,m+1))
        difference = sum((-1)**(k-i)*comb(k,i)*quotient(i*step) for i in range(k+1))
        expected = factorial(k)*step**k*coeffs[m]*comb(m-1,k)
        require(difference==expected, "leading coefficient in the center")
    print("center-variable finite differences: all 17 proper depths match")


def main():
    denominator_test(60)
    rate_test()
    difference_test()
    # If a root multiplicity reaches p, differentiation can miss that factor.
    # 1+T^p over F_p has endpoint distance p despite radical degree one.
    require(all(comb(17,i)%17==0 for i in range(1,17)),"inseparability control")
    A = base_matrix()
    for p in (317,331):
        support(p,A)
    print("PASS: supplied factorization replayed on the actual base design at two different index primes")


if __name__ == "__main__":
    main()
