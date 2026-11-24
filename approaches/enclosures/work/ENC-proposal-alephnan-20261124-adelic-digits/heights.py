"""Exclude bounded-height numerical identities on the remaining planes and lines."""
import argparse
from pathlib import Path

BITS = 10240
GUARD = 64
HEIGHT = 10**1000
BASE = 4096
PUBLISHED = {2: 36864, 3: -30720, 4: -30720, 6: -6144, 7: -1536,
             9: 2304, 10: 2304, 11: 384, 12: 1536, 14: 768, 15: 480,
             19: 24, 20: -120, 21: -36, 22: 48, 23: -6}
CASES = [
    ('plane 12,24', [{12: 1}, {24: 1}]),
    ('plane 8,12,24', [{8: 4, 12: -9}, {24: 1}]),
    ('plane 12,16,24', [{12: -36, 16: 1}, {24: 1}]),
    ('line 8,24', [{8: 64, 24: -9}]),
    ('line 16,24', [{16: 4, 24: -9}]),
]


def ceildiv(a, b):
    return -((-a) // b)


def bbp_bounds(coefficients, bits):
    """Integer enclosing endpoints for 2**bits times the exact BBP value."""
    count = (bits + 11) // 12
    lo = 0
    for k in range(count):
        shift = 12 * (k + 1)
        for j, c in coefficients.items():
            lo += (c << bits) // ((24*k + j)**2 << shift)
    trunc_error = ceildiv(sum(map(abs, coefficients.values())) << bits,
                          (BASE-1) << (12*count))
    hi = lo + len(coefficients)*count
    return lo - trunc_error, hi + trunc_error


def catalan_bounds(bits):
    """Independently evaluate ENC-0001 with directed rounding at every moment."""
    scale = 1 << bits
    jl = jh = il = ih = scale
    lo = hi = 0
    for n in range(bits):
        lo += il >> (n+1)
        hi += ceildiv(ih, 1 << (n+1))
        a = 2*(n+1)
        b = a+1
        il, ih = a*(b*il+jl) // (b*b), ceildiv(a*(b*ih+jh), b*b)
        jl, jh = a*jl // b, ceildiv(a*jh, b)
    # Every later I_n <= 1, hence the scaled remaining tail is <= 1.
    return lo, hi + 1


def nearest(numerator, denominator):
    return (2*numerator + denominator) // (2*denominator)


def dot(a, b):
    return sum(x*y for x, y in zip(a, b))


def subtract(a, multiple, b):
    return [x-multiple*y for x,y in zip(a,b)]


def reduce_basis(rows):
    """Integral size reductions and swaps for ranks 2 and 3."""
    k = 1
    while k < len(rows):
        a, b = rows[:2]
        aa, ab = dot(a,a), dot(a,b)
        if k == 1:
            b = rows[1] = subtract(b, nearest(ab, aa), a)
            ordered = 4 * dot(b,b) >= 3 * aa
        else:
            c = rows[2]
            ac = dot(a,c)
            det2 = aa*dot(b,b)-ab*ab
            c = subtract(c, nearest(aa*dot(b,c)-ab*ac, det2), b)
            c = rows[2] = subtract(c, nearest(dot(a,c), aa), a)
            ordered = 4 * (aa*dot(c,c) - dot(a,c)**2) >= 3 * det2
        if ordered:
            k += 1
        else:
            rows[k-1], rows[k] = rows[k], rows[k-1]
            k = max(1, k-1)
    return rows


def leading_determinants(basis):
    a, b = basis[:2]
    aa, ab, bb = dot(a,a), dot(a,b), dot(b,b)
    dets = [1, aa, aa*bb-ab*ab]
    if len(basis) == 3:
        c = basis[2]
        ac, bc, cc = dot(a,c), dot(b,c), dot(c,c)
        dets.append(aa*(bb*cc-bc*bc) - ab*(ab*cc-bc*ac) + ac*(ab*bc-bb*ac))
    return dets


def certificate():
    bits = BITS + GUARD
    direct = catalan_bounds(bits)
    published = bbp_bounds(PUBLISHED, bits)
    assert max(direct[0], published[0]) <= min(direct[1], published[1])
    report = [f'G intervals intersect at integer scale 2^{bits} (BBP and directed Euler moments)',
              f'common-height limit: 10^1000; lattice scale: 2^{BITS}']
    for label, formulas in CASES:
        intervals = [direct] + [bbp_bounds(f,bits) for f in formulas]
        values = [lo >> GUARD for lo, hi in intervals]
        assert all((v << GUARD) <= lo <= hi < ((v + 2) << GUARD)
                   for v, (lo,hi) in zip(values,intervals))
        d = len(values)
        basis = [[int(i == j) for j in range(d)] + [v] for i,v in enumerate(values)]
        basis = reduce_basis(basis)
        # The initial identity minor and unimodular row operations preserve the lattice.
        assert leading_determinants([row[:-1] for row in basis])[-1] == 1
        assert all(row[-1] == dot(row[:-1],values) for row in basis)
        dets = leading_determinants(basis)
        target = (d + 4*d*d) * HEIGHT**2
        margins = []
        for i in range(1, d+1):
            assert dets[i] > dets[i-1] * target
            margins.append((dets[i] // (dets[i-1]*target)).bit_length()-1)
        report.append(f'{label}: rank {d}; floor log2 Gram-Schmidt squared margins {margins}')
    return '\n'.join(report) + '\n'


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--check', action='store_true')
    args = parser.parse_args()
    output = certificate()
    if args.check and output != Path(__file__).with_name('heights.txt').read_text():
        raise SystemExit('height certificate mismatch')
    print(output,end='')
