"""Exact controls for the even-weight Fourier projections and primitive-level sum."""
from fractions import Fraction as Q
from math import comb, factorial, gcd


def evaluate(coefficients, t):
    value = Q(0)
    for c in reversed(coefficients):
        value = value*t + c
    return value


def bernoulli_numbers(m):
    result = [Q(1)]
    for j in range(1, m+1):
        result.append(-sum(comb(j+1,k)*result[k] for k in range(j))/(j+1))
    return result


def fourier_polynomials():
    bernoulli = bernoulli_numbers(20)
    coefficients = [Q(1,8), -Q(1,4)]
    for s in range(1, 11):
        weight = 2*s
        # Subtract the even Fourier terms from the full Bernoulli polynomial.
        factor = Q((-1)**(s+1)*2**(weight-1), factorial(weight))
        expected = [factor*comb(weight,k)*bernoulli[weight-k]*(Q(1,2**k)-Q(1,2**weight))
                    for k in range(weight+1)]
        assert coefficients == expected[:len(coefficients)] and not any(expected[len(coefficients):])
        assert evaluate(coefficients,Q(1,2)) == 0
        assert evaluate(coefficients,Q(1,6)) == -evaluate(coefficients,Q(5,6)) > 0
        if s == 1:
            assert evaluate(coefficients,Q(1,6)) == Q(1,12)
        # Two integrations using C_s'(0)=0 at the new weight and C_s(π/2)=0.
        coefficients = [Q(0), Q(0)] + [-c/Q((k+1)*(k+2)) for k,c in enumerate(coefficients)]
        coefficients[0] = -evaluate(coefficients,Q(1,2))
    print('Even-weight projections through weight 20 equal the independent Bernoulli polynomials.')


def chi4(n):
    return (0,1,0,-1)[n%4]


