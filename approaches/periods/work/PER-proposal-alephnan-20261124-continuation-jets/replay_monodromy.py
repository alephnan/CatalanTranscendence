"""Exact checks of the disk paths, the slope determinant and a finite parameter choice."""

from fractions import Fraction as Q
from itertools import pairwise
from math import comb, factorial, prod

GRID = 32
Point = tuple[int, int]


def path(vertices: list[Point]) -> list[Point]:
    """Walk the prescribed axis-aligned segments, taking steps of length 1/32."""
    points = [vertices[0]]
    for (x, y), (x1, y1) in pairwise(vertices):
        dx, dy = x1 - x, y1 - y
        assert (dx == 0) != (dy == 0)
        steps = abs(dx) + abs(dy)
        for j in range(1, steps + 1):
            points.append((x + j * (dx // steps), y + j * (dy // steps)))
    return points


def winding(loop: list[Point], center: Point) -> int:
    """Signed crossings to the right of center, with half-open vertical intervals."""
    px, py = center
    number = 0
    for (x, y), (z, w) in pairwise(loop):
        if x == z and x > px:
            if y <= py < w:
                number += 1
            if w <= py < y:
                number -= 1
    return number


def determinant(matrix: list[list[int]]) -> int:
    """Fraction-free elimination. The tested Vandermonde matrices need no pivot swaps."""
    matrix = [row[:] for row in matrix]
    previous = 1
    for i in range(len(matrix) - 1):
        pivot = matrix[i][i]
        assert pivot
        for r in range(i + 1, len(matrix)):
            for c in range(i + 1, len(matrix)):
                num = pivot * matrix[r][c] - matrix[r][i] * matrix[i][c]
                value, remainder = divmod(num, previous)
                assert remainder == 0
                matrix[r][c] = value
        previous = pivot
    return matrix[-1][-1]


def main() -> None:
    straight = path([(0, 0), (32, 0)])
    upper = path(
        [(32, 0), (32, 32), (8, 32), (8, 40), (-8, 40), (-8, 24),
         (8, 24), (8, 32), (32, 32), (32, 0)]
    )
    lower = [(x, -y) for x, y in upper]
    special_points = [(0, GRID), (0, -GRID), (0, 0)]
    for name, loop, expected in [
        ("upper", upper, [1, 0, 0]), ("lower", lower, [0, -1, 0])
    ]:
        windings = [winding(loop, point) for point in special_points]
        assert windings == expected and len(loop) - 1 == 176
        assert all(x*x + y*y > 4**2 for x, y in loop)
        print(f"{name} loop: {len(loop)-1} steps, windings at i,-i,0 = {windings}")

    for x, y in straight + upper + lower:
        assert x*x + y*y < (2*GRID - 4)**2
        assert all(x*x + (y - v)**2 >= 8**2 for v in [-GRID, GRID])
    assert len(straight) - 1 == 32
    print("radii 1/32, 1/16 and 1/8: every tested center has pole clearance >= 1/4")

    # Write Delta J as a multiple of pi and Delta T as a multiple of i*pi^2/2.
    # The two period maps follow independently from residues of omega and -log(r)*omega.
    for n in range(10):
        loops = [upper, lower] * n
        wi = sum(winding(loop, (0, GRID)) for loop in loops)
        wj = sum(winding(loop, (0, -GRID)) for loop in loops)
        assert (wi - wj, -wi - wj) == (2*n, 0)
        assert len(straight) - 1 + sum(len(loop)-1 for loop in loops) == 32 + 352*n
    print("0..9 loop pairs: Delta J/pi = 2m, Delta T/(i*pi^2/2) = 0, N_m = 32+352m")

    for j in range(10):
        for start, step in [(0, 1), (-3, 2), (7, -4)]:
            matrix = [[comb(j, b) * (start + step*m)**b for b in range(j+1)]
                      for m in range(j+1)]
            expected = prod(comb(j, b) for b in range(j+1))
            expected *= step**(j*(j+1)//2) * prod(factorial(v) for v in range(1, j+1))
            assert determinant(matrix) == expected
    print("30 exact slope determinants checked through order 9, with either spacing sign")

    # Absolute constants in the logarithmic-chart estimate. Use e<3 and pi<22/7.
    d0, eps = Q(1,128), Q(1,1280)
    assert 2*eps/(1-eps) < 3*eps < d0
    assert 4*d0 < Q(1,12)
    relative_r = 4*3*d0
    assert relative_r/(1-relative_r) < Q(1,4)
    for m in range(101):
        radius = Q(9,4) + 2*Q(22,7)*m
        assert 9*(1+m) >= radius
        assert 3/radius**2 >= Q(1,54*(1+m*m))
    assert 128 + 4*256 == 1152
    print("logarithmic charts: disk inclusions, 1152-step bound and 101 harmonic-weight checks")

    # k=1, h=1, d=2. For s=2^800, H_s <= 1+log(s) < 801 and log 2 < 1.
    s, lam = 2**800, 2**386
    assert 2*801*lam**2 + lam < s + 1 - lam
    exponent = (2*lam) // 2**(32 + 352)
    assert exponent == 8 and 4**exponent > 40*3**2
    print("k=1, d=2, h=1, lambda=2^386, s=2^800: c_s(lambda)<1 and 4^8>40*e^2")


if __name__ == "__main__":
    main()
