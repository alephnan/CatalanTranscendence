"""Certified multi-prime reconstruction of the primitive determinant polynomial."""

from math import gcd, isqrt, prod
from subprocess import run

from pencil import integer_pencil


def primes_below_start():
    start = (1 << 29) - 1
    limit = isqrt(start)
    sieve = bytearray(b"\x01") * (limit + 1)
    sieve[:2] = b"\x00\x00"
    for p in range(2, isqrt(limit) + 1):
        if sieve[p]:
            count = (limit - p * p) // p + 1
            sieve[p * p :: p] = bytes(count)
    divisors = [p for p in range(3, limit + 1, 2) if sieve[p]]
    for k in range(start, start // 2, -2):
        if all(k % p for p in divisors if p * p <= k):
            yield k


def coefficient_bound(a, b):
    # Hadamard on |x|=1 and Cauchy's coefficient formula.
    norms = []
    for u, v in zip(a, b):
        squared = sum((abs(x) + abs(y)) ** 2 for x, y in zip(u, v))
        norms.append(isqrt(squared) + 1)
    return prod(norms)


def modular_reconstruction(index, executable):
    a, b, scale = integer_pencil(index)
    n = len(a)
    bound = coefficient_bound(a, b)
    matrix = [str(n)]
    for left, right in zip(a, b):
        matrix.append(" ".join(format(x, "x") for x in left + right))
    prefix = "\n".join(matrix) + "\n"
    primes = primes_below_start()
    modulus = 1
    degree = 44 * index
    coefficients = [0] * (degree + 1)
    while modulus <= 2 * bound:
        count = max(4, ((2 * bound // modulus).bit_length() + 27) // 28)
        candidates = [next(primes) for _ in range(count)]
        source = prefix + " ".join(map(str, candidates)) + "\n"
        data = run(
            [executable], input=source, text=True, capture_output=True, check=True
        )
        lines = data.stdout.splitlines()
        if len(lines) != len(candidates):
            raise ValueError("incomplete modular output")
        for p, line in zip(candidates, lines):
            prime, *residues = map(int, line.split())
            if prime != p:
                raise ValueError("wrong field returned")
            if not residues:
                continue  # constant matrix singular in this field
            if len(residues) != n + 1 or any(residues[degree + 1 :]):
                raise ValueError("degree bound violated")
            inverse = pow(modulus, -1, p)
            for k, x in enumerate(coefficients):
                t = ((residues[k] - x % p) * inverse) % p
                coefficients[k] = x + modulus * t
            modulus *= p
            if modulus > 2 * bound:
                break
    centered = [x - modulus if 2 * x > modulus else x for x in coefficients]
    if any(abs(x) > bound for x in centered):
        raise ValueError("coefficient bound violated")
    while len(centered) > 1 and centered[-1] == 0:
        centered.pop()
    content = gcd(*centered)
    if not content:
        raise ValueError("zero determinant polynomial")
    if centered[-1] < 0:
        content = -content
    return [x // content for x in centered], scale / content
