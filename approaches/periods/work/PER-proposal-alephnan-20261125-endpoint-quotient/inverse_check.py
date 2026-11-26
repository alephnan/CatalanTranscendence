"""Verify the inverse-branch grades by solving the original triangular composition."""

from fractions import Fraction as Q
from math import comb, gcd, lcm


def primes_upto(stop):
    primes = []
    for number in range(2,stop+1):
        if all(number%p for p in primes if p*p <= number):
            primes.append(number)
    return primes


def valuation(number, prime):
    number = Q(number)
    if not number:
        return float('inf')
    numerator, denominator = abs(number.numerator), number.denominator
    value = 0
    while numerator % prime == 0:
        numerator //= prime
        value += 1
    while denominator % prime == 0:
        denominator //= prime
        value -= 1
    return value


def inverse_values(count, b):
    # Build [z^t](F-1)^i without a reversion or Lagrange formula.
    h = [Q(0)]+[Q((-1)**i,(2*i+1)**2) for i in range(1,count)]
    columns = [[Q(1)]+[Q(0)]*(count-1)]
    for i in range(1,count):
        prev = columns[-1]
        columns.append([sum(prev[j]*h[t-j] for j in range(i-1,t)) for t in range(count)])
    # phi=(-1)^b*(1+z)^b/(1-z)^b, directly in z.
    phi = [(-1)**b*sum(comb(b,j)*comb(b+t-j-1,b-1) for j in range(min(b,t)+1))
           for t in range(count)]
    result = []
    for t in range(count):
        old = sum(c*columns[i][t] for i,c in enumerate(result))
        result.append((phi[t]-old)/columns[t][t])
    assert all(sum(result[i]*columns[i][t] for i in range(t+1)) == phi[t] for t in range(count))
    return result, columns



