"""Reconstruct Litsey's complete prime-index polynomial through integer CRT."""

import argparse
from fractions import Fraction
import gzip
from importlib.util import module_from_spec, spec_from_file_location
from itertools import islice
import json
from math import gcd, lcm
from pathlib import Path
import subprocess
import sys


HERE = Path(__file__).resolve().parent
ARCHIVE = HERE.parent / "DET-proposal-alephnan-20261122-conjugate"
SIGNED = HERE.parent / "DET-proposal-signed-conjugate-followup"
sys.path.insert(0, str(ARCHIVE))
from reconstruct import coefficient_bound, primes_below_start


def litsey_rows(index):
    spec = spec_from_file_location("litsey_original_rows", SIGNED / "pencil.py")
    module = module_from_spec(spec)
    spec.loader.exec_module(module)
    return module.pencil(index, range(58 * index), range(58 * index))


def integer_rows(left, slope):
    matrix = []
    row_scale = Fraction(1)
    for a, b in zip(left, slope):
        row = a + b
        denominator = lcm(*(value.denominator for value in row))
        integers = [int(value * denominator) for value in row]
        common = gcd(*integers)
        if not common:
            raise ArithmeticError("zero row in original pencil")
        matrix.append([x // common for x in integers])
        row_scale *= Fraction(denominator, common)
    return matrix, row_scale


def reconstruct(index, engine):
    degree = 53 * index
    rows, scale = integer_rows(*litsey_rows(index))
    size = len(rows)
    limit = coefficient_bound([r[:size] for r in rows], [r[size:] for r in rows])
    fields = primes_below_start()
    modulus = 1
    coefficients = [0] * (degree + 1)
    used = 0
    prefix = str(size) + "\n" + "\n".join(
        " ".join(format(x, "x") for x in row) for row in rows
    ) + "\n"
    while modulus <= 2 * limit:
        count = max(4, ((2 * limit // modulus).bit_length() + 27) // 28)
        primes = list(islice(fields, count))
        computed = subprocess.run(
            [str(engine)], input=prefix + " ".join(map(str, primes)) + "\n",
            text=True, capture_output=True, check=True,
        )
        output = computed.stdout.splitlines()
        if len(output) != len(primes):
            raise ArithmeticError("missing modular determinants")
        for p, line in zip(primes, output):
            field, *residues = map(int, line.split())
            if field != p:
                raise ArithmeticError("wrong field")
            if not residues:  # A(0) singular in this field
                continue
            if len(residues) != size + 1 or any(residues[degree + 1:]):
                raise ArithmeticError("unexpected polynomial degree")
            inverse = pow(modulus, -1, p)
            for j, old in enumerate(coefficients):
                delta = (residues[j] - old) * inverse % p
                coefficients[j] = old + modulus * delta
            modulus *= p
            used += 1
            if modulus > 2 * limit:
                break
    centered = [x - modulus if 2 * x > modulus else x for x in coefficients]
    if max(map(abs, centered)) > limit or not centered[-1]:
        raise ArithmeticError("Hadamard bound or exact leading term failed")
    content = gcd(*centered) * (1 if centered[-1] > 0 else -1)
    primitive = [value // content for value in centered]
    multiplier = scale / content
    return {
        "index": index,
        "degree": degree,
        "ascending_primitive_hex": [hex(value) for value in primitive],
        "Delta_to_positive_primitive_hex":
            [hex(multiplier.numerator), hex(multiplier.denominator)],
        "height_hex": hex(max(map(abs, primitive))),
        "length_hex": hex(sum(map(abs, primitive))),
        "CRT_primes_used": used,
        "Hadamard_coefficient_bound_bits": limit.bit_length(),
        "CRT_modulus_bits": modulus.bit_length(),
    }


def record_file(index):
    return HERE / ("polynomial-" + str(index) + ".json.gz")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--engine", required=True, type=Path,
                        help="compiled modular_pencil.cpp from the September archive")
    parser.add_argument("--index", required=True, type=int, choices=(1, 2))
    parser.add_argument("--write", action="store_true",
                        help="write the designated record, otherwise compare with it")
    args = parser.parse_args()
    result = reconstruct(args.index, args.engine.resolve())
    destination = record_file(args.index)
    if args.write:
        data = (json.dumps(result, separators=(",", ":")) + "\n").encode("ascii")
        destination.write_bytes(gzip.compress(data, compresslevel=9, mtime=0))
    else:
        with gzip.open(destination, "rt", encoding="ascii") as source:
            if json.load(source) != result:
                raise SystemExit("FAIL: different coefficients or normalization")
    print(f"N={args.index} degree={result['degree']} "
          f"CRT_primes={result['CRT_primes_used']} "
          f"modulus_bits={result['CRT_modulus_bits']} "
          f"bound_bits={result['Hadamard_coefficient_bound_bits']} PASS")
