"""Build the original Litsey pencil and keep the signs of its reflected rows."""

from fractions import Fraction as F
from math import comb, lcm
from pathlib import Path
import sys

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "DET-proposal-alephnan-20261123-conjugate-minors"))
from blocks import DESIGN, arcsine, differences
from base_matrices import chebyshev_rows, rational_moments, row_form


def pencil(index, rows, columns):
    """Equations (2.1)–(2.4), restricted only after fixing the full design."""
    n, b, q, g, h = (v * index for v in DESIGN)
    shift = n + b + q + g - 1
    height = shift + h + 1
    first, second = rational_moments(height)
    max_degree = max(abs(r - g) for r in rows)
    cheb_t = chebyshev_rows(max_degree, 1)
    cheb_u = chebyshev_rows(max(0, max_degree - 1), 2)
    weights = differences(q)
    moment_slope = [4 * arcsine(i) for i in range(height)]

    # Applying the column filter to monomials before the row combinations
    # avoids recomputing the same q+1 moments for every Chebyshev row.
    col_m = []
    col_z = []
    col_l = []
    for i in range(height):
        m_row, z_row, l_row = [], [], []
        for k in columns:
            j = b + k
            m_value = sum(w * first[i][j+v] for v, w in enumerate(weights))
            z_value = sum(w * second[i][j+v] for v, w in enumerate(weights))
            l_value = sum(w * moment_slope[i-j-v] for v, w in enumerate(weights)
                          if i >= j + v)
            m_row.append(m_value)
            z_row.append(z_value)
            l_row.append(l_value)
        col_m.append(m_row)
        col_z.append(z_row)
        col_l.append(l_row)

    left, slope = [], []
    for r in rows:
        degree = abs(r - g)
        poly = row_form(cheb_t[degree], shift, h)
        companion = row_form(cheb_u[degree-1], shift, h) if degree else []
        factor = F(3 if r >= g else -3, 2)
        a_row, s_row = [], []
        for k in range(len(columns)):
            a = (sum(w * col_m[i][k] for i, w in poly)
                 - factor * sum(w * col_z[i][k] for i, w in companion))
            s = sum(w * col_l[i][k] for i, w in poly)
            a_row.append(a)
            s_row.append(s)
        left.append(a_row)
        slope.append(s_row)
    return left, slope


def paired(index, indices, left, slope, prime=None):
    """Return [upper slopes; differences], upper constants, and orientation."""
    g = 5 * index
    indices = list(indices)
    upper = [i for i in indices if i >= g]
    lower = sorted((i for i in indices if i < g), reverse=True)
    permutation = [indices.index(i) for i in upper + lower]
    inversions = sum(b < a for i, a in enumerate(permutation) for b in permutation[i+1:])
    orientation = (-1)**inversions
    half = pow(2, -1, prime) if prime else F(1, 2)
    upper_constants, slopes, differences_block = [], [], []
    for i in upper:
        j = indices.index(i)
        row = left[j]
        if i != g and 2*g-i in lower:
            partner = indices.index(2*g-i)
            if slope[partner] != slope[j]:
                raise ArithmeticError("Reflected slopes disagree")
            row = [half * (a+b) for a, b in zip(row, left[partner])]
        upper_constants.append([v % prime for v in row] if prime else list(row))
        slopes.append(slope[j])
    for i in lower:
        lo, hi = indices.index(i), indices.index(2*g-i)
        row = [a-b for a, b in zip(left[lo], left[hi])]
        differences_block.append([v % prime for v in row] if prime else row)
    return slopes + differences_block, upper_constants, orientation


def specialize(left, slope, x):
    return [[a+x*s for a, s in zip(previous, linear)]
            for previous, linear in zip(left, slope)]


def integral_rows(matrix):
    """Clear each rational row separately, including any augmented columns."""
    rows = []
    for row in matrix:
        den = lcm(*(v.denominator for v in row))
        rows.append([int(den * v) for v in row])
    return rows


def exact_divider(divisor, numerator_bits):
    """Use one reciprocal for a row of exact integer divisions.

    For |v| < 2^bits, multiplying by the rounded-down binary reciprocal
    with bits+1 places misses v/divisor by < 1/2. Round to the unique
    integer, then verify the product. This avoids dense long divisions.
    """
    shift = numerator_bits+1
    reciprocal = (1 << shift)//divisor
    half = 1 << (shift-1)

    def divide(value):
        quotient = (value*reciprocal+half) >> shift
        if quotient*divisor != value:
            raise ArithmeticError("Inexact fraction-free division")
        return quotient

    return divide


def projected_diagonal(stacked, constants, prime=None):
    """Diagonal of the upper block of constants times stacked^{-1}.

    Solve stacked * X = [I; 0], then take one dot product per upper row.
    Keeping the rational first-moment rows out of the elimination limits
    denominator growth. Bareiss returns its solutions times the last pivot.
    """
    n, m = len(stacked), len(constants)
    augmented = [list(row) + [int(i == j) for j in range(m)]
                 for i, row in enumerate(stacked)]
    work = augmented if prime else integral_rows(augmented)
    last = 1
    for k in range(n-1):
        pivot_row = next(i for i in range(k, n) if work[i][k])
        work[k], work[pivot_row] = work[pivot_row], work[k]
        pivot = work[k][k]
        if prime:
            inv = pow(last, -1, prime)
        else:
            bits = max(v.bit_length() for row in work[k:] for v in row[k:])
            divide = exact_divider(last, 2*bits+1)
        for i in range(k+1, n):
            row = work[i]
            factor = row[k]
            for j in range(k+1, n+m):
                numerator = pivot * row[j] - factor * work[k][j]
                if prime:
                    row[j] = numerator * inv % prime
                else:
                    row[j] = divide(numerator)
            row[k] = 0
        last = pivot
    scale = work[-1][n-1]
    if scale == 0:
        raise ArithmeticError("Singular top stack")
    solutions = [[0]*m for _ in range(n)]
    for i in reversed(range(n)):
        pivot = work[i][i]
        numerators = [scale * work[i][n+j] - sum(work[i][k] * solutions[k][j]
                                                    for k in range(i+1, n)) for j in range(m)]
        if prime:
            inv = pow(pivot, -1, prime)
            solutions[i] = [v*inv % prime for v in numerators]
        else:
            divide = exact_divider(pivot, max(v.bit_length() for v in numerators))
            solutions[i] = [divide(v) for v in numerators]
    diagonal = []
    for i, row in enumerate(constants):
        if prime:
            dot = sum(v*solutions[j][i] for j, v in enumerate(row))
            diagonal.append(dot * pow(scale, -1, prime) % prime)
        else:
            den = lcm(*(v.denominator for v in row))
            dot = sum(v.numerator*(den//v.denominator)*solutions[j][i]
                      for j, v in enumerate(row))
            diagonal.append(F(dot, den*scale))
    return diagonal


def interpolated_coefficients(values):
    """Newton interpolation at consecutive integers, converted to powers."""
    coeff = [F(0)] * len(values)
    basis = [F(1)]
    diff = list(values)
    for j in range(len(coeff)):
        for k, value in enumerate(basis):
            coeff[k] += diff[0]*value
        diff = [b-a for a, b in zip(diff, diff[1:])]
        next_basis = [F(0)] * (len(basis)+1)
        for k, value in enumerate(basis):
            next_basis[k] -= j*value/(j+1)
            next_basis[k+1] += value/(j+1)
        basis = next_basis
    return coeff


def shifted(coeff, center):
    return [sum(comb(i, j)*coeff[i]*center**(i-j) for i in range(j, len(coeff)))
            for j in range(len(coeff))]
