"""Exact sign, reflection and attainable-contact controls for the dyadic weight family."""
from fractions import Fraction
from math import comb, lcm


def twice_coefficients(exponent, bits, last):
    """Twice each centered-u coefficient modulo 2^bits, computed by differences."""
    modulus = 1 << (bits + last + 2)
    differences = [pow(2*i + 1, exponent, modulus) for i in range(1, last+1)]
    coefficients = [2]
    for j in range(1, last+1):
        divisor = 1 << (j-1)
        assert differences[0] % divisor == 0
        val = differences[0] // divisor
        coefficients.append(((-1)**j * val) % (1 << bits))
        differences = [(b-a) % modulus for a,b in zip(differences,differences[1:])]
    return coefficients


def evaluate(coefficients, x, modulus):
    value = 0
    for c in reversed(coefficients):
        value = (value*x + c) % modulus
    return value


def weight_checks():
    bits, last = 96, 112
    modulus = 1 << bits
    # Order after the truncation for twice the coefficients is >=v_2(last!).
    assert last - last.bit_count() >= bits
    euler = [1]
    for k in range(1, 29):
        euler.append(-sum(comb(k,j)*euler[j] for j in range(k) if (k-j)%2 == 0))
    for k, expected in enumerate(euler):
        coeffs = twice_coefficients(k,bits,last)
        assert all(n == 0 for n in coeffs[k+2:])
        assert evaluate(coeffs,1,modulus) == expected % modulus

    previous = None
    prior_eta = int("e635118835d684c6835894948845db",16) % modulus
    for w in range(10):
        coeffs = twice_coefficients(-w,bits,last)
        endpoint = evaluate(coeffs,1,modulus)
        for u in (-11,-3,-1,0,1,2,3,4,8,17):
            assert ((u*evaluate(coeffs,u,modulus)
                    -(-1)**w*(2-u)*evaluate(coeffs,2-u,modulus)) % modulus) == 0
        if w==0:
            assert coeffs == [2,modulus-1]+[0]*(last-1)
        else:
            derivative = sum(j*c for j,c in enumerate(coeffs)) % modulus
            assert (derivative + endpoint) % modulus == previous
        if w%2:
            assert endpoint==0 and derivative % 2 == 1
        else:
            assert endpoint%2
        if w==2:
            assert endpoint == prior_eta
        previous = endpoint
    print("29 polynomial Euler endpoints and 100 reflected evaluations checked modulo 2^96.")
    print("Odd simple roots, even derivative signs, f_0 and the signed weight-two endpoint agree.")


def solve(matrix, rhs):
    a = [list(map(Fraction,row))+[Fraction(q)] for row,q in zip(matrix,rhs)]
    n = len(a)
    for j in range(n):
        i = next(i for i in range(j,n) if a[i][j])
        a[i],a[j] = a[j],a[i]
        unit = a[j][j]
        a[j] = [x/unit for x in a[j]]
        for i in range(n):
            if i!=j:
                q = a[i][j]
                a[i] = [x-q*y for x,y in zip(a[i],a[j])]
    return [row[-1] for row in a]


def contact_check(p, k, w, order):
    n = (p**k - 1)//2
    assert n<order<=2*n
    prefix = [Fraction(1)]
    for j in range(1,order):
        prefix.append(sum(Fraction((-1)**t * comb(j-1,t-1), 2**j*(2*t+1)**w)
                          for t in range(1,j+1)))
    scale = p**(k*w)
    g = [scale*x for x in prefix]
    assert all(x.denominator%p for x in g)
    assert all(x.numerator%p==0 for x in g[:n]) and g[n].numerator%p
    t = order - n
    mat = [[g[n+i-j] for j in range(t)] for i in range(t)]
    B = solve(mat,[1]*t)
    product = [sum(B[j]*g[i-j] for j in range(min(t,i+1))) for i in range(order)]
    A = [1-x for x in product[:n]]
    assert [a+b for a,b in zip(A,product[:n])] + product[n:] == [1]*order
    denom = lcm(*(x.denominator for x in A+B))
    assert denom%p != 0
    c = denom*pow(denom,-1,p)
    assert c%p==1 and all((c*x).denominator==1 for x in A+B)
    print(f"p={p}, n={n}, M={order}, weight={w}: matched integral lift with constant endpoint 1 mod p.")


if __name__ == "__main__":
    weight_checks()
    contact_check(5,1,1,4)
    contact_check(5,2,1,19)
    contact_check(5,2,3,19)
    contact_check(3,2,5,8)
