"""Exact controls for the odd Taylor poles, raw endpoint and top-column sections."""

from fractions import Fraction
from math import comb, factorial, lcm, log
from pathlib import Path
import sys


def convolve(left, right, length):
    result = [0] * length
    for i, x in enumerate(left[:length]):
        if x:
            for j, y in enumerate(right[:length - i]):
                result[i + j] += x * y
    return result


def catalan_jet(length):
    # [u^k] (u/(2-u))^i = 2^-k binom(k-1,i-1), for i>0.
    coefficients = [Fraction(1)]
    for k in range(1, length):
        value = sum(Fraction((-1)**i * comb(k-1, i-1), (2*i+1)**2)
                    for i in range(1, k+1))
        coefficients.append(value / 2**k)
    return coefficients


def endpoint_residue(m):
    return [int(i in (0, m // 2, m)) for i in range(m + 1)]


def specialize(columns, powers, derivative, length):
    result = [0] * length
    for degree in range(derivative, len(columns)):
        factor = comb(degree, derivative)
        term = convolve(columns[degree], powers[degree - derivative], length)
        for i, entry in enumerate(term):
            result[i] += factor * entry
    return result


def to_centered(column):
    # column is in u, while the measured coefficients are in y=u-1.
    return [sum(comb(k, j) * column[k] for k in range(j, len(column)))
            for j in range(len(column))]


def impose_endpoint(columns, m, order):
    target = endpoint_residue(m)
    for a, column in enumerate(columns):
        column[order] += target[a] - sum(column)
    centered = [to_centered(column) for column in columns]
    assert [column[0] for column in centered] == target
    assert all(Fraction(c).denominator == 1 for column in centered for c in column)
    return centered


def derivative_controls():
    # A genuine mixed form with exact endpoint S and ambient degree exceeding p.
    # D X^(m-1)(X-f_<M(u)) is integral and already has the required contact.
    m = 18
    verified_rows = exact_twos = 0
    for prime in (5, 7, 11, 13, 17):
        ell = (prime - 1) // 2
        order = 4 * ell + 1
        assert prime**2 > 2 * order
        germ = catalan_jet(order + 1)
        den = lcm(*(v.denominator for v in germ[:order]))
        columns = [[0] * (order + 1) for _ in range(m + 1)]
        columns[m][0] = den
        columns[m - 1][:order] = [-den * v for v in germ[:order]]
        impose_endpoint(columns, m, order)
        powers = [[1]]
        for _ in range(m):
            powers.append(convolve(powers[-1], germ, order + 1))
        matched = specialize(columns, powers, 0, order + 1)
        assert all(c == 0 for c in matched[:order])
        for a in range(1, 1 + (order - 1) // ell):
            jet = specialize(columns, powers, a, order)
            for t in range(min(ell, order - a * ell)):
                value = Fraction(jet[t])
                assert value.denominator % prime
                assert value.numerator % (prime**2) == 0
                bound = 2**t * factorial(3*t)**2
                assert (bound * value).denominator == 1
                verified_rows += 1
                exact_twos += value.numerator % (prime**3) != 0
    assert exact_twos > 0
    print(f"Mixed raw S, m=18, 5 primes, {verified_rows} partial derivative rows, "
          f"{exact_twos} with exact valuation two")


def top_column_controls():
    # Use u^q [D(X-f_<ell)]^m and a u^M correction for the exact endpoint.
    # A(u-1) first survives mod p^2 at q. We test that boundary as well.
    for n, m, order, prime in ((64, 2, 56, 11), (100, 6, 75, 13),
                                (168, 6, 160, 19)):
        ell = (prime - 1) // 2
        q = order - m * ell
        t = q // prime - 1
        assert 0 < t and order <= n and prime**2 > 2 * order
        germ = catalan_jet(order + 1)
        prefix = germ[:ell]
        den = lcm(*(v.denominator for v in prefix))
        assert den % prime
        prefix_powers = [[1]]
        for _ in range(m):
            prefix_powers.append(convolve(prefix_powers[-1], prefix, order + 1))
        columns = [[0] * (order + 1) for _ in range(m + 1)]
        for a, column in enumerate(columns):
            mult = den**m * comb(m, a) * (-1)**(m-a)
            for i, v in enumerate(prefix_powers[m-a][:order + 1 - q]):
                column[q + i] += mult * v
        centered = impose_endpoint(columns, m, order)
        # Compose the defining power directly before and after the endpoint correction.
        tail = [0] * ell + germ[ell:]
        product = [1]
        for _ in range(m):
            product = convolve(product, tail, order + 1)
        first = den**m * product[order - q]
        correction = sum(endpoint_residue(m)) - den**m * (1 - sum(prefix))**m
        assert all(v == 0 for v in product[:order - q]) and first + correction != 0
        powers = [[1]]
        for _ in range(m):
            powers.append(convolve(powers[-1], germ, order + 1))
        actual = specialize(columns, powers, 0, order + 1)
        assert all(v == 0 for v in actual[:order]) and actual[order] == first + correction
        assert all(c % (prime**2) == 0 for c in columns[m][:q])
        assert columns[m][q] % (prime**2)
        top = [int(v) for v in centered[m]]
        check_prime_sections({i: c for i, c in enumerate(top) if c}, prime, t)
        positive_multiples = sum(c % prime**2 != 0 for c in top[prime::prime])
        assert positive_multiples >= t
        section_rows = 0
        for r in range(prime):
            section = top[r::prime]
            for j in range(t):
                value = sum((-1)**(k-j) * comb(k, j) * section[k]
                            for k in range(j, len(section)))
                assert value % (prime**2) == 0
                section_rows += 1
        print(f"Top column n={n} m={m} M={order} p={prime} first unit at {q}, "
              f"{section_rows} signed section rows, {positive_multiples} positive multiples")


def check_prime_sections(coefficients, prime, t):
    support = list(coefficients)
    counts = [0] * prime
    for i in support:
        counts[i % prime] += 1
    divisible = collisions = 0
    for i, value in coefficients.items():
        collision = any(j != i and (i-j) % prime**2 == 0 for j in support)
        divisible += value % prime**2 == 0
        collisions += collision
        if not collision and value % prime**2:
            assert counts[i % prime] >= t + 1
    size = len(support)
    variance_numerator = prime * sum(n*n for n in counts) - size**2
    # Exact Fourier energy after summing over all nonzero frequencies mod prime.
    assert variance_numerator == sum(
        prime - 1 if (i-j) % prime == 0 else -1 for i in support for j in support
    )
    needed = size - Fraction(size**2 + variance_numerator, prime * (t+1))
    assert divisible + collisions >= needed
    return divisible, collisions, needed


def collision_control():
    # A=(1+y^(p^2))^2 has repeated positions modulo p^2.
    p, n, m, order = 23, 1296, 6, 216
    q = order - m * ((p-1) // 2)
    t = q // p - 1
    terms = [(0, 1), (p*p, 2), (2*p*p, 1)]
    assert t == 5 and terms[-1][0] <= n
    for j in range(q):
        jet = sum(a * (-1)**(i-j) * comb(i, j) for i, a in terms if i >= j)
        assert jet % (p*p) == 0
    assert len(terms) < t + 1
    assert len({i % (p*p) for i, _ in terms}) == 1
    divisible, collisions, needed = check_prime_sections(dict(terms), p, t)
    assert collisions and divisible < needed
    print(f"Collision control p=23: {len(terms)} terms in one class, "
          f"jet zero through {q-1} mod 529")


def rate_scales():
    # Leading expressions only. Unknown constants in the proofs do not give
    # finite height bounds for these individual s values.
    for k in (6, 18, 54):
        s = 3**k
        n = s**8
        upper = s * log(s)
        lower = s**(4/3) / log(2*n)**(2/3)
        print(f"Rate illustration k={k}: s log s={upper:.6e}, "
              f"s^(4/3)/log(2n)^(2/3)={lower:.6e}")


def main():
    derivative_controls()
    top_column_controls()
    collision_control()
    rate_scales()


if __name__ == "__main__":
    if sys.argv[1:] == ["--check"]:
        from contextlib import redirect_stdout
        from io import StringIO

        result = StringIO()
        with redirect_stdout(result):
            main()
        output = result.getvalue()
        if output != Path(__file__).with_name("output.txt").read_text(encoding="utf-8"):
            raise SystemExit("Output differs from output.txt")
        print(output, end="")
    elif sys.argv[1:]:
        raise SystemExit("usage: replay.py [--check]")
    else:
        main()