def primitive_sums():
    for p, r in ((3,1),(3,2),(3,3),(5,1),(5,2),(7,2),(11,1),(13,1)):
        n = p**r
        smaller = n//p
        units = [a for a in range(n) if gcd(a,n)==1]
        for j in range(1,4*n,2):
            # Sum ζ_n^(aj) over units by counting each residue, independently of the divisibility formula.
            counts = [0]*n
            for a in units:
                counts[a*j%n] += 1
            # For n=p^r reduce the coefficient list using Φ_n(T)=1+T^smaller+...+T^((p−1)smaller).
            for k in range(n-smaller,n):
                for h in range(1,p):
                    counts[k-h*smaller] -= counts[k]
                counts[k] = 0
            assert not any(counts[1:])
            assert counts[0] == n*(j%n==0) - smaller*(j%smaller==0)
            if j%n==0:
                assert chi4(j)==chi4(n)*chi4(j//n)
        for s in range(1,8):
            factor = Q(chi4(p),p**(2*s-1))
            assert factor**r - factor**(r-1) != 0
    # For q=exp(iπ/6), 2sin(jπ/6) on odd classes, then separate multiples of three.
    for j, twice_sin in zip(range(1,12,2),(1,2,1,-1,-2,-1)):
        assert twice_sin == (-2 if j%3==0 else 1)*chi4(j)
    print('Primitive orbit filters agree at every odd residue for eight prime-power levels.')


def reciprocal_controls():
    # Coefficients of 1/(2 cos(w/2)) from multiplication of formal series.
    sec = [Q(1,2)]
    for k in range(1,12):
        sec.append(-sum(sec[k-j]*Q((-1)**j, 2**(2*j)*factorial(2*j)) for j in range(1,k+1)))
    for s in range(1,13):
        coeff = [sec[s-j-1]/factorial(2*j+1) for j in range(s)]
        assert all(c > 0 for c in coeff)
        assert coeff[-1] == Q(1,2*factorial(2*s-1))
        if s == 2:
            assert coeff == [Q(1,16), Q(1,12)]
        for k in range(1,5):
            # P_s(i k)/i, checked against the finite sine expression.
            lhs = sum(c*(-1)**j*k**(2*j+1) for j,c in enumerate(coeff))
            rhs = Q((-1)**(s-1),factorial(2*s-1))*sum((-1)**(k-j)*(Q(j)-Q(1,2))**(2*s-1) for j in range(1,k+1))
            assert lhs == rhs != 0
    exp8_upper = sum(Q(8**j,factorial(j)) for j in range(45)) + Q(8**45,factorial(45))/(1-Q(8,46))
    assert 2916*exp8_upper < 8692474
    cluster_scale = 4346237
    assert (2*cluster_scale)**9019 > (cluster_scale+1)**9428
    assert 2916**2*Q(68,25)**16 < min(17**13,161**7,8*10**13-3)
    print('Reciprocal polynomials, four imaginary frequencies and the real field thresholds passed.')


def multiply_in_pure_field(left, right):
    """Multiply in the power basis for Q[T]/(T^p - 2)."""
    p = len(left)
    result = [0] * p
    for i, a in enumerate(left):
        for j, b in enumerate(right):
            index = i + j
            if index < p:
                result[index] += a * b
            else:
                result[index - p] += 2 * a * b
    return result


def integral_arguments():
    cases = 0
    for p in (3, 5, 7, 11, 13, 17, 19):
        k = p // 4
        parameters = [(1, 2)]
        if p >= 5:
            parameters.append((p * factorial(k), 2 * k))
        one = [1] + [0] * (p - 1)
        generator = [0, 1] + [0] * (p - 2)
        control = one
        for _ in range(p):
            control = multiply_in_pure_field(control, generator)
        assert control == [2] + [0] * (p - 1)

        for scale, order in parameters:
            delta = [scale * comb(order, i) * (-1)**(order - i)
                     if i <= order else 0 for i in range(p)]
            numerator = [x + d for x, d in zip(one, delta)]
            denominator = [x - d for x, d in zip(one, delta)]
            top, bottom = one, one
            for _ in range(4):
                top = multiply_in_pure_field(top, numerator)
                bottom = multiply_in_pure_field(bottom, denominator)
                pivot = next(i for i, value in enumerate(bottom) if value)
                assert any(x * bottom[pivot] != y * top[pivot]
                           for x, y in zip(top, bottom))
                cases += 1
    print(f'{cases} nonrational powers of the reciprocal parameters checked in exact prime-degree fields.')


def central_degree_controls():
    precision = 64
    modulus = 1 << precision
    for degree in range(2, 17):
        required_power = 4 * (degree & -degree)
        q = next(n for n in range(3, 9 * required_power + 1, 9)
                 if n % required_power == 1)
        term = Q(1)
        radical = 1
        for j in range(1, precision + 1):
            term *= Q(1 - degree * (j - 1), degree * j) * (q - 1)
            assert term.denominator % 2 and term.numerator % (1 << j) == 0
            radical += term.numerator * pow(term.denominator, -1, modulus)
        assert pow(radical, degree, modulus) == q % modulus
    for index in range(17):
        s = Q(index, 16)
        pullback = s * (3 - 4 * s)**2
        assert pullback == 1 - (1 - s) * (1 - 4 * s)**2
        assert 0 <= pullback <= 1
        if s in (Q(1, 4), 1):
            assert pullback == 1
    assert Q(1, 2) * Q(4, 3) == Q(2, 3)
    for x in (Q(2, 3), Q(5, 4), Q(3)):
        u = 2 * x**2 / (1 + x**2)
        assert x * (2 - u) == u / x
        assert u * (2 - u) == (2 - u) * (2 - (2 - u))
    print('Prescribed-degree radical comparisons for degrees 2 through 16 agree modulo 2^64.')


if __name__ == '__main__':
    fourier_polynomials()
    primitive_sums()
    reciprocal_controls()
    integral_arguments()
    central_degree_controls()
