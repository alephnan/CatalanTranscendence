"""Targeted exact WZ checks; the selected rows are fixed in source."""

from fractions import Fraction
from functools import cache
from math import gcd, lcm
from pathlib import Path
import runpy

HERE = Path(__file__).resolve().parent
SOURCE = HERE.parent / "ENC-proposal-alephnan-20261128-alternative" / "replay.py"
wz = runpy.run_path(str(SOURCE))
horizontal = wz["horizontal"]
vertical = wz["vertical"]
valuation = wz["valuation"]
primes_up_to = wz["primes_up_to"]


@cache
def endpoint(row, column):
    bottom = wz["trunc"](2, column)
    result = bottom + sum((vertical(i, column) for i in range(row)), Fraction(0))
    other = sum((vertical(i, 0) for i in range(row)), Fraction(0))
    other += sum((horizontal(row, j) for j in range(column)), Fraction(0))
    assert result == other
    return result


def on_ray(row):
    return endpoint(row, 5*row // 7)


def order(row):
    return 8*row - 3*row.bit_count()


def check_determinants():
    assert on_ray(1) == Fraction(19, 18)
    assert on_ray(2) == Fraction(545449, 595350)
    assert on_ray(5) == Fraction(296698761849486253, 323919112048008750)
    for row in (1, 2, 5, 7, 35):
        assert on_ray(row) == wz["partial_fraction"](row, 5*row // 7)
    tested = zeros = 0
    for n in (1, 2, 7):
        middle_orders = []
        for m in (5*n - 1, 5*n, 5*n + 1):
            for r, s in ((n, m), (5*n, 5*m), (5*n, m)):
                x, y = on_ray(r), on_ray(s)
                q, d = x.denominator, y.denominator
                det = x.numerator*d - y.numerator*q
                div = gcd(q, d)
                linear = lcm(q, d) * (x - y)
                assert linear.denominator == 1 and linear == Fraction(det, div)
                assert valuation(q) == valuation(d) == 1
                upper = abs(horizontal(r, 5*r//7)) + abs(horizontal(s, 5*s//7))
                assert abs(x - y) < upper
                tested += 1
                if r == s:
                    assert det == 0
                    zeros += 1
                else:
                    assert valuation(linear) == order(min(r, s))
                    assert abs(linear) >= 2**order(min(r, s))
                if (r, s) == (5*n, m):
                    middle_orders.append("zero" if det == 0 else str(valuation(det)))
                if n == 1 and (r, s) == (5, 4):
                    assert (det, div) == (15776324650501423497216000, 5831652030750)
        print(f"n={n}: middle determinant orders at 5n-1,5n,5n+1 = "
              + ", ".join(middle_orders))
    assert (tested, zeros) == (27, 3)
    print("27 determinant controls: 24 nonzero, 3 identical middle rows")


def check_prime_witness():
    p = 79
    targets = {70: 21, 126: 41}
    for r, expected in targets.items():
        k = 5*r // 7
        value = on_ray(r)
        a, rem = divmod(r, p)
        m, y = divmod(k + (p-1)//2, p)
        delta, t = divmod(2*rem, p)
        assert y + t < p and valuation(value.denominator, p) == 2
        coarse = endpoint(a, m) + delta * horizontal(a, m) / 2
        chi = 1 if p % 4 == 1 else -1
        assert wz["residue"](p*p*value, p) == wz["residue"](chi*coarse, p) == expected
    print("Rows 70,126 at p=79: both valuations 2; p^2 R residues 21,41")


def check_sparse_candidates():
    expected = {7: (640, 156, 36), 14: (1352, 311, 66), 28: (2707, 622, 123)}
    for n, (expected_bits, cutoff_bits, expected_count) in expected.items():
        q_product = 1
        count = absent = 0
        for row in (n, 5*n):
            k = 5*row // 7
            q = on_ray(row).denominator
            q_product *= q
            bound = 2*k + 4*row
            for p in primes_up_to(bound):
                if p*p <= bound+1:
                    continue
                r = (2*row) % p
                y = (k + (p-1)//2) % p
                if y+r < p:
                    continue
                z = y+r-p+1
                assert (14*z - 19*r - 7 + 2*((5*row) % 7)) % p == 0
                count += 1
                absent += int(q % p != 0)
        assert (q_product.bit_length(), (4_844_179**n).bit_length(),
                count, absent) == (expected_bits, cutoff_bits, expected_count, 0)
        print(f"n={n}: product/cutoff bits {expected_bits}/{cutoff_bits}; "
              f"{count} carry instances, {absent} absent")


def check_exceptional_steps():
    tested = 0
    for p in (43, 47, 59, 67):
        half = (p-1)//2
        chi = 1 if p % 4 == 1 else -1
        for u in (0, 1, 2):
            for m in (0, 1, 3):
                if p <= 2*abs(2*m-1) + 8*(u+3):
                    continue
                col = m*p - half
                first = p*p*vertical(u*p + half, col)
                last = p*p*vertical((u+1)*p-1, col)
                assert wz["residue"](first, p) == wz["residue"](chi*horizontal(u,m)/2, p)
                assert wz["residue"](first + last, p) == wz["residue"](chi*vertical(u,m), p)
                if (p, u, m) == (43, 0, 0):
                    assert (wz["residue"](first, p), wz["residue"](last, p)) == (21, 9)
                tested += 1
    assert tested == 34
    print("34 exceptional vertical step pairs; p=43,u=m=0 residues 21,9")


def check_different_slopes():
    # exp(21 times the symmetric rate threshold) for slopes 2 and 5/7, ratio 2.
    top = 2**119 * 19**114
    bottom = 5**30 * 7**84
    for n in (7, 14, 28):
        product = endpoint(n, 2*n).denominator * on_ray(2*n).denominator
        assert product**21 * bottom**n > top**n
        print(f"Unequal slopes at n={n}: product bits {product.bit_length()}, "
              "above the symmetric cutoff")


if __name__ == "__main__":
    check_determinants()
    check_prime_witness()
    check_sparse_candidates()
    check_exceptional_steps()
    check_different_slopes()