def branch_controls():
    # Unramified quadratic ring modulo 7^12, with omega^2=3.
    p, digits = 7, 12
    modulus = p**digits

    def add(x, y):
        return ((x[0]+y[0])%modulus,(x[1]+y[1])%modulus)

    def subtract(x, y):
        return ((x[0]-y[0])%modulus,(x[1]-y[1])%modulus)

    def multiply(x, y):
        return ((x[0]*y[0]+3*x[1]*y[1])%modulus,(x[0]*y[1]+x[1]*y[0])%modulus)

    def scale(x, integer):
        return (integer*x[0]%modulus,integer*x[1]%modulus)

    def inverse(x):
        denom = pow((x[0]**2-3*x[1]**2)%modulus,-1,modulus)
        return scale((x[0],-x[1]),denom)

    def raised(x, exponent):
        result = (1,0)
        while exponent:
            if exponent%2:
                result = multiply(result,x)
            x = multiply(x,x)
            exponent //= 2
        return result

    def local_v(x):
        return min(valuation(x[0],p),valuation(x[1],p),digits)

    # Compute (F(7t)-1)/7. For k >= 34, 2*k+1 <= 7**((k-1)/4),
    # initially and by comparison of successive ratios. The omitted valuations
    # k-1-2*v_7(2*k+1) are at least (k-1)/2 > digits.
    coeffs = [0]
    for k in range(1,2*digits+10):
        odd = 2*k+1
        v = valuation(odd,p)
        coeffs.append((-1)**k*p**(k-1-2*v)*pow(odd//p**v,-2,modulus)%modulus)

    def source(t, h):
        accum = (0,0)
        for coeff in reversed(coeffs):
            accum = add(multiply(accum,t),(coeff,0))
        return subtract(accum,(h//p,0))

    zero, one = (0,0),(1,0)
    profiles = ((0,1,2),(0,7,14),(0,7,49),(0,1,50),(0,49,98))
    details = []
    for h in (0,49,98):
        roots = []
        for initial in ((0,0),(0,1),(0,6)):
            # Reduced polynomial is 3t-t^3, with roots 0, omega, -omega.
            t = initial
            derivative = (3 if t==zero else -6)%p
            for k in range(1,digits):
                old = source(t,h)
                assert local_v(old) >= k
                correction = scale((old[0]//p**k%p,old[1]//p**k%p),-pow(derivative,-1,p)*p**k)
                t = add(t,correction)
            assert source(t,h) == zero
            z = scale(t,p)
            roots.append(multiply(subtract(z,one),inverse(add(z,one))))
        for profile in profiles:
            vals = [[raised(y,b) for b in profile] for y in roots]
            cofactors = []
            for i in range(3):
                first,second = [j for j in range(3) if j!=i]
                minor = subtract(multiply(vals[first][1],vals[second][2]),
                                 multiply(vals[first][2],vals[second][1]))
                cofactors.append(scale(minor,(-1)**i))
            determinant = add(add(cofactors[0],cofactors[1]),cofactors[2])
            det_v = local_v(determinant)
            target = 3+sum(valuation(profile[j]-profile[i],p) for j in range(3) for i in range(j))
            assert det_v == target < digits
            co_v = 1+valuation(profile[2]-profile[1],p)
            assert all(local_v(c)==co_v for c in cofactors)
            assert det_v-co_v == 2+valuation(profile[1]*profile[2],p)
            if h == 0:
                details.append((profile,det_v,co_v))
    return len(profiles)*3,details

def inverse_report():
    count = 92
    ls, _ = inverse_values(count,1)
    lower_checks = 0
    leading_checks = 0
    for p in primes_upto(2*count+1):
        if p < 5:
            assert all(x.denominator%p for x in ls)
            continue
        a = (p-3)//2
        for t in range(1,count):
            assert valuation(ls[t],p) >= -2*((t-1)//a)
            lower_checks += 1
        for j in range(1,1+(count-2)//a):
            t = 1+j*a
            if t%p and comb(j*(a+1),j)%p:
                assert valuation(ls[t],p) == -2*j
                leading_checks += 1
    skipped = [(p,j) for p,j in ((5,3),(7,5),(11,7))
               if (1+j*((p-3)//2))%p and comb(j*((p-1)//2),j)%p == 0]
    assert skipped
    for p,j in skipped:
        assert valuation(ls[1+j*((p-3)//2)],p) > -2*j
    lift_grades = []
    for p,j in ((5,5),(5,25),(7,7),(7,14),(11,11),(11,22)):
        t = 1+j*((p-3)//2)
        assert valuation(ls[t],p) == -2*j
        lift_grades.append((p,j,t))

    # W0=X-1=h; the actual inverse coefficients choose the least raw multiple.
    contact, b = 10, 2
    branch, cols = inverse_values(contact,b)
    formal = [Q(0)]+[-u for u in branch[:-1]]
    clearing = lcm(*(v.denominator for v in formal))
    # Evaluate Q(h+1) and h*phi(z) back at the original F(z) series.
    h = [Q(0)]+[Q((-1)**i,(2*i+1)**2) for i in range(1,contact)]
    left = [sum(formal[i]*cols[i][t] for i in range(t+1)) for t in range(contact)]
    phi_z = [(-1)**b*sum(comb(b,j)*comb(b+t-j-1,b-1) for j in range(min(b,t)+1)) for t in range(contact)]
    assert all(left[t]+sum(h[k]*phi_z[t-k] for k in range(t+1)) == 0 for t in range(contact))
    q = [sum(clearing*formal[t]*comb(t,i)*(-1)**(t-i) for t in range(i,contact)) for i in range(contact)]
    assert all(v.denominator == 1 for v in q)
    height = max(clearing,*(abs(v.numerator) for v in q))
    assert gcd(clearing,*(v.numerator for v in q)) == 1
    crude = 1
    for p in primes_upto(2*contact+1):
        if p >= 5:
            crude *= p**(2*((contact-2)//((p-3)//2)))
    assert crude%clearing == 0
    branch_checks,details = branch_controls()
    return [f"Inverse-branch bounds: {lower_checks} actual coefficient valuations, {leading_checks} exact leading grades; {len(skipped)} vanishing binomial exceptions.",
            f"Exact Frobenius-stretched (prime, weight, source index) cases: {lift_grades}.",
            f"Two-layer inverse construction for W0=X-1, b=2, M={contact}: least endpoint content {clearing}, primitive full height {height}, interior degree {len(q)-1}.",
            f"Multi-row inverse fibers: {branch_checks} actual three-branch matrices in the unramified quadratic ring modulo 7^12.",
            f"(Parameter exponents, determinant valuation, each target cofactor valuation): {details}."]
