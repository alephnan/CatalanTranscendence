"""Additional finite checks of the block embedding, the odd identity and the rate."""
from fractions import Fraction
from math import gcd, lcm
import json


def check_embeddings():
    """Construct supports from original exponents, including both integer seams."""
    shapes = {"-": 0, "0": 0, "+": 0}
    for p in (7, 11, 17, 41):
        h = (p-1)//2
        for n in range(h, 5*p):
            m, d = divmod(n, p)
            for r in range(p):
                groups = [[j//p for j in range(start, stop+1) if j % p == r]
                          for start, stop in ((0,n),(h,n+h),(p,n+p-1))]
                order = len(range(r, 3*n+1, p))
                if d < h:
                    side, degrees, needed = "-", (m-1,m,m), 3*m
                    shift = -1 if r <= d else 0
                elif d == h:
                    side, degrees, needed = "0", (m,m,m), 3*m+1
                    shift = -1 if r < h else 0
                else:
                    side, degrees, needed = "+", (m,m+1,m+1), 3*m+2
                    shift = 1 if order < needed else 0
                if shift == -1:
                    assert 0 not in groups[1] and 0 not in groups[2] and order > 0
                    groups[0] = [j for j in groups[0] if j != 0]
                assert order + shift >= needed
                for i, powers in enumerate(groups):
                    start = int(i == 2 and side == "+")
                    assert all(start <= j+shift <= degrees[i] for j in powers)
                shapes[side] += 1
    print(f"Original exponent blocks embedded: lower={shapes['-']} "
          f"seam={shapes['0']} upper={shapes['+']}")


def odd_normal(m):
    """Build the two simultaneous Padé numerators from rational moment equations."""
    k = 2*m+1
    length = 3*m+3
    u = [Fraction(1, (2*j+1)**2) for j in range(length)]
    v = [sum(u[i]*u[j-i] for i in range(j+1)) for j in range(length)]
    matrix = []
    for moments, count in ((u,m+1),(v,m)):
        for j in range(count):
            matrix.append(moments[j:j+k] + [-moments[j+k]])
    for j in range(k):
        row = next(i for i in range(j,k) if matrix[i][j])
        matrix[j], matrix[row] = matrix[row], matrix[j]
        lead = matrix[j][j]
        matrix[j] = [x/lead for x in matrix[j]]
        for i in range(k):
            if i != j:
                factor = matrix[i][j]
                matrix[i] = [x-factor*y for x,y in zip(matrix[i],matrix[j])]
    reverse = [1] + [row[-1] for row in reversed(matrix)]
    at_minus_one = lambda a: sum((-1)**j * x for j,x in enumerate(a))
    values = [at_minus_one(reverse)]
    for moments, order in ((u,3*m+2),(v,3*m+1)):
        product = [sum(reverse[i]*moments[j-i] for i in range(min(k,j)+1))
                   for j in range(order)]
        assert not any(product[k:])
        values.append(at_minus_one(product[:k]))
    assert all(x > 0 for x in values)
    common = lcm(*(x.denominator for x in values))
    integers = [int(x*common) for x in values]
    content = gcd(*integers)
    return tuple(x//content for x in integers)


def check_odd():
    assert [odd_normal(m) for m in range(3)] == [
        (10,9,9), (54246708,49689414,45517603),
        (1172738751894058734198337500,1074188381316636454156942650,
         983919410881548817672935931)]
    print("3 positive simultaneous Padé normals and both remainder orders verified")


def check_rates(here):
    harmonic_tail = sum(Fraction(1,j) for j in range(34,67))
    # log(2) = 2 atanh(1/3), enclosed by the first 32 terms and a geometric tail.
    t = Fraction(1,3)
    lo = 2*sum(t**(2*k+1)/(2*k+1) for k in range(32))
    hi = lo + 2*t**65/(65*(1-t*t))
    w = [Fraction(65,33)+2*x-2*harmonic_tail for x in (lo,hi)]
    cert = here.parents[3]/"approaches/periods/work/PER-proposal-alephnan-20261128-hermite-arithmetic/certificate.json"
    constants = json.loads(cert.read_text(encoding="utf-8"))["constants"]
    intervals = [("covered width", w)]
    uncapped = []
    for label,key in (("quadratic", "cutoff"), ("all degrees", "all_degree_cutoff")):
        a,b,digits = constants[key]
        scale = 2*10**digits
        intervals.append((f"{label} fifth-power threshold",
                          [w[0]-Fraction(b,scale), w[1]-Fraction(a,scale)]))
        uncapped.append((f"{label} covered log-gcd threshold",
                         [6*w[0]-Fraction(2*b,10**digits),
                          6*w[1]-Fraction(2*a,10**digits)]))
    intervals.extend(uncapped)
    unit = Fraction(1,10**12)
    for (label,(lower,upper)), expected in zip(intervals,
            (1984733713812, 468934196941, 974200702565, 5845204215390, 7866270237884)):
        assert lower//unit == upper//unit == expected
        print(f"{label} in [{expected},{expected+1}] / 10^12")
