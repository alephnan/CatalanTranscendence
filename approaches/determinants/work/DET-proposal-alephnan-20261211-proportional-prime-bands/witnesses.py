"""Original integer contact solves and a separate local solve at n=44, p=17."""
from collections import Counter
from fractions import Fraction
from importlib.util import module_from_spec, spec_from_file_location
import json
from math import gcd, lcm, log


def valuation(value, prime):
    if not value:
        return float("inf")
    exponent = 0
    while value % prime == 0:
        value //= prime
        exponent += 1
    return exponent


def specialize(row):
    return sum((-1)**j * x for j, x in enumerate(row))


def check_full_jets(n, triple):
    """Recheck all original equations after an independent integer clearing."""
    a, b, c = triple
    assert all(len(row) == n+1 for row in triple) and c[0] == 0
    assert gcd(*(v for row in triple for v in row)) == 1
    d = lcm(*range(1, 6*n+2, 2))**2
    u = [d // (2*k+1)**2 for k in range(3*n+1)]
    square = [sum(u[j]*u[k-j] for j in range(k+1)) for k in range(3*n+1)]
    for k in range(3*n+1):
        value = d*d*a[k] if k <= n else 0
        value += sum(d*b[j]*u[k-j] + c[j]*square[k-j]
                     for j in range(min(k, n)+1))
        assert value == 0, (n, k)


def local_line(n, p, digits):
    """Resolve the original high equations over Z_p with controlled precision loss."""
    modulus = p**digits
    g = []
    for k in range(3*n+1):
        u = 2*k+1
        if u % p:
            g.append(p*p * pow(u*u, -1, modulus) % modulus)
        else:
            assert u % (p*p)
            g.append(pow((u//p)**2, -1, modulus))
    square = [sum(g[j]*g[k-j] for j in range(k+1)) % modulus
              for k in range(3*n+1)]
    rows = [[g[k-j] for j in range(n+1)] + [square[k-j] for j in range(1,n+1)]
            for k in range(n+1, 3*n+1)]
    original = [row[:] for row in rows]
    count = len(rows)
    order = list(range(count+1))
    depth, pivot_depths = 0, []
    for k in range(count):
        pivot = next(((i, j) for i in range(k, count)
                      for j in range(k, count+1) if rows[i][j] % p), None)
        while pivot is None:
            if modulus <= p:
                raise ArithmeticError("insufficient local precision")
            for i in range(k, count):
                rows[i][k:] = [u//p for u in rows[i][k:]]
            modulus //= p
            depth += 1
            pivot = next(((i,j) for i in range(k, count)
                          for j in range(k, count+1) if rows[i][j] % p), None)
        i, j = pivot
        rows[k], rows[i] = rows[i], rows[k]
        if j != k:
            for row in rows:
                row[k], row[j] = row[j], row[k]
            order[k], order[j] = order[j], order[k]
        inverse = pow(rows[k][k], -1, modulus)
        rows[k][k:] = [u*inverse % modulus for u in rows[k][k:]]
        for i in range(k+1, count):
            mult = rows[i][k]
            rows[i][k:] = [(u-mult*v) % modulus
                            for u,v in zip(rows[i][k:], rows[k][k:])]
        pivot_depths.append(depth)
    solution = [0]*count + [1]
    for k in reversed(range(count)):
        solution[k] = -sum(rows[k][j]*solution[j] for j in range(k+1,count+1)) % modulus
    x = [0]*(count+1)
    for j, coordinate in enumerate(order):
        x[coordinate] = solution[j]
    assert all(sum(v*y for v,y in zip(row,x)) % modulus == 0 for row in original)
    b, c = x[:n+1], [0]+x[n+1:]
    a = [-sum(b[j]*g[k-j] + c[j]*square[k-j] for j in range(k+1)) % modulus
         for k in range(n+1)]
    assert any(u % p for u in a)
    return (modulus, order[-1], Counter(pivot_depths), a,
            [specialize(row) % modulus for row in (a,b,c)])


def check_witnesses(here, emit):
    repo = here.parents[3]
    source = repo / "approaches/periods/work/PER-proposal-alephnan-20261128-specialization-gcd/replay.py"
    spec = spec_from_file_location("archived_contact", source)
    module = module_from_spec(spec)
    spec.loader.exec_module(module)
    bounds = module.previous.enclosure(512)
    records = []
    for n,p in ((23,13),(24,17),(44,17)):
        triple = module.original_triple(n)
        check_full_jets(n, triple)
        values = [specialize(row) for row in triple]
        d = gcd(*values)
        assert values[2]
        sign = 1 if values[2] > 0 else -1
        primitive = [sign*v//d for v in values]
        assert gcd(*primitive) == 1
        raw_vals = [valuation(v,p) for v in values]
        height = max(map(abs, primitive))
        norm = sum(map(abs, primitive))
        low, high = module.previous.polynomial_interval(primitive, bounds)
        assert low*high > 0
        exponent = module.previous.floor_log2(min(abs(low), abs(high))) - 16
        unit = Fraction(2)**exponent
        dyadic = [low//unit, -((-high)//unit), exponent]
        records.append(dict(n=n, prime=p, raw_gcd=d,
                            raw_valuations=raw_vals, degree=2, sign="positive leading",
                            primitive_ascending_hex=[hex(v) for v in primitive],
                            max_height_hex=hex(height), l1_norm_hex=hex(norm),
                            value_interval_dyadic=dyadic))
        print(f"n={n} p={p} full d={d} raw valuations={raw_vals} "
              f"primitive leading v={valuation(primitive[2],p)} "
              f"log(H)/n={log(norm)/n:.6f} P(G) in [{dyadic[0]},{dyadic[1]}]*2^{exponent}")
        if n == 24:
            assert (d,raw_vals) == (142606336,[1,3,5])
        if n == 44:
            assert (d,raw_vals) == (747667906887680,[1,2,4])
            modulus, free, depths, a, result = local_line(n,p,4)
            assert (modulus,free,depths,a[8] % p,result) == (
                289,88,{0:85,2:3},10,[153,150,124])
            assert (196*result[0]+200*result[1]+result[2]) % modulus == 0
            assert all(v%p**2 == 0 for v in triple[1])
            assert all(v%p**4 == 0 for v in triple[2])
            scale = pow(triple[2][-1]//p**4, -1, modulus)
            assert [scale*(v//p**(2*j)) % modulus for j,v in enumerate(values)] == result
            print(f"Direct local solve: 85 unit pivots, 3 at depth 2, "
                  f"scaled endpoints mod 289 = {result}")
    saved = here / "witnesses.json"
    serialized = json.dumps(records, indent=2)+"\n"
    if emit:
        saved.write_text(serialized, encoding="utf-8")
    else:
        assert saved.read_text(encoding="utf-8")==serialized
    print("All original contact equations, joint contents and witness records checked.")
