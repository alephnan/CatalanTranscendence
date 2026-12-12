"""Checks for two translated order flags. Python 3.10+, standard library."""
from fractions import Fraction as Q
from functools import cache
from math import comb, factorial

def budget(h, k):
    return (h+1)**2//4 - max(0, 2*h-k)**2//4

def budget_sum(h):
    """Sum budget(h,k) from h through 4h, inclusive."""
    q = h//2
    even = q*(q+1)*(2*q+1)//6
    r = (h+1)//2
    odd = (r-1)*r*(r+1)//3
    return (3*h+1)*((h+1)**2//4)-even-odd

def check_counts():
    count = 0
    for h in range(1, 101):
        r = h//2
        middle = h*r+2*sum(max(0, j-r) for j in range(h))
        assert middle == sum(min(h, 2*i) for i in range(1, h))
        assert budget_sum(h) == sum(budget(h, k) for k in range(h, 4*h+1))
        assert 3*budget_sum(h) >= 2*h**3
        for k in range(h, 4*h+1):
            # Codimension in the first k coefficients from the formal
            # matrix factorization, before using the two target flags.
            low = sum(min(k, 2*i+1) for i in range(h))
            assert budget(h, k) == low-middle
            count += 1
    print("Integer threshold checks", count)

@cache
def layer(D, r):
    # Record a finite lower bound in millionths, rounding down separately
    # on each block. The proof uses unrounded bounds.
    h = D//6
    if not h:
        return 0
    width = h*(D+1)-h*(h-1)//2
    amount = budget_sum(h)**2*10**6//(r*width)
    return amount + layer(D-h, r)

def controls():
    limit = Q(12, 1) * Q(4, 27) * Q(1, 6)**5 / (1-Q(5, 6)**4)
    assert limit == Q(8, 18117)
    assert limit * Q(3, 2) == Q(4, 6039)
    print("Limits", limit, limit*Q(3, 2))
    print("m rank reversal lower_ppm transverse_lower_ppm")
    for m in (36, 120, 360, 1080):
        rev = 2*comb(m+4, 5)
        rank = comb(m+3, 3)
        assert sum(2*comb(D+3, 4) for D in range(m+1)) == rev
        assert sum(comb(D+2, 2) for D in range(m+1)) == rank
        def lower(r):
            return sum(layer(D, r) for D in range(m+1))//rev
        print(m, rank, rev, lower(3), lower(2))

def matrix_rank(rows):
    pivots = {}
    for row in rows:
        v = list(map(Q, row))
        for i in range(len(v)):
            a = v[i]
            if not a:
                continue
            if i not in pivots:
                pivots[i] = [b/a for b in v]
                break
            v = [b-a*c for b, c in zip(v, pivots[i])]
    return len(pivots)

def change(h, k, tau):
    """Coefficients [z^d] of exp(tau z) Y C - C Y."""
    t = [Q(tau)**d/factorial(d) for d in range(h+k+1)]
    c = [(-1)**d*a for d, a in enumerate(t)]

    def item(d, j, i):
        value = sum(t[d-r]*comb(j+r, j)*c[j+r-i]
                    for r in range(max(0, i-j), min(h-j, d+1)))
        if d <= i and i-d <= j:
            value -= c[j+d-i]*comb(i, d)
        tail = -sum(t[d-r]*comb(j+r, j)*c[j+r-i]
                    for r in range(h-j, d+1))
        assert value == tail
        return value
    return [[[item(d, j, i) for i in range(h)] for j in range(h)]
            for d in range(k)]

def smith_checks():
    n = 0
    for h in range(1, 8):
        for tau in (Q(-1), Q(3, 5)):
            m = change(h, 2*h+2, tau)
            for k in sorted({h, 2*h-2, 2*h+2} - {0}):
                rows = [[m[a-b][j][i] if a >= b else 0
                         for b in range(k) for i in range(h)]
                        for a in range(k) for j in range(h)]
                rank = matrix_rank(rows)
                assert rank == h*k-sum(min(k, 2*i+1) for i in range(h))
                n += 1
    print("Truncated rank checks", n)

if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions for verification.")
    check_counts()
    smith_checks()
    controls()
