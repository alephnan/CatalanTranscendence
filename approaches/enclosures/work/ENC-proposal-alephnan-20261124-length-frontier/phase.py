"""Run the independent whole-coefficient search with certified tail tables."""

import argparse
from fractions import Fraction
import itertools
import os
from pathlib import Path
import subprocess
import tempfile

HERE = Path(__file__).resolve().parent
SCALE = 1 << 104
GUARD = 1 << 264


def defining_interval(terms=280):
    # Euler-transform the alternating series directly by forward differences.
    # Each difference at 0 is a moment of (1-x²)^k against -log(x) dx,
    # hence lies between zero and one. The unsummed tail is at most 2^-terms.
    row = [Fraction(1, (2*k+1)**2) for k in range(terms)]
    partial = Fraction(0)
    for j in range(terms):
        partial += row[0] / (1 << (j+1))
        row = [a-b for a, b in zip(row, row[1:])]
    return partial, partial + Fraction(1, 1 << terms)


def rounded_powers(interval=None):
    lo, hi = defining_interval() if interval is None else interval

    def compute(a, b, count):
        base_lo, base_hi = (a*GUARD)//1, -((-b*GUARD)//1)
        lower = upper = GUARD
        floors = []
        for _ in range(count):
            value = lower*SCALE//GUARD
            if upper*SCALE > (value+1)*GUARD:
                raise ArithmeticError("the power is not certified to one scale unit")
            floors.append(value)
            lower = lower*base_lo//GUARD
            upper = -((-upper*base_hi)//GUARD)
        return floors

    return compute(1/hi,1/lo,33)[:0:-1] + compute(lo, hi, 1025)


def compile_search(exe):
    subprocess.run([os.environ.get("CXX","c++"), "-std=c++20", "-O3",
                    "-pthread", str(HERE/"phase.cpp"), "-o", str(exe)], check=True)


def candidates(exe, powers, length, cap, bits, threads=1):
    # If |P(G)| <= 2^-bits, its signed sum of integer power centers is
    # in this band for every polynomial of length exactly 'length'.
    if bits < 1:
        raise ValueError("threshold bits must be positive")
    return search_bound(exe, powers, length, cap, (SCALE >> bits)+length, threads)


def require_decreasing(powers, cap):
    # The leaf search starts at the last power >= its upper endpoint. If
    # that endpoint is a power, its index must be unique up to the cap,
    # including the transition from the cap to the next table entry.
    if cap < 0 or 32+cap+1 >= len(powers):
        raise ValueError("degree cap outside the power table")
    if any(powers[32+e] <= powers[33+e] for e in range(cap+1)):
        raise ArithmeticError("power centers are not strictly decreasing through the degree cap")


def search_bound(exe, powers, length, cap, bound, threads):
    require_decreasing(powers, cap)
    header = f"{length} {cap} {threads} {bound}\n"
    data = header + "\n".join(map(str,powers)) + "\n"
    result = subprocess.run([str(exe)], input=data, capture_output=True,
                            text=True, check=True)
    rows = []
    for line in result.stdout.splitlines():
        tag, *coeff = line.split()
        if tag != "candidate" or len(coeff) != length:
            raise ValueError("unexpected phase output")
        rows.append(tuple(map(int,coeff)))
    if len(set(rows)) != len(rows):
        raise ValueError("duplicate phase output")
    return rows


def control(exe):
    # This rational input gives an actual normalized polynomial root,
    # 2-3X. Dense coefficient enumeration includes both repeated signs and
    # the equality case at the chosen integer tolerance.
    x = Fraction(2,3)
    powers = rounded_powers((x,x))
    length, cap, bound = 5, 5, SCALE//500
    found = search_bound(exe,powers,length,cap,bound,2)
    expected = set()
    for rest in itertools.product(range(-length,length+1),repeat=cap):
        a = length - sum(map(abs,rest))
        if a <= 0:
            continue
        coeff = (a,*rest)
        if abs(sum(c*powers[32+j] for j,c in enumerate(coeff))) <= bound:
            expected.add(tuple((j+1)*(1 if c>0 else -1)
                               for j,c in enumerate(coeff) for _ in range(abs(c))))
    if set(found) != expected or (1,1,-2,-2,-2) not in expected:
        raise ArithmeticError("dense rational control failed")


def control_five(exe):
    # The chosen algebraic input is a root of a polynomial with 8 prefix
    # units and a 5-unit tail. It is close enough to G to exercise this
    # table inside its phase window. The root need not be identified with G.
    coeff = (2, -4, -2, 0, 2, 3)
    def evaluate(x):
        value = Fraction(0)
        for c in reversed(coeff):
            value = value*x+c
        return value
    a, b = Fraction(9159, 10000), Fraction(9161, 10000)
    if not evaluate(a) < 0 < evaluate(b):
        raise ArithmeticError("algebraic control bracket")
    for _ in range(300):
        middle = (a+b)/2
        if evaluate(middle) < 0:
            a = middle
        else:
            b = middle
    powers = rounded_powers((a, b))
    length, cap, bound = 13, 5, 13
    expected = set()
    def coefficients(word, budget, exponent, value):
        if exponent > cap:
            if budget == 0 and abs(value) <= bound:
                expected.add(word)
            return
        # Enumerate every dense coefficient independently of phase pruning.
        options = range(1, budget+1) if exponent == 0 else range(-budget, budget+1)
        for c in options:
            code = (exponent+1) * (-1 if c<0 else 1)
            coefficients(word + (code,)*abs(c), budget-abs(c), exponent+1,
                         value + c*powers[32+exponent])
    coefficients((), length, 0, 0)
    found = search_bound(exe, powers, length, cap, bound, 2)
    target = tuple((e+1)*(1 if c>0 else -1) for e,c in enumerate(coeff) for _ in range(abs(c)))
    if set(found) != expected or target not in expected:
        raise ArithmeticError("dense fifth-tail algebraic control failed")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("length", type=int)
    parser.add_argument("cap", type=int)
    parser.add_argument("bits", type=int)
    parser.add_argument("--threads", type=int, default=1)
    args = parser.parse_args()
    with tempfile.TemporaryDirectory() as scratch:
        exe = Path(scratch)/"phase"
        compile_search(exe)
        control(exe)
        if args.length >= 13:
            control_five(exe)
        for row in candidates(exe,rounded_powers(),args.length,args.cap,args.bits,args.threads):
            print("candidate", *row)
