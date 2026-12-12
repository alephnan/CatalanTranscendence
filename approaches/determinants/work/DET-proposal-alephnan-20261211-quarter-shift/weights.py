"""All rational ratios for the three fixed, fully active configurations."""

from fractions import Fraction as Q
from functools import lru_cache
from itertools import combinations
from math import gcd, isqrt, lcm

from arithmetic import affine_savings, block_matrix, upper_integral
from curve import I
from finite import determinant, interpolate


EXCEPTIONS = tuple(sorted(map(Q, (
    "-5", "-4", "-3", "-7/3", "-2", "-1", "-2/3", "-4/9",
    "-1/3", "-7/27", "0", "1/3", "1",
))))
ACTIVE = [s for s in EXCEPTIONS if s not in (0, -1)]


def primitive(poly):
    assert any(poly)
    mult = lcm(*(v.denominator for v in poly))
    ints = [int(v*mult) for v in poly]
    while not ints[-1]:
        ints.pop()
    g = gcd(*ints)
    return [v//g for v in ints]


def remove_linear(poly, root):
    """Divide by X-root whenever the remainder vanishes."""
    while len(poly) > 1:
        rev = [poly[-1]]
        for v in reversed(poly[1:-1]):
            rev.append(v+root*rev[-1])
        if poly[0]+root*rev[-1]:
            break
        poly = primitive(rev[::-1])
    return poly


def exclude_roots(coeff):
    """Return a prime excluding any further rational root, or 1 for a constant."""
    poly = primitive(coeff)
    for s in EXCEPTIONS:
        poly = remove_linear(poly, s)
    if len(poly) == 1:
        return 1
    for p in range(13, 98):
        if any(p % d == 0 for d in range(2, isqrt(p)+1)) or poly[-1] % p == 0:
            continue
        if all(sum(c*x**j for j, c in enumerate(poly)) % p for x in range(p)):
            return p
    raise AssertionError("No root exclusion for residual polynomial")


@lru_cache(None)
def analyze(key):
    """Classify a singleton, or find a nonvanishing maximal minor."""
    _, _, common, size = key
    a, v = block_matrix((1, 0, -1), *key)
    b, w = block_matrix((0, 1, -1), *key)
    if size == 1:
        tag = (v[0], w[0])
        if common:
            x, y = a[0][0], b[0][0]
            if y:
                assert -x/y in EXCEPTIONS
            if x or y:
                return 0, None, 0
        return 1+common, tag, 0

    assert 1 <= common <= size <= common+1
    scale = lcm(*(x.denominator for m in (a, b) for row in m for x in row))
    for start in range(size-common+1):
        def minor(s):
            return determinant([[int(scale*(x+s*y)) for x, y in zip(row_a, row_b)]
                                for row_a, row_b in zip(a[start:start+common], b[start:start+common])])
        poly = interpolate(minor, common)
        if any(poly):
            return size-common, None, exclude_roots(poly)
    raise AssertionError("No generically full-rank minor")


def envelope(parts):
    """Upper bound the rule of §3, relaxing the slope constraint on larger blocks."""
    basic = [Q(0), Q(0)]
    free = [Q(0), Q(0)]
    tags = {}
    for key, width in parts:
        dim, tag, _ = analyze(key)
        dest = free if tag is None else tags.setdefault(tag, [Q(0), Q(0)])
        for j, length in enumerate(width):
            basic[j] += dim*length/2
            dest[j] += dim*length
    for (a, b), (c, d) in combinations(tags, 2):
        if b != d:
            assert (c-a)/(b-d) in EXCEPTIONS
    return {tuple(basic), tuple(free)} | {
        (free[0]+m, free[1]+t) for m, t in tags.values()
    }


def classify(case, bound, large, decay):
    cap = 2*(1+case.parameters[-1])
    # For all three nonzero weights the small-ratio rule is identical.
    base = bound + sum(v for _, _, _, v in large)/2
    lower = base
    by_ratio = dict.fromkeys(ACTIVE, base)
    for l, r, parts, _ in large:
        lower -= upper_integral(envelope(parts), l, r, cap)/2
        for s in ACTIVE:
            lines = affine_savings(parts, (1, s, -1-s))
            by_ratio[s] -= upper_integral(lines, l, r, cap)/2
    u, v, _ = case.weights
    assert by_ratio[Q(v, u)] == bound
    assert decay.hi < lower
    print(f"  Upper bound for D0-Lambda outside exception list in {I(decay.hi-lower).report()}")
    passed = []
    for s in ACTIVE:
        diff = decay-by_ratio[s]
        assert diff.lo > 0 or diff.hi < 0
        if diff.lo > 0:
            passed.append(s)
        print(f"    s={str(s):>5}  D0-Lambda={diff.report()}")
    expected = [Q(-4)] if case.slope == Q(1, 16) else [Q(-3), Q(-1, 3)]
    assert passed == expected
    print("  passing ratios = " + ", ".join(map(str, passed)))
    return {key for _, _, parts, _ in large for key, _ in parts if key[3] > 1}
