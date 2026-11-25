"""Exact scalar Pade basis and fixed-prime endpoint reduction controls."""

import argparse
import math
from fractions import Fraction as Q
from pathlib import Path


def choose(x, k):
    x = Q(x)
    answer = Q(1)
    for i in range(k):
        answer *= (x - i) / (i + 1)
    return answer


def series(r):
    return Q((-1)**r, (2*r+1)**2)


def harmonic(k):
    return sum((Q(1, i) for i in range(1, k+1)), Q(0))


def primitive(coefficients):
    denominator = math.lcm(*(x.denominator for x in coefficients))
    raw = [int(x*denominator) for x in coefficients]
    divisor = math.gcd(*raw)
    return [x//divisor for x in raw]


def centered(rows):
    n = len(rows)-1
    result = [0]*(n+1)
    for j, coefficient in enumerate(rows):
        for i in range(j+1):
            base = coefficient*math.comb(j, i)
            for h in range(n-j+1):
                result[i+h] += base*math.comb(n-j, h)*(-1)**h
    return result


def scalar_basis(n, order):
    t = order-n-1
    assert 1 <= t and 2*t <= n+1
    nodes = list(range(n+1, order))
    poles = [Q(2*j-1, 2) for j in range(n+1)]
    slopes = [sum(1/(node-pole) for pole in poles)
              - 2*(harmonic(i)-harmonic(t-1-i)) for i, node in enumerate(nodes)]
    basis = []
    for kind, count in (("double", n-2*t+1), ("cardinal", t)):
        for k in range(count):
            b = []
            for j, pole in enumerate(poles):
                if kind == "double":
                    value = choose(pole-nodes[0], t)**2 * choose(pole+Q(1, 2), k)
                else:
                    left = choose(pole-nodes[0], k)
                    right = choose(nodes[-1]-pole, t-1-k)
                    value = (left*right)**2 * (1+slopes[k]*(pole-nodes[k]))
                # n!/D'(a_j) contributes (-1)^(n-j)*binom(n, j).
                b.append((-1)**n * math.comb(n, j) * value)
            product = [sum(b[j]*series(r-j) for j in range(min(n, r)+1))
                       for r in range(order)]
            assert not any(product[n+1:])
            a = [-x for x in product[:n+1]]
            basis.append(primitive(centered(a)+centered(b)))
    return basis


def coordinates(columns, target):
    """Solve a possibly tall full-column-rank system, checking every row."""
    ncols = len(columns)
    rows = [[Q(x) for x in entries]+[Q(y)]
            for entries, y in zip(zip(*columns), target)]
    for i in range(ncols):
        pivot = next(j for j in range(i, len(rows)) if rows[j][i])
        rows[i], rows[pivot] = rows[pivot], rows[i]
        value = rows[i][i]
        rows[i] = [a/value for a in rows[i]]
        for j, row in enumerate(rows):
            if j != i and row[i]:
                value = row[i]
                rows[j] = [a-value*b for a, b in zip(row, rows[i])]
    assert all(not any(row) for row in rows[ncols:])
    return [row[-1] for row in rows[:ncols]]


def local_lift(n, order):
    scale = (2*n+1)**2
    g = [scale*series(i) for i in range(order)]
    size = order-n
    cols = [[g[r-i] for r in range(n, order)] for i in range(size)]
    v = coordinates(cols, [1]*size)
    u = [1-sum(v[i]*g[r-i] for i in range(min(r+1, size))) for r in range(n)]
    a = [Q(0)]*(n+1)
    b = a.copy()
    a[0] = 1
    for src, dst, weight in ((u, a, 1),(v, b, scale)):
        for i, x in enumerate(src):
            dst[i] -= x*weight
            dst[i+1] += x*weight
    assert sum(a) == 1 and sum(b) == 0
    raw = centered(a)+centered(b)
    d = math.lcm(*(Q(x).denominator for x in raw))
    d *= pow(d,-1, 5)
    return [int(d*x) for x in raw]


def reduce_class(w, basis):
    c = coordinates(basis, w)
    multiples = [5*math.floor(x/5+Q(1, 2)) for x in c]
    out = [a-sum(q*v for q, v in zip(multiples, entries))
           for a, entries in zip(w, zip(*basis))]
    assert all((a-b)%5 == 0 for a, b in zip(w, out))
    assert 2*max(map(abs, out)) <= 5*len(basis)*max(abs(x) for row in basis for x in row)
    return out


def check_centered(vector, n, order):
    def f_coeff(r):
        if r == 0:
            return Q(1)
        return sum(series(j)*math.comb(r-1, j-1) for j in range(1, r+1))/2**r

    f = [f_coeff(r) for r in range(order)]
    a, b = [vector[i:i+n+1] for i in (0, n+1)]

    def shift(row, r):
        return sum(row[i]*math.comb(i, r)*(-1)**(i-r) for i in range(r, n+1))

    for r in range(order):
        assert shift(a, r)+sum(shift(b, j)*f[r-j] for j in range(r+1)) == 0
    return a[0], b[0]


def moving_prime_control():
    """Tail equations at 19/12 and an exact constant after removing y zeros."""
    lam, theta = Q(19, 12), Q(21, 100)
    log2_hi = Q(7, 10)
    # exp(7/10) already exceeds 2 after four Taylor terms.
    assert sum(log2_hi**j/math.factorial(j) for j in range(4)) > 2
    cost_hi = (4 + (1+theta)*log2_hi
               + (2*(lam**2-1) + theta*(lam-1)*log2_hi)/(2-lam-theta))
    assert 1-lam/2 < theta < 2-lam and cost_hi < 20
    # At this small finite index, choose the integer m directly so that
    # both finite dimension inequalities hold without an asymptotic floor.
    n, order, m = 12, 19, 4
    t = order-n-1
    assert n-m >= t and order >= 2*(n-m)+2
    shift = [(-1)**(m-j)*math.comb(m, j) for j in range(m+1)]
    def tail_entry(r, i):
        return sum(x*series(r-i-j) for j,x in enumerate(shift))

    columns = [[tail_entry(r, i) for r in range(n+1, order)] for i in range(t)]
    target = [-tail_entry(r, t) for r in range(n+1, order)]
    v = coordinates(columns, target) + [Q(1)]
    b = [Q(0)]*(n+1)
    for i, x in enumerate(v):
        for j, a in enumerate(shift):
            b[i+j] += x*a
    product = [sum(b[j]*series(r-j) for j in range(min(r,n)+1)) for r in range(order)]
    assert not any(product[n+1:])
    raw = primitive(centered([-x for x in product[:n+1]]) + centered(b))
    a, b = raw[:n+1], raw[n+1:]
    j = next(i for i in range(n+1) if a[i] or b[i])
    assert j < m
    stripped = a[j:] + [0]*j + b[j:] + [0]*j
    value, slope = check_centered(stripped, n, order)
    assert value and not slope
    prime = next(q for q in range(n*n, 2*n*n+1) if value%q
                 and all(q%p for p in range(2, math.isqrt(q)+1)))
    assert value*pow(value,-1,prime)%prime == 1
    return (f"n=12, M=19, m=4: stripped order {j}, nonzero constant endpoint, "
            f"moving prime {prime}; 19/12 exponent <20")


def run():
    output = []
    for n, order in ((4, 6),(7, 12),(9, 15),(12, 18)):
        basis = scalar_basis(n, order)
        width = 2*(n+1)
        coordinates(basis, [0]*width)
        for v in basis:
            check_centered(v, n, order)
        t = order-n-1
        assert len(basis) == n+1-t
        output.append(f"n={n}, M={order}, tail={t}: full rank {len(basis)}, all centered jets zero")
    n, order = 12, 18
    w = local_lift(n, order)
    initial_constant, initial_slope = check_centered(w, n, order)
    assert initial_constant % 5 == 1 and initial_slope == 0
    basis = scalar_basis(n, order)
    # Add a known multiple to exercise reduction even if an initial lift is small.
    lifted = [a+500*b for a, b in zip(w, basis[0])]
    reduced = reduce_class(lifted, basis)
    a, b = check_centered(reduced, n, order)
    assert (a%5, b%5) == (1, 0)
    pivot = next(v for v in basis if v[n+1])
    exact = [primitive([pivot[n+1]*a-v[n+1]*b for a, b in zip(v, pivot)])
             for v in basis if v is not pivot]
    reduced_exact = reduce_class(w, exact)
    ca, cb = check_centered(reduced_exact, n, order)
    assert ca%5 == 1 and cb == 0
    output.append(f"p=5, k=2: raw reduced scalar endpoint mod 5 = ({a%5}, {b%5}); height = {max(map(abs, reduced))}")
    output.append(f"p=5, k=2: exact reduced scalar endpoint = {ca}; height = {max(map(abs, reduced_exact))}")
    output.append(moving_prime_control())
    return "\n".join(output)+"\n"


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--check", action="store_true")
    args = parser.parse_args()
    result = run()
    if args.check and result != Path(__file__).with_name("linear-height-output.txt").read_text():
        raise SystemExit("recorded linear-height certificate differs")
    print(result, end="")
